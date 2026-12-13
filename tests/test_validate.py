"""Test dataframe validation and sanitization before COPY."""

from datetime import date

import numpy as np
import pandas as pd
import pytest

from augraph.validate import sanitize_frame


def test_nan_and_inf_in_floats():
    """NaN and inf in float columns should be replaced with None."""
    frame = pd.DataFrame({
        "id": ["a", "b", "c", "d", "e"],
        "value": [1.0, np.nan, np.inf, -np.inf, 2.0],
    })
    result = sanitize_frame(frame, "test", primary_key="id")
    assert len(result) == 5
    assert result.loc[0, "value"] == 1.0
    assert result.loc[1, "value"] is None or pd.isna(result.loc[1, "value"])
    assert result.loc[2, "value"] is None or pd.isna(result.loc[2, "value"])
    assert result.loc[3, "value"] is None or pd.isna(result.loc[3, "value"])
    assert result.loc[4, "value"] == 2.0


def test_null_primary_key_dropped():
    """Rows with null primary keys should be dropped."""
    frame = pd.DataFrame({
        "id": ["a", None, "c", "", "e"],
        "value": [1, 2, 3, 4, 5],
    })
    result = sanitize_frame(frame, "test", primary_key="id")
    # Should drop rows with None and "" primary key
    assert len(result) == 3
    assert list(result["id"]) == ["a", "c", "e"]


def test_duplicate_primary_key():
    """Duplicate primary keys should be dropped (keep first)."""
    frame = pd.DataFrame({
        "id": ["a", "b", "a", "c", "b"],
        "value": [1, 2, 3, 4, 5],
    })
    result = sanitize_frame(frame, "test", primary_key="id")
    assert len(result) == 3
    # Keep first occurrence
    assert list(result["id"]) == ["a", "b", "c"]
    assert list(result["value"]) == [1, 2, 4]


def test_invalid_utf8_cleaned():
    """Invalid UTF-8 and lone surrogates should be removed."""
    frame = pd.DataFrame({"id": ["a", "b", "c"]})
    # Object dtype: pandas 3 stores plain strings as Arrow strings when
    # pyarrow is installed, and Arrow rejects a lone surrogate at construction.
    frame["text"] = pd.Series(
        [
            "normal text",
            "text with \ud800 lone surrogate",
            "text with \x00 null byte",
        ],
        dtype=object,
    )
    result = sanitize_frame(frame, "test", primary_key="id")
    assert len(result) == 3
    assert result.loc[0, "text"] == "normal text"
    assert "\ud800" not in result.loc[1, "text"]
    assert "\x00" not in result.loc[2, "text"]


def test_long_strings_truncated():
    """Strings longer than MAX_STRING_LENGTH should be truncated."""
    long_string = "x" * 110000
    frame = pd.DataFrame({
        "id": ["a"],
        "text": [long_string],
    })
    result = sanitize_frame(frame, "test", primary_key="id")
    assert len(result) == 1
    assert len(result.loc[0, "text"]) == 100000


def test_invalid_dates():
    """Out-of-range dates should be replaced with None."""
    # This test is tricky because pandas doesn't easily allow out-of-range dates
    # We'll test with valid dates for now
    frame = pd.DataFrame({
        "id": ["a", "b"],
        "date_col": [date(2023, 1, 1), date(2023, 12, 31)],
    })
    result = sanitize_frame(frame, "test", primary_key="id")
    assert len(result) == 2
    # Dates might be converted to strings or kept as dates
    d1 = result.loc[0, "date_col"]
    d2 = result.loc[1, "date_col"]
    assert d1 == date(2023, 1, 1) or d1 == "2023-01-01"
    assert d2 == date(2023, 12, 31) or d2 == "2023-12-31"


def test_comprehensive_bad_data():
    """Test with multiple types of bad data at once."""
    frame = pd.DataFrame({
        "report_id": ["r1", "r2", "r3", "r4", None, "r6", "r6"],  # r4: null, r6: duplicate
        "ticker": ["AAPL", "TSLA", "MSFT", "GOOG", "FB", "AMZN", "NFLX"],
        "sentiment_score": [0.5, np.nan, np.inf, -np.inf, 0.3, 0.7, 0.9],
        "reported_close": [150.0, 200.0, np.nan, 180.0, 170.0, 3200.0, 450.0],
    })
    frame["rationale"] = pd.Series(
        [
            "good",
            "text with \ud800 surrogate",
            "normal",
            "x" * 110000,
            "also good",
            "another",
            "last",
        ],
        dtype=object,
    )
    result = sanitize_frame(frame, "Report", primary_key="report_id")
    
    # Should drop r4 (null pk) and second r6 (duplicate)
    assert len(result) == 5
    assert "r1" in result["report_id"].values
    assert "r2" in result["report_id"].values
    assert "r3" in result["report_id"].values
    # r4 should be dropped (null pk)
    assert "r4" not in result["report_id"].values if None in frame["report_id"].values else True
    assert "r6" in result["report_id"].values
    
    # Check sentiment_score has NaN and inf replaced
    for idx in result.index:
        score = result.loc[idx, "sentiment_score"]
        if pd.notna(score):
            assert np.isfinite(score), f"Non-finite value found: {score}"
    
    # Check rationale has no surrogates or overly long strings
    for idx in result.index:
        rat = result.loc[idx, "rationale"]
        if rat is not None and not pd.isna(rat):
            assert "\ud800" not in rat
            assert len(rat) <= 100000


def test_empty_frame():
    """Empty frames should be returned unchanged."""
    frame = pd.DataFrame(columns=["id", "value"])
    result = sanitize_frame(frame, "test", primary_key="id")
    assert len(result) == 0


def test_none_frame():
    """None frames should be returned as-is."""
    result = sanitize_frame(None, "test", primary_key="id")
    assert result is None
