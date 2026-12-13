"""Free daily bars and sector metadata.

Yahoo's chart API is the price source. Stooq's CSV is attempted once per run
and used only when the body is actually a CSV. Sector and industry come from
the public S&P 500 constituents file (GICS). The ledger universe file fills
sector when that file has no row. Nothing is filled in from memory.
"""

from __future__ import annotations

import csv
import io
import json
import logging
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from augraph.comention import company_aliases
from augraph.models import Bar, Classification, Issue

log = logging.getLogger("augraph.market")

# The ledger universe uses a shorter sector label for the same GICS sector.
SECTOR_SYNONYM = {
    "technology": "information technology",
    "healthcare": "health care",
    "health care": "health care",
    "financial": "financials",
    "financials": "financials",
}

YAHOO_CHART = "https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
STOOQ_CSV = "https://stooq.com/q/d/l/?s={symbol}&i=d"
SECTOR_URL = "https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv"
UA = "agents-unite-graph/0.1 (research; github.com/rahiakil/agents-unite-graph)"
NY = ZoneInfo("America/New_York")


def yahoo_symbol(symbol: str) -> str:
    return symbol.replace(".", "-").upper()


def stooq_symbol(symbol: str) -> str:
    return symbol.replace(".", "-").lower() + ".us"


def http_get(url: str, timeout: int = 30) -> tuple[int, bytes]:
    request = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as exc:
        body = exc.read() if exc.fp else b""
        return exc.code, body


def probe_stooq() -> str | None:
    """Return an error string when Stooq does not serve a CSV. None means usable."""
    url = STOOQ_CSV.format(symbol="spy.us")
    try:
        status, body = http_get(url, timeout=20)
    except Exception as exc:
        return f"Stooq request failed ({exc.__class__.__name__}: {exc})."
    text = body.decode("utf-8", errors="replace")
    if status != 200:
        return f"Stooq returned HTTP {status}."
    head = text.lstrip()[:80].lower()
    if head.startswith("date,"):
        return None
    if head.startswith("<") or "javascript" in text[:500].lower():
        return (
            "Stooq did not return a CSV. The response was an HTML browser check, "
            "so daily bars were not read from Stooq."
        )
    return f"Stooq returned an unrecognized payload ({len(body)} bytes)."


def fetch_yahoo(symbol: str, start: date, end: date) -> tuple[list[Bar], str | None]:
    quote = urllib.parse.quote(yahoo_symbol(symbol), safe="-")
    start_ts = int(datetime(start.year, start.month, start.day, tzinfo=timezone.utc).timestamp())
    end_ts = int(datetime(end.year, end.month, end.day, tzinfo=timezone.utc).timestamp())
    url = (
        YAHOO_CHART.format(symbol=quote)
        + f"?interval=1d&period1={start_ts}&period2={end_ts}&events=div%7Csplit&includeAdjustedClose=true"
    )
    try:
        status, body = http_get(url)
    except Exception as exc:
        return [], f"Yahoo chart request failed ({exc.__class__.__name__}: {exc})."
    if status != 200:
        return [], f"Yahoo chart returned HTTP {status} for {quote}."
    try:
        payload = json.loads(body.decode("utf-8"))
    except json.JSONDecodeError as exc:
        return [], f"Yahoo chart JSON could not be parsed ({exc})."
    chart = payload.get("chart") or {}
    error = chart.get("error")
    if error:
        detail = error.get("description") if isinstance(error, dict) else str(error)
        return [], f"Yahoo chart error for {quote}: {detail}"
    result = (chart.get("result") or [None])[0]
    if not result:
        return [], f"Yahoo chart returned no result for {quote}."
    bars = _bars_from_yahoo(symbol, result)
    if not bars:
        return [], f"Yahoo chart returned no daily bars for {quote}."
    return bars, None


def _bars_from_yahoo(symbol: str, result: dict) -> list[Bar]:
    timestamps = result.get("timestamp") or []
    quote = ((result.get("indicators") or {}).get("quote") or [{}])[0]
    adj_block = ((result.get("indicators") or {}).get("adjclose") or [{}])[0]
    adj = adj_block.get("adjclose") or []
    opens = quote.get("open") or []
    highs = quote.get("high") or []
    lows = quote.get("low") or []
    closes = quote.get("close") or []
    volumes = quote.get("volume") or []
    bars: list[Bar] = []
    for index, ts in enumerate(timestamps):
        close = _at(closes, index)
        if close is None:
            continue
        session = datetime.fromtimestamp(int(ts), NY).date()
        volume = _at(volumes, index)
        bars.append(
            Bar(
                symbol=symbol,
                session_date=session,
                open=_at(opens, index),
                high=_at(highs, index),
                low=_at(lows, index),
                close=close,
                adj_close=_at(adj, index),
                volume=int(volume) if volume is not None else None,
                source="yahoo_chart_v8",
            )
        )
    return bars


def _at(values: list, index: int) -> float | None:
    if index >= len(values):
        return None
    value = values[index]
    if value is None:
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    if number != number:
        return None
    return number


def fetch_prices(
    symbols: list[str],
    start: date,
    end: date,
    workers: int = 6,
    allow_stooq: bool = True,
) -> tuple[list[Bar], list[Issue], dict]:
    issues: list[Issue] = []
    if allow_stooq:
        stooq_error = probe_stooq()
    else:
        stooq_error = "skipped"
    meta = {
        "start": start.isoformat(),
        "end": end.isoformat(),
        "yahoo_ok": [],
        "yahoo_failed": [],
        "stooq": "usable" if stooq_error is None else stooq_error,
    }
    if allow_stooq and stooq_error:
        issues.append(Issue("market_source", "stooq", stooq_error, STOOQ_CSV.format(symbol="spy.us")))
    bars: list[Bar] = []
    unique = sorted(set(symbols))
    log.info("fetching prices for %s symbols", len(unique))

    def _one(symbol: str) -> tuple[str, list[Bar], str | None]:
        fetched, error = fetch_yahoo(symbol, start, end)
        if error and stooq_error is None:
            alt, alt_error = _fetch_stooq(symbol, start, end)
            if alt and not alt_error:
                return symbol, alt, None
            error = f"{error} Stooq fallback: {alt_error}"
        return symbol, fetched, error

    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(_one, symbol) for symbol in unique]
        done = 0
        for future in as_completed(futures):
            done += 1
            symbol, fetched, error = future.result()
            if done % 100 == 0 or done == len(unique):
                log.info("fetched prices for %s/%s symbols", done, len(unique))
            if error:
                issues.append(Issue("market_source", symbol, error, "yahoo_chart_v8"))
                meta["yahoo_failed"].append(symbol)
                log.warning("price fetch failed for %s: %s", symbol, error)
            else:
                bars.extend(fetched)
                meta["yahoo_ok"].append(symbol)
    meta["yahoo_ok"].sort()
    meta["yahoo_failed"].sort()
    return bars, issues, meta


def _fetch_stooq(symbol: str, start: date, end: date) -> tuple[list[Bar], str | None]:
    url = STOOQ_CSV.format(symbol=stooq_symbol(symbol))
    try:
        status, body = http_get(url)
    except Exception as exc:
        return [], f"request failed ({exc.__class__.__name__}: {exc})"
    text = body.decode("utf-8", errors="replace")
    if status != 200 or not text.lstrip().lower().startswith("date,"):
        return [], f"HTTP {status}, not a CSV"
    reader = csv.DictReader(io.StringIO(text))
    bars: list[Bar] = []
    for row in reader:
        session = _parse_date(row.get("Date"))
        close = _float(row.get("Close"))
        if session is None or close is None or session < start or session >= end:
            continue
        bars.append(
            Bar(
                symbol=symbol,
                session_date=session,
                open=_float(row.get("Open")),
                high=_float(row.get("High")),
                low=_float(row.get("Low")),
                close=close,
                adj_close=close,
                volume=_int(row.get("Volume")),
                source="stooq_csv",
            )
        )
    if not bars:
        return [], "CSV had no rows in range"
    return bars, None


def fetch_sector_table() -> tuple[dict[str, dict[str, str]], list[Issue]]:
    issues: list[Issue] = []
    try:
        status, body = http_get(SECTOR_URL)
    except Exception as exc:
        issues.append(Issue("sector_source", "constituents.csv", f"Download failed ({exc.__class__.__name__}: {exc}).", SECTOR_URL))
        return {}, issues
    if status != 200:
        issues.append(Issue("sector_source", "constituents.csv", f"HTTP {status}.", SECTOR_URL))
        return {}, issues
    text = body.decode("utf-8", errors="replace")
    if "Symbol" not in text.splitlines()[0]:
        issues.append(Issue("sector_source", "constituents.csv", "Header did not contain Symbol.", SECTOR_URL))
        return {}, issues
    table: dict[str, dict[str, str]] = {}
    for row in csv.DictReader(io.StringIO(text)):
        symbol = (row.get("Symbol") or "").strip().upper()
        if not symbol:
            continue
        table[symbol] = {
            "name": (row.get("Security") or "").strip(),
            "sector": (row.get("GICS Sector") or "").strip(),
            "industry": (row.get("GICS Sub-Industry") or "").strip(),
        }
    if not table:
        issues.append(Issue("sector_source", "constituents.csv", "The file parsed but had no rows.", SECTOR_URL))
    return table, issues


def build_classifications(
    symbols: list[str],
    sector_table: dict[str, dict[str, str]],
    universe: list[dict],
    sector_table_ok: bool,
    issue_symbols: set[str] | None = None,
) -> tuple[dict[str, Classification], list[Issue]]:
    issues: list[Issue] = []
    universe_map: dict[str, dict] = {}
    for row in universe:
        symbol = str(row.get("ticker") or "").upper()
        if symbol:
            universe_map[symbol] = row
    out: dict[str, Classification] = {}
    for symbol in sorted(set(symbols)):
        gics = sector_table.get(symbol) or sector_table.get(symbol.replace("-", "."))
        uni = universe_map.get(symbol)
        sector = None
        sector_source = None
        industry = None
        industry_source = None
        name = None
        exchange = None
        if gics and gics.get("sector"):
            sector = gics["sector"]
            sector_source = SECTOR_URL
        if gics and gics.get("industry"):
            industry = gics["industry"]
            industry_source = SECTOR_URL
            if gics.get("name"):
                name = gics["name"]
        if uni:
            exchange = uni.get("exchange") or exchange
            if not name and uni.get("name"):
                name = uni["name"]
            if sector is None and uni.get("sector"):
                sector = uni["sector"]
                sector_source = "ledger:tickers/universe.json"
            elif (
                sector
                and uni.get("sector")
                and not _same_sector(uni["sector"], sector)
                and (issue_symbols is None or symbol in issue_symbols)
            ):
                issues.append(
                    Issue(
                        "sector_mismatch",
                        symbol,
                        f"GICS sector is {sector} and the ledger universe says {uni['sector']}. GICS is kept.",
                        "ledger:tickers/universe.json",
                    )
                )
        report_symbol = issue_symbols is None or symbol in issue_symbols
        if report_symbol and sector is None:
            issues.append(
                Issue(
                    "sector_unresolved",
                    symbol,
                    "No sector row in the constituents file or the ledger universe.",
                    SECTOR_URL if sector_table_ok else "ledger:tickers/universe.json",
                )
            )
        elif report_symbol and industry is None and sector_table_ok:
            issues.append(
                Issue(
                    "industry_unresolved",
                    symbol,
                    "No GICS sub-industry row. Sector was taken from the other available source.",
                    SECTOR_URL,
                )
            )
        out[symbol] = Classification(
            symbol=symbol,
            name=name,
            exchange=exchange,
            sector=sector,
            industry=industry,
            sector_source=sector_source,
            industry_source=industry_source,
            aliases=company_aliases(name),
        )
    return out, issues


def _same_sector(left: str, right: str) -> bool:
    def norm(value: str) -> str:
        key = value.strip().lower()
        return SECTOR_SYNONYM.get(key, key)

    return norm(left) == norm(right)


def price_window(report_dates: list[date], today: date | None = None) -> tuple[date, date]:
    today = today or datetime.now(timezone.utc).date()
    if report_dates:
        start = min(report_dates) - timedelta(days=200)
    else:
        start = today - timedelta(days=200)
    end = today + timedelta(days=1)
    return start, end


def _parse_date(value: str | None) -> date | None:
    if not value:
        return None
    try:
        return datetime.strptime(value.strip()[:10], "%Y-%m-%d").date()
    except ValueError:
        return None


def _float(value: str | None) -> float | None:
    if value is None or value.strip() in {"", "N/A"}:
        return None
    try:
        return float(value)
    except ValueError:
        return None


def _int(value: str | None) -> int | None:
    number = _float(value)
    if number is None:
        return None
    return int(number)
