"""Trade a report that arrives after a quiet spell for that ticker.

The trailing frequency excludes the signal day. The maximum frequency is
chosen on the train set.
"""

from __future__ import annotations

from augraph.backtest.strategies.base import Strategy
from augraph.backtest.weights import decile_weights


class AttentionSpike(Strategy):
    id = "attention_spike"
    name = "Attention after a quiet spell"

    def param_grid(self):
        return [{"max_freq": freq} for freq in (0.25, 0.50)]

    def weights(self, panel, params):
        presence = (panel.n_reports > 0).astype(float)
        frequency = presence.rolling(20, min_periods=10).mean().shift(1)
        signal = panel.score * (1.0 - frequency)
        signal = signal.where((panel.n_reports > 0) & (frequency <= float(params["max_freq"])))
        return decile_weights(signal, "long_short")
