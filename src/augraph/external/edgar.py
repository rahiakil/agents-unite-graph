"""SEC EDGAR submissions and a capped filing-text score.

User-Agent is exactly the contact string required for this project.
The client stays at or under 8 requests per second (the SEC limit is 10).
Filing text is scored in memory and is not stored. US EDGAR filings are
public-domain government works. EDGAR-CORPUS is a separate optional adapter.
"""

from __future__ import annotations

import json
import logging
import re
import threading
import time
import urllib.error
import urllib.request
from datetime import date, datetime
from pathlib import Path

from augraph.external.lexicon import score_document
from augraph.external.records import make_row, source_class
from augraph.external.store import ParquetSink

log = logging.getLogger("augraph.external.edgar")

EDGAR_CLASS = source_class("edgar", "1")
EDGAR_LICENSE = "US public domain (SEC EDGAR filings)"
EDGAR_HOME = "https://www.sec.gov/edgar"
EDGAR_UA = "Parag Paul parag@rigai.co"
TICKER_URL = "https://www.sec.gov/files/company_tickers.json"
SUBMISSIONS = "https://data.sec.gov/submissions/CIK{cik}.json"
ARCHIVE = "https://www.sec.gov/Archives/edgar/data/{cik}/{accession}/{name}"

INDEX_FORMS = {"10-K", "10-K/A", "10-Q", "10-Q/A", "8-K", "8-K/A"}
SCORE_FORMS = {"10-K", "10-K/A"}
MAX_BYTES = 1_000_000
MAX_PER_SECOND = 8.0

_TAG = re.compile(r"<[^>]+>")
_SPACE = re.compile(r"\s+")
_ITEM7 = re.compile(r"item\s+7\b|management's discussion", re.I)


class RateLimiter:
    def __init__(self, per_second: float = MAX_PER_SECOND):
        self.interval = 1.0 / per_second
        self._lock = threading.Lock()
        self._next = 0.0

    def wait(self) -> None:
        with self._lock:
            now = time.monotonic()
            if now < self._next:
                time.sleep(self._next - now)
                now = time.monotonic()
            self._next = now + self.interval


LIMITER = RateLimiter()


def _request(url: str, timeout: int = 60) -> tuple[int, bytes]:
    LIMITER.wait()
    request = urllib.request.Request(
        url,
        headers={"User-Agent": EDGAR_UA, "Accept": "application/json,text/html,*/*"},
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status, response.read(MAX_BYTES)
    except urllib.error.HTTPError as exc:
        body = exc.read(MAX_BYTES) if exc.fp else b""
        return exc.code, body


def _get_json(url: str) -> dict | None:
    for attempt in range(4):
        status, body = _request(url)
        if status == 200:
            try:
                return json.loads(body.decode("utf-8"))
            except json.JSONDecodeError:
                return None
        if status in {429, 503}:
            time.sleep(1.0 + attempt)
            continue
        log.warning("edgar HTTP %s for %s", status, url)
        return None
    return None


def resolve_ticker(cik_map: dict[str, dict], symbol: str) -> dict | None:
    """Match a ledger ticker to SEC company_tickers, including dot and hyphen forms."""

    found = cik_map.get(symbol)
    if found is not None:
        return found
    for alt in (symbol.replace(".", "-"), symbol.replace("-", ".")):
        if alt != symbol and alt in cik_map:
            return cik_map[alt]
    return None


def load_cik_map() -> dict[str, dict]:
    payload = _get_json(TICKER_URL)
    if not payload:
        return {}
    out: dict[str, dict] = {}
    for row in payload.values():
        if not isinstance(row, dict):
            continue
        ticker = str(row.get("ticker") or "").upper()
        if not ticker:
            continue
        out[ticker] = {
            "cik": int(row["cik_str"]),
            "title": row.get("title") or "",
        }
    return out


def _filing_rows(recent: dict) -> list[dict]:
    forms = recent.get("form") or []
    dates = recent.get("filingDate") or []
    accessions = recent.get("accessionNumber") or []
    documents = recent.get("primaryDocument") or []
    descriptions = recent.get("primaryDocDescription") or []
    rows = []
    for index, form in enumerate(forms):
        if form not in INDEX_FORMS:
            continue
        if index >= len(dates) or index >= len(accessions):
            continue
        rows.append(
            {
                "form": form,
                "filing_date": dates[index],
                "accession": accessions[index],
                "primary_document": documents[index] if index < len(documents) else "",
                "description": descriptions[index] if index < len(descriptions) else "",
            }
        )
    return rows


def _parse_day(value: str) -> date | None:
    try:
        return datetime.strptime(value[:10], "%Y-%m-%d").date()
    except (TypeError, ValueError):
        return None


def _strip(html: str) -> str:
    return _SPACE.sub(" ", _TAG.sub(" ", html))


def score_filing_html(html: str) -> float | None:
    text = _strip(html)
    match = _ITEM7.search(text)
    if match:
        window = text[match.start() : match.start() + 50_000]
        scored = score_document(window)
        if scored is not None:
            return scored
    return score_document(text[:20_000])


def document_url(cik: int, accession: str, name: str) -> str:
    folded = accession.replace("-", "")
    return ARCHIVE.format(cik=int(cik), accession=folded, name=name)


def iter_company_filings(cik: int, start: date, end: date) -> list[dict]:
    """Recent submissions plus older submission pages that overlap the window."""

    primary = _get_json(SUBMISSIONS.format(cik=f"{int(cik):010d}"))
    if not primary:
        return []
    collected = _filing_rows((primary.get("filings") or {}).get("recent") or {})
    for extra in (primary.get("filings") or {}).get("files") or []:
        name = extra.get("name")
        if not name:
            continue
        filing_to = _parse_day(str(extra.get("filingTo") or ""))
        filing_from = _parse_day(str(extra.get("filingFrom") or ""))
        if filing_to and filing_to < start:
            continue
        if filing_from and filing_from > end:
            continue
        page = _get_json(f"https://data.sec.gov/submissions/{name}")
        if page:
            collected.extend(_filing_rows(page))
    kept = []
    seen = set()
    for row in collected:
        session = _parse_day(row["filing_date"])
        if session is None or session < start or session > end:
            continue
        key = (row["accession"], row["form"])
        if key in seen:
            continue
        seen.add(key)
        row["session_date"] = session
        kept.append(row)
    return kept


def ingest_edgar(
    symbols: list[str],
    start: date,
    end: date,
    retrieval_date: str,
    out_path: Path,
    *,
    score_limit: int | None = None,
) -> dict:
    """Index 10-K, 10-Q, and 8-K filings. Score 10-K text with the document lexicon.

    ``score_limit`` caps how many 10-K documents are fetched. None means every
    10-K in the window for the mapped tickers.
    """

    started = time.perf_counter()
    cik_map = load_cik_map()
    sink = ParquetSink(out_path)
    batch: list[dict] = []
    stats = {
        "source": "edgar",
        "source_class": EDGAR_CLASS,
        "license": EDGAR_LICENSE,
        "source_url": EDGAR_HOME,
        "user_agent": EDGAR_UA,
        "max_requests_per_second": MAX_PER_SECOND,
        "forms_indexed": sorted(INDEX_FORMS),
        "forms_scored": sorted(SCORE_FORMS),
        "symbols_requested": len(symbols),
        "symbols_mapped": 0,
        "symbols_unmapped": 0,
        "filings_indexed": 0,
        "filings_scored": 0,
        "rows_written": 0,
        "tickers": set(),
        "min_date": None,
        "max_date": None,
        "text_stored": False,
        "score_note": "10-K and 10-K/A prefixes are scored in memory, up to 1 MB, then discarded. 10-Q and 8-K rows keep the filing URL and a null score.",
    }
    scored = 0
    try:
        for index_no, symbol in enumerate(symbols, start=1):
            mapped = resolve_ticker(cik_map, symbol)
            if mapped is None:
                stats["symbols_unmapped"] += 1
                continue
            stats["symbols_mapped"] += 1
            filings = iter_company_filings(mapped["cik"], start, end)
            log.info("edgar %s/%s %s filings %s", index_no, len(symbols), symbol, len(filings))
            for filing in filings:
                session = filing["session_date"]
                url = document_url(mapped["cik"], filing["accession"], filing["primary_document"]) if filing["primary_document"] else EDGAR_HOME
                score = None
                if filing["form"] in SCORE_FORMS and filing["primary_document"]:
                    if score_limit is None or scored < score_limit:
                        status, body = _request(url, timeout=90)
                        scored += 1
                        if status == 200 and body:
                            html = body.decode("utf-8", errors="replace")
                            score = score_filing_html(html)
                            stats["filings_scored"] += 1
                            del html
                        del body
                stats["filings_indexed"] += 1
                row = make_row(
                    ticker=symbol,
                    session_date=session,
                    sentiment_score=score,
                    lexicon_score=score,
                    score_source="filing_lexicon_v1" if score is not None else "filing_index",
                    source_class_value=EDGAR_CLASS,
                    license_name=EDGAR_LICENSE,
                    retrieval_date=retrieval_date,
                    provenance_url=url,
                    publisher="SEC EDGAR",
                    identity=f"{filing['accession']}|{filing['form']}",
                    article_count=1,
                )
                batch.append(row)
                stats["tickers"].add(symbol)
                if stats["min_date"] is None or session < stats["min_date"]:
                    stats["min_date"] = session
                if stats["max_date"] is None or session > stats["max_date"]:
                    stats["max_date"] = session
                if len(batch) >= 5_000:
                    sink.write(batch)
                    batch.clear()
    finally:
        if batch:
            sink.write(batch)
        sink.close()
    stats["rows_written"] = sink.rows
    stats["tickers"] = len(stats["tickers"])
    stats["seconds"] = round(time.perf_counter() - started, 1)
    log.info("edgar wrote %s rows, scored %s filings, in %ss", stats["rows_written"], stats["filings_scored"], stats["seconds"])
    return stats
