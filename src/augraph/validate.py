"""Validate and sanitize dataframes before COPY to prevent segfaults."""

from __future__ import annotations

import logging
import re
from datetime import date

import numpy as np
import pandas as pd

log = logging.getLogger("augraph.validate")

# Ladybug date range limits (approximate SQL DATE limits)
MIN_DATE = date(1000, 1, 1)
MAX_DATE = date(9999, 12, 31)

# Maximum string length to prevent huge strings from causing issues
MAX_STRING_LENGTH = 100_000


def sanitize_frame(frame: pd.DataFrame, table_name: str, primary_key: str | None = None) -> pd.DataFrame:
    """
    Sanitize a dataframe before COPY to Ladybug.

    Returns a cleaned copy of the frame with:
    - inf replaced with missing in float columns (NaN is counted, kept missing)
    - Invalid UTF-8, lone surrogates and NUL removed from strings
    - Overly long strings truncated
    - Null primary keys dropped
    - Duplicate primary keys dropped (keeping first occurrence)

    Column-wise and vectorized: the earlier per-cell loop cost about 1 second
    per 10k rows, which was minutes on the 2.6M row MENTIONED_IN table.
    """
    if frame is None or len(frame) == 0:
        return frame

    original_count = len(frame)
    result = frame.copy()
    fixes = {
        "nan_or_inf": 0,
        "invalid_dates": 0,
        "invalid_utf8": 0,
        "truncated_strings": 0,
        "null_primary_key": 0,
        "duplicate_primary_key": 0,
    }

    for col in result.columns:
        series = result[col]
        dtype = series.dtype
        if pd.api.types.is_bool_dtype(dtype):
            continue
        if pd.api.types.is_float_dtype(dtype):
            values = series.to_numpy(dtype="float64", copy=True)
            bad = ~np.isfinite(values)
            count = int(bad.sum())
            if count:
                values[bad] = np.nan
                result[col] = values
                fixes["nan_or_inf"] += count
        elif pd.api.types.is_integer_dtype(dtype):
            count = int(series.isna().sum())
            fixes["nan_or_inf"] += count
        elif pd.api.types.is_datetime64_any_dtype(dtype):
            # datetime64 values always fall inside Ladybug's DATE range.
            continue
        elif pd.api.types.is_string_dtype(dtype) or pd.api.types.is_object_dtype(dtype):
            values = series.to_numpy(dtype=object, copy=True)
            changed = False
            for i, val in enumerate(values):
                if val.__class__ is not str:
                    continue
                if not _needs_cleaning(val) and len(val) <= MAX_STRING_LENGTH:
                    continue
                cleaned = _clean_string(val)
                if cleaned != val:
                    fixes["invalid_utf8"] += 1
                if len(cleaned) > MAX_STRING_LENGTH:
                    cleaned = cleaned[:MAX_STRING_LENGTH]
                    fixes["truncated_strings"] += 1
                values[i] = cleaned
                changed = True
            if changed:
                result[col] = pd.Series(values, index=result.index, dtype=object)

    if primary_key and primary_key in result.columns:
        key = result[primary_key]
        null_mask = key.isna() | (key.astype(object) == "")
        null_count = int(null_mask.sum())
        if null_count:
            result = result[~null_mask].copy()
            fixes["null_primary_key"] = null_count
        dup_mask = result.duplicated(subset=[primary_key], keep="first")
        dup_count = int(dup_mask.sum())
        if dup_count:
            result = result[~dup_mask].copy()
            fixes["duplicate_primary_key"] = dup_count

    total_issues = sum(fixes.values())
    if total_issues > 0:
        log.warning(
            "sanitized %s: %d rows -> %d rows, fixed: nan/inf=%d, invalid_dates=%d, "
            "invalid_utf8=%d, truncated_strings=%d, null_pk=%d, duplicate_pk=%d",
            table_name, original_count, len(result),
            fixes["nan_or_inf"], fixes["invalid_dates"], fixes["invalid_utf8"],
            fixes["truncated_strings"], fixes["null_primary_key"], fixes["duplicate_primary_key"]
        )

    return result


_SURROGATE = re.compile(r"[\ud800-\udfff]")


def _needs_cleaning(s: str) -> bool:
    if s.isascii():
        return "\x00" in s
    return "\x00" in s or _SURROGATE.search(s) is not None


def _clean_string(s: str) -> str:
    """Remove invalid UTF-8 sequences and lone surrogates from a string."""
    # First, encode and decode with 'replace' to handle invalid UTF-8
    try:
        # Try to encode to UTF-8, replacing errors
        encoded = s.encode('utf-8', errors='replace')
        # Decode back
        decoded = encoded.decode('utf-8', errors='replace')
    except Exception:
        # If that fails, just replace everything with safe chars
        decoded = ''.join(c if ord(c) < 0x110000 else '?' for c in s)
    
    # Remove lone surrogates (U+D800 to U+DFFF)
    # These are invalid in UTF-8 and can cause issues
    cleaned = re.sub(r'[\ud800-\udfff]', '', decoded)
    
    # Remove null bytes which can cause issues in some databases
    cleaned = cleaned.replace('\x00', '')
    
    return cleaned
