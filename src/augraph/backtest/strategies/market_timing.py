"""Hold SPY when the cross-sectional mean sentiment is above its trailing median."""

from __future__ import annotations

import numpy as np
import pandas as pd

from augraph.backtest.strategies.base import Strategy


class MarketTiming(Strategy):
    id = "market_timing_spy"
    name = "Market timing on SPY"

    def param_grid(self):
        return [{"mode": mode} for mode in ("flat", "short")]

    def weights(self, panel, params):
        market = panel.score.mean(axis=1)
        median = market.rolling(60, min_periods=40).median()
        above = market > median
        out = pd.DataFrame(0.0, index=panel.dates, columns=panel.symbols)
        if panel.spy not in out.columns:
            return out
        if params.get("mode") == "short":
            position = np.where(above.fillna(False), 1.0, -1.0)
        else:
            position = np.where(above.fillna(False), 1.0, 0.0)
        position = np.where(median.notna(), position, 0.0)
        out[panel.spy] = position
        return out
