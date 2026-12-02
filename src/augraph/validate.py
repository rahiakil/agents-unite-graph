"""Validate and sanitize dataframes before COPY to prevent segfaults."""

from __future__ import annotations

import logging
import re
from datetime import date, datetime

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
    - NaN and inf replaced with None in numeric columns
    - Invalid dates replaced with None or clamped to valid range
    - Invalid UTF-8 and lone surrogates removed from strings
    - Overly long strings truncated
    - Null primary keys dropped
    - Duplicate primary keys dropped (keeping first occurrence)
    
    Logs counts of what was fixed or dropped.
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
    
    # 1. Replace NaN and inf in numeric columns
    for col in result.columns:
        dtype = result[col].dtype
        if pd.api.types.is_float_dtype(dtype):
            mask = result[col].isna() | np.isinf(result[col])
            count = mask.sum()
            if count > 0:
                result.loc[mask, col] = None
                fixes["nan_or_inf"] += count
        elif pd.api.types.is_integer_dtype(dtype):
            # For integer columns, check for NA values (they become float)
            # In pandas nullable integer columns, pd.NA is used
            if result[col].isna().any():
                count = result[col].isna().sum()
                fixes["nan_or_inf"] += count
                # Already None/NA, no need to set
    
    # 2. Validate and fix date columns
    for col in result.columns:
        if pd.api.types.is_datetime64_any_dtype(result[col].dtype):
            # Convert to date objects and check range
            original = result[col].copy()
            # Replace out-of-range dates with None
            mask = pd.notna(result[col])
            for idx in result.index[mask]:
                val = result.at[idx, col]
                if pd.isna(val):
                    continue
                try:
                    if isinstance(val, (datetime, pd.Timestamp)):
                        d = val.date() if hasattr(val, 'date') else val.to_pydatetime().date()
                    elif isinstance(val, date):
                        d = val
                    else:
                        # Try to parse
                        d = pd.to_datetime(val).date()
                    
                    if d < MIN_DATE or d > MAX_DATE:
                        result.at[idx, col] = None
                        fixes["invalid_dates"] += 1
                except Exception:
                    result.at[idx, col] = None
                    fixes["invalid_dates"] += 1
    
    # 3. Clean string columns: remove invalid UTF-8, lone surrogates, and truncate
    for col in result.columns:
        dtype = result[col].dtype
        if pd.api.types.is_string_dtype(dtype) or pd.api.types.is_object_dtype(dtype):
            for idx in result.index:
                val = result.at[idx, col]
                if val is None or pd.isna(val):
                    continue
                if not isinstance(val, str):
                    # Convert to string
                    val = str(val)
                
                # Remove invalid UTF-8 and lone surrogates
                cleaned = _clean_string(val)
                if cleaned != val:
                    fixes["invalid_utf8"] += 1
                    val = cleaned
                
                # Truncate if too long
                if len(val) > MAX_STRING_LENGTH:
                    val = val[:MAX_STRING_LENGTH]
                    fixes["truncated_strings"] += 1
                
                result.at[idx, col] = val
    
    # 4. Drop rows with null primary key
    if primary_key and primary_key in result.columns:
        null_mask = result[primary_key].isna() | (result[primary_key] == "") | (result[primary_key] == None)
        null_count = null_mask.sum()
        if null_count > 0:
            result = result[~null_mask].copy()
            fixes["null_primary_key"] = null_count
    
    # 5. Drop duplicate primary keys (keep first)
    if primary_key and primary_key in result.columns:
        dup_mask = result.duplicated(subset=[primary_key], keep='first')
        dup_count = dup_mask.sum()
        if dup_count > 0:
            result = result[~dup_mask].copy()
            fixes["duplicate_primary_key"] = dup_count
    
    # Log summary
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
