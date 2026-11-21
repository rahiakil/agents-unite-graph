"""Headline theme rules.

A theme is recorded only when a source title matches one of these patterns.
The report lists the same rules, so a hit can be checked against the headline.
"""

from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class ThemeRule:
    name: str
    label: str
    description: str
    patterns: tuple[str, ...]

    def matches(self, text: str) -> bool:
        if not text or not text.strip():
            return False
        return any(re.search(pattern, text, re.IGNORECASE) for pattern in self.patterns)


RULES: tuple[ThemeRule, ...] = (
    ThemeRule(
        "ai_capex",
        "AI capex",
        "AI infrastructure, GPUs, data centers, or hyperscaler spending.",
        (
            r"\bAI\b.{0,60}\b(capex|spending|spend|infrastructure|build[- ]?out)\b",
            r"\b(capex|capital expenditure|hyperscal\w*|infrastructure).{0,60}\bAI\b",
            r"\bdata centers?\b",
            r"\bGPUs?\b",
            r"\bhyperscal\w*\b",
            r"\bartificial intelligence\b",
        ),
    ),
    ThemeRule(
        "rates",
        "Rates",
        "Federal Reserve, rate cuts or hikes, or Treasury yields.",
        (
            r"\b(federal reserve|fomc|rate cut|rate hike|interest rates?)\b",
            r"\b(treasury|bond) yields?\b",
            r"\bpowell\b",
            r"\bbasis points\b|\b\d+\s*bps\b",
        ),
    ),
    ThemeRule(
        "tariffs",
        "Tariffs",
        "Tariffs, import duties, or a trade war.",
        (
            r"\btariffs?\b",
            r"\btrade war\b",
            r"\bimport dut(?:y|ies)\b",
        ),
    ),
    ThemeRule(
        "regulation",
        "Regulation",
        "SEC or DOJ action, antitrust, probes, or lawsuits.",
        (
            r"\bSEC\b",
            r"\bDOJ\b",
            r"\bantitrust\b",
            r"\b(?:probe|investigation|lawsuit|subpoena)\b",
            r"\bregulators?\b",
        ),
    ),
    ThemeRule(
        "earnings",
        "Earnings",
        "Earnings, EPS, or formal guidance.",
        (
            r"\bearnings\b",
            r"\bEPS\b",
            r"\bguidance\b",
            r"\b(?:revenue|sales)\s+(?:beat|miss)\b",
        ),
    ),
    ThemeRule(
        "layoffs",
        "Layoffs",
        "Layoffs, job cuts, or a workforce reduction.",
        (
            r"\blayoffs?\b",
            r"\bjob cuts?\b",
            r"\bworkforce reduction\b",
            r"\broles?\s+cut\b",
        ),
    ),
    ThemeRule(
        "china",
        "China",
        "China, Beijing, or export controls.",
        (
            r"\bchina\b",
            r"\bbeijing\b",
            r"\bexport controls?\b",
        ),
    ),
    ThemeRule(
        "inflation",
        "Inflation",
        "Inflation, CPI, or PCE.",
        (
            r"\binflation\b",
            r"\bCPI\b",
            r"\bPCE\b",
        ),
    ),
    ThemeRule(
        "oil",
        "Oil",
        "Crude, OPEC, WTI, or Brent.",
        (
            r"\bcrude\b",
            r"\boil prices?\b",
            r"\bOPEC\b",
            r"\bWTI\b",
            r"\bBrent\b",
        ),
    ),
    ThemeRule(
        "market_stress",
        "Market stress",
        "Recession, selloff, rout, bear market, or turmoil.",
        (
            r"\brecession\b",
            r"\bsell[- ]?off\b",
            r"\brout\b",
            r"\bbear market\b",
            r"\bturmoil\b",
        ),
    ),
)

RULES_BY_NAME = {rule.name: rule for rule in RULES}


def match_themes(text: str) -> list[ThemeRule]:
    return [rule for rule in RULES if rule.matches(text)]


def headline_text(title: str, snippet: str) -> str:
    if title and title.strip():
        return title.strip()
    return (snippet or "").strip()
