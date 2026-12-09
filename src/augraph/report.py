"""Markdown report and charts from Cypher results."""

from __future__ import annotations

import logging
import math
import time
from datetime import date, datetime, timezone
from pathlib import Path

import pandas as pd

from augraph import __version__
from augraph.analyze import CORR_TAIL_HIGH, CORR_TAIL_LOW, AnalysisSummary
from augraph.cypher import query_text, run_query
from augraph.models import Issue, LedgerBundle, ReportTally, tally_reports
from augraph.themes import RULES

log = logging.getLogger("augraph.report")

REPORT_QUERIES = [
    "coverage.cypher",
    "batch_sentiment.cypher",
    "sector_sentiment.cypher",
    "theme_by_sector.cypher",
    "theme_propagation.cypher",
    "co_mentions.cypher",
    "correlations.cypher",
    "lead_lag.cypher",
    "clusters.cypher",
    "forward_returns.cypher",
    "contributor_reliability.cypher",
    "main_reports.cypher",
    "ingest_issues.cypher",
]


def write_report(
    conn,
    out: Path,
    bundle: LedgerBundle,
    summary: AnalysisSummary,
    market_meta: dict,
    issues: list[Issue],
    ladybug_version: str,
) -> Path:
    out.mkdir(parents=True, exist_ok=True)
    charts = out / "charts"
    charts.mkdir(exist_ok=True)
    focus = _focus_day(conn)
    params = {"day": focus} if focus else {}
    frames: dict[str, pd.DataFrame | None] = {}
    errors: list[str] = []
    for name in REPORT_QUERIES:
        key = name.replace(".cypher", "")
        if "$day" in query_text(name) and focus is None:
            frames[key] = pd.DataFrame()
            errors.append(f"{name}: skipped because the batch focus day is empty.")
            continue
        started = time.perf_counter()
        log.info("query %s", name)
        try:
            if name == "correlations.cypher" and len(summary.symbols) > 140:
                frames[key] = _correlation_extremes(conn)
            elif name == "theme_propagation.cypher":
                frames[key] = propagation_table(run_query(conn, name, params))
            else:
                frames[key] = run_query(conn, name, params)
        except Exception as exc:
            frames[key] = None
            errors.append(f"{name}: {exc.__class__.__name__}: {exc}")
        log.info("query %s finished in %.1fs", name, time.perf_counter() - started)

    chart_notes = _charts(frames, summary, charts)
    body = _markdown(
        bundle=bundle,
        summary=summary,
        market_meta=market_meta,
        issues=issues,
        frames=frames,
        errors=errors,
        chart_notes=chart_notes,
        focus=focus,
        ladybug_version=ladybug_version,
    )
    path = out / "report.md"
    path.write_text(body, encoding="utf-8")
    return path


def _focus_day(conn) -> date | None:
    try:
        frame = run_query(conn, "focus_day.cypher")
    except Exception:
        return None
    if frame.empty or "day" not in frame.columns:
        return None
    value = frame.iloc[0]["day"]
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return None
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if hasattr(value, "date"):
        return value.date()
    return None


def _markdown(bundle, summary, market_meta, issues, frames, errors, chart_notes, focus, ladybug_version) -> str:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    private = {True: "private", False: "public", None: "unknown"}.get(bundle.private, "unknown")
    lines: list[str] = [
        "# Agents Unite graph report",
        "",
        f"Generated {now} by agents-unite-graph {__version__} on Ladybug {ladybug_version}.",
        "",
        f"Ledger: `{bundle.repo}` ({private}), read with `{bundle.auth_mode}`.",
        "",
        "Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.",
        "",
        "## Sources this run",
        "",
    ]
    if bundle.refs:
        lines.append(_table(
            ["Ref", "Kind", "Provisional", "Pull request", "Commit"],
            [
                [
                    ref.name,
                    ref.kind,
                    "yes" if ref.provisional else "no",
                    ref.pr_url or "",
                    (ref.commit or "")[:12],
                ]
                for ref in bundle.refs
            ],
        ))
    else:
        lines.append("No ledger refs were recorded.")
    lines.extend(["", _market_status(market_meta), ""])
    if focus:
        lines.append(f"Focus session for the batch tables: **{focus.isoformat()}**.")
    else:
        lines.append("No batch cohort with a usable sentiment score was loaded, so the batch tables are empty.")
    lines.append("")
    if summary.notes:
        lines.append("## Analysis notes")
        lines.append("")
        for note in summary.notes:
            lines.append(f"- {note}")
        lines.append("")
    if errors:
        lines.append("## Queries that failed")
        lines.append("")
        for error in errors:
            lines.append(f"- {error}")
        lines.append("")

    lines.extend(_section_coverage(frames.get("coverage"), bundle))
    lines.extend(_section_batch(frames.get("batch_sentiment"), frames.get("sector_sentiment"), focus))
    lines.extend(_section_themes(frames.get("theme_by_sector"), frames.get("theme_propagation"), focus))
    lines.extend(_section_comentions(frames.get("co_mentions")))
    lines.extend(_section_corr(frames.get("correlations"), frames.get("clusters"), frames.get("lead_lag"), summary))
    lines.extend(_section_forward(frames.get("forward_returns"), frames.get("contributor_reliability"), frames.get("main_reports")))
    lines.extend(_section_rules())
    lines.extend(_section_issues(frames.get("ingest_issues"), issues))
    lines.extend(
        [
            "## Queries",
            "",
            "The tables above come from the Cypher files in `queries/`. Python computes Pearson correlations, lead/lag, and clusters, writes those edges, and then reads them back.",
            "",
        ]
    )
    for name in ["focus_day.cypher", *REPORT_QUERIES]:
        lines.append(f"- `queries/{name}`")
    lines.append("")
    if chart_notes:
        lines.append("## Chart notes")
        lines.append("")
        for note in chart_notes:
            lines.append(f"- {note}")
        lines.append("")
    text = "\n".join(lines).rstrip() + "\n"
    return text


def _market_status(meta: dict) -> str:
    ok = meta.get("yahoo_ok") or []
    failed = meta.get("yahoo_failed") or []
    stooq = meta.get("stooq") or "not attempted"
    window = f"{meta.get('start', '')} to {meta.get('end', '')}"
    parts = [
        f"Price window requested: {window}.",
        f"Yahoo chart bars loaded for {len(ok)} symbol(s).",
    ]
    if failed:
        parts.append("Yahoo failed for: " + ", ".join(failed) + ".")
    parts.append(f"Stooq: {stooq}")
    return " ".join(parts)


def _coverage_tally(bundle: LedgerBundle) -> ReportTally:
    if bundle.tally is not None:
        return bundle.tally
    return tally_reports(bundle.reports)


def _section_coverage(frame, bundle: LedgerBundle) -> list[str]:
    tally = _coverage_tally(bundle)
    lines = [
        "## Coverage",
        "",
        _table(
            ["Item", "Count"],
            [
                ["Reports loaded", tally.reports],
                ["Batch cohort (open batch/ ref)", tally.batch],
                ["Main cohort", tally.main],
                ["Provisional (not on main)", tally.provisional],
                ["Flagged synthetic and excluded from efficacy tables", tally.synthetic],
                ["Usable sentiment rows", tally.usable],
            ],
        ),
        "",
    ]
    if frame is not None and not frame.empty:
        lines.append("Graph counts from `queries/coverage.cypher`:")
        lines.append("")
        lines.append(_frame_table(frame))
        lines.append("")
    return lines


def _section_batch(sentiment, sectors, focus) -> list[str]:
    lines = ["## Batch sentiment", ""]
    if sentiment is None or sentiment.empty:
        lines.append("No usable batch sentiment rows for the focus session.")
        lines.append("")
        return lines
    lines.append(
        "Rows are usable scores from the focus session. Provisional means the file is on an open batch ref and is not on main."
    )
    lines.append("")
    rho_sess, n_sess = _corr(sentiment, "score", "session_return")
    rho_1, n_1 = _corr(sentiment, "score", "fwd_1d")
    rho_5, n_5 = _corr(sentiment, "score", "fwd_5d")
    lines.append(
        _table(
            ["Comparison", "Pearson r", "N"],
            [
                ["Score vs same-session return (diagnostic)", _fmt_rho(rho_sess), n_sess],
                ["Score vs next-session return", _fmt_rho(rho_1), n_1],
                ["Score vs 5-session return", _fmt_rho(rho_5), n_5],
            ],
        )
    )
    lines.append("")
    if n_1 < 5:
        lines.append(
            "Next-session and 5-session returns are missing when those later closes are not in the price history yet. A single post-close batch cannot be scored for forecast skill until the following sessions print."
        )
        lines.append("")
    lines.append("![Sentiment distribution](charts/sentiment_hist.png)")
    lines.append("")
    lines.append("![Score against the same-session return](charts/session_diagnostic.png)")
    lines.append("")
    if sectors is not None and not sectors.empty:
        lines.append("### By sector")
        lines.append("")
        lines.append(_frame_table(sectors, formats={"avg_score": "score", "avg_session_return": "pct", "avg_fwd_1d": "pct"}))
        lines.append("")
        lines.append("![Average score by sector](charts/sector_sentiment.png)")
        lines.append("")
    show = sentiment.copy()
    lines.append("### Lowest and highest scores")
    lines.append("")
    lines.append(_frame_table(_ends(show, "score", 8), formats={
        "score": "score",
        "lexicon_score": "score",
        "session_return": "pct",
        "fwd_1d": "pct",
        "fwd_5d": "pct",
    }))
    lines.append("")
    gap = sentiment.dropna(subset=["lexicon_score"]).copy()
    if not gap.empty:
        gap["gap"] = gap["score"] - gap["lexicon_score"]
        gap["abs_gap"] = gap["gap"].abs()
        widest = gap.sort_values("abs_gap", ascending=False).head(8)
        lines.append("### Agent score versus lexicon score")
        lines.append("")
        lines.append("The ledger stores an agent review (`sentiment_score`) and a deterministic lexicon check. The widest gaps on this session:")
        lines.append("")
        lines.append(_frame_table(widest[["ticker", "score", "lexicon_score", "gap"]], formats={
            "score": "score", "lexicon_score": "score", "gap": "score",
        }))
        lines.append("")
    return lines


def _section_themes(by_sector, propagation, focus) -> list[str]:
    lines = ["## Themes", ""]
    lines.append(
        "Themes are pattern matches on source titles (the headline or the post text). The rules are listed at the end of this report. A hit is not a judgment added by the report."
    )
    lines.append("")
    if by_sector is None or by_sector.empty:
        lines.append("No theme hits on the focus session.")
        lines.append("")
    else:
        lines.append(_frame_table(by_sector.head(40)))
        lines.append("")
        lines.append("![Theme hits by sector](charts/theme_by_sector.png)")
        lines.append("")
    lines.append("### Across later sessions")
    lines.append("")
    lines.append(
        "The query links a theme in one sector to the same theme in a different sector on a later session. That is co-occurrence over time."
    )
    lines.append("")
    if propagation is None or propagation.empty:
        lines.append("No cross-sector, cross-session theme pairs are in the graph yet. One session cannot show a theme moving from one sector to another on a later day.")
        lines.append("")
    else:
        grouped = propagation if "ticker_pairs" in propagation.columns else propagation_table(propagation)
        lines.append(_frame_table(grouped))
        lines.append("")
    return lines


def propagation_table(frame: pd.DataFrame | None, limit: int = 20) -> pd.DataFrame:
    """Top cross-sector theme moves, counted from per-ticker exposures.

    A ticker-day product is the same count the pairwise join would return
    when each ticker has one exposure for that theme and session.
    """
    columns = ["from_sector", "to_sector", "theme", "first_day", "later_day", "ticker_pairs"]
    if frame is None or frame.empty:
        return pd.DataFrame(columns=columns)
    if {"from_sector", "to_sector", "theme", "first_day", "later_day"} <= set(frame.columns):
        if "ticker_pairs" in frame.columns:
            ranked = frame.sort_values(
                ["ticker_pairs", "from_sector", "to_sector", "theme", "first_day", "later_day"],
                ascending=[False, True, True, True, True, True],
            )
            return ranked.head(limit).reset_index(drop=True)
        grouped = (
            frame.groupby(["from_sector", "to_sector", "theme", "first_day", "later_day"], dropna=False)
            .size()
            .reset_index(name="ticker_pairs")
        )
        return propagation_table(grouped, limit=limit)

    import numpy as np

    work = frame.copy()
    work["day"] = work["day"].map(_plain_date)
    counts = (
        work.groupby(["theme", "sector", "day"], dropna=False)["ticker"]
        .nunique()
        .reset_index(name="n")
    )
    best: list[tuple] = []
    for theme, group in counts.groupby("theme", sort=False):
        sectors = group["sector"].astype(str).to_numpy()
        days = group["day"].to_numpy()
        weights = group["n"].to_numpy(dtype=np.int64)
        ordinals = np.array([day.toordinal() if isinstance(day, date) else -1 for day in days], dtype=np.int64)
        best.extend(_top_theme_pairs(str(theme), sectors, days, ordinals, weights, limit))
    best.sort(key=lambda row: (-row[0], row[1], row[2], row[3], str(row[4]), str(row[5])))
    chosen = best[:limit]
    return pd.DataFrame(
        [
            {
                "from_sector": row[1],
                "to_sector": row[2],
                "theme": row[3],
                "first_day": row[4],
                "later_day": row[5],
                "ticker_pairs": row[0],
            }
            for row in chosen
        ],
        columns=columns,
    )


def _top_theme_pairs(theme: str, sectors, days, ordinals, weights, limit: int) -> list[tuple]:
    import numpy as np

    size = len(weights)
    if size < 2:
        return []
    found: list[tuple] = []
    # Outer products of a few thousand sector-days fit in memory. Larger
    # themes are scanned in row blocks so the pair matrix is not retained.
    block = 512 if size > 4000 else size
    for start in range(0, size, block):
        end = min(start + block, size)
        left_w = weights[start:end]
        left_ord = ordinals[start:end]
        left_sec = sectors[start:end]
        prod = left_w[:, None] * weights[None, :]
        later = ordinals[None, :] > left_ord[:, None]
        different = sectors[None, :] != left_sec[:, None]
        mask = later & different & (prod > 0)
        if not mask.any():
            continue
        masked = np.where(mask, prod, 0)
        flat = masked.ravel()
        k = min(limit, int(mask.sum()))
        if k == 0:
            continue
        positions = np.argpartition(flat, -k)[-k:]
        width = size
        for pos in positions:
            value = int(flat[int(pos)])
            if value <= 0:
                continue
            left, right = divmod(int(pos), width)
            found.append((
                value,
                str(left_sec[left]),
                str(sectors[right]),
                theme,
                days[start + left],
                days[right],
            ))
    found.sort(key=lambda row: (-row[0], row[1], row[2], str(row[4]), str(row[5])))
    return found[:limit]


def _plain_date(value):
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return None
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if hasattr(value, "to_pydatetime"):
        return value.to_pydatetime().date()
    if hasattr(value, "date"):
        try:
            return value.date()
        except Exception:
            return value
    return value


def _correlation_extremes(conn) -> pd.DataFrame:
    """Highest and lowest pairs, without pulling every pair into the report."""
    columns = "a.symbol AS left_symbol, b.symbol AS right_symbol, c.rho AS rho, c.n AS n, c.window AS window, c.method AS method"
    top = conn.execute(
        f"""
        MATCH (a:Ticker)-[c:CORRELATED_WITH]->(b:Ticker)
        RETURN {columns}
        ORDER BY c.rho DESC
        LIMIT 15
        """
    ).get_as_df()
    bottom = conn.execute(
        f"""
        MATCH (a:Ticker)-[c:CORRELATED_WITH]->(b:Ticker)
        RETURN {columns}
        ORDER BY c.rho ASC
        LIMIT 10
        """
    ).get_as_df()
    if bottom is None or bottom.empty:
        frame = top if top is not None else pd.DataFrame()
    elif top is None or top.empty:
        frame = bottom.iloc[::-1].reset_index(drop=True)
    else:
        frame = pd.concat([top, bottom.iloc[::-1]], ignore_index=True)
    frame.attrs["complete"] = False
    return frame


def _section_comentions(frame) -> list[str]:
    lines = ["## Co-mentions", ""]
    lines.append(
        "A shared URL is an undirected link. A text link is directed from the report ticker to a symbol, cashtag, or company alias in that source title. Short tickers and ordinary words are not matched as bare symbols."
    )
    lines.append("")
    if frame is None or frame.empty:
        lines.append("No co-mentions on the focus session.")
        lines.append("")
        return lines
    lines.append(f"{len(frame)} co-mention edge(s) on the focus session. The first 25:")
    lines.append("")
    show = frame.head(25).copy()
    if "detail" in show.columns:
        show["detail"] = show["detail"].map(lambda value: _clip(value, 80))
    lines.append(_frame_table(show))
    lines.append("")
    return lines


def _section_corr(corr, clusters, leads, summary: AnalysisSummary) -> list[str]:
    lines = ["## Return correlation and lead/lag", ""]
    if summary.window:
        median = _fmt_rho(summary.median_rho)
        lines.append(
            f"Window `{summary.window}` uses adjusted-close daily returns, pairwise, with at least 30 overlapping sessions. Median pairwise correlation: {median}. Distance for clustering is 1 minus correlation, average linkage, cut at {summary.cluster_threshold:.2f}."
        )
        if summary.corr_min_abs is not None and summary.corr_pairs:
            lines.append(
                f"Stored correlation edges: {summary.corr_edges} of {summary.corr_pairs} eligible pairs. "
                f"Absolute rho below {summary.corr_min_abs:.2f} is omitted, except the {CORR_TAIL_HIGH} highest and the {CORR_TAIL_LOW} lowest. "
                f"The median uses every eligible pair, and clusters use the full matrix."
            )
    else:
        lines.append("No correlation window was written.")
    lines.append("")
    lines.append("SPY is included as a benchmark when its bars were fetched. It is labeled `benchmark` and it is not a ledger sentiment row.")
    lines.append("")
    if corr is not None and not corr.empty:
        lines.append("### Highest correlations")
        lines.append("")
        lines.append(_frame_table(corr.head(15), formats={"rho": "rho"}))
        lines.append("")
        lines.append("### Lowest correlations")
        lines.append("")
        lines.append(_frame_table(corr.tail(10), formats={"rho": "rho"}))
        lines.append("")
        lines.append("![Correlation clusters](charts/correlation.png)")
        lines.append("")
    if clusters is not None and not clusters.empty:
        lines.append("### Clusters")
        lines.append("")
        rows = []
        for cluster_id, group in clusters.groupby("cluster_id", sort=False):
            members = ", ".join(group["ticker"].astype(str).tolist())
            size = int(group["size"].iloc[0]) if "size" in group.columns else len(group)
            rows.append([_short_cluster(cluster_id), size, members])
        lines.append(_table(["Cluster", "Size", "Members"], rows))
        lines.append("")
    if leads is None or leads.empty:
        lines.append("No lead/lag edges cleared the 0.30 absolute correlation floor at lags of 1, 2, or 5 sessions.")
        lines.append("")
    else:
        ranked = leads.copy()
        ranked["abs_strength"] = ranked["strength"].abs()
        ranked = ranked.sort_values("abs_strength", ascending=False).head(15)
        lines.append("### Lead / lag")
        lines.append("")
        lines.append(
            "A row means the leader's return at time t has Pearson correlation `strength` with the follower's return t+lag sessions later. The stored lag is the one with the largest absolute correlation among 1, 2, and 5. The search covers every ordered pair, so a value near 0.5 is a screen, not a result adjusted for the number of comparisons."
        )
        lines.append("")
        lines.append(_frame_table(ranked.drop(columns=["abs_strength"]), formats={"strength": "rho"}))
        lines.append("")
    return lines


def _section_forward(forward, reliability, main_reports) -> list[str]:
    lines = ["## Forward returns and contributor reliability", ""]
    lines.append(
        "A call counts when the absolute score is at least 0.20 and the next session has a market return. Alignment means the score and that next-session return have the same sign. Synthetic reports are excluded."
    )
    lines.append("")
    if forward is None or forward.empty:
        lines.append("No usable score has a next-session or 5-session return in the loaded prices.")
        lines.append("")
    else:
        lines.append(f"{len(forward)} score(s) have a forward return.")
        lines.append("")
        lines.append(_frame_table(forward.head(30), formats={"score": "score", "fwd_1d": "pct", "fwd_5d": "pct"}))
        lines.append("")
        lines.append("![Score against the next session](charts/forward_1d.png)")
        lines.append("")
    if reliability is not None and not reliability.empty:
        rel = reliability.copy()
        rel["hit_rate_1d"] = rel["sign_aligned_1d"] / rel["calls"]
        lines.append(_frame_table(rel, formats={"avg_fwd_1d": "pct", "avg_score": "score", "hit_rate_1d": "pct"}))
        lines.append("")
    else:
        lines.append(
            "No call has both an absolute score of at least 0.20 and a next-session return. The batch has scores, and the next close after 2026-11-20 is not in the price history yet. Earlier main-branch scores are either below 0.20 or dated on a day with no trading bar."
        )
        lines.append("")
    lines.append("### Earlier main-branch reports")
    lines.append("")
    lines.append("These rows are on main, are not flagged synthetic, and are kept separate from the nightly batch.")
    lines.append("")
    if main_reports is None or main_reports.empty:
        lines.append("No usable main-branch sentiment rows.")
        lines.append("")
    else:
        show = main_reports
        if len(show) > 40:
            lines.append(f"{len(show)} usable main-branch sentiment rows. The first 40 are below. The rest stay in the graph.")
            lines.append("")
            show = show.head(40)
        lines.append(_frame_table(show, formats={
            "score": "score", "session_return": "pct", "fwd_1d": "pct", "fwd_5d": "pct",
        }))
        lines.append("")
    return lines


def _section_rules() -> list[str]:
    lines = ["## Theme rules", ""]
    rows = []
    for rule in RULES:
        rows.append([rule.label, rule.description, " ; ".join(rule.patterns)])
    lines.append(_table(["Theme", "What it matches", "Patterns"], rows))
    lines.append("")
    return lines


def _section_issues(frame, issues: list[Issue]) -> list[str]:
    lines = ["## Ingest issues", ""]
    lines.append("A failed source is recorded here and left empty. The run does not substitute a guessed value.")
    lines.append("")
    if frame is not None and not frame.empty:
        counts = frame.groupby("kind").size().reset_index(name="count").sort_values("kind")
        lines.append(_frame_table(counts))
        lines.append("")
        preview = frame.head(40)
        lines.append(_frame_table(preview))
        if len(frame) > 40:
            lines.append("")
            lines.append(f"{len(frame) - 40} further issue row(s) are in the graph and in `ingest_log.json`.")
        lines.append("")
    elif issues:
        lines.append(_table(
            ["Kind", "Target", "Message"],
            [[item.kind, item.target, item.message] for item in issues[:40]],
        ))
        lines.append("")
    else:
        lines.append("No ingest issues were recorded.")
        lines.append("")
    return lines


def _charts(frames, summary: AnalysisSummary, charts: Path) -> list[str]:
    notes: list[str] = []
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    sentiment = frames.get("batch_sentiment")
    if sentiment is not None and not sentiment.empty and "score" in sentiment.columns:
        fig, ax = plt.subplots(figsize=(8, 4.5))
        scores = pd.to_numeric(sentiment["score"], errors="coerce").dropna()
        ax.hist(scores, bins=15, color="#2c5f8a", edgecolor="white")
        ax.set_title("Batch sentiment scores")
        ax.set_xlabel("Score")
        ax.set_ylabel("Tickers")
        fig.tight_layout()
        fig.savefig(charts / "sentiment_hist.png", dpi=120)
        plt.close(fig)

        fig, ax = plt.subplots(figsize=(7, 5))
        x = pd.to_numeric(sentiment["score"], errors="coerce")
        y = pd.to_numeric(sentiment["session_return"], errors="coerce")
        ax.scatter(x, y, c="#2c5f8a", alpha=0.8)
        ax.axhline(0, color="#999999", linewidth=0.8)
        ax.axvline(0, color="#999999", linewidth=0.8)
        ax.set_title("Same session (diagnostic)")
        ax.set_xlabel("Sentiment score")
        ax.set_ylabel("Session return")
        fig.tight_layout()
        fig.savefig(charts / "session_diagnostic.png", dpi=120)
        plt.close(fig)
    else:
        notes.append("Sentiment charts were skipped because the batch table was empty.")

    sectors = frames.get("sector_sentiment")
    if sectors is not None and not sectors.empty:
        fig, ax = plt.subplots(figsize=(8, max(3.5, 0.35 * len(sectors))))
        ordered = sectors.sort_values("avg_score")
        colors = ["#8c2f2f" if value < 0 else "#2c5f8a" for value in ordered["avg_score"]]
        ax.barh(ordered["sector"].astype(str), ordered["avg_score"], color=colors)
        ax.axvline(0, color="#999999", linewidth=0.8)
        ax.set_title("Average sentiment by sector")
        ax.set_xlabel("Average score")
        fig.tight_layout()
        fig.savefig(charts / "sector_sentiment.png", dpi=120)
        plt.close(fig)

    themes = frames.get("theme_by_sector")
    if themes is not None and not themes.empty:
        pivot = themes.pivot_table(index="sector", columns="theme", values="headline_hits", aggfunc="sum", fill_value=0)
        if not pivot.empty:
            fig, ax = plt.subplots(figsize=(max(8, 0.7 * pivot.shape[1]), max(4, 0.4 * pivot.shape[0])))
            image = ax.imshow(pivot.to_numpy(), aspect="auto", cmap="Blues")
            ax.set_xticks(range(len(pivot.columns)))
            ax.set_xticklabels(list(pivot.columns), rotation=45, ha="right")
            ax.set_yticks(range(len(pivot.index)))
            ax.set_yticklabels(list(pivot.index))
            ax.set_title("Headline hits by sector and theme")
            fig.colorbar(image, ax=ax, fraction=0.046, pad=0.04)
            fig.tight_layout()
            fig.savefig(charts / "theme_by_sector.png", dpi=120)
            plt.close(fig)

    corr = frames.get("correlations")
    if corr is not None and not corr.empty:
        symbols = sorted(set(corr["left_symbol"]).union(set(corr["right_symbol"])))
        complete = bool(corr.attrs.get("complete", True))
        if complete and len(symbols) <= 140:
            index = {symbol: i for i, symbol in enumerate(symbols)}
            import numpy as np

            matrix = np.eye(len(symbols))
            for row in corr.itertuples(index=False):
                i = index[row.left_symbol]
                j = index[row.right_symbol]
                matrix[i, j] = matrix[j, i] = row.rho
            fig, ax = plt.subplots(figsize=(12, 10))
            image = ax.imshow(matrix, vmin=-1, vmax=1, cmap="coolwarm", aspect="auto")
            ax.set_xticks(range(len(symbols)))
            ax.set_yticks(range(len(symbols)))
            ax.set_xticklabels(symbols, rotation=90, fontsize=6)
            ax.set_yticklabels(symbols, fontsize=6)
            ax.set_title(summary.window or "Return correlation")
            fig.colorbar(image, ax=ax, fraction=0.046, pad=0.04)
            fig.tight_layout()
            fig.savefig(charts / "correlation.png", dpi=120)
            plt.close(fig)

    forward = frames.get("forward_returns")
    if forward is not None and not forward.empty and forward["fwd_1d"].notna().any():
        fig, ax = plt.subplots(figsize=(7, 5))
        ax.scatter(forward["score"], forward["fwd_1d"], c="#2c5f8a", alpha=0.8)
        ax.axhline(0, color="#999999", linewidth=0.8)
        ax.axvline(0, color="#999999", linewidth=0.8)
        ax.set_title("Score against the next session")
        ax.set_xlabel("Sentiment score")
        ax.set_ylabel("Next-session return")
        fig.tight_layout()
        fig.savefig(charts / "forward_1d.png", dpi=120)
        plt.close(fig)
    return notes


def _corr(frame: pd.DataFrame, left: str, right: str) -> tuple[float | None, int]:
    if left not in frame.columns or right not in frame.columns:
        return None, 0
    sub = frame[[left, right]].apply(pd.to_numeric, errors="coerce").dropna()
    if len(sub) < 5 or float(sub[left].std()) == 0 or float(sub[right].std()) == 0:
        return None, int(len(sub))
    return float(sub[left].corr(sub[right])), int(len(sub))


def _ends(frame: pd.DataFrame, column: str, count: int) -> pd.DataFrame:
    ordered = frame.sort_values(column)
    if len(ordered) <= count * 2:
        return ordered
    return pd.concat([ordered.head(count), ordered.tail(count)])


def _fmt_rho(value) -> str:
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return ""
    return f"{float(value):+.2f}"


def _clip(value, limit: int) -> str:
    text = "" if value is None else str(value).replace("\n", " ")
    if len(text) <= limit:
        return text
    return text[: limit - 3] + "..."


def _short_cluster(value) -> str:
    text = str(value)
    if ":" in text:
        return text.split(":")[-1]
    return text


def _frame_table(frame: pd.DataFrame, formats: dict[str, str] | None = None) -> str:
    formats = formats or {}
    columns = list(frame.columns)
    rows = []
    for record in frame.itertuples(index=False):
        row = []
        for column, value in zip(columns, record):
            row.append(_cell(value, formats.get(column)))
        rows.append(row)
    return _table(columns, rows)


def _cell(value, kind: str | None) -> str:
    if value is None:
        return ""
    if isinstance(value, float) and math.isnan(value):
        return ""
    try:
        import pandas as pd

        if pd.isna(value):
            return ""
    except Exception:
        pass
    if isinstance(value, datetime):
        return value.date().isoformat()
    if isinstance(value, date):
        return value.isoformat()
    if kind == "score":
        return f"{float(value):+.2f}"
    if kind == "pct":
        return f"{float(value):+.2%}"
    if kind == "rho":
        return f"{float(value):+.2f}"
    if isinstance(value, float):
        return f"{value:.4g}"
    return str(value).replace("\n", " ").replace("|", "/")


def _table(headers: list[str], rows: list[list]) -> str:
    head = "| " + " | ".join(str(item) for item in headers) + " |"
    rule = "| " + " | ".join("---" for _ in headers) + " |"
    body = ["| " + " | ".join(_cell(item, None) if not isinstance(item, str) else item.replace("|", "/") for item in row) + " |" for row in rows]
    return "\n".join([head, rule, *body])
