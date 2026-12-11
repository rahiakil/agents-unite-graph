"""Long the strongest bullish scores."""

from __future__ import annotations

from augraph.backtest.strategies.base import Strategy
from augraph.backtest.weights import decile_weights


class BullishDecileLong(Strategy):
    id = "bullish_decile_long"
    name = "Bullish decile, long only"

    def weights(self, panel, params):
        return decile_weights(panel.score, "long_high")


class BullishDecileLongShort(Strategy):
    id = "bullish_decile_ls"
    name = "Bullish decile, long/short"

    def weights(self, panel, params):
        return decile_weights(panel.score, "long_short")
