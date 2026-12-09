"""Correlation storage, blocked products, and the memory helpers."""

from datetime import date, timedelta

import numpy as np
import pandas as pd
import pytest

from augraph.analyze import (
    CORR_BLOCK,
    AnalysisSummary,
    _calendar,
    _cross_corr,
    _pairwise_corr,
    build_relationships,
    correlation_keep_mask,
    return_on,
)
from augraph.models import Bar, LedgerBundle, ReportDoc, ReportTally
from augraph.report import _section_corr, _section_coverage
from augraph.resources import buffer_pool_bytes, log_resources, release_memory


def test_buffer_pool_is_a_quarter_of_ram_with_a_cap():
    gib = 1 << 30
    assert buffer_pool_bytes(16 * gib) == 4 * gib
    assert buffer_pool_bytes(8 * gib) == 2 * gib
    assert buffer_pool_bytes(2 * gib) == 1 * gib
    assert buffer_pool_bytes(0) == 1 * gib
    assert buffer_pool_bytes(None) >= 1 * gib


def test_resource_log_does_not_raise():
    log_resources("unit")
    release_memory()


def test_keep_mask_stores_a_small_universe_whole():
    rho = np.array([0.1, np.nan, -0.2])
    assert list(correlation_keep_mask(rho)) == [True, False, True]


def test_keep_mask_drops_weak_pairs_and_keeps_both_tails(monkeypatch):
    monkeypatch.setattr("augraph.analyze.CORR_STORE_ALL_BELOW", 3)
    monkeypatch.setattr("augraph.analyze.CORR_KEEP_ABS", 0.50)
    monkeypatch.setattr("augraph.analyze.CORR_TAIL_HIGH", 1)
    monkeypatch.setattr("augraph.analyze.CORR_TAIL_LOW", 1)
    rho = np.array([0.9, 0.2, 0.0, -0.1, 0.6, np.nan])
    assert list(correlation_keep_mask(rho)) == [True, False, False, True, True, False]


def test_blocked_pairwise_matches_one_shot():
    rng = np.random.default_rng(3)
    data = rng.normal(size=(CORR_BLOCK + 40, 36))
    data[10, 5:8] = np.nan
    data[CORR_BLOCK, 0] = np.nan
    rho, counts = _pairwise_corr(data)
    direct, direct_n = _cross_corr(data, data, diagonal=1.0)
    assert counts.shape == direct_n.shape
    assert np.allclose(counts, direct_n)
    assert np.allclose(np.nan_to_num(rho), np.nan_to_num(direct), equal_nan=True)


def test_report_states_when_correlation_edges_are_omitted():
    summary = AnalysisSummary(
        window="60d_ending_2026-12-04",
        median_rho=0.21,
        corr_edges=1200,
        corr_pairs=1_136_278,
        corr_min_abs=0.50,
    )
    text = "\n".join(_section_corr(pd.DataFrame(), None, None, summary))
    assert "1200 of 1136278" in text
    assert "0.50" in text
    assert "15 highest" in text
    assert "10 lowest" in text
    assert "every eligible pair" in text


def test_report_skips_the_omission_sentence_when_every_pair_is_stored():
    summary = AnalysisSummary(
        window="60d_ending_2026-12-04",
        median_rho=0.2,
        corr_edges=3,
        corr_pairs=3,
    )
    text = "\n".join(_section_corr(pd.DataFrame(), None, None, summary))
    assert "Stored correlation edges" not in text
    assert "Median pairwise correlation" in text


def test_coverage_uses_the_tally_after_report_objects_are_released():
    bundle = LedgerBundle(
        repo="example/ledger",
        auth_mode="local",
        private=False,
        refs=[],
        reports=[],
        universe=[],
        issues=[],
        tally=ReportTally(reports=4, batch=1, main=3, provisional=1, synthetic=2, usable=3),
    )
    text = "\n".join(_section_coverage(None, bundle))
    assert "Reports loaded" in text
    assert "4" in text
    assert "Usable sentiment rows" in text


def _sessions(n: int) -> list[date]:
    days: list[date] = []
    cursor = date(2026, 1, 5)
    while len(days) < n:
        if cursor.weekday() < 5:
            days.append(cursor)
        cursor += timedelta(days=1)
    return days


def _bars_from_returns(symbols: list[str], rets: np.ndarray) -> list[Bar]:
    days = _sessions(rets.shape[1] + 1)
    bars: list[Bar] = []
    for index, symbol in enumerate(symbols):
        price = 100.0
        bars.append(Bar(symbol, days[0], price, price, price, price, price, 1000, "fixture"))
        for step, value in enumerate(rets[index]):
            price = price * (1.0 + float(value))
            day = days[step + 1]
            bars.append(Bar(symbol, day, price, price, price, price, price, 1000, "fixture"))
    return bars


def _open(tmp_path):
    import ladybug as lb

    from augraph.schema import apply_schema

    db = lb.Database(str(tmp_path / "graph"))
    conn = lb.Connection(db)
    apply_schema(conn)
    return conn


def test_small_universe_stores_every_pair_and_frees_bars(tmp_path):
    from augraph.analyze import load_prices

    rng = np.random.default_rng(4)
    rets = rng.normal(scale=0.01, size=(3, 80))
    rets[1] = rets[0]
    symbols = ["AAA", "BBB", "CCC"]
    bars = _bars_from_returns(symbols, rets)
    conn = _open(tmp_path)
    load_prices(conn, bars, set(symbols))
    summary = build_relationships(conn, bars)
    assert bars == []
    assert summary.corr_pairs == 3
    assert summary.corr_edges == 3
    assert summary.corr_min_abs is None
    assert summary.median_rho is not None
    stored = conn.execute(
        """
        MATCH (a:Ticker)-[c:CORRELATED_WITH]->(b:Ticker)
        RETURN a.symbol AS left_symbol, b.symbol AS right_symbol, c.rho AS rho
        """
    ).get_as_df()
    assert len(stored) == 3
    pair = stored[(stored["left_symbol"] == "AAA") & (stored["right_symbol"] == "BBB")]
    assert len(pair) == 1
    assert float(pair.iloc[0]["rho"]) > 0.99


def test_large_rule_omits_weak_pairs_and_keeps_extremes(tmp_path, monkeypatch):
    from augraph.analyze import load_prices

    monkeypatch.setattr("augraph.analyze.CORR_STORE_ALL_BELOW", 0)
    monkeypatch.setattr("augraph.analyze.CORR_KEEP_ABS", 0.80)
    monkeypatch.setattr("augraph.analyze.CORR_TAIL_HIGH", 1)
    monkeypatch.setattr("augraph.analyze.CORR_TAIL_LOW", 1)
    rng = np.random.default_rng(5)
    base = rng.normal(scale=0.01, size=80)
    noise = rng.normal(scale=0.01, size=80)
    other = rng.normal(scale=0.01, size=80)
    rets = np.vstack(
        [
            base,
            base.copy(),
            other,
            other.copy(),
            -0.3 * base + 0.7 * noise,
            rng.normal(scale=0.01, size=80),
        ]
    )
    symbols = ["AAA", "BBB", "CCC", "DDD", "EEE", "FFF"]
    bars = _bars_from_returns(symbols, rets)
    saved = list(bars)
    conn = _open(tmp_path)
    load_prices(conn, bars, set(symbols))
    summary = build_relationships(conn, bars)
    assert bars == []
    assert summary.corr_pairs == 15
    assert summary.corr_edges < summary.corr_pairs
    assert summary.corr_min_abs == 0.80
    assert any("omitted" in note for note in summary.notes)

    grouped: dict[str, list[Bar]] = {symbol: [] for symbol in symbols}
    for bar in saved:
        grouped[bar.symbol].append(bar)
    series = {symbol: return_on(rows) for symbol, rows in grouped.items()}
    window_dates = _calendar(series)[-60:]
    data = np.array(
        [[series[symbol].get(day, np.nan) for day in window_dates] for symbol in symbols],
        dtype=float,
    )
    rho, _counts = _pairwise_corr(data)
    pair = rho[np.triu_indices(len(symbols), k=1)]
    finite = pair[np.isfinite(pair)]
    assert summary.corr_pairs == int(finite.size)
    assert summary.median_rho == pytest.approx(float(np.median(finite)))

    stored = conn.execute(
        """
        MATCH (a:Ticker)-[c:CORRELATED_WITH]->(b:Ticker)
        RETURN a.symbol AS left_symbol, b.symbol AS right_symbol, c.rho AS rho
        """
    ).get_as_df()
    assert len(stored) == summary.corr_edges
    rhos = [float(value) for value in stored["rho"]]
    assert max(rhos) == pytest.approx(float(np.nanmax(pair)))
    assert min(rhos) == pytest.approx(float(np.nanmin(pair)))
    weak = stored[(stored["left_symbol"] == "AAA") & (stored["right_symbol"] == "FFF")]
    assert weak.empty
    strong = stored[(stored["left_symbol"] == "AAA") & (stored["right_symbol"] == "BBB")]
    assert len(strong) == 1
    assert float(strong.iloc[0]["rho"]) > 0.99


def test_lead_edge_uses_the_shifted_series(tmp_path):
    from augraph.analyze import load_prices

    rng = np.random.default_rng(6)
    leader = rng.normal(scale=0.01, size=80)
    follower = np.zeros(80)
    follower[1:] = leader[:-1]
    symbols = ["AAA", "BBB"]
    bars = _bars_from_returns(symbols, np.vstack([leader, follower]))
    conn = _open(tmp_path)
    load_prices(conn, bars, set(symbols))
    summary = build_relationships(conn, bars)
    assert summary.corr_edges == 1
    leads = conn.execute(
        """
        MATCH (a:Ticker {symbol: 'AAA'})-[l:LEADS]->(b:Ticker {symbol: 'BBB'})
        RETURN l.lag AS lag, l.strength AS strength
        """
    ).get_as_df()
    assert len(leads) == 1
    assert int(leads.iloc[0]["lag"]) == 1
    assert float(leads.iloc[0]["strength"]) > 0.9


def test_ingest_log_keeps_counts_after_reports_and_bars_are_released(tmp_path):
    import json

    from augraph.pipeline import _write_log

    bundle = LedgerBundle(
        repo="example/ledger",
        auth_mode="local",
        private=False,
        refs=[],
        reports=[],
        universe=[],
        issues=[],
        tally=ReportTally(reports=9, batch=2, main=7, provisional=2, synthetic=1, usable=8),
    )
    summary = AnalysisSummary(
        window="60d_ending_2026-12-04",
        median_rho=0.21,
        notes=["Stored 4 of 10 eligible correlation pairs."],
        corr_pairs=10,
        corr_edges=4,
        corr_min_abs=0.50,
    )
    _write_log(tmp_path, bundle, summary, {}, [], "0.22.3", 123)
    payload = json.loads((tmp_path / "ingest_log.json").read_text())
    assert payload["reports"] == 9
    assert payload["provisional_reports"] == 2
    assert payload["synthetic_reports"] == 1
    assert payload["bars"] == 123
    assert payload["corr_pairs"] == 10
    assert payload["corr_edges"] == 4
    assert payload["corr_min_abs"] == 0.50


def test_tally_counts_match_the_report_flags():
    from augraph.models import tally_reports

    def doc(cohort: str, provisional: bool, synthetic: bool, use: bool) -> ReportDoc:
        return ReportDoc(
            report_id=f"{cohort}-{provisional}-{synthetic}-{use}",
            path="data/x",
            ticker="AAA",
            session_date=date(2026, 1, 5),
            username="ada",
            sentiment_score=0.1,
            lexicon_score=0.1,
            score_source="agent",
            rationale="text",
            reported_close=1.0,
            reported_prev_close=1.0,
            reported_change_pct=0.0,
            reported_volume=1,
            harness=None,
            method=None,
            collected_at=None,
            source_ref="main",
            source_kind="main",
            provisional=provisional,
            synthetic=synthetic,
            synthetic_reason=None,
            pr_number=None,
            pr_url=None,
            cohort=cohort,
            use_in_analysis=use,
            content_hash="h",
        )

    reports = [
        doc("main", False, False, True),
        doc("main", False, True, False),
        doc("batch", True, False, True),
    ]
    tally = tally_reports(reports)
    assert tally.reports == 3
    assert tally.main == 2
    assert tally.batch == 1
    assert tally.provisional == 1
    assert tally.synthetic == 1
    assert tally.usable == 2
    reports.clear()
    assert tally.reports == 3
