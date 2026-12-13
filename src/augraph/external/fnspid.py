"""FNSPID news rows, scored from titles and stored without the text.

Dataset: https://huggingface.co/datasets/Zihan1004/FNSPID
License: CC BY-NC 4.0. Non-commercial research use, with attribution.
Two files cover the window: Stock_news/All_external.csv and
Stock_news/nasdaq_exteral_data.csv (the upstream filename spelling).
The raw CSV is not written to git or to the release. A short hash of the
scored text is part of row_hash. The text itself is dropped.
"""

from __future__ import annotations

import csv
import hashlib
import logging
import time
from datetime import date, datetime
from pathlib import Path

from augraph.external.lexicon import score_headline
from augraph.external.records import make_row, source_class
from augraph.external.store import ParquetSink

log = logging.getLogger("augraph.external.fnspid")

FNSPID_CLASS = source_class("fnspid", "1")
FNSPID_LICENSE = "CC BY-NC 4.0"
FNSPID_URL = "https://huggingface.co/datasets/Zihan1004/FNSPID"
FNSPID_FILE = "Stock_news/All_external.csv"
FNSPID_NASDAQ_FILE = "Stock_news/nasdaq_exteral_data.csv"
FNSPID_CITATION = "Dong, Fan, and Peng, FNSPID: A Comprehensive Financial News Dataset in Time Series, arXiv:2402.06698, 2024."
# Hugging Face LFS oids on the main branch. The nasdaq filename spelling is upstream.
FNSPID_LFS_OID = "5d4c018036bd82ca821da71b7a9c0c7db3289642e0fc6f897ea69f4a0c5135c3"
FNSPID_NASDAQ_LFS_OID = "1a7a3eb8e6b97ec19f286f2cfca3371542bddb272ab1eb8f36e33ad98fa5c4da"


def _parse_day(value: str) -> date | None:
    text = (value or "").strip()
    if len(text) < 10:
        return None
    try:
        return datetime.strptime(text[:10], "%Y-%m-%d").date()
    except ValueError:
        return None


def ingest_fnspid(
    csv_path: Path,
    lookup: dict[str, str],
    start: date,
    end: date,
    retrieval_date: str,
    out_path: Path,
    extra_csvs: list[Path] | None = None,
) -> dict:
    """Filter FNSPID CSV files to the ledger universe and the date window."""

    paths = [Path(csv_path), *[Path(item) for item in (extra_csvs or [])]]
    started = time.perf_counter()
    csv.field_size_limit(50_000_000)
    sink = ParquetSink(out_path)
    batch: list[dict] = []
    stats = {
        "source": "fnspid",
        "source_class": FNSPID_CLASS,
        "license": FNSPID_LICENSE,
        "source_url": FNSPID_URL,
        "source_file": FNSPID_FILE,
        "source_files": [path.name for path in paths],
        "source_lfs_oid": FNSPID_LFS_OID,
        "source_lfs_oids": {
            "All_external.csv": FNSPID_LFS_OID,
            "nasdaq_exteral_data.csv": FNSPID_NASDAQ_LFS_OID,
        },
        "citation": FNSPID_CITATION,
        "rows_read": 0,
        "rows_bad": 0,
        "rows_in_universe": 0,
        "rows_in_window": 0,
        "rows_scored": 0,
        "rows_written": 0,
        "tickers": set(),
        "min_date": None,
        "max_date": None,
        "text_stored": False,
    }
    try:
        for csv_item in paths:
            _read_fnspid_csv(csv_item, lookup, start, end, retrieval_date, sink, batch, stats)
    finally:
        if batch:
            sink.write(batch)
            batch.clear()
        sink.close()
    stats["rows_written"] = sink.rows
    stats["tickers"] = len(stats["tickers"])
    stats["seconds"] = round(time.perf_counter() - started, 1)
    log.info(
        "fnspid wrote %s scored rows for %s tickers in %ss",
        stats["rows_written"],
        stats["tickers"],
        stats["seconds"],
    )
    return stats


def _read_fnspid_csv(csv_path, lookup, start, end, retrieval_date, sink, batch, stats) -> None:
    with Path(csv_path).open(newline="", encoding="utf-8", errors="replace") as handle:
        reader = csv.DictReader(handle)
        for raw in reader:
            stats["rows_read"] += 1
            if stats["rows_read"] % 1_000_000 == 0:
                log.info(
                    "fnspid read %s rows, scored %s",
                    stats["rows_read"],
                    stats["rows_scored"],
                )
            symbol = lookup.get((raw.get("Stock_symbol") or "").strip().upper())
            if not symbol:
                continue
            stats["rows_in_universe"] += 1
            session = _parse_day(raw.get("Date") or "")
            if session is None or session < start or session > end:
                continue
            stats["rows_in_window"] += 1
            title = raw.get("Article_title") or ""
            score = score_headline(title)
            scored_text = title
            if score is None:
                article = raw.get("Article") or ""
                if article and not title:
                    scored_text = article[:1500]
                    score = score_headline(scored_text)
            if score is None:
                continue
            stats["rows_scored"] += 1
            url = (raw.get("Url") or "").strip() or FNSPID_URL
            publisher = (raw.get("Publisher") or "").strip()[:120] or None
            text_digest = hashlib.sha256(scored_text.encode("utf-8", errors="replace")).hexdigest()[:16]
            row = make_row(
                ticker=symbol,
                session_date=session,
                sentiment_score=score,
                lexicon_score=score,
                score_source="title_lexicon_v1",
                source_class_value=FNSPID_CLASS,
                license_name=FNSPID_LICENSE,
                retrieval_date=retrieval_date,
                provenance_url=url,
                publisher=publisher,
                identity=f"{url}|{text_digest}",
                article_count=1,
            )
            batch.append(row)
            stats["tickers"].add(symbol)
            if stats["min_date"] is None or session < stats["min_date"]:
                stats["min_date"] = session
            if stats["max_date"] is None or session > stats["max_date"]:
                stats["max_date"] = session
            if len(batch) >= 20_000:
                sink.write(batch)
                batch.clear()
