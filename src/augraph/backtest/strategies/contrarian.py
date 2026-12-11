"""Fade the most extreme scores: long the gloomiest decile, short the brightest."""

from __future__ import annotations

from augraph.backtest.strategies.base import Strategy
from augraph.backtest.weights import decile_weights


class Contrarian(Strategy):
    id = "contrarian_ls"
    name = "Contrarian extremes"

    def weights(self, panel, params):
        return decile_weights(-panel.score, "long_short")
