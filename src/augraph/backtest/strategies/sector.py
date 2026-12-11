"""Long the sector with the highest average sentiment and, optionally, short the lowest.

Only tickers that have a sector label are eligible. A sector needs at least
three scored names that day.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from augraph.backtest.strategies.base import Strategy


class SectorRotation(Strategy):
    id = "sector_rotation"
    name = "Sector rotation"

    def param_grid(self):
        return [{"mode": mode} for mode in ("long_short", "long_only")]

    def weights(self, panel, params):
        score = panel.score
        out = np.zeros(score.shape, dtype=float)
        values = score.to_numpy(dtype=float)
        columns = {symbol: index for index, symbol in enumerate(score.columns)}
        groups: dict[str, np.ndarray] = {}
        for symbol, name in panel.sector.dropna().items():
            index = columns.get(symbol)
            if index is None:
                continue
            groups.setdefault(str(name), []).append(index)
        groups = {name: np.asarray(indexes, dtype=int) for name, indexes in groups.items()}
        mode = params.get("mode", "long_short")
        for day in range(values.shape[0]):
            means: dict[str, float] = {}
            for name, indexes in groups.items():
                row = values[day, indexes]
                row = row[np.isfinite(row)]
                if row.size >= 3:
                    means[name] = float(row.mean())
            if len(means) < 2:
                continue
            best = max(means, key=means.get)
            worst = min(means, key=means.get)
            if best == worst or means[best] == means[worst]:
                continue
            long_idx = groups[best]
            long_idx = long_idx[np.isfinite(values[day, long_idx])]
            if long_idx.size == 0:
                continue
            if mode == "long_only":
                out[day, long_idx] = 1.0 / long_idx.size
                continue
            short_idx = groups[worst]
            short_idx = short_idx[np.isfinite(values[day, short_idx])]
            if short_idx.size == 0 or np.intersect1d(long_idx, short_idx).size:
                continue
            out[day, long_idx] = 0.5 / long_idx.size
            out[day, short_idx] = -0.5 / short_idx.size
        return pd.DataFrame(out, index=score.index, columns=score.columns)
