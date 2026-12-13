"""GDELT 1.0 daily GKG tone, sampled one calendar day per month.

The DOC 2.0 API only covers about the last year, so 2015-2023 is read from
the public daily files at https://data.gdeltproject.org/gkg/YYYYMMDD.gkg.csv.zip.
GDELT data is free for any use. Redistribution must cite the GDELT Project
and link https://www.gdeltproject.org/. Full GKG history is multiple terabytes.
This loader keeps the 15th of each month (or the nearest published day),
matches organization names to ledger companies, scales tone into [-1, 1],
and does not store article text. GDELT files do not include the article body.
"""

from __future__ import annotations

import csv
import io
import logging
import time
import urllib.error
import urllib.request
import zipfile
from datetime import date, timedelta
from pathlib import Path

from augraph.comention import company_aliases
from augraph.external.records import make_row, source_class
from augraph.external.store import ParquetSink

log = logging.getLogger("augraph.external.gdelt")

GDELT_CLASS = source_class("gdelt", "1")
GDELT_LICENSE = "GDELT Project: unlimited use with citation"
GDELT_HOME = "https://www.gdeltproject.org/"
GDELT_FILE = "https://data.gdeltproject.org/gkg/{ymd}.gkg.csv.zip"
GDELT_CITATION = "The GDELT Project, https://www.gdeltproject.org/"
UA = "agents-unite-graph/0.1 (research; github.com/rahiakil/agents-unite-graph)"


def sample_days(start: date, end: date) -> list[date]:
    """The 15th of each month that falls inside the window."""

    days: list[date] = []
    year, month = start.year, start.month
    while (year, month) <= (end.year, end.month):
        candidate = date(year, month, 15)
        if start <= candidate <= end:
            days.append(candidate)
        if month == 12:
            year += 1
            month = 1
        else:
            month += 1
    return days


def alias_index(universe: list[dict]) -> dict[str, str]:
    """Company alias to one ledger ticker. Shared aliases are dropped."""

    buckets: dict[str, set[str]] = {}
    for row in universe:
        symbol = str(row.get("ticker") or "").upper()
        if not symbol:
            continue
        for alias in company_aliases(row.get("name")):
            buckets.setdefault(alias, set()).add(symbol)
    exact = {alias: next(iter(symbols)) for alias, symbols in buckets.items() if len(symbols) == 1}
    by_first: dict[str, list[tuple[str, str]]] = {}
    for alias, symbol in exact.items():
        first = alias.split(" ", 1)[0]
        by_first.setdefault(first, []).append((alias, symbol))
    for rows in by_first.values():
        rows.sort(key=lambda item: len(item[0]), reverse=True)
    return {"exact": exact, "by_first": by_first}  # type: ignore[return-value]


def match_org(org: str, index: dict) -> str | None:
    text = " ".join(org.lower().split())
    if not text:
        return None
    exact = index["exact"]
    hit = exact.get(text)
    if hit:
        return hit
    first = text.split(" ", 1)[0]
    for alias, symbol in index["by_first"].get(first, ()):
        if text == alias or text.startswith(alias + " "):
            return symbol
    return None


def scale_tone(tone: float) -> float:
    """GDELT tone runs from -100 to +100. Common values sit between -10 and +10."""

    score = tone / 10.0
    if score > 1:
        return 1.0
    if score < -1:
        return -1.0
    return float(score)


def _parse_tone(value: str) -> float | None:
    head = (value or "").split(",", 1)[0].strip()
    if not head:
        return None
    try:
        return float(head)
    except ValueError:
        return None


def _parse_file_day(value: str) -> date | None:
    text = (value or "").strip()
    if len(text) < 8 or not text[:8].isdigit():
        return None
    try:
        return date(int(text[0:4]), int(text[4:6]), int(text[6:8]))
    except ValueError:
        return None


def parse_gkg_bytes(payload: bytes, index: dict, file_day: date, file_url: str, retrieval_date: str) -> tuple[list[dict], list[dict]]:
    """Return sentiment rows and co-mention pair rows from one GKG zip or TSV."""

    csv.field_size_limit(50_000_000)
    if payload[:2] == b"PK":
        with zipfile.ZipFile(io.BytesIO(payload)) as archive:
            name = archive.namelist()[0]
            text = io.TextIOWrapper(archive.open(name), encoding="utf-8", errors="replace")
            return _parse_gkg_reader(csv.reader(text, delimiter="\t"), index, file_day, file_url, retrieval_date)
    text = io.StringIO(payload.decode("utf-8", errors="replace"))
    return _parse_gkg_reader(csv.reader(text, delimiter="\t"), index, file_day, file_url, retrieval_date)


def _parse_gkg_reader(reader, index: dict, file_day: date, file_url: str, retrieval_date: str) -> tuple[list[dict], list[dict]]:
    rows: list[dict] = []
    pairs: dict[tuple[str, str, date], int] = {}
    for record in reader:
        if len(record) < 8:
            continue
        if record[0].strip().upper() == "DATE":
            continue
        session = _parse_file_day(record[0]) or file_day
        tone = _parse_tone(record[7])
        if tone is None:
            continue
        matched: set[str] = set()
        for org in (record[6] or "").split(";"):
            symbol = match_org(org, index)
            if symbol:
                matched.add(symbol)
        if not matched:
            continue
        score = scale_tone(tone)
        source_urls = (record[10] if len(record) > 10 else "") or ""
        article_url = source_urls.split(";")[0].split()[0].strip() if source_urls else ""
        provenance = article_url or file_url
        publisher = ((record[9] if len(record) > 9 else "") or "").split(";")[0].strip()[:120] or None
        for symbol in sorted(matched):
            rows.append(
                make_row(
                    ticker=symbol,
                    session_date=session,
                    sentiment_score=score,
                    lexicon_score=score,
                    score_source="gdelt_v1_tone",
                    source_class_value=GDELT_CLASS,
                    license_name=GDELT_LICENSE,
                    retrieval_date=retrieval_date,
                    provenance_url=provenance[:500],
                    publisher=publisher,
                    identity=provenance[:500],
                    article_count=1,
                )
            )
        ordered = sorted(matched)
        for left_at, left in enumerate(ordered):
            for right in ordered[left_at + 1 :]:
                key = (left, right, session)
                pairs[key] = pairs.get(key, 0) + 1
    pair_rows = [
        {
            "ticker_a": left,
            "ticker_b": right,
            "session_date": session,
            "count": count,
            "source_class": GDELT_CLASS,
            "evidence": "external_gkg",
        }
        for (left, right, session), count in pairs.items()
    ]
    return rows, pair_rows


def _download(day: date) -> tuple[date, str, bytes] | None:
    for shift in (0, -1, 1, -2, 2, -3, 3):
        candidate = day + timedelta(days=shift)
        url = GDELT_FILE.format(ymd=candidate.strftime("%Y%m%d"))
        request = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                if response.status != 200:
                    continue
                return candidate, url, response.read()
        except urllib.error.HTTPError:
            continue
        except Exception as exc:
            log.warning("gdelt %s failed: %s", url, exc)
            continue
    return None


def ingest_gdelt(
    universe: list[dict],
    start: date,
    end: date,
    retrieval_date: str,
    out_path: Path,
    comention_path: Path | None = None,
    days: list[date] | None = None,
) -> dict:
    started = time.perf_counter()
    index = alias_index(universe)
    sink = ParquetSink(out_path)
    pair_sink_rows: list[dict] = []
    files = days if days is not None else sample_days(start, end)
    stats = {
        "source": "gdelt",
        "source_class": GDELT_CLASS,
        "license": GDELT_LICENSE,
        "source_url": GDELT_HOME,
        "citation": GDELT_CITATION,
        "sample": "one GKG file per month, calendar day 15, nearest published day if that file is missing",
        "files_requested": len(files),
        "files_read": 0,
        "files_missing": 0,
        "rows_written": 0,
        "comention_rows": 0,
        "tickers": set(),
        "min_date": None,
        "max_date": None,
        "text_stored": False,
        "tone_scale": "clip(tone / 10, -1, 1). GDELT tone is -100 to +100 and commonly -10 to +10.",
    }
    batch: list[dict] = []
    try:
        for index_no, day in enumerate(files, start=1):
            fetched = _download(day)
            if fetched is None:
                stats["files_missing"] += 1
                log.warning("gdelt missing around %s", day.isoformat())
                continue
            got_day, url, payload = fetched
            stats["files_read"] += 1
            rows, pairs = parse_gkg_bytes(payload, index, got_day, url, retrieval_date)
            for row in rows:
                if row["session_date"] < start or row["session_date"] > end:
                    continue
                batch.append(row)
                stats["tickers"].add(row["ticker"])
                session = row["session_date"]
                if stats["min_date"] is None or session < stats["min_date"]:
                    stats["min_date"] = session
                if stats["max_date"] is None or session > stats["max_date"]:
                    stats["max_date"] = session
            pair_sink_rows.extend(pairs)
            if len(batch) >= 20_000:
                sink.write(batch)
                batch.clear()
            log.info(
                "gdelt %s/%s %s matched %s rows",
                index_no,
                len(files),
                got_day.isoformat(),
                len(rows),
            )
            del payload
    finally:
        if batch:
            sink.write(batch)
        sink.close()
    if comention_path is not None:
        _write_comentions(comention_path, pair_sink_rows)
    stats["rows_written"] = sink.rows
    stats["comention_rows"] = len(pair_sink_rows)
    stats["tickers"] = len(stats["tickers"])
    stats["seconds"] = round(time.perf_counter() - started, 1)
    log.info("gdelt wrote %s rows in %ss", stats["rows_written"], stats["seconds"])
    return stats


def _write_comentions(path: Path, rows: list[dict]) -> None:
    import pyarrow as pa
    import pyarrow.parquet as pq

    path.parent.mkdir(parents=True, exist_ok=True)
    schema = pa.schema(
        [
            ("ticker_a", pa.string()),
            ("ticker_b", pa.string()),
            ("session_date", pa.date32()),
            ("count", pa.int64()),
            ("source_class", pa.string()),
            ("evidence", pa.string()),
        ]
    )
    if not rows:
        pq.write_table(pa.Table.from_pydict({name: [] for name in schema.names}, schema=schema), path, compression="zstd")
        return
    columns = {name: [row[name] for row in rows] for name in schema.names}
    pq.write_table(pa.Table.from_pydict(columns, schema=schema), path, compression="zstd")
