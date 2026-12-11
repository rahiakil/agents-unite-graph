"""No look-ahead, cost math, and the walk-forward split."""

from __future__ import annotations

import numpy as np
import pandas as pd

from augraph.backtest.metrics import net_returns
from augraph.backtest.panel import adjusted_open, assemble, attach_graph, forward_from_opens
from augraph.backtest.run import _best_param, evaluate_strategy
from augraph.backtest.split import holdout_start, walk_forward
from augraph.backtest.strategies import all_strategies
from augraph.backtest.strategies.base import Strategy
from augraph.backtest.strategies.bullish import BullishDecileLongShort
from augraph.backtest.strategies.cluster import ClusterReversion
from augraph.backtest.strategies.contributor import ContributorFollow
from augraph.backtest.strategies.leadlag import LeadLag
from augraph.backtest.strategies.ml_logit import LogisticEnsemble


def _panel(n_days=90, n_names=12, seed=0, score_scale=0.4):
    rng = np.random.default_rng(seed)
    dates = pd.bdate_range("2021-01-04", periods=n_days)
    symbols = [f"S{i:02d}" for i in range(n_names)] + ["SPY"]
    shocks = rng.normal(0.0004, 0.01, size=(n_days, len(symbols)))
    close = 40 * np.exp(np.cumsum(shocks, axis=0))
    close_df = pd.DataFrame(close, index=dates, columns=symbols)
    open_df = close_df * (1 + rng.normal(0, 0.001, size=close.shape))
    score = pd.DataFrame(rng.normal(0.05, score_scale, size=(n_days, len(symbols))), index=dates, columns=symbols)
    score["SPY"] = np.nan
    lexicon = score * 0.8
    n_reports = pd.DataFrame(1.0, index=dates, columns=symbols)
    n_reports["SPY"] = 0.0
    n_users = n_reports.copy()
    sector = pd.Series({sym: ("Tech" if i % 2 == 0 else "Energy") for i, sym in enumerate(symbols) if sym != "SPY"})
    rows = []
    for day in dates:
        for sym in symbols:
            if sym == "SPY":
                continue
            rows.append({"username": "bot", "symbol": sym, "day": day, "score": float(score.at[day, sym])})
    calls = pd.DataFrame(rows)
    return assemble(score, lexicon, n_reports, n_users, open_df, close_df, close_df, sector, calls)


def test_at_least_twelve_strategies():
    assert len(all_strategies()) >= 12
    assert len({item.id for item in all_strategies()}) == len(all_strategies())


def test_forward_return_is_the_next_open_to_the_following_open():
    dates = pd.bdate_range("2024-01-02", periods=5)
    opens = pd.DataFrame({"AAA": [10.0, 10.0, 11.0, 12.0, 13.2]}, index=dates)
    fwd = forward_from_opens(opens)
    assert abs(float(fwd.iloc[0, 0]) - (11.0 / 10.0 - 1.0)) < 1e-12
    assert abs(fwd.iloc[1, 0] - (12.0 / 11.0 - 1.0)) < 1e-12
    assert abs(fwd.iloc[2, 0] - (13.2 / 12.0 - 1.0)) < 1e-12
    assert np.isnan(fwd.iloc[3, 0])
    assert np.isnan(fwd.iloc[4, 0])


def test_open_is_split_adjusted_and_falls_back_when_missing():
    dates = pd.bdate_range("2024-01-02", periods=2)
    opens = pd.DataFrame({"AAA": [20.0, np.nan]}, index=dates)
    closes = pd.DataFrame({"AAA": [10.0, 10.0]}, index=dates)
    adj = pd.DataFrame({"AAA": [5.0, 6.0]}, index=dates)
    out = adjusted_open(opens, closes, adj)
    assert abs(out.iloc[0, 0] - 10.0) < 1e-12
    assert abs(out.iloc[1, 0] - 6.0) < 1e-12


def test_cost_is_bps_per_side_including_a_flip_and_the_exit():
    dates = pd.bdate_range("2024-01-02", periods=3)
    weights = pd.DataFrame({"AAA": [1.0, -1.0, 0.0]}, index=dates)
    fwd = pd.DataFrame({"AAA": [0.01, 0.02, 0.0]}, index=dates)
    net = net_returns(weights, fwd, 10)
    # Day 0 enters a weight of 1: gross 1bp of price move wait, 0.01 minus 10 bps.
    assert abs(net.iloc[0] - (0.01 - 0.001)) < 1e-12
    # Day 1 flips from +1 to -1, two sides, and the book is still open so no exit yet.
    assert abs(net.iloc[1] - (-0.02 - 0.002)) < 1e-12
    # Day 2 leaves the short: one side.
    assert abs(net.iloc[2] - (0.0 - 0.001)) < 1e-12
    free = net_returns(weights, fwd, 0)
    assert abs(free.iloc[0] - 0.01) < 1e-12
    assert abs(free.iloc[1] - (-0.02)) < 1e-12


def test_walk_forward_never_touches_the_holdout():
    dates = pd.bdate_range("2020-01-02", periods=800)
    start = holdout_start(dates, 6)
    folds = walk_forward(dates, start, min_train=252, test_len=63)
    assert folds
    assert start > dates[252]
    for fold in folds:
        assert fold.test_start > fold.train_end
        assert fold.test_end < start
        assert fold.train_end < fold.test_start
    covered = []
    for fold in folds:
        covered.extend(dates[(dates >= fold.test_start) & (dates <= fold.test_end)])
    assert all(day < start for day in covered)


def test_parameter_choice_uses_train_dates_only():
    dates = pd.bdate_range("2024-01-02", periods=30)
    early = pd.Series(0.01, index=dates)
    late = pd.Series(-0.01, index=dates)
    early.iloc[:12] = 0.02
    late.iloc[:12] = -0.02
    early = early + np.linspace(-0.001, 0.001, len(dates))
    late = late + np.linspace(0.001, -0.001, len(dates))
    # The selector sees the first 10 sessions of a 12-session train slice (it drops two).
    chosen = _best_param([late, early], dates[:12])
    assert chosen == 1


class _SignBook(Strategy):
    id = "sign_book"
    name = "Sign book"

    def param_grid(self):
        # Short is first so a broken selector, which keeps index 0, fails the test.
        return [{"which": "short"}, {"which": "long"}]

    def weights(self, panel, params):
        frame = pd.DataFrame(0.0, index=panel.dates, columns=panel.symbols)
        sign = 1.0 if params["which"] == "long" else -1.0
        frame["S00"] = sign
        return frame


def test_holdout_does_not_choose_the_parameter():
    dates = pd.bdate_range("2023-01-02", periods=180)
    symbols = ["S00", "SPY"]
    rng = np.random.default_rng(7)
    # The pre-holdout slice of this sample is inside the first block, where the drift is positive.
    shocks = np.concatenate([rng.normal(0.004, 0.002, 80), rng.normal(-0.004, 0.002, 100)])
    level = 100 * np.exp(np.cumsum(shocks))
    close = pd.DataFrame({"S00": level, "SPY": level}, index=dates)
    score = pd.DataFrame({"S00": 0.3, "SPY": np.nan}, index=dates)
    reports = pd.DataFrame({"S00": 1.0, "SPY": 0.0}, index=dates)
    sector = pd.Series({"S00": "Tech"})
    calls = pd.DataFrame(columns=["username", "symbol", "day", "score"])
    panel = assemble(score, score, reports, reports, close, close, close, sector, calls)
    result = evaluate_strategy(_SignBook(), panel, panel.label, holdout_start(panel.dates, 6), [], 10)
    assert result["params"]["which"] == "long"
    holdout = panel.dates[panel.dates >= holdout_start(panel.dates, 6)]
    assert holdout.size > 20
    assert result["oos"].loc[holdout].notna().all()


def test_future_scores_do_not_change_past_weights():
    panel = _panel(100, 12, seed=1)
    cut = 70
    rng = np.random.default_rng(2)
    for strategy in all_strategies():
        if strategy.id in {"ml_logit", "lead_lag", "cluster_reversion"}:
            continue
        params = strategy.param_grid()[0]
        before = strategy.weights(panel, params)
        saved = panel.score.copy()
        panel.score.iloc[cut:] = rng.normal(0, 1, size=panel.score.iloc[cut:].shape)
        panel.score["SPY"] = np.nan
        after = strategy.weights(panel, params)
        panel.score = saved
        pd.testing.assert_frame_equal(before.iloc[:cut], after.iloc[:cut])
    bullish = BullishDecileLongShort().weights(panel, {})
    assert bullish.iloc[:cut].abs().to_numpy().sum() > 0


def test_future_returns_do_not_change_past_graph_features():
    panel = _panel(120, 24, seed=3)
    ret = panel.close_ret.copy()
    ret["S01"] = ret["S00"].shift(1)
    ret["S02"] = ret["S00"]
    ret["S03"] = ret["S00"]
    panel.close_ret = ret
    attach_graph(panel)
    assert panel.lead.notna().any().any()
    assert panel.residual.notna().any().any()
    lead_before = panel.lead.iloc[:100].copy()
    resid_before = panel.residual.iloc[:100].copy()
    panel.score.iloc[100:] = 4.0
    panel.close_ret.iloc[100:] = panel.close_ret.iloc[100:] + 0.05
    attach_graph(panel)
    pd.testing.assert_frame_equal(lead_before, panel.lead.iloc[:100])
    pd.testing.assert_frame_equal(resid_before, panel.residual.iloc[:100])
    # The weight functions only read those frames, so they stay causal too.
    saved_lead = panel.lead.copy()
    saved_resid = panel.residual.copy()
    panel.lead = lead_before.reindex(index=panel.dates, columns=panel.symbols)
    # Restoring the full frames and comparing strategy output on the prefix is enough.
    panel.lead = saved_lead
    panel.residual = saved_resid
    w_lead = LeadLag().weights(panel, {})
    w_cluster = ClusterReversion().weights(panel, {})
    panel.lead.iloc[100:] = 0.0
    panel.residual.iloc[100:] = 0.0
    assert w_lead.iloc[:100].equals(LeadLag().weights(panel, {}).iloc[:100])
    assert w_cluster.iloc[:100].equals(ClusterReversion().weights(panel, {}).iloc[:100])


def test_future_labels_do_not_change_past_model_or_contributor_weights():
    panel = _panel(400, 12, seed=4, score_scale=0.5)
    # Make the contributor's past calls look successful, so the book is not empty.
    panel.label = np.sign(panel.score.fillna(0.0)).replace(0, np.nan) * 0.01
    panel.score = panel.score.clip(-1, 1)
    panel.score = panel.score.mask(panel.score.abs() < 0.25, np.sign(panel.score) * 0.3)
    panel.score["SPY"] = np.nan
    calls = panel.calls.copy()
    calls["score"] = calls.apply(lambda row: panel.score.at[row["day"], row["symbol"]], axis=1)
    panel.calls = calls

    contributor = ContributorFollow()
    model = LogisticEnsemble()
    before_c = contributor.weights(panel, {"hit_rate": 0.55})
    before_m = model.weights(panel, {"l2": 1.0})
    assert before_c.abs().to_numpy().sum() > 0
    assert before_m.iloc[260:].abs().to_numpy().sum() > 0

    saved = panel.label.copy()
    # The model trained at session 317 reads labels through 315. Labels from 300 on
    # would change that model, and must not change weights from the earlier model.
    panel.label.iloc[300:] = 9.0
    after_m = model.weights(panel, {"l2": 1.0})
    panel.label = saved.copy()
    panel.label.iloc[120:] = -saved.iloc[120:]
    after_c = contributor.weights(panel, {"hit_rate": 0.55})
    pd.testing.assert_frame_equal(before_m.iloc[:317], after_m.iloc[:317])
    pd.testing.assert_frame_equal(before_c.iloc[:120], after_c.iloc[:120])
