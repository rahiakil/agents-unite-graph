"""Deterministic headline and filing lexicon.

Scores are in [-1, 1]. A text with no rule hit returns None.
The lists are original patterns for this loader. Article and filing text
are scored in memory and are not stored.
"""

from __future__ import annotations

import re

# (weight, pattern). Headline score is the clipped sum. Document score is
# the clipped balance of positive and negative weight.
_RULES: tuple[tuple[float, re.Pattern[str]], ...] = (
    (1.0, re.compile(r"\b(?:upgrades?|upgraded|outperform|overweight|strong buy)\b", re.I)),
    (1.0, re.compile(r"\b(?:raises?|raised)\b.{0,40}\bprice targets?\b", re.I)),
    (1.0, re.compile(r"\b(?:beats?|beaten|tops)\b.{0,40}\b(?:estimates?|expectations?|forecasts?)\b", re.I)),
    (0.7, re.compile(r"\b(?:better[- ]than[- ]expected|above estimates|record highs?|52[- ]week highs?)\b", re.I)),
    (0.5, re.compile(r"\b(?:surges?|surged|rall(?:y|ies|ied)|trading higher)\b", re.I)),
    (-1.0, re.compile(r"\b(?:downgrades?|downgraded|underperform|underweight)\b", re.I)),
    (-1.0, re.compile(r"\b(?:lowers?|lowered|cuts?|cut)\b.{0,40}\b(?:price targets?|guidance)\b", re.I)),
    (-1.0, re.compile(r"\b(?:miss(?:es|ed)?)\b.{0,40}\b(?:estimates?|expectations?|forecasts?)\b", re.I)),
    (-0.7, re.compile(r"\b(?:worse[- ]than[- ]expected|below estimates|record lows?|52[- ]week lows?|bankruptcy|fraud)\b", re.I)),
    (-0.5, re.compile(r"\b(?:plung(?:e|es|ed)|slumps?|slumped|layoffs?|trading lower|withdraws guidance)\b", re.I)),
)


def _hits(text: str) -> list[float]:
    if not text or not text.strip():
        return []
    return [weight for weight, pattern in _RULES if pattern.search(text)]


def score_headline(text: str) -> float | None:
    weights = _hits(text)
    if not weights:
        return None
    total = sum(weights)
    if total > 1:
        return 1.0
    if total < -1:
        return -1.0
    return float(total)


def score_document(text: str) -> float | None:
    weights = _hits(text)
    if not weights:
        return None
    positive = sum(weight for weight in weights if weight > 0)
    negative = sum(-weight for weight in weights if weight < 0)
    denom = positive + negative
    if denom <= 0:
        return None
    score = (positive - negative) / denom
    if score > 1:
        return 1.0
    if score < -1:
        return -1.0
    return float(score)
