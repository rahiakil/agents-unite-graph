"""Shared row shape for external sentiment.

Processed rows carry a score, a source class, and provenance. They do not
carry article or filing text.
"""

from __future__ import annotations

import hashlib
import re
from datetime import date

SOURCE_CLASS_RE = re.compile(r"^external:[a-z0-9][a-z0-9._-]*@[A-Za-z0-9][A-Za-z0-9._-]*$")

PARQUET_COLUMNS = (
    "report_id",
    "ticker",
    "session_date",
    "sentiment_score",
    "lexicon_score",
    "score_source",
    "source_class",
    "license",
    "retrieval_date",
    "row_hash",
    "provenance_url",
    "publisher",
    "cohort",
    "use_in_analysis",
    "provisional",
    "synthetic",
    "article_count",
)


def source_class(name: str, version: str) -> str:
    value = f"external:{name}@{version}"
    if SOURCE_CLASS_RE.match(value) is None:
        raise ValueError(f"Bad source_class {value}")
    return value


def row_hash(*parts: str) -> str:
    text = "|".join(parts)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def make_row(
    *,
    ticker: str,
    session_date: date,
    sentiment_score: float | None,
    lexicon_score: float | None,
    score_source: str,
    source_class_value: str,
    license_name: str,
    retrieval_date: str,
    provenance_url: str,
    publisher: str | None,
    identity: str,
    article_count: int = 1,
) -> dict:
    if SOURCE_CLASS_RE.match(source_class_value) is None:
        raise ValueError(f"Bad source_class {source_class_value}")
    digest = row_hash(
        source_class_value,
        ticker,
        session_date.isoformat(),
        identity,
        "" if sentiment_score is None else f"{sentiment_score:.8f}",
    )
    return {
        "report_id": digest[:32],
        "ticker": ticker,
        "session_date": session_date,
        "sentiment_score": sentiment_score,
        "lexicon_score": lexicon_score,
        "score_source": score_source,
        "source_class": source_class_value,
        "license": license_name,
        "retrieval_date": retrieval_date,
        "row_hash": digest,
        "provenance_url": provenance_url,
        "publisher": publisher or None,
        "cohort": "external",
        "use_in_analysis": False,
        "provisional": False,
        "synthetic": False,
        "article_count": int(article_count),
    }
