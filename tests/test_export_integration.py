"""Integration test for web export with a real Ladybug database."""

from pathlib import Path
import json
import tempfile
import shutil

import ladybug as lb

from augraph.schema import apply_schema
from augraph.export import export_web_data


def test_export_with_real_database():
    """Test export_web_data with a minimal real Ladybug database."""
    with tempfile.TemporaryDirectory() as tmpdir:
        tmppath = Path(tmpdir)
        db_path = tmppath / "test.lbdb"
        web_dir = tmppath / "web"
        
        # Create database and apply schema
        db = lb.Database(str(db_path))
        conn = lb.Connection(db)
        apply_schema(conn)
        
        # Insert minimal fixture data
        conn.execute("CREATE (t:Ticker {symbol: 'AAPL', name: 'Apple Inc.', in_ledger: true})")
        conn.execute("CREATE (t:Ticker {symbol: 'MSFT', name: 'Microsoft Corp.', in_ledger: true})")
        conn.execute("CREATE (s:Sector {name: 'Information Technology'})")
        conn.execute("MATCH (t:Ticker {symbol: 'AAPL'}), (s:Sector {name: 'Information Technology'}) CREATE (t)-[:IN_SECTOR {source: 'test'}]->(s)")
        conn.execute("MATCH (t:Ticker {symbol: 'MSFT'}), (s:Sector {name: 'Information Technology'}) CREATE (t)-[:IN_SECTOR {source: 'test'}]->(s)")
        
        conn.execute("CREATE (c:Contributor {username: 'testuser'})")
        conn.execute("CREATE (d:Day {session_date: date('2024-01-15')})")
        
        conn.execute("""
        MATCH (c:Contributor {username: 'testuser'}), (t:Ticker {symbol: 'AAPL'})
        CREATE (c)-[:HAS_SENTIMENT {
            report_id: 'test_report_1',
            day: date('2024-01-15'),
            score: 0.5,
            lexicon_score: 0.4,
            score_source: 'test',
            provisional: false,
            synthetic: false,
            use_in_analysis: true,
            source_kind: 'test',
            source_ref: 'test',
            cohort: 'main'
        }]->(t)
        """)
        
        conn.execute("""
        MATCH (a:Ticker {symbol: 'AAPL'}), (b:Ticker {symbol: 'MSFT'})
        CREATE (a)-[:CORRELATED_WITH {
            window: '60d_ending_2024-01-15',
            rho: 0.85,
            n: 60,
            method: 'pearson_adj_close'
        }]->(b)
        """)
        
        conn.execute("""
        MATCH (a:Ticker {symbol: 'AAPL'}), (b:Ticker {symbol: 'MSFT'})
        CREATE (a)-[:LEADS {
            lag: 1,
            strength: 0.65,
            n: 60,
            window: '60d_ending_2024-01-15',
            method: 'pearson_adj_close'
        }]->(b)
        """)
        
        # Run export
        export_web_data(db_path, web_dir)
        
        # Verify all files were created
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
            filepath = web_dir / filename
            assert filepath.exists(), f"Missing {filename}"
            assert filepath.stat().st_size > 0, f"{filename} is empty"
            
            # Verify JSON is valid
            with open(filepath) as f:
                data = json.load(f)
                assert data is not None
        
        # Verify content of key files
        with open(web_dir / "tickers.json") as f:
            tickers = json.load(f)
            assert len(tickers) == 2
            aapl = next(t for t in tickers if t["symbol"] == "AAPL")
            assert aapl["name"] == "Apple Inc."
            assert aapl["sector"] == "Information Technology"
            assert aapl["report_count"] == 1
        
        with open(web_dir / "correlations.json") as f:
            correlations = json.load(f)
            assert len(correlations) == 1
            assert correlations[0]["source"] == "AAPL"
            assert correlations[0]["target"] == "MSFT"
            assert correlations[0]["rho"] == 0.85
        
        with open(web_dir / "lead_lag.json") as f:
            lead_lag = json.load(f)
            assert len(lead_lag) == 1
            assert lead_lag[0]["leader"] == "AAPL"
            assert lead_lag[0]["follower"] == "MSFT"
            assert lead_lag[0]["lag"] == 1
        
        with open(web_dir / "metadata.json") as f:
            metadata = json.load(f)
            assert metadata["window"] == "60d_ending_2024-01-15"
            assert "date_range" in metadata
            assert "generated_at" in metadata
        
        print("Integration test passed!")
