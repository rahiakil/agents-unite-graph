"""End-to-end rebuild: ledger, prices, Ladybug graph, markdown report."""

from __future__ import annotations

import json
import logging
import os
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path

import ladybug as lb

from augraph.analyze import attach_forward_returns, build_relationships, load_prices
from augraph.graph import insert_issues, load_reports
from augraph.ledger import LedgerAccessError, load_ledger, load_local
from augraph.market import (
    SECTOR_URL,
    build_classifications,
    fetch_prices,
    fetch_sector_table,
    price_window,
)
from augraph.models import Issue
from augraph.parse import compact_issues
from augraph.report import write_report
from augraph.schema import apply_schema

log = logging.getLogger("augraph")


@dataclass
class Settings:
    repo: str = "rahiakil/agents-unite"
    out: Path = Path("reports/latest")
    cache: Path = Path(".cache")
    ledger_path: Path | None = None


def allow_skip() -> bool:
    return os.environ.get("GITHUB_ACTIONS") == "true" or os.environ.get("AUG_ALLOW_SKIP") == "1"


def run(settings: Settings) -> int:
    out = Path(settings.out)
    out.mkdir(parents=True, exist_ok=True)
    issues: list[Issue] = []
    try:
        if settings.ledger_path:
            bundle = load_local(Path(settings.ledger_path), issues)
        else:
            bundle = load_ledger(settings.repo, Path(settings.cache), issues)
    except LedgerAccessError as exc:
        (out / "SKIPPED.txt").write_text(exc.message, encoding="utf-8")
        print(exc.message)
        return 0 if allow_skip() else 1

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

    start, end = price_window([item.session_date for item in bundle.reports])
    bars, price_issues, market_meta = fetch_prices(price_symbols, start, end)
    issues.extend(price_issues)
    market_meta["sector_url"] = SECTOR_URL if sector_table else None
    issues[:] = compact_issues(issues)

    db_path = out / "graph.lbdb"
    if db_path.exists():
        db_path.unlink()
    database = lb.Database(str(db_path))
    conn = lb.Connection(database)
    apply_schema(conn)
    load_reports(conn, bundle.reports, classifications, issues)
    names = {symbol: row.name for symbol, row in classifications.items() if row.name}
    load_prices(conn, bars, set(report_symbols), names)
    attach_forward_returns(conn, bars, issues)
    summary = build_relationships(conn, bars)
    insert_issues(conn, issues)

    ladybug_version = version("ladybug")
    report_path = write_report(conn, out, bundle, summary, market_meta, issues, ladybug_version)
    _write_log(out, bundle, summary, market_meta, issues, ladybug_version, len(bars))
    log.info("wrote %s", report_path)
    print(f"Wrote {report_path}")
    print(f"Graph database: {db_path}")
    return 0


def _write_log(out, bundle, summary, market_meta, issues: list[Issue], ladybug_version: str, n_bars: int) -> None:
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "ladybug": ladybug_version,
        "repo": bundle.repo,
        "auth_mode": bundle.auth_mode,
        "private": bundle.private,
        "refs": [asdict(ref) for ref in bundle.refs],
        "reports": len(bundle.reports),
        "provisional_reports": sum(1 for item in bundle.reports if item.provisional),
        "synthetic_reports": sum(1 for item in bundle.reports if item.synthetic),
        "bars": n_bars,
        "window": summary.window,
        "median_rho": summary.median_rho,
        "notes": summary.notes,
        "market": market_meta,
        "issues": [asdict(issue) for issue in _dedupe_issues(issues)],
    }
    (out / "ingest_log.json").write_text(json.dumps(payload, indent=2, default=str) + "\n", encoding="utf-8")


def _dedupe_issues(issues: list[Issue]) -> list[Issue]:
    seen: set[str] = set()
    out: list[Issue] = []
    for issue in issues:
        if issue.issue_id in seen:
            continue
        seen.add(issue.issue_id)
        out.append(issue)
    return out
