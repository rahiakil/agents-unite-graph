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


# One pass over a headline. The nested "every ticker" scan is the same rule,
# but at a few million source titles it takes many hours.
_TAG_RE = re.compile(r"\$([A-Za-z][A-Za-z0-9]*(?:[.\-][A-Za-z][A-Za-z0-9]*)*)\b")
_PAREN_RE = re.compile(r"\(([A-Za-z][A-Za-z0-9]*(?:[.\-][A-Za-z][A-Za-z0-9]*)*)\)")
_BARE_RE = re.compile(r"\b([A-Z][A-Z0-9]*(?:[.\-][A-Z][A-Z0-9]*)*)\b")
_ALIAS_WORD_RE = re.compile(r"[a-z0-9]+(?:&[a-z0-9]+)*")
_SEP_RE = re.compile(r"[.\-]")


def _prefix_forms(token: str) -> list[str]:
    """Token, plus each prefix that ends on a dot or hyphen.

    `$BRK` matches inside `$BRK.B` because the dot is a word boundary.
    `(BRK.B)` does not match `(BRK)`.
    """
    forms: list[str] = []
    built = ""
    parts = re.split(r"([.\-])", token)
    for part in parts:
        built += part
        if part not in {".", "-"}:
            forms.append(built)
    return forms


def _bare_forms(token: str) -> list[str]:
    forms = _prefix_forms(token)
    parts = _SEP_RE.split(token)
    if len(parts) > 1:
        forms.extend(parts[1:])
    return forms


class MentionIndex:
    """Symbols and aliases a headline can hit, scanned once per headline."""

    def __init__(self, alias_map: dict[str, list[str]]):
        self.long: set[str] = set()
        self.short_fold: dict[str, str] = {}
        self.single_alias: dict[str, list[str]] = {}
        self.phrases: dict[str, list[tuple[re.Pattern[str], str]]] = {}
        for symbol, aliases in alias_map.items():
            if len(symbol) <= 2 or symbol in BARE_SKIP:
                self.short_fold[symbol.upper()] = symbol
            else:
                self.long.add(symbol)
            for alias in aliases:
                if len(alias) < 4:
                    continue
                if " " in alias:
                    first = alias.split()[0]
                    pattern = re.compile(rf"\b{re.escape(alias)}\b")
                    self.phrases.setdefault(first, []).append((pattern, symbol))
                else:
                    self.single_alias.setdefault(alias, []).append(symbol)

    def find(self, text: str) -> set[str]:
        if not text:
            return set()
        found: set[str] = set()
        for token in _TAG_RE.findall(text):
            for form in _prefix_forms(token):
                self._add(form, found, bare=False)
        for token in _PAREN_RE.findall(text):
            self._add(token, found, bare=False)
        for token in _BARE_RE.findall(text):
            for form in _bare_forms(token):
                self._add(form, found, bare=True)
        if self.single_alias or self.phrases:
            lowered = text.lower()
            words = set(_ALIAS_WORD_RE.findall(lowered))
            for word in words:
                for symbol in self.single_alias.get(word, ()):
                    found.add(symbol)
            for word in words:
                for pattern, symbol in self.phrases.get(word, ()):
                    if pattern.search(lowered):
                        found.add(symbol)
        return found

    def _add(self, token: str, found: set[str], bare: bool) -> None:
        if token in self.long:
            found.add(token)
            return
        if bare:
            return
        hit = self.short_fold.get(token.upper())
        if hit is not None:
            found.add(hit)
