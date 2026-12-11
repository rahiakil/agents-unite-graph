"""Change in a ticker's rolling mean sentiment. The window is chosen on the train set."""

from __future__ import annotations

from augraph.backtest.strategies.base import Strategy
from augraph.backtest.weights import decile_weights


class SentimentMomentum(Strategy):
    id = "sentiment_momentum"
    name = "Sentiment momentum"

    def param_grid(self):
        return [{"window": window} for window in (3, 5, 10)]

    def weights(self, panel, params):
        window = int(params["window"])
        rolling = panel.score.rolling(window, min_periods=window).mean()
        change = rolling - rolling.shift(window)
        return decile_weights(change, "long_short")
