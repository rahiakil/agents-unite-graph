"""Long positive surprises versus the ticker's own trailing sentiment, short negative ones."""

from __future__ import annotations

import numpy as np
import pandas as pd

from augraph.backtest.strategies.base import Strategy


class SentimentZScore(Strategy):
    id = "sentiment_zscore"
    name = "Sentiment z-score"

    def param_grid(self):
        return [{"threshold": threshold} for threshold in (1.0, 1.5, 2.0)]

    def weights(self, panel, params):
        threshold = float(params["threshold"])
        mean = panel.score.rolling(60, min_periods=40).mean()
        std = panel.score.rolling(60, min_periods=40).std()
        z = (panel.score - mean) / std
        values = z.to_numpy(dtype=float)
        long = values >= threshold
        short = values <= -threshold
        n_long = long.sum(axis=1)
        n_short = short.sum(axis=1)
        long_scale = np.divide(0.5, n_long, out=np.zeros(len(n_long)), where=n_long > 0)
        short_scale = np.divide(0.5, n_short, out=np.zeros(len(n_short)), where=n_short > 0)
        out = long * long_scale[:, None] - short * short_scale[:, None]
        ok = (n_long > 0) & (n_short > 0)
        out[~ok] = 0.0
        return pd.DataFrame(out, index=panel.score.index, columns=panel.score.columns)
