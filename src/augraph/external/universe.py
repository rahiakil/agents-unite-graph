"""Ledger ticker universe used to keep external rows on known symbols."""

from __future__ import annotations

import json
import urllib.request
from pathlib import Path

UNIVERSE_URL = "https://raw.githubusercontent.com/rahiakil/agents-unite/main/tickers/universe.json"
UA = "agents-unite-graph/0.1 (research; github.com/rahiakil/agents-unite-graph)"


def load_universe(path: Path | None = None, url: str = UNIVERSE_URL) -> list[dict]:
    if path is not None:
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
    else:
        request = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
        with urllib.request.urlopen(request, timeout=60) as response:
            payload = json.loads(response.read().decode("utf-8"))
    rows = payload.get("tickers") if isinstance(payload, dict) else payload
    if not isinstance(rows, list):
        raise ValueError("Universe file has no tickers list")
    out = []
    for row in rows:
        if not isinstance(row, dict):
            continue
        ticker = str(row.get("ticker") or "").strip().upper()
        if not ticker:
            continue
        out.append({
            "ticker": ticker,
            "name": row.get("name") or None,
            "exchange": row.get("exchange") or None,
            "sector": row.get("sector") or None,
        })
    return out


def ticker_lookup(symbols: list[str]) -> dict[str, str]:
    """Map common spellings onto the ledger symbol. Ambiguous keys are omitted."""

    found: dict[str, set[str]] = {}

    def add(key: str, symbol: str) -> None:
        if not key:
            return
        found.setdefault(key, set()).add(symbol)

    for symbol in symbols:
        upper = symbol.strip().upper()
        if not upper:
            continue
        add(upper, upper)
        add(upper.replace(".", "-"), upper)
        add(upper.replace("-", "."), upper)
        stripped = upper.replace(".", "").replace("-", "")
        add(stripped, upper)
    return {key: next(iter(symbols_for_key)) for key, symbols_for_key in found.items() if len(symbols_for_key) == 1}
