"""Co-mention rules for headlines.

Shared URLs are the strong link. Text links accept a cashtag, a parenthetical
ticker, a bare uppercase symbol that is not an ordinary word, or a company
alias that is specific enough to be unlikely as plain English.
"""

from __future__ import annotations

import re
from functools import lru_cache

from augraph.models import Classification

# Uppercase tokens that are also ordinary words, so a bare match is too loose.
BARE_SKIP = {
    "ALL",
    "BIG",
    "CAN",
    "COST",
    "DAY",
    "EPS",
    "ETF",
    "FAST",
    "FOR",
    "GDP",
    "HAS",
    "IPO",
    "KEY",
    "LOW",
    "NEW",
    "NOW",
    "OUT",
    "PAY",
    "SEE",
    "TEN",
    "THE",
    "TOP",
    "TWO",
    "WELL",
}

AMBIGUOUS_ALIAS = {
    "advanced",
    "american",
    "block",
    "capital",
    "digital",
    "energy",
    "extra",
    "first",
    "general",
    "global",
    "health",
    "international",
    "match",
    "national",
    "northern",
    "pacific",
    "realty",
    "snap",
    "southern",
    "target",
    "united",
    "western",
    "bank",
    "group",
    "financial",
    "technology",
    "systems",
    "services",
    "motors",
}

_LEGAL = re.compile(
    r"\b(incorporated|inc|corp|corporation|company|co|plc|ltd|limited|class|holdings|group|adr|nv|sa|se)\b\.?",
    re.IGNORECASE,
)


def company_aliases(name: str | None) -> list[str]:
    if not name:
        return []
    cleaned = _LEGAL.sub(" ", name)
    cleaned = re.sub(r"[^A-Za-z0-9& ]+", " ", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    aliases: list[str] = []
    lowered = cleaned.lower()
    parts = lowered.split()
    if len(lowered) >= 5 and " " in lowered:
        aliases.append(lowered)
    elif len(lowered) >= 5 and lowered not in AMBIGUOUS_ALIAS:
        aliases.append(lowered)
    if len(parts) >= 2:
        first = parts[0]
        if len(first) >= 4 and first not in AMBIGUOUS_ALIAS and first not in aliases:
            aliases.append(first)
    return aliases


def with_aliases(row: Classification) -> Classification:
    row.aliases = company_aliases(row.name)
    return row


@lru_cache(maxsize=2048)
def symbol_regex(symbol: str) -> re.Pattern[str]:
    escaped = re.escape(symbol)
    if len(symbol) <= 2 or symbol in BARE_SKIP:
        return re.compile(rf"(\${escaped}\b|\({escaped}\))", re.IGNORECASE)
    return re.compile(rf"(\${escaped}\b|\({escaped}\)|\b{escaped}\b)")


def text_mentions(text: str, symbol: str, aliases: list[str]) -> bool:
    if not text:
        return False
    if symbol_regex(symbol).search(text):
        return True
    lowered = text.lower()
    for alias in aliases:
        if len(alias) < 4:
            continue
        if re.search(rf"\b{re.escape(alias)}\b", lowered):
            return True
    return False
