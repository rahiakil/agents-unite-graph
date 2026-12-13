"""Commands that ingest, load, and backtest external history."""

from __future__ import annotations

import json
import logging
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from augraph.external.store import file_sha256, write_manifest

log = logging.getLogger("augraph.external")

EXTERNAL_HEADING = "External history backtest"

RELEASE_NAMES = {
    "fnspid": "external-fnspid-1",
    "gdelt": "external-gdelt-1",
    "edgar": "external-edgar-1",
    "edgar-corpus": "external-edgar-corpus-1",
}


def external_preamble(source_classes: list[str]) -> str:
    listed = ", ".join(source_classes) if source_classes else "external:<source>@<version>"
    return (
        "This is the external-history run. It is separate from the Agents Unite ledger backtest. "
        f"Scores use these source_class values: {listed}. "
        "The live backtest reads rows with use_in_analysis true. "
        "This run reads rows whose source_class starts with external:. "
        "These figures are not live ledger accuracy."
    )


def manifest_entry(stats: dict, parquet_path: Path, release_tag: str, repo: str) -> dict:
    digest = file_sha256(parquet_path)
    filename = parquet_path.name
    return {
        "source": stats.get("source"),
        "source_class": stats.get("source_class"),
        "license": stats.get("license"),
        "source_url": stats.get("source_url"),
        "citation": stats.get("citation"),
        "retrieval_date": stats.get("retrieval_date"),
        "filename": filename,
        "sha256": digest,
        "bytes": parquet_path.stat().st_size,
        "rows": stats.get("rows_written"),
        "tickers": stats.get("tickers"),
        "min_date": _iso(stats.get("min_date")),
        "max_date": _iso(stats.get("max_date")),
        "seconds": stats.get("seconds"),
        "text_stored": False,
        "release_tag": release_tag,
        "release_asset_url": f"https://github.com/{repo}/releases/download/{release_tag}/{filename}",
        "notes": {key: value for key, value in stats.items() if key not in {
            "source", "source_class", "license", "source_url", "citation", "tickers",
            "min_date", "max_date", "seconds", "rows_written",
        }},
    }


def write_run_manifest(path: Path, entries: list[dict], window: dict, universe_count: int, repo: str) -> dict:
    payload = {
        "generated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "repo": repo,
        "window": window,
        "universe_tickers": universe_count,
        "universe_url": "https://raw.githubusercontent.com/rahiakil/agents-unite/main/tickers/universe.json",
        "text_stored": False,
        "files": entries,
    }
    write_manifest(path, payload)
    return payload


def run_external_backtest(db_path: Path, out: Path, random_seeds: int = 300) -> dict:
    from augraph.backtest.panel import load_panel
    from augraph.backtest.run import run_on_panel

    panel = load_panel(db_path, external=True)
    classes = _source_classes(db_path)
    if panel.score.notna().sum().sum() == 0 or len(panel.dates) < 5:
        message = (
            f"# {EXTERNAL_HEADING}\n\n"
            + external_preamble(classes)
            + "\n\nNo external score panel was available, so no strategy numbers were computed.\n"
        )
        path = Path(out) / "backtest" / "RESULTS.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(message, encoding="utf-8")
        return {"wrote": str(path), "rows": 0}
    bundle = run_on_panel(
        panel,
        Path(out),
        random_seeds=random_seeds,
        heading=EXTERNAL_HEADING,
        preamble=external_preamble(classes),
        extra_caveats=[
            "These scores are external history. source_class starts with external:. "
            "They are not Agents Unite ledger claims, and these figures are not live ledger accuracy."
        ],
    )
    return {"wrote": str(Path(out) / "backtest" / "RESULTS.md"), "rows": bundle["facts"]["report_rows"]}


def fetch_and_load_prices(conn, symbols: list[str], start: date, end: date) -> dict:
    from augraph.analyze import load_prices
    from augraph.market import fetch_prices

    price_end = end + timedelta(days=10)
    bars, issues, meta = fetch_prices(sorted(set(symbols) | {"SPY"}), start, price_end, allow_stooq=False)
    load_prices(conn, bars, set(symbols))
    meta["issues"] = len(issues)
    meta["bars"] = len(bars)
    return meta


def _source_classes(db_path: Path) -> list[str]:
    import ladybug as lb

    from augraph.resources import buffer_pool_bytes

    database = lb.Database(str(db_path), buffer_pool_size=buffer_pool_bytes())
    conn = lb.Connection(database)
    frame = conn.execute(
        """
        MATCH (c:Contributor)-[hs:HAS_SENTIMENT]->(t:Ticker)
        WHERE hs.source_class STARTS WITH 'external:'
        RETURN DISTINCT hs.source_class AS source_class
        ORDER BY source_class
        """
    ).get_as_df()
    if frame.empty:
        return []
    return [str(value) for value in frame["source_class"].tolist()]


def _iso(value) -> str | None:
    if value is None:
        return None
    if hasattr(value, "isoformat"):
        return value.isoformat()
    return str(value)


def dump_stats(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, default=_iso) + "\n", encoding="utf-8")
