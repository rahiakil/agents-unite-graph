"""Logistic regression on causal features, retrained on a walk-forward schedule.

Labels are the sign of the open-to-open return, and a label is used only after
its exit session. Coefficients are fit with L2 penalty. The penalty is chosen
on the train window. No third-party model library is required.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from augraph.backtest.strategies.base import Strategy
from augraph.backtest.weights import decile_weights

TRAIN = 252
STEP = 63
LABEL_GAP = 2
FIT_STEPS = 250
LEARNING_RATE = 0.5
MIN_SAMPLES = 100


def feature_tensor(panel) -> np.ndarray:
    score = panel.score
    rolling = score.rolling(5, min_periods=5).mean()
    momentum = rolling - rolling.shift(5)
    mean = score.rolling(60, min_periods=40).mean()
    std = score.rolling(60, min_periods=40).std()
    zscore = (score - mean) / std
    presence = (panel.n_reports > 0).astype(float)
    frequency = presence.rolling(20, min_periods=10).mean().shift(1)
    attention = (1.0 - frequency).where(panel.n_reports > 0)
    count = np.log1p(panel.n_reports)
    columns = [score, momentum, zscore, attention, panel.lexicon, count]
    return np.stack([frame.to_numpy(dtype=float) for frame in columns], axis=-1)


def _fit(features: np.ndarray, labels: np.ndarray, l2: float) -> tuple[np.ndarray, float]:
    count, width = features.shape
    coef = np.zeros(width)
    intercept = 0.0
    for _ in range(FIT_STEPS):
        linear = np.clip(features @ coef + intercept, -20.0, 20.0)
        prob = 1.0 / (1.0 + np.exp(-linear))
        error = prob - labels
        coef -= LEARNING_RATE * (features.T @ error / count + l2 * coef)
        intercept -= LEARNING_RATE * float(error.mean())
    return coef, intercept


class LogisticEnsemble(Strategy):
    id = "ml_logit"
    name = "Logistic ensemble"

    def param_grid(self):
        return [{"l2": l2} for l2 in (0.1, 1.0)]

    def weights(self, panel, params):
        l2 = float(params["l2"])
        features = feature_tensor(panel)
        labels = panel.label.to_numpy(dtype=float)
        scores = panel.score.to_numpy(dtype=float)
        length, width, _n_features = features.shape
        prob = np.full((length, width), np.nan)
        anchors = list(range(TRAIN + LABEL_GAP, length, STEP))
        for index, anchor in enumerate(anchors):
            label_end = anchor - LABEL_GAP
            label_start = label_end - (TRAIN - 1)
            if label_start < 0:
                continue
            block = features[label_start : label_end + 1]
            lab = labels[label_start : label_end + 1]
            observed = scores[label_start : label_end + 1]
            mask = np.isfinite(observed) & np.isfinite(lab)
            if int(mask.sum()) < MIN_SAMPLES:
                continue
            sample = block[mask].copy()
            target = (lab[mask] > 0).astype(float)
            if target.min() == target.max():
                continue
            median = np.nanmedian(sample, axis=0)
            median = np.where(np.isfinite(median), median, 0.0)
            missing = ~np.isfinite(sample)
            if missing.any():
                sample[missing] = np.take(median, np.where(missing)[1])
            center = sample.mean(axis=0)
            scale = sample.std(axis=0)
            scale[scale == 0] = 1.0
            coef, intercept = _fit((sample - center) / scale, target, l2)
            stop = anchors[index + 1] if index + 1 < len(anchors) else length
            for day in range(anchor, stop):
                row = features[day]
                row = np.where(np.isfinite(row), row, median)
                row = (row - center) / scale
                linear = np.clip(row @ coef + intercept, -20.0, 20.0)
                day_prob = 1.0 / (1.0 + np.exp(-linear))
                day_prob[~np.isfinite(scores[day])] = np.nan
                prob[day] = day_prob
        frame = pd.DataFrame(prob, index=panel.dates, columns=panel.symbols)
        return decile_weights(frame, "long_short")
