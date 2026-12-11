"""Portfolio statistics. Sharpe uses 252 sessions and a zero risk-free rate."""

from __future__ import annotations

import math

import numpy as np
import pandas as pd
from scipy.stats import norm, t as student_t


def _clean(returns: pd.Series) -> np.ndarray:
    arr = pd.Series(returns).to_numpy(dtype=float)
    return arr[np.isfinite(arr)]


def equity_curve(returns: pd.Series) -> pd.Series:
    r = pd.Series(returns).fillna(0.0).astype(float)
    return (1.0 + r).cumprod()


def max_drawdown(returns: pd.Series) -> float:
    eq = equity_curve(returns)
    if eq.empty:
        return float("nan")
    peak = eq.cummax()
    dd = eq / peak - 1.0
    return float(dd.min())


def sharpe(returns: pd.Series) -> float:
    arr = _clean(returns)
    if arr.size < 5:
        return float("nan")
    sd = arr.std(ddof=1)
    if sd == 0 or not np.isfinite(sd):
        return float("nan")
    return float(arr.mean() / sd * math.sqrt(252))


def sortino(returns: pd.Series) -> float:
    arr = _clean(returns)
    if arr.size < 5:
        return float("nan")
    downside = arr[arr < 0]
    if downside.size < 2:
        return float("nan")
    sd = math.sqrt(float(np.mean(downside ** 2)))
    if sd == 0:
        return float("nan")
    return float(arr.mean() / sd * math.sqrt(252))


def cagr(returns: pd.Series) -> float:
    arr = _clean(returns)
    if arr.size < 5:
        return float("nan")
    eq = float(np.prod(1.0 + arr))
    if eq <= 0:
        return -1.0
    return float(eq ** (252 / arr.size) - 1.0)


def t_stat(returns: pd.Series) -> float:
    arr = _clean(returns)
    if arr.size < 5:
        return float("nan")
    sd = arr.std(ddof=1)
    if sd == 0 or not np.isfinite(sd):
        return float("nan")
    return float(arr.mean() / (sd / math.sqrt(arr.size)))


def t_pvalue(returns: pd.Series) -> float:
    arr = _clean(returns)
    stat = t_stat(returns)
    if not np.isfinite(stat) or arr.size < 5:
        return float("nan")
    return float(2 * (1 - student_t.cdf(abs(stat), df=arr.size - 1)))


def period_returns(returns: pd.Series, freq: str) -> pd.Series:
    r = pd.Series(returns).dropna()
    if r.empty:
        return r
    grouped = (1.0 + r).groupby(pd.Grouper(freq=freq)).prod() - 1.0
    return grouped.dropna()


def positive_share(series: pd.Series) -> float:
    if series is None or len(series) == 0:
        return float("nan")
    return float((series > 0).mean())


def rolling_sharpe_positive_share(returns: pd.Series, window: int = 126) -> float:
    r = pd.Series(returns).dropna()
    if len(r) < window:
        return float("nan")
    mu = r.rolling(window).mean()
    sd = r.rolling(window).std(ddof=1)
    sharpe_w = mu / sd * math.sqrt(252)
    sharpe_w = sharpe_w.dropna()
    if sharpe_w.empty:
        return float("nan")
    return float((sharpe_w > 0).mean())


def summarize(returns: pd.Series) -> dict:
    r = pd.Series(returns).dropna()
    months = period_returns(r, "ME")
    quarters = period_returns(r, "QE")
    return {
        "days": int(r.size),
        "cagr": cagr(r),
        "sharpe": sharpe(r),
        "sortino": sortino(r),
        "max_drawdown": max_drawdown(r),
        "hit_rate_days": float((r > 0).mean()) if r.size else float("nan"),
        "t_stat": t_stat(r),
        "t_pvalue": t_pvalue(r),
        "positive_months": positive_share(months),
        "positive_quarters": positive_share(quarters),
        "n_quarters": int(quarters.size),
        "rolling_6m_sharpe_positive": rolling_sharpe_positive_share(r),
        "months": {str(k): float(v) for k, v in months.items()},
        "quarters": {str(k): float(v) for k, v in quarters.items()},
    }


def trade_stats(weights: pd.DataFrame, fwd: pd.DataFrame, when: pd.DatetimeIndex | None = None) -> dict:
    """Name-session trades: a name enters when its weight becomes non-zero.

    ``when`` limits the turnover average and the new trades to those dates.
    The prior day's weight still counts, so a holdout does not look like a fresh entry.
    """
    w = weights.reindex(index=fwd.index, columns=fwd.columns).fillna(0.0)
    r = fwd.reindex(index=w.index, columns=w.columns)
    prev = w.shift(1).fillna(0.0)
    opened = (prev == 0) & (w != 0) & r.notna()
    delta = w.diff().abs().sum(axis=1)
    delta.iloc[0] = w.iloc[0].abs().sum()
    if when is not None:
        opened = opened.loc[opened.index.isin(when)]
        delta = delta.loc[delta.index.isin(when)]
    signed = np.sign(w) * r
    vals = signed.where(opened).to_numpy().ravel()
    vals = vals[np.isfinite(vals)]
    turnover = float(delta.mean()) if len(delta) else 0.0
    return {
        "n_trades": int(vals.size),
        "avg_trade": float(vals.mean()) if vals.size else float("nan"),
        "hit_rate_trades": float((vals > 0).mean()) if vals.size else float("nan"),
        "turnover": turnover,
    }


def invested_days(weights: pd.DataFrame) -> int:
    gross = weights.fillna(0.0).abs().sum(axis=1)
    return int((gross > 0).sum())


def deflated_sharpe(returns: pd.Series, n_trials: int) -> float:
    """Probability the Sharpe beats the expected maximum of n_trials nulls.

    Bailey and Lopez de Prado, using daily (not annualized) Sharpe.
    """
    arr = _clean(returns)
    if arr.size < 10 or n_trials < 1:
        return float("nan")
    sd = arr.std(ddof=1)
    if sd == 0 or not np.isfinite(sd):
        return float("nan")
    sr = float(arr.mean() / sd)
    s = pd.Series(arr)
    skew = float(s.skew())
    kurt = float(s.kurt()) + 3.0
    if not np.isfinite(skew):
        skew = 0.0
    if not np.isfinite(kurt):
        kurt = 3.0
    n = int(n_trials)
    euler = 0.5772156649015329
    z1 = norm.ppf(1 - 1 / n) if n > 1 else 0.0
    z2 = norm.ppf(1 - 1 / (n * math.e)) if n > 1 else 0.0
    sr0 = ((1 - euler) * z1 + euler * z2) / math.sqrt(arr.size - 1)
    se_num = 1 - skew * sr + ((kurt - 1) / 4.0) * sr * sr
    if se_num <= 0 or not np.isfinite(se_num):
        return float("nan")
    se = math.sqrt(se_num / (arr.size - 1))
    if se == 0:
        return float("nan")
    return float(norm.cdf((sr - sr0) / se))


def net_returns(weights: pd.DataFrame, fwd: pd.DataFrame, cost_bps: float) -> pd.Series:
    """Gross weight times next open-to-open return, minus cost_bps per side.

    A change in weight of 1.0 (fully entering or exiting) costs cost_bps.
    Flipping from long 1 to short 1 costs two sides.
    """
    w = weights.reindex(index=fwd.index, columns=fwd.columns).fillna(0.0)
    w = w.where(fwd.notna(), 0.0)
    gross = (w * fwd.fillna(0.0)).sum(axis=1)
    delta = w.diff().abs().sum(axis=1)
    delta.iloc[0] = w.iloc[0].abs().sum()
    # The last session liquidates whatever is still held, so the exit is paid too.
    if len(delta):
        delta.iloc[-1] = delta.iloc[-1] + w.iloc[-1].abs().sum()
    cost = delta * (float(cost_bps) / 10000.0)
    net = gross - cost
    net.name = "net"
    return net
