"""Cross-sectional weights. Ties break on column order, which is stable."""

from __future__ import annotations

import numpy as np
import pandas as pd


def decile_weights(signal: pd.DataFrame, mode: str) -> pd.DataFrame:
    """Turn a signal grid into portfolio weights.

    mode is long_high, long_low, or long_short.
    A day with fewer than 10 finite values is left in cash.
    The long and short books are skipped when they would be the same names.
    """
    arr = signal.to_numpy(dtype=float)
    out = np.zeros(arr.shape, dtype=float)
    for t in range(arr.shape[0]):
        row = arr[t]
        idx = np.flatnonzero(np.isfinite(row))
        n = idx.size
        if n < 10:
            continue
        k = max(1, n // 10)
        vals = row[idx]
        high = idx[np.argsort(-vals, kind="mergesort")[:k]]
        low = idx[np.argsort(vals, kind="mergesort")[:k]]
        if mode == "long_high":
            out[t, high] = 1.0 / k
        elif mode == "long_low":
            out[t, low] = 1.0 / k
        elif mode == "long_short":
            if np.intersect1d(high, low).size:
                continue
            out[t, high] = 0.5 / k
            out[t, low] = -0.5 / k
        else:
            raise ValueError(mode)
    return pd.DataFrame(out, index=signal.index, columns=signal.columns)
