"""Backtest a tiny real Ladybug graph, not a mocked frame."""

from __future__ import annotations

import json
from pathlib import Path
import tempfile

import numpy as np
import ladybug as lb

from augraph.backtest.panel import load_panel
from augraph.backtest.run import run_on_panel
from augraph.backtest.strategies.bullish import BullishDecileLong
from augraph.schema import apply_schema


def test_backtest_on_a_real_ladybug_sample():
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        db_path = root / "graph.lbdb"
        database = lb.Database(str(db_path))
        conn = lb.Connection(database)
        apply_schema(conn)
        symbols = [f"S{i:02d}" for i in range(15)] + ["SPY"]
        dates = [f"2024-01-{day:02d}" for day in range(2, 22)]
        conn.execute("CREATE (s:Sector {name: 'Information Technology'})")
        conn.execute("CREATE (c:Contributor {username: 'bot'})")
        conn.execute("CREATE (c:Contributor {username: 'ignored'})")
        for symbol in symbols:
            conn.execute(
                f"CREATE (t:Ticker {{symbol: '{symbol}', name: '{symbol}', in_ledger: true}})"
            )
            if symbol != "SPY":
                conn.execute(
                    "MATCH (t:Ticker {symbol: '" + symbol + "'}), (s:Sector {name: 'Information Technology'}) "
                    "CREATE (t)-[:IN_SECTOR {source: 'test'}]->(s)"
                )
        for day in dates:
            conn.execute(f"CREATE (d:Day {{session_date: date('{day}')}})")
        for index, day in enumerate(dates):
            for sym_i, symbol in enumerate(symbols):
                price = 20.0 + index + sym_i * 0.01
                conn.execute(
                    "MATCH (t:Ticker {symbol: '" + symbol + "'}), (d:Day {session_date: date('" + day + "')}) "
                    f"CREATE (t)-[:TRADED {{open: {price}, high: {price}, low: {price}, close: {price}, "
                    f"adj_close: {price / 2}, volume: 1000, source: 'test'}}]->(d)"
                )
                if symbol == "SPY":
                    continue
                score = (sym_i - 7) / 10
                conn.execute(
                    "MATCH (c:Contributor {username: 'bot'}), (t:Ticker {symbol: '" + symbol + "'}) "
                    "CREATE (c)-[:HAS_SENTIMENT {report_id: '" + symbol + day + "', day: date('" + day + "'), "
                    f"score: {score}, lexicon_score: {score / 2}, score_source: 'test', provisional: false, "
                    "synthetic: false, use_in_analysis: true, source_kind: 'test', source_ref: 'test', "
                    "cohort: 'main'}]->(t)"
                )
        # A report flagged out of the analysis must not move the average.
        conn.execute(
            "MATCH (c:Contributor {username: 'ignored'}), (t:Ticker {symbol: 'S00'}) "
            "CREATE (c)-[:HAS_SENTIMENT {report_id: 'skip', day: date('2024-01-02'), score: 9.0, "
            "lexicon_score: 9.0, score_source: 'test', provisional: false, synthetic: true, "
            "use_in_analysis: false, source_kind: 'test', source_ref: 'test', cohort: 'main'}]->(t)"
        )

        panel = load_panel(db_path)
        assert "S00" in panel.symbols
        assert "SPY" in panel.symbols
        assert abs(panel.score.loc["2024-01-02", "S00"] - ((0 - 7) / 10)) < 1e-9
        first = panel.dates[0]
        entry = panel.adj_open.shift(-1).loc[first, "S00"]
        exit_ = panel.adj_open.shift(-2).loc[first, "S00"]
        assert abs(panel.label.loc[first, "S00"] - (exit_ / entry - 1)) < 1e-12
        assert np.isnan(panel.label.iloc[-1]["S00"])
        weights = BullishDecileLong().weights(panel, {})
        assert weights.shape[0] == len(panel.dates)
        assert np.isfinite(weights.to_numpy()).all()

        out = root / "out"
        bundle = run_on_panel(panel, out, random_seeds=8, strategies=[BullishDecileLong()])
        report = (out / "backtest" / "RESULTS.md").read_text(encoding="utf-8")
        assert "Holdout" in report
        assert "No strategy" in report or "consistent" in report.lower() or "Bullish" in report
        meta = json.loads((out / "web" / "data" / "backtest_meta.json").read_text(encoding="utf-8"))
        assert meta["explanation"]
        assert meta["cost_bps"] == 10
        equity = json.loads((out / "web" / "data" / "backtest_equity.json").read_text(encoding="utf-8"))
        assert "bullish_decile_long" in equity["series"]
        assert bundle["elapsed"] >= 0
