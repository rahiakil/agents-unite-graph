"""Walk-forward folds and a final holdout that no fold may touch."""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd


@dataclass(frozen=True)
class Fold:
    train_start: pd.Timestamp
    train_end: pd.Timestamp
    test_start: pd.Timestamp
    test_end: pd.Timestamp


def holdout_start(dates: pd.DatetimeIndex, months: int = 6) -> pd.Timestamp:
    """First date of a trailing calendar holdout."""
    if len(dates) == 0:
        raise ValueError("no dates")
    return pd.Timestamp(dates.max()) - pd.DateOffset(months=months)


def walk_forward(
    dates: pd.DatetimeIndex,
    holdout: pd.Timestamp,
    min_train: int = 252,
    test_len: int = 63,
) -> list[Fold]:
    """Expanding train, contiguous test blocks, all strictly before the holdout.

    The last two sessions before the holdout are not used as training labels,
    because a signal's exit is two sessions after the signal date.
    """
    pre = dates[dates < holdout]
    if len(pre) <= min_train + 2:
        return []
    usable_end = len(pre) - 2
    folds: list[Fold] = []
    cursor = min_train
    while cursor + test_len <= usable_end:
        train = pre[:cursor]
        test = pre[cursor : cursor + test_len]
        folds.append(
            Fold(
                train_start=pd.Timestamp(train[0]),
                train_end=pd.Timestamp(train[-1]),
                test_start=pd.Timestamp(test[0]),
                test_end=pd.Timestamp(test[-1]),
            )
        )
        cursor += test_len
    return folds
