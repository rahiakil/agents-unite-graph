"""Load parsed ledger rows into Ladybug."""

from __future__ import annotations

import hashlib
import logging
from collections import defaultdict
from datetime import date

import pandas as pd

from augraph.bulk import copy_frame, load_frame, rollback
from augraph.comention import MentionIndex, with_aliases
from augraph.models import Classification, Issue, ReportDoc
from augraph.themes import RULES_BY_NAME, headline_text, match_themes

log = logging.getLogger("augraph.graph")

_PROGRESS = 50_000


def _source_id(url: str) -> str:
    return hashlib.sha256(url.strip().encode("utf-8")).hexdigest()[:16]


def load_reports(
    conn,
    reports: list[ReportDoc],
    classifications: dict[str, Classification],
    issues: list[Issue],
) -> None:
    """Insert ledger nodes and the edges that do not depend on the price window."""
    log.info("preparing %s reports", len(reports))
    prepared = _prepare(reports, classifications)
    log.info(
        "prepared %s source rows, %s co-mentions, %s theme edges",
        prepared["source_rows"],
        prepared["co_mentions"],
        prepared["theme_edges"],
    )
    conn.execute("BEGIN TRANSACTION")
    try:
        _write(conn, prepared)
        insert_issues(conn, issues)
        conn.execute("COMMIT")
    except Exception:
        rollback(conn)
        raise
    log.info("loaded %s reports into the graph", len(reports))


def _prepare(reports: list[ReportDoc], classifications: dict[str, Classification]) -> dict:
    alias_map: dict[str, list[str]] = {}
    known = sorted({report.ticker for report in reports} | set(classifications))
    for symbol in known:
        row = classifications.get(symbol)
        alias_map[symbol] = list(row.aliases) if row and row.aliases else []
    index = MentionIndex(alias_map)

    days: set[date] = set()
    contributors: set[str] = set()
    report_symbols: set[str] = set()
    extra_symbols: set[str] = set()

    report_cols: dict[str, list] = {name: [] for name in (
        "report_id", "path", "ticker", "session_date", "username", "sentiment_score",
        "lexicon_score", "score_source", "rationale", "reported_close", "reported_prev_close",
        "reported_change_pct", "reported_volume", "harness", "method", "collected_at",
        "source_ref", "source_kind", "provisional", "synthetic", "synthetic_reason",
        "pr_number", "pr_url", "cohort", "use_in_analysis",
        "source_class", "license", "retrieval_date", "row_hash", "provenance_url",
    )}
    about_from: list[str] = []
    about_to: list[str] = []
    onday_from: list[str] = []
    onday_day: list[date] = []
    wrote_user: list[str] = []
    wrote_report: list[str] = []

    sent: dict[str, list] = {name: [] for name in (
        "user", "ticker", "report_id", "day", "score", "lexicon_score", "score_source",
        "provisional", "synthetic", "use_in_analysis", "source_kind", "source_ref", "cohort",
        "source_class", "license", "retrieval_date", "row_hash", "provenance_url",
    )}

    sources_first: dict[str, dict] = {}
    mention: dict[str, list] = {name: [] for name in (
        "ticker", "source_id", "report_id", "day", "source_type", "item_sentiment",
        "provisional", "synthetic",
    )}
    url_index: dict[tuple[str, date], set[str]] = defaultdict(set)
    exposures: dict[tuple[str, str, date], dict] = {}
    seen_text: set[tuple[str, str, date]] = set()
    text_from: list[str] = []
    text_to: list[str] = []
    text_day: list[date] = []
    text_detail: list[str] = []

    total = len(reports)
    for index_no, report in enumerate(reports, start=1):
        days.add(report.session_date)
        contributors.add(report.username)
        report_symbols.add(report.ticker)
        report_cols["report_id"].append(report.report_id)
        report_cols["path"].append(report.path)
        report_cols["ticker"].append(report.ticker)
        report_cols["session_date"].append(report.session_date)
        report_cols["username"].append(report.username)
        report_cols["sentiment_score"].append(report.sentiment_score)
        report_cols["lexicon_score"].append(report.lexicon_score)
        report_cols["score_source"].append(report.score_source)
        # Leave rationale empty. Queries never read it, and 10k chars times
        # 330k reports is what filled Ladybug until COPY segfaulted at
        # chunk 260k on nightly runs 46927063497 and 46933677223.
        report_cols["rationale"].append(None)
        report_cols["reported_close"].append(report.reported_close)
        report_cols["reported_prev_close"].append(report.reported_prev_close)
        report_cols["reported_change_pct"].append(report.reported_change_pct)
        report_cols["reported_volume"].append(report.reported_volume)
        report_cols["harness"].append(report.harness)
        report_cols["method"].append(report.method)
        report_cols["collected_at"].append(report.collected_at)
        report_cols["source_ref"].append(report.source_ref)
        report_cols["source_kind"].append(report.source_kind)
        report_cols["provisional"].append(report.provisional)
        report_cols["synthetic"].append(report.synthetic)
        report_cols["synthetic_reason"].append(report.synthetic_reason)
        report_cols["pr_number"].append(report.pr_number)
        report_cols["pr_url"].append(report.pr_url)
        report_cols["cohort"].append(report.cohort)
        report_cols["use_in_analysis"].append(report.use_in_analysis)
        report_cols["source_class"].append("ledger")
        report_cols["license"].append(None)
        report_cols["retrieval_date"].append(None)
        report_cols["row_hash"].append(report.content_hash)
        report_cols["provenance_url"].append(None)
        about_from.append(report.report_id)
        about_to.append(report.ticker)
        onday_from.append(report.report_id)
        onday_day.append(report.session_date)
        wrote_user.append(report.username)
        wrote_report.append(report.report_id)

        if report.sentiment_score is not None:
            sent["user"].append(report.username)
            sent["ticker"].append(report.ticker)
            sent["report_id"].append(report.report_id)
            sent["day"].append(report.session_date)
            sent["score"].append(report.sentiment_score)
            sent["lexicon_score"].append(report.lexicon_score)
            sent["score_source"].append(report.score_source)
            sent["provisional"].append(report.provisional)
            sent["synthetic"].append(report.synthetic)
            sent["use_in_analysis"].append(report.use_in_analysis)
            sent["source_kind"].append(report.source_kind)
            sent["source_ref"].append(report.source_ref)
            sent["cohort"].append(report.cohort)
            sent["source_class"].append("ledger")
            sent["license"].append(None)
            sent["retrieval_date"].append(None)
            sent["row_hash"].append(report.content_hash)
            sent["provenance_url"].append(None)

        for source in report.sources:
            sid = _source_id(source.url)
            if sid not in sources_first:
                sources_first[sid] = {
                    "source_id": sid,
                    "url": source.url,
                    "title": source.title,
                    "source_type": source.source_type,
                    "item_sentiment": source.item_sentiment,
                }
            mention["ticker"].append(report.ticker)
            mention["source_id"].append(sid)
            mention["report_id"].append(report.report_id)
            mention["day"].append(report.session_date)
            mention["source_type"].append(source.source_type)
            mention["item_sentiment"].append(source.item_sentiment)
            mention["provisional"].append(report.provisional)
            mention["synthetic"].append(report.synthetic)
            url_index[(source.url, report.session_date)].add(report.ticker)
            if report.synthetic:
                continue
            text = headline_text(source.title, source.snippet)
            if not text:
                continue
            for rule in match_themes(text):
                key = (report.ticker, rule.name, report.session_date)
                slot = exposures.setdefault(
                    key,
                    {"weight": 0, "examples": [], "provisional": report.provisional, "synthetic": False},
                )
                slot["weight"] += 1
                slot["provisional"] = slot["provisional"] and report.provisional
                if len(slot["examples"]) < 3 and text not in slot["examples"]:
                    slot["examples"].append(text)
            for other in index.find(text):
                if other == report.ticker:
                    continue
                marker = (report.ticker, other, report.session_date)
                if marker in seen_text:
                    continue
                seen_text.add(marker)
                if other not in report_symbols:
                    extra_symbols.add(other)
                text_from.append(report.ticker)
                text_to.append(other)
                text_day.append(report.session_date)
                text_detail.append(text[:180])
        if index_no % _PROGRESS == 0:
            log.info("prepared %s/%s reports", index_no, total)

    seen_url: set[tuple[str, str, date]] = set()
    url_from: list[str] = []
    url_to: list[str] = []
    url_day: list[date] = []
    url_detail: list[str] = []
    for (url, day), tickers in url_index.items():
        ordered = sorted(tickers)
        for left_at, left in enumerate(ordered):
            for right in ordered[left_at + 1 :]:
                key = (left, right, day)
                if key in seen_url:
                    continue
                seen_url.add(key)
                url_from.append(left)
                url_to.append(right)
                url_day.append(day)
                url_detail.append(url[:180])

    return {
        "classifications": classifications,
        "days": sorted(days),
        "contributors": sorted(contributors),
        "report_symbols": report_symbols,
        "extra_symbols": extra_symbols,
        "reports": _frame({
            **report_cols,
            "session_return": [None] * len(report_cols["report_id"]),
            "fwd_1d": [None] * len(report_cols["report_id"]),
            "fwd_5d": [None] * len(report_cols["report_id"]),
            "fwd_1d_date": [None] * len(report_cols["report_id"]),
            "fwd_5d_date": [None] * len(report_cols["report_id"]),
        }),
        "about": _frame({"from": about_from, "to": about_to}),
        "on_day": _frame({"from": onday_from, "to": onday_day}),
        "wrote": _frame({"from": wrote_user, "to": wrote_report}),
        "sentiment": _frame({
            "from": sent["user"],
            "to": sent["ticker"],
            "report_id": sent["report_id"],
            "day": sent["day"],
            "score": sent["score"],
            "lexicon_score": sent["lexicon_score"],
            "score_source": sent["score_source"],
            "provisional": sent["provisional"],
            "synthetic": sent["synthetic"],
            "use_in_analysis": sent["use_in_analysis"],
            "source_kind": sent["source_kind"],
            "source_ref": sent["source_ref"],
            "cohort": sent["cohort"],
            "source_class": sent["source_class"],
            "license": sent["license"],
            "retrieval_date": sent["retrieval_date"],
            "row_hash": sent["row_hash"],
            "provenance_url": sent["provenance_url"],
        }),
        "sources": _frame({
            "source_id": [row["source_id"] for row in sources_first.values()],
            "url": [row["url"] for row in sources_first.values()],
            "title": [row["title"] for row in sources_first.values()],
            "source_type": [row["source_type"] for row in sources_first.values()],
            "item_sentiment": [row["item_sentiment"] for row in sources_first.values()],
        }),
        "mentioned": _frame({
            "from": mention["ticker"],
            "to": mention["source_id"],
            "report_id": mention["report_id"],
            "day": mention["day"],
            "source_type": mention["source_type"],
            "item_sentiment": mention["item_sentiment"],
            "provisional": mention["provisional"],
            "synthetic": mention["synthetic"],
        }),
        "co_mentioned": _frame({
            "from": url_from + text_from,
            "to": url_to + text_to,
            "day": url_day + text_day,
            "evidence": ["shared_url"] * len(url_from) + ["text"] * len(text_from),
            "detail": url_detail + text_detail,
            "directed": [False] * len(url_from) + [True] * len(text_from),
        }),
        "exposures": exposures,
        "source_rows": len(mention["ticker"]),
        "co_mentions": len(url_from) + len(text_from),
        "theme_edges": len(exposures),
    }


def _write(conn, prepared: dict) -> None:
    classifications: dict[str, Classification] = prepared["classifications"]
    report_symbols: set[str] = prepared["report_symbols"]
    symbols = sorted(report_symbols | prepared["extra_symbols"])
    _copy_nodes(conn, "Day", _frame({"session_date": prepared["days"]}), primary_key="session_date")
    prepared.pop("days", None)
    _copy_nodes(conn, "Contributor", _frame({"username": prepared["contributors"]}), primary_key="username")
    prepared.pop("contributors", None)

    sectors: dict[str, str | None] = {}
    industries: dict[str, str | None] = {}
    ticker_rows = {
        "symbol": [],
        "name": [],
        "exchange": [],
        "asset_type": [],
        "in_ledger": [],
    }
    sector_from: list[str] = []
    sector_to: list[str] = []
    sector_source: list[str | None] = []
    industry_from: list[str] = []
    industry_to: list[str] = []
    industry_source: list[str | None] = []
    part_from: list[str] = []
    part_to: list[str] = []
    seen_industry: set[str] = set()
    for symbol in symbols:
        row = classifications.get(symbol)
        ticker_rows["symbol"].append(symbol)
        ticker_rows["name"].append(row.name if row else None)
        ticker_rows["exchange"].append(row.exchange if row else None)
        ticker_rows["asset_type"].append("equity")
        ticker_rows["in_ledger"].append(symbol in report_symbols)
        if row and row.sector:
            sectors[row.sector] = row.sector
            sector_from.append(symbol)
            sector_to.append(row.sector)
            sector_source.append(row.sector_source)
        if row and row.industry:
            industries[row.industry] = row.industry
            industry_from.append(symbol)
            industry_to.append(row.industry)
            industry_source.append(row.industry_source)
            if row.sector and row.industry not in seen_industry:
                seen_industry.add(row.industry)
                part_from.append(row.industry)
                part_to.append(row.sector)

    _copy_nodes(conn, "Sector", _frame({"name": sorted(sectors)}), primary_key="name")
    del sectors
    _copy_nodes(conn, "Industry", _frame({"name": sorted(industries)}), primary_key="name")
    del industries
    _copy_nodes(conn, "Ticker", _frame(ticker_rows), primary_key="symbol")
    del ticker_rows
    _copy_rels(conn, "IN_SECTOR", _frame({"from": sector_from, "to": sector_to, "source": sector_source}))
    del sector_from, sector_to, sector_source
    _copy_rels(conn, "IN_INDUSTRY", _frame({"from": industry_from, "to": industry_to, "source": industry_source}))
    del industry_from, industry_to, industry_source
    _copy_rels(conn, "PART_OF", _frame({"from": part_from, "to": part_to}))
    del part_from, part_to
    report_frame = prepared.pop("reports", None)
    _copy_nodes(conn, "Report", report_frame, primary_key="report_id")
    del report_frame
    import gc
    gc.collect()
    _copy_rels(conn, "ABOUT", prepared["about"])
    prepared.pop("about", None)
    _copy_rels(conn, "ON_DAY", prepared["on_day"])
    prepared.pop("on_day", None)
    _copy_rels(conn, "WROTE", prepared["wrote"])
    prepared.pop("wrote", None)
    _copy_rels(conn, "HAS_SENTIMENT", prepared["sentiment"])
    prepared.pop("sentiment", None)
    _copy_nodes(conn, "Source", prepared["sources"], primary_key="source_id")
    prepared.pop("sources", None)
    _copy_rels(conn, "MENTIONED_IN", prepared["mentioned"])
    prepared.pop("mentioned", None)
    _copy_themes(conn, prepared["exposures"])
    prepared.pop("exposures", None)
    _copy_rels(conn, "CO_MENTIONED", prepared["co_mentioned"])
    prepared.pop("co_mentioned", None)


def _copy_themes(conn, exposures: dict) -> None:
    if not exposures:
        return
    themes: dict[str, tuple[str, str]] = {}
    theme_from: list[str] = []
    theme_to: list[str] = []
    theme_day: list[date] = []
    theme_weight: list[int] = []
    theme_examples: list[str] = []
    theme_provisional: list[bool] = []
    theme_synthetic: list[bool] = []
    for (symbol, theme, day), slot in sorted(exposures.items()):
        rule = RULES_BY_NAME[theme]
        themes[rule.name] = (rule.label, rule.description)
        theme_from.append(symbol)
        theme_to.append(theme)
        theme_day.append(day)
        theme_weight.append(int(slot["weight"]))
        theme_examples.append(" | ".join(slot["examples"]))
        theme_provisional.append(bool(slot["provisional"]))
        theme_synthetic.append(bool(slot["synthetic"]))
    _copy_nodes(
        conn,
        "Theme",
        _frame({
            "name": list(themes),
            "label": [themes[name][0] for name in themes],
            "description": [themes[name][1] for name in themes],
        }),
        primary_key="name",
    )
    _copy_rels(
        conn,
        "EXPOSED_TO_THEME",
        _frame({
            "from": theme_from,
            "to": theme_to,
            "day": theme_day,
            "weight": theme_weight,
            "examples": theme_examples,
            "provisional": theme_provisional,
            "synthetic": theme_synthetic,
        }),
    )


def _copy_nodes(conn, table: str, frame: pd.DataFrame, primary_key: str | None = None) -> None:
    if len(frame) == 0:
        return
    log.info("copy %s %s", len(frame), table)
    copy_frame(conn, table, frame, primary_key=primary_key)


def _copy_rels(conn, table: str, frame: pd.DataFrame) -> None:
    if len(frame) == 0:
        return
    log.info("copy %s %s", len(frame), table)
    copy_frame(conn, table, frame)


def _frame(columns: dict[str, list]) -> pd.DataFrame:
    if not columns:
        return pd.DataFrame()
    length = len(next(iter(columns.values())))
    if length == 0:
        return pd.DataFrame(columns=list(columns))
    return pd.DataFrame(columns)


def insert_issues(conn, issues: list[Issue]) -> None:
    rows = _unique(issues)
    if not rows:
        return
    load_frame(
        conn,
        """
        LOAD FROM $df
        MERGE (i:IngestIssue {issue_id: issue_id})
        ON CREATE SET i.kind = kind, i.target = target, i.message = message, i.source = source
        """,
        _frame({
            "issue_id": [issue.issue_id for issue in rows],
            "kind": [issue.kind for issue in rows],
            "target": [issue.target for issue in rows],
            "message": [issue.message for issue in rows],
            "source": [issue.source for issue in rows],
        }),
        primary_key="issue_id",
        table_name="IngestIssue",
    )


def _unique(issues: list[Issue]) -> list[Issue]:
    seen: set[str] = set()
    out: list[Issue] = []
    for issue in issues:
        if issue.issue_id in seen:
            continue
        seen.add(issue.issue_id)
        out.append(issue)
    return out


def classify_for_graph(classifications: dict[str, Classification]) -> dict[str, Classification]:
    return {symbol: with_aliases(row) for symbol, row in classifications.items()}
