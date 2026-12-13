"""Optional EDGAR-CORPUS adapter (Apache-2.0).

The Hugging Face snapshot is about 40 GB. This loader reads a local JSON
or JSONL file of records with cik, year, and section text, scores the text,
and drops the text. It does not download the full corpus.
"""

from __future__ import annotations

import json
import logging
from datetime import date
from pathlib import Path

from augraph.external.lexicon import score_document
from augraph.external.records import make_row, source_class
from augraph.external.store import ParquetSink

log = logging.getLogger("augraph.external.edgar_corpus")

CORPUS_CLASS = source_class("edgar-corpus", "1")
CORPUS_LICENSE = "Apache-2.0"
CORPUS_URL = "https://huggingface.co/datasets/eloukas/edgar-corpus"
CORPUS_CITATION = (
    "Loukas, Fergadiotis, Androutsopoulos, and Malakasiotis, "
    "EDGAR-CORPUS: Billions of Tokens Make The World Go Round, ECONLP 2021."
)


def rows_from_records(
    records: list[dict],
    ticker_by_cik: dict[str, str],
    start: date,
    end: date,
    retrieval_date: str,
) -> list[dict]:
    rows = []
    for record in records:
        cik = str(record.get("cik") or "").lstrip("0") or "0"
        ticker = ticker_by_cik.get(cik) or ticker_by_cik.get(str(record.get("cik") or ""))
        if not ticker:
            continue
        try:
            year = int(record.get("year"))
        except (TypeError, ValueError):
            continue
        session = date(year, 12, 31)
        if session < start or session > end:
            continue
        parts = []
        for key in ("section_7", "section_1A", "section_1"):
            text = record.get(key)
            if isinstance(text, str) and text.strip():
                parts.append(text[:20_000])
        if not parts:
            continue
        score = score_document("\n".join(parts))
        if score is None:
            continue
        filename = str(record.get("filename") or f"{cik}-{year}")
        rows.append(
            make_row(
                ticker=ticker,
                session_date=session,
                sentiment_score=score,
                lexicon_score=score,
                score_source="edgar_corpus_section_lexicon_v1",
                source_class_value=CORPUS_CLASS,
                license_name=CORPUS_LICENSE,
                retrieval_date=retrieval_date,
                provenance_url=CORPUS_URL,
                publisher="EDGAR-CORPUS",
                identity=filename,
                article_count=1,
            )
        )
    return rows


def ingest_edgar_corpus(
    path: Path,
    ticker_by_cik: dict[str, str],
    start: date,
    end: date,
    retrieval_date: str,
    out_path: Path,
) -> dict:
    records = _read_records(Path(path))
    rows = rows_from_records(records, ticker_by_cik, start, end, retrieval_date)
    sink = ParquetSink(out_path)
    try:
        sink.write(rows)
    finally:
        sink.close()
    tickers = {row["ticker"] for row in rows}
    dates = [row["session_date"] for row in rows]
    log.info("edgar-corpus wrote %s rows from %s", sink.rows, path)
    return {
        "source": "edgar-corpus",
        "source_class": CORPUS_CLASS,
        "license": CORPUS_LICENSE,
        "source_url": CORPUS_URL,
        "citation": CORPUS_CITATION,
        "input_path": str(path),
        "rows_read": len(records),
        "rows_written": sink.rows,
        "tickers": len(tickers),
        "min_date": min(dates) if dates else None,
        "max_date": max(dates) if dates else None,
        "text_stored": False,
        "note": "Optional. The full Hugging Face snapshot is about 40 GB and is not downloaded by this loader.",
    }


def _read_records(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".jsonl":
        return [json.loads(line) for line in text.splitlines() if line.strip()]
    payload = json.loads(text)
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict) and isinstance(payload.get("records"), list):
        return payload["records"]
    raise ValueError(f"Unsupported EDGAR-CORPUS file {path}")
