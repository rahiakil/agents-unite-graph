"""Follow a trailing leader. The leader map is rebuilt from past returns, not stored edges."""

from __future__ import annotations

from augraph.backtest.strategies.base import Strategy
from augraph.backtest.weights import decile_weights


class LeadLag(Strategy):
    id = "lead_lag"
    name = "Lead and lag"

    def weights(self, panel, params):
        return decile_weights(panel.lead, "long_short")
