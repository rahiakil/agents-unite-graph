"""Follow contributors whose past calls were right often enough.

A call is a report with absolute score at least 0.20. It counts as a hit when
its sign matches the sign of the subsequent open-to-open return. The call is
usable only three sessions later, after that return's exit. Contributors need
at least 30 resolved calls. The hit-rate bar is chosen on the train set.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from augraph.backtest.strategies.base import Strategy
from augraph.backtest.weights import decile_weights

MIN_CALLS = 30
ABS_SCORE = 0.20
RESOLVE_LAG = 3


class ContributorFollow(Strategy):
    id = "contributor_follow"
    name = "Contributor track record"

    def param_grid(self):
        return [{"hit_rate": rate} for rate in (0.52, 0.55, 0.58)]

    def weights(self, panel, params):
        empty = pd.DataFrame(0.0, index=panel.dates, columns=panel.symbols)
        calls = panel.calls
        if calls is None or calls.empty:
            return empty
        threshold = float(params["hit_rate"])
        date_to_i = {day: index for index, day in enumerate(panel.dates)}
        frame = calls.copy()
        frame["day"] = pd.to_datetime(frame["day"])
        frame["i"] = frame["day"].map(date_to_i)
        frame = frame.dropna(subset=["i", "score"])
        if frame.empty:
            return empty
        frame["i"] = frame["i"].astype(int)
        label = panel.label.stack(future_stack=True).rename("label").reset_index()
        label.columns = ["day", "symbol", "label"]
        frame = frame.merge(label, on=["day", "symbol"], how="left")
        resolved = frame[frame["score"].abs() >= ABS_SCORE].dropna(subset=["label"])
        resolved = resolved[resolved["label"] != 0]
        if resolved.empty:
            return empty
        resolved = resolved.copy()
        resolved["hit"] = np.sign(resolved["score"].to_numpy()) == np.sign(resolved["label"].to_numpy())
        length = len(panel.dates)
        daily = resolved.groupby(["i", "username"], sort=False).agg(hits=("hit", "sum"), n=("hit", "size"))
        users = sorted(resolved["username"].unique())
        index = range(length)
        counts = daily["n"].unstack().reindex(index=index, columns=users).fillna(0.0)
        hits = daily["hits"].unstack().reindex(index=index, columns=users).fillna(0.0)
        known_n = counts.cumsum().shift(RESOLVE_LAG)
        known_hits = hits.cumsum().shift(RESOLVE_LAG)
        ok = (known_n >= MIN_CALLS) & (known_hits / known_n >= threshold)
        stacked = ok.stack(future_stack=True)
        stacked = stacked[stacked.astype(bool)]
        if stacked.empty:
            return empty
        allowed = stacked.reset_index()
        allowed.columns = ["i", "username", "ok"]
        live = frame[frame["score"].abs() >= ABS_SCORE]
        live = live.merge(allowed[["i", "username"]], on=["i", "username"], how="inner")
        if live.empty:
            return empty
        grouped = live.groupby(["i", "symbol"], sort=False)["score"].mean().unstack()
        signal = pd.DataFrame(np.nan, index=panel.dates, columns=panel.symbols)
        for symbol in grouped.columns:
            if symbol not in signal.columns:
                continue
            values = grouped[symbol]
            signal.iloc[values.index.to_numpy(), signal.columns.get_loc(symbol)] = values.to_numpy()
        return decile_weights(signal, "long_short")
