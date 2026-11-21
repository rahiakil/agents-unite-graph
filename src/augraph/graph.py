"""Load parsed ledger rows into Ladybug."""

from __future__ import annotations

import hashlib
from collections import defaultdict
from datetime import date

from augraph.comention import text_mentions, with_aliases
from augraph.models import Classification, Issue, ReportDoc
from augraph.themes import RULES_BY_NAME, headline_text, match_themes


def _source_id(url: str) -> str:
    return hashlib.sha256(url.strip().encode("utf-8")).hexdigest()[:16]


def load_reports(
    conn,
    reports: list[ReportDoc],
    classifications: dict[str, Classification],
    issues: list[Issue],
) -> None:
    """Insert ledger nodes and the edges that do not depend on the price window."""
    conn.execute("BEGIN TRANSACTION")
    try:
        _insert(conn, reports, classifications, issues)
        conn.execute("COMMIT")
    except Exception:
        conn.execute("ROLLBACK")
        raise


def _insert(conn, reports: list[ReportDoc], classifications: dict[str, Classification], issues: list[Issue]) -> None:
    days: set[date] = set()
    contributors: set[str] = set()
    for report in reports:
        days.add(report.session_date)
        contributors.add(report.username)
    for day in sorted(days):
        conn.execute("MERGE (d:Day {session_date: $d})", {"d": day})
    for username in sorted(contributors):
        conn.execute("MERGE (c:Contributor {username: $u})", {"u": username})

    symbols = {report.ticker for report in reports}
    for symbol in sorted(symbols):
        _ensure_ticker(conn, symbol, classifications, in_ledger=True)

    insert_issues(conn, issues)

    exposures: dict[tuple[str, str, date], dict] = {}
    url_index: dict[tuple[str, date], set[str]] = defaultdict(set)

    for report in reports:
        conn.execute(
            """
            CREATE (r:Report {
                report_id: $report_id,
                path: $path,
                ticker: $ticker,
                session_date: $session_date,
                username: $username,
                sentiment_score: $sentiment_score,
                lexicon_score: $lexicon_score,
                score_source: $score_source,
                rationale: $rationale,
                reported_close: $reported_close,
                reported_prev_close: $reported_prev_close,
                reported_change_pct: $reported_change_pct,
                reported_volume: $reported_volume,
                harness: $harness,
                method: $method,
                collected_at: $collected_at,
                source_ref: $source_ref,
                source_kind: $source_kind,
                provisional: $provisional,
                synthetic: $synthetic,
                synthetic_reason: $synthetic_reason,
                pr_number: $pr_number,
                pr_url: $pr_url,
                cohort: $cohort,
                use_in_analysis: $use_in_analysis
            })
            """,
            {
                "report_id": report.report_id,
                "path": report.path,
                "ticker": report.ticker,
                "session_date": report.session_date,
                "username": report.username,
                "sentiment_score": report.sentiment_score,
                "lexicon_score": report.lexicon_score,
                "score_source": report.score_source,
                "rationale": report.rationale,
                "reported_close": report.reported_close,
                "reported_prev_close": report.reported_prev_close,
                "reported_change_pct": report.reported_change_pct,
                "reported_volume": report.reported_volume,
                "harness": report.harness,
                "method": report.method,
                "collected_at": report.collected_at,
                "source_ref": report.source_ref,
                "source_kind": report.source_kind,
                "provisional": report.provisional,
                "synthetic": report.synthetic,
                "synthetic_reason": report.synthetic_reason,
                "pr_number": report.pr_number,
                "pr_url": report.pr_url,
                "cohort": report.cohort,
                "use_in_analysis": report.use_in_analysis,
            },
        )
        conn.execute(
            """
            MATCH (r:Report {report_id: $id}), (t:Ticker {symbol: $ticker}), (d:Day {session_date: $day}), (c:Contributor {username: $user})
            CREATE (r)-[:ABOUT]->(t)
            CREATE (r)-[:ON_DAY]->(d)
            CREATE (c)-[:WROTE]->(r)
            """,
            {"id": report.report_id, "ticker": report.ticker, "day": report.session_date, "user": report.username},
        )
        if report.sentiment_score is not None:
            conn.execute(
                """
                MATCH (c:Contributor {username: $user}), (t:Ticker {symbol: $ticker})
                CREATE (c)-[:HAS_SENTIMENT {
                    report_id: $report_id,
                    day: $day,
                    score: $score,
                    lexicon_score: $lexicon_score,
                    score_source: $score_source,
                    provisional: $provisional,
                    synthetic: $synthetic,
                    use_in_analysis: $use_in_analysis,
                    source_kind: $source_kind,
                    source_ref: $source_ref,
                    cohort: $cohort,
                    session_return: NULL,
                    fwd_1d: NULL,
                    fwd_5d: NULL,
                    fwd_1d_date: NULL,
                    fwd_5d_date: NULL
                }]->(t)
                """,
                {
                    "user": report.username,
                    "ticker": report.ticker,
                    "report_id": report.report_id,
                    "day": report.session_date,
                    "score": report.sentiment_score,
                    "lexicon_score": report.lexicon_score,
                    "score_source": report.score_source,
                    "provisional": report.provisional,
                    "synthetic": report.synthetic,
                    "use_in_analysis": report.use_in_analysis,
                    "source_kind": report.source_kind,
                    "source_ref": report.source_ref,
                    "cohort": report.cohort,
                },
            )

        for source in report.sources:
            sid = _source_id(source.url)
            conn.execute(
                """
                MERGE (s:Source {source_id: $id})
                ON CREATE SET s.url = $url, s.title = $title, s.source_type = $source_type, s.item_sentiment = $item_sentiment
                """,
                {
                    "id": sid,
                    "url": source.url,
                    "title": source.title,
                    "source_type": source.source_type,
                    "item_sentiment": source.item_sentiment,
                },
            )
            conn.execute(
                """
                MATCH (t:Ticker {symbol: $ticker}), (s:Source {source_id: $id})
                CREATE (t)-[:MENTIONED_IN {
                    report_id: $report_id,
                    day: $day,
                    source_type: $source_type,
                    item_sentiment: $item_sentiment,
                    provisional: $provisional,
                    synthetic: $synthetic
                }]->(s)
                """,
                {
                    "ticker": report.ticker,
                    "id": sid,
                    "report_id": report.report_id,
                    "day": report.session_date,
                    "source_type": source.source_type,
                    "item_sentiment": source.item_sentiment,
                    "provisional": report.provisional,
                    "synthetic": report.synthetic,
                },
            )
            url_index[(source.url, report.session_date)].add(report.ticker)
            if report.synthetic:
                continue
            text = headline_text(source.title, source.snippet)
            for rule in match_themes(text):
                key = (report.ticker, rule.name, report.session_date)
                slot = exposures.setdefault(
                    key,
                    {"weight": 0, "examples": [], "provisional": report.provisional, "synthetic": False},
                )
                slot["weight"] += 1
                slot["provisional"] = slot["provisional"] and report.provisional
                if text and len(slot["examples"]) < 3 and text not in slot["examples"]:
                    slot["examples"].append(text)

    _co_mentions(conn, reports, classifications, url_index)
    _exposures(conn, exposures)


def _ensure_ticker(
    conn,
    symbol: str,
    classifications: dict[str, Classification],
    in_ledger: bool,
    asset_type: str = "equity",
) -> None:
    row = classifications.get(symbol)
    name = row.name if row else None
    exchange = row.exchange if row else None
    conn.execute(
        """
        MERGE (t:Ticker {symbol: $symbol})
        ON CREATE SET t.name = $name, t.exchange = $exchange, t.asset_type = $asset_type, t.in_ledger = $in_ledger
        ON MATCH SET t.in_ledger = t.in_ledger OR $in_ledger
        """,
        {
            "symbol": symbol,
            "name": name,
            "exchange": exchange,
            "asset_type": asset_type,
            "in_ledger": in_ledger,
        },
    )
    if row and row.sector:
        conn.execute("MERGE (s:Sector {name: $name})", {"name": row.sector})
        conn.execute(
            """
            MATCH (t:Ticker {symbol: $symbol}), (s:Sector {name: $sector})
            MERGE (t)-[e:IN_SECTOR]->(s)
            ON CREATE SET e.source = $source
            """,
            {"symbol": symbol, "sector": row.sector, "source": row.sector_source},
        )
    if row and row.industry:
        conn.execute("MERGE (i:Industry {name: $name})", {"name": row.industry})
        conn.execute(
            """
            MATCH (t:Ticker {symbol: $symbol}), (i:Industry {name: $industry})
            MERGE (t)-[e:IN_INDUSTRY]->(i)
            ON CREATE SET e.source = $source
            """,
            {"symbol": symbol, "industry": row.industry, "source": row.industry_source},
        )
        if row.sector:
            conn.execute(
                """
                MATCH (i:Industry {name: $industry}), (s:Sector {name: $sector})
                MERGE (i)-[:PART_OF]->(s)
                """,
                {"industry": row.industry, "sector": row.sector},
            )


def _co_mentions(conn, reports: list[ReportDoc], classifications: dict[str, Classification], url_index) -> None:
    known = sorted({report.ticker for report in reports} | set(classifications))
    alias_map = {}
    for symbol in known:
        row = classifications.get(symbol)
        alias_map[symbol] = row.aliases if row else []

    seen_url: set[tuple[str, str, date]] = set()
    for (url, day), tickers in url_index.items():
        ordered = sorted(tickers)
        for i, left in enumerate(ordered):
            for right in ordered[i + 1 :]:
                key = (left, right, day)
                if key in seen_url:
                    continue
                seen_url.add(key)
                _ensure_ticker(conn, left, classifications, in_ledger=left in {r.ticker for r in reports})
                _ensure_ticker(conn, right, classifications, in_ledger=right in {r.ticker for r in reports})
                conn.execute(
                    """
                    MATCH (a:Ticker {symbol: $a}), (b:Ticker {symbol: $b})
                    CREATE (a)-[:CO_MENTIONED {day: $day, evidence: 'shared_url', detail: $detail, directed: false}]->(b)
                    """,
                    {"a": left, "b": right, "day": day, "detail": url[:180]},
                )

    seen_text: set[tuple[str, str, date, str]] = set()
    ledger_symbols = {report.ticker for report in reports}
    for report in reports:
        if report.synthetic:
            continue
        for source in report.sources:
            text = headline_text(source.title, source.snippet)
            if not text:
                continue
            for other in known:
                if other == report.ticker:
                    continue
                if not text_mentions(text, other, alias_map.get(other, [])):
                    continue
                marker = (report.ticker, other, report.session_date, "text")
                if marker in seen_text:
                    continue
                seen_text.add(marker)
                _ensure_ticker(conn, other, classifications, in_ledger=other in ledger_symbols)
                conn.execute(
                    """
                    MATCH (a:Ticker {symbol: $a}), (b:Ticker {symbol: $b})
                    CREATE (a)-[:CO_MENTIONED {day: $day, evidence: 'text', detail: $detail, directed: true}]->(b)
                    """,
                    {
                        "a": report.ticker,
                        "b": other,
                        "day": report.session_date,
                        "detail": text[:180],
                    },
                )


def _exposures(conn, exposures: dict) -> None:
    for (symbol, theme, day), slot in sorted(exposures.items()):
        rule = RULES_BY_NAME[theme]
        conn.execute(
            """
            MERGE (th:Theme {name: $name})
            ON CREATE SET th.label = $label, th.description = $description
            """,
            {"name": rule.name, "label": rule.label, "description": rule.description},
        )
        conn.execute(
            """
            MATCH (t:Ticker {symbol: $symbol}), (th:Theme {name: $theme})
            CREATE (t)-[:EXPOSED_TO_THEME {
                day: $day,
                weight: $weight,
                examples: $examples,
                provisional: $provisional,
                synthetic: $synthetic
            }]->(th)
            """,
            {
                "symbol": symbol,
                "theme": theme,
                "day": day,
                "weight": int(slot["weight"]),
                "examples": " | ".join(slot["examples"]),
                "provisional": bool(slot["provisional"]),
                "synthetic": bool(slot["synthetic"]),
            },
        )


def insert_issues(conn, issues: list[Issue]) -> None:
    for issue in _unique(issues):
        conn.execute(
            """
            MERGE (i:IngestIssue {issue_id: $id})
            ON CREATE SET i.kind = $kind, i.target = $target, i.message = $message, i.source = $source
            """,
            {
                "id": issue.issue_id,
                "kind": issue.kind,
                "target": issue.target,
                "message": issue.message,
                "source": issue.source,
            },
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
