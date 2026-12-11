"""Long a name that has lagged its trailing peers, short one that has led them."""

from __future__ import annotations

from augraph.backtest.strategies.base import Strategy
from augraph.backtest.weights import decile_weights


class ClusterReversion(Strategy):
    id = "cluster_reversion"
    name = "Cluster mean reversion"

    def weights(self, panel, params):
        return decile_weights(-panel.residual, "long_short")
