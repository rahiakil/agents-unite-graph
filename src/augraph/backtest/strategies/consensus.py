"""Confidence-weighted sentiment, with an option to require more than one contributor.

Almost every ticker-day in this ledger has a single report, so the stricter
setting is usually in cash. The train window picks the setting.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from augraph.backtest.strategies.base import Strategy
from augraph.backtest.weights import decile_weights


class Consensus(Strategy):
    id = "consensus"
    name = "Consensus and confidence"

    def param_grid(self):
        return [{"min_users": users} for users in (1, 2)]

    def weights(self, panel, params):
        minimum = int(params["min_users"])
        confidence = panel.score.to_numpy(dtype=float) * np.log1p(panel.n_reports.to_numpy(dtype=float))
        keep = panel.n_users.to_numpy(dtype=float) >= minimum
        confidence = np.where(keep, confidence, np.nan)
        bonus = np.where(panel.n_users.to_numpy(dtype=float) >= 2, 1.5, 1.0)
        weighted = pd.DataFrame(confidence * bonus, index=panel.score.index, columns=panel.score.columns)
        return decile_weights(weighted, "long_short")
