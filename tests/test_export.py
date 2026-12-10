"""Test the web export module."""

from pathlib import Path
from unittest.mock import MagicMock, Mock

import pytest


def test_export_imports():
    """Test that the export module can be imported."""
    from augraph.export import export_web_data, WebExport
    
    assert export_web_data is not None
    assert WebExport is not None


def test_web_export_dataclass():
    """Test that WebExport dataclass can be instantiated."""
    from augraph.export import WebExport
    
    export = WebExport(
        tickers=[],
        correlations=[],
        lead_lag=[],
        sentiment_series={},
        daily_market=[],
        sectors={},
        metadata={}
    )
    
    assert export.tickers == []
    assert export.correlations == []
    assert export.lead_lag == []
    assert export.sentiment_series == {}
    assert export.daily_market == []
    assert export.sectors == {}
    assert export.metadata == {}


def test_export_creates_directory(tmp_path, monkeypatch):
    """Test that export_web_data creates the output directory."""
    from augraph.export import export_web_data
    
    mock_db = MagicMock()
    mock_conn = MagicMock()
    mock_result = MagicMock()
    mock_df = MagicMock()
    mock_df.empty = True
    mock_df.columns = []
    mock_result.get_as_df.return_value = mock_df
    mock_conn.execute.return_value = mock_result
    
    def mock_database(path):
        return mock_db
    
    def mock_connection(db):
        return mock_conn
    
    import ladybug as lb
    monkeypatch.setattr(lb, "Database", mock_database)
    monkeypatch.setattr(lb, "Connection", mock_connection)
    
    db_path = tmp_path / "test.lbdb"
    out_dir = tmp_path / "web"
    
    export_web_data(db_path, out_dir)
    
    assert out_dir.exists()
    assert out_dir.is_dir()
    
    expected_files = [
        "metadata.json",
        "tickers.json",
        "sectors.json",
        "correlations.json",
        "lead_lag.json",
        "sentiment_series.json",
        "daily_market.json"
    ]
    
    for filename in expected_files:
        file_path = out_dir / filename
        assert file_path.exists(), f"Missing {filename}"
        assert file_path.stat().st_size > 0, f"{filename} is empty"
