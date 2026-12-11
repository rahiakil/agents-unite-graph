"""Long or short only when the model score and the lexicon score agree in sign."""

from __future__ import annotations

import numpy as np

from augraph.backtest.strategies.base import Strategy
from augraph.backtest.weights import decile_weights


class LexiconAgreement(Strategy):
    id = "lexicon_agree"
    name = "Lexicon agreement"

    def weights(self, panel, params):
        same_sign = np.sign(panel.score) == np.sign(panel.lexicon)
        signal = panel.score.where(same_sign & panel.score.abs().ge(0.20) & panel.lexicon.abs().ge(0.05))
        return decile_weights(signal, "long_short")
