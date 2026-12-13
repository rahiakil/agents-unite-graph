"""End-to-end rebuild: ledger, prices, Ladybug graph, markdown report."""

from __future__ import annotations

import json
import logging
import os
import time
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path

import ladybug as lb

from augraph.analyze import attach_forward_returns, build_relationships, load_prices
from augraph.export import export_web_data
from augraph.graph import insert_issues, load_reports
from augraph.ledger import LedgerAccessError, load_ledger, load_local
from augraph.market import (
    SECTOR_URL,
    build_classifications,
    fetch_prices,
    fetch_sector_table,
    price_window,
)
from augraph.models import Issue, tally_reports
from augraph.parse import compact_issues
from augraph.report import write_report
from augraph.resources import buffer_pool_bytes, log_resources, release_memory
from augraph.schema import apply_schema

log = logging.getLogger("augraph")


@dataclass
class Settings:
    repo: str = "rahiakil/agents-unite"
    out: Path = Path("reports/latest")
    cache: Path = Path(".cache")
    ledger_path: Path | None = None
    include_external: bool = False
    external_parquet: tuple[Path, ...] = ()


def allow_skip() -> bool:
    return os.environ.get("GITHUB_ACTIONS") == "true" or os.environ.get("AUG_ALLOW_SKIP") == "1"


def _timed(label: str):
    log_resources(f"before {label}")
    log.info("start %s", label)
    return time.perf_counter()


def _finished(label: str, started: float, *paths) -> None:
    log.info("finished %s in %.1fs", label, time.perf_counter() - started)
    release_memory()
    log_resources(f"after {label}", *paths)


def run(settings: Settings) -> int:
    out = Path(settings.out)
    out.mkdir(parents=True, exist_ok=True)
    issues: list[Issue] = []
    started = _timed("ledger read")
    try:
        if settings.ledger_path:
            bundle = load_local(Path(settings.ledger_path), issues)
        else:
            bundle = load_ledger(settings.repo, Path(settings.cache), issues)
    except LedgerAccessError as exc:
        (out / "SKIPPED.txt").write_text(exc.message, encoding="utf-8")
        print(exc.message)
        return 0 if allow_skip() else 1

    _finished("ledger read", started)

    if not bundle.reports:
        message = (
            "The ledger was read and it contained no report files. "
            "No graph was built and no prices were invented.\n"
        )
        (out / "SKIPPED.txt").write_text(message, encoding="utf-8")
        print(message)
        return 1

    report_symbols = sorted({item.ticker for item in bundle.reports})
    price_symbols = sorted(set(report_symbols) | {"SPY"})
    started = _timed("classifications")
    sector_table, sector_issues = fetch_sector_table()
    issues.extend(sector_issues)
    class_symbols = set(price_symbols)
    class_symbols.update(sector_table)
    for row in bundle.universe:
        ticker = str(row.get("ticker") or "").upper()
        if ticker:
            class_symbols.add(ticker)
    classifications, class_issues = build_classifications(
        sorted(class_symbols),
        sector_table,
        bundle.universe,
        sector_table_ok=bool(sector_table),
        issue_symbols=set(price_symbols),
    )
    issues.extend(class_issues)
    _finished("classifications", started)
    log.info("classified %s symbols", len(classifications))

    started = _timed("price fetch")
    start, end = price_window([item.session_date for item in bundle.reports])
    bars, price_issues, market_meta = fetch_prices(price_symbols, start, end)
    issues.extend(price_issues)
    market_meta["sector_url"] = SECTOR_URL if sector_table else None
    issues[:] = compact_issues(issues)
    _finished("price fetch", started)
    n_bars = len(bars)
    log.info("fetched %s bars", n_bars)

    started = _timed("graph load")
    db_path = out / "graph.lbdb"
    if db_path.exists():
        db_path.unlink()
    pool = buffer_pool_bytes()
    log.info("ladybug buffer pool %s MB", pool // (1 << 20))
    database = lb.Database(str(db_path), buffer_pool_size=pool)
    conn = lb.Connection(database)
    apply_schema(conn)
    load_reports(conn, bundle.reports, classifications, issues)
    if settings.include_external:
        _load_external(conn, settings, issues)
    bundle.tally = tally_reports(bundle.reports)
    held = len(bundle.reports)
    bundle.reports.clear()
    log.info("released %s report objects after the graph load", held)
    _finished("graph load", started, db_path)
    names = {symbol: row.name for symbol, row in classifications.items() if row.name}
    started = _timed("price load")
    load_prices(conn, bars, set(report_symbols), names)
    _finished("price load", started, db_path)
    started = _timed("forward returns")
    attach_forward_returns(conn, bars, issues)
    _finished("forward returns", started, db_path)
    started = _timed("relationships")
    summary = build_relationships(conn, bars)
    _finished("relationships", started, db_path)
    insert_issues(conn, issues)

    ladybug_version = version("ladybug")
    started = _timed("report")
    report_path = write_report(conn, out, bundle, summary, market_meta, issues, ladybug_version)
    _finished("report", started)
    _write_log(out, bundle, summary, market_meta, issues, ladybug_version, n_bars)
    
    started = _timed("web export")
    web_dir = out / "web"
    export_web_data(db_path, web_dir)
    _finished("web export", started)

    started = _timed("backtest")
    from augraph.backtest.run import run_backtest

    run_backtest(db_path, out)
    _finished("backtest", started)

    log.info("wrote %s", report_path)
    print(f"Wrote {report_path}")
    print(f"Graph database: {db_path}")
    return 0


def _load_external(conn, settings: Settings, issues: list[Issue]) -> None:
    """Optional external rows. Off unless --include-external is passed.

    The nightly workflow does not pass that flag. Loaded rows keep
    use_in_analysis false and source_class external:<name>@<version>.
    """
    from augraph.external.load import load_into

    paths = [Path(item) for item in settings.external_parquet]
    missing = [str(path) for path in paths if not path.exists()]
    if not paths or missing:
        issues.append(Issue(
            "external_source",
            "include-external",
            "External parquet was requested and was not found. No external rows were loaded.",
            ", ".join(missing) or "(no paths)",
        ))
        log.warning("include-external set but parquet is missing: %s", missing or "(no paths)")
        return
    summary = load_into(conn, paths, grain="auto")
    log.info("included external rows %s", summary)


def _write_log(out, bundle, summary, market_meta, issues: list[Issue], ladybug_version: str, n_bars: int) -> None:
    tally = _tally(bundle)
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "ladybug": ladybug_version,
        "repo": bundle.repo,
        "auth_mode": bundle.auth_mode,
        "private": bundle.private,
        "refs": [asdict(ref) for ref in bundle.refs],
        "reports": tally.reports,
        "provisional_reports": tally.provisional,
        "synthetic_reports": tally.synthetic,
        "bars": n_bars,
        "window": summary.window,
        "median_rho": summary.median_rho,
        "corr_pairs": summary.corr_pairs,
        "corr_edges": summary.corr_edges,
        "corr_min_abs": summary.corr_min_abs,
        "notes": summary.notes,
        "market": market_meta,
        "issues": [asdict(issue) for issue in _dedupe_issues(issues)],
    }
    (out / "ingest_log.json").write_text(json.dumps(payload, indent=2, default=str) + "\n", encoding="utf-8")


def _tally(bundle):
    if bundle.tally is not None:
        return bundle.tally
    return tally_reports(bundle.reports)


def _dedupe_issues(issues: list[Issue]) -> list[Issue]:
    seen: set[str] = set()
    out: list[Issue] = []
    for issue in issues:
        if issue.issue_id in seen:
            continue
        seen.add(issue.issue_id)
        out.append(issue)
    return out
