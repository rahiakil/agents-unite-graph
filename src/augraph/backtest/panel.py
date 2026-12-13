"""Load the ledger into causal panels.

A signal dated D may use reports and prices through the close of session D.
The trade is entered at the next session open and exited at the following
session open. Forward returns live on ``Panel.label`` for training targets
only. Strategy weight functions must not trade on that column directly.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field

import numpy as np
import pandas as pd

log = logging.getLogger("augraph.backtest")

MAX_GRAPH_NAMES = 500
GRAPH_WINDOW = 60
GRAPH_STEP = 21
MIN_CORR_N = 30
LEAD_MIN_ABS = 0.30
PEER_MIN_CORR = 0.50
PEER_K = 8
LEAD_LAGS = (1, 2, 5)
MIN_NAME_RETURNS = 80


@dataclass
class Panel:
    dates: pd.DatetimeIndex
    symbols: list[str]
    score: pd.DataFrame
    lexicon: pd.DataFrame
    n_reports: pd.DataFrame
    n_users: pd.DataFrame
    close_ret: pd.DataFrame
    adj_open: pd.DataFrame
    sector: pd.Series
    calls: pd.DataFrame
    label: pd.DataFrame
    lead: pd.DataFrame = field(default_factory=pd.DataFrame)
    residual: pd.DataFrame = field(default_factory=pd.DataFrame)
    graph_names: list[str] = field(default_factory=list)
    notes: dict = field(default_factory=dict)
    spy: str = "SPY"


def forward_from_opens(adj_open: pd.DataFrame) -> pd.DataFrame:
    """Return from the next open to the open after that, aligned to the signal date.

    ``fwd`` at row i is ``open[i+2] / open[i+1] - 1``. The same-session move is not used.
    """
    entry = adj_open.shift(-1)
    exit_ = adj_open.shift(-2)
    fwd = exit_ / entry - 1.0
    fwd = fwd.where(entry > 0)
    return fwd.replace([np.inf, -np.inf], np.nan)


def adjusted_open(open_px: pd.DataFrame, close_px: pd.DataFrame, adj_close: pd.DataFrame) -> pd.DataFrame:
    """Split-adjust the session open with that session's close-to-adjusted-close ratio.

    When the open is missing, the adjusted close stands in for the trade price.
    """
    ratio = adj_close / close_px.where(close_px > 0)
    adj_open = open_px * ratio
    return adj_open.where(np.isfinite(adj_open), adj_close)


def _pair_corr(left: np.ndarray, right: np.ndarray) -> np.ndarray:
    """Column correlation of two (T, N) blocks. Missing values are filled with the column mean."""

    def _center(block: np.ndarray) -> np.ndarray:
        finite = np.isfinite(block)
        count = finite.sum(axis=0)
        total = np.where(finite, block, 0.0).sum(axis=0)
        mean = np.divide(total, count, out=np.zeros(block.shape[1]), where=count > 0)
        filled = np.where(finite, block, mean)
        filled = filled - filled.mean(axis=0)
        std = filled.std(axis=0)
        std[std == 0] = np.nan
        out = np.where(np.isfinite(std), filled / std, 0.0)
        return np.where(np.isfinite(out), out, 0.0)

    length = left.shape[0]
    return (_center(left).T @ _center(right)) / length


def _pair_n(left: np.ndarray, right: np.ndarray) -> np.ndarray:
    return np.isfinite(left).astype(float).T @ np.isfinite(right).astype(float)


def attach_graph(panel: Panel) -> None:
    """Trailing correlation and lead/lag from past close-to-close returns only.

    A snapshot at session i uses returns through the close of i, then is applied
    until the next snapshot. It does not read the stored CORRELATED_WITH or LEADS edges.
    """
    ret = panel.close_ret
    coverage = ret.notna().sum().sort_values(ascending=False)
    names = [name for name in coverage.index if int(coverage[name]) >= MIN_NAME_RETURNS]
    names = names[:MAX_GRAPH_NAMES]
    panel.graph_names = names
    empty = pd.DataFrame(np.nan, index=panel.dates, columns=panel.symbols)
    if len(names) < 20:
        panel.lead = empty
        panel.residual = empty.copy()
        return

    R = ret[names].to_numpy(dtype=float)
    score = panel.score.reindex(columns=names).to_numpy(dtype=float)
    own5 = ret[names].rolling(5, min_periods=5).sum().to_numpy(dtype=float)
    length, width = R.shape
    lead = np.full((length, width), np.nan)
    residual = np.full((length, width), np.nan)

    for end in range(GRAPH_WINDOW - 1, length, GRAPH_STEP):
        start = end - GRAPH_WINDOW + 1
        block = R[start : end + 1]
        counts = _pair_n(block, block)
        corr = _pair_corr(block, block)
        np.fill_diagonal(corr, -np.inf)
        weak = counts < MIN_CORR_N
        corr = np.where(weak, -np.inf, corr)

        peer_idx = np.full((width, PEER_K), -1, dtype=int)
        for name_i in range(width):
            order = np.argsort(-corr[name_i])
            chosen: list[int] = []
            for other in order:
                if corr[name_i, other] <= PEER_MIN_CORR:
                    break
                chosen.append(int(other))
                if len(chosen) == PEER_K:
                    break
            if chosen:
                peer_idx[name_i, : len(chosen)] = chosen

        best_abs = np.zeros(width)
        best_leader = np.full(width, -1, dtype=int)
        best_sign = np.ones(width)
        for lag in LEAD_LAGS:
            if start - lag < 0:
                continue
            lagged = R[start - lag : end + 1 - lag]
            lead_corr = _pair_corr(lagged, block)
            lead_n = _pair_n(lagged, block)
            strength = np.abs(lead_corr)
            strength[lead_n < MIN_CORR_N] = 0.0
            leader = np.argmax(strength, axis=0)
            picked = strength[leader, np.arange(width)]
            better = picked > best_abs
            best_abs = np.where(better, picked, best_abs)
            best_leader = np.where(better, leader, best_leader).astype(int)
            sign = np.sign(lead_corr[leader, np.arange(width)])
            sign[sign == 0] = 1.0
            best_sign = np.where(better, sign, best_sign)
        use_lead = (best_abs >= LEAD_MIN_ABS) & (best_leader >= 0)

        last = min(end + GRAPH_STEP, length)
        for day in range(end, last):
            signal = np.full(width, np.nan)
            active = np.flatnonzero(use_lead)
            if active.size:
                leaders = best_leader[active]
                raw = score[day, leaders]
                missing = ~np.isfinite(raw)
                raw = np.where(missing, R[day, leaders], raw)
                signal[active] = best_sign[active] * raw
                signal[~np.isfinite(signal)] = np.nan
            lead[day] = signal

            o5 = own5[day]
            peer_ok = peer_idx >= 0
            gathered = o5[np.where(peer_ok, peer_idx, 0)]
            gathered = np.where(peer_ok, gathered, np.nan)
            counts = np.isfinite(gathered).sum(axis=1)
            peer_mean = np.divide(
                np.nansum(gathered, axis=1),
                counts,
                out=np.full(width, np.nan),
                where=counts > 0,
            )
            has_peer = peer_ok.any(axis=1) & np.isfinite(o5) & np.isfinite(peer_mean)
            peer_vals = np.full(width, np.nan)
            peer_vals[has_peer] = o5[has_peer] - peer_mean[has_peer]
            residual[day] = peer_vals

    lead_frame = pd.DataFrame(lead, index=panel.dates, columns=names)
    resid_frame = pd.DataFrame(residual, index=panel.dates, columns=names)
    panel.lead = lead_frame.reindex(columns=panel.symbols)
    panel.residual = resid_frame.reindex(columns=panel.symbols)


def assemble(
    score: pd.DataFrame,
    lexicon: pd.DataFrame,
    n_reports: pd.DataFrame,
    n_users: pd.DataFrame,
    open_px: pd.DataFrame,
    close_px: pd.DataFrame,
    adj_close: pd.DataFrame,
    sector: pd.Series,
    calls: pd.DataFrame,
    calendar: pd.DatetimeIndex | None = None,
) -> Panel:
    """Align frames to the trading calendar and attach the forward label and the trailing graph."""
    if calendar is None:
        if "SPY" in adj_close.columns:
            calendar = adj_close.index[adj_close["SPY"].notna()]
        else:
            calendar = adj_close.index[adj_close.notna().sum(axis=1) >= 5]
    calendar = pd.DatetimeIndex(pd.to_datetime(calendar)).sort_values().unique()
    calendar = pd.DatetimeIndex(calendar)

    symbols = list(dict.fromkeys(list(adj_close.columns) + list(score.columns)))
    score = score.reindex(index=calendar, columns=symbols)
    lexicon = lexicon.reindex(index=calendar, columns=symbols)
    n_reports = n_reports.reindex(index=calendar, columns=symbols).fillna(0.0)
    n_users = n_users.reindex(index=calendar, columns=symbols).fillna(0.0)
    open_px = open_px.reindex(index=calendar, columns=symbols)
    close_px = close_px.reindex(index=calendar, columns=symbols)
    adj_close = adj_close.reindex(index=calendar, columns=symbols)
    adj_open = adjusted_open(open_px, close_px, adj_close)
    label = forward_from_opens(adj_open)
    close_ret = adj_close / adj_close.shift(1) - 1.0
    close_ret = close_ret.replace([np.inf, -np.inf], np.nan)

    if calls is None or calls.empty:
        calls = pd.DataFrame(columns=["username", "symbol", "day", "score"])
    else:
        calls = calls.copy()
        calls["day"] = pd.to_datetime(calls["day"])
        calls = calls[calls["day"].isin(calendar)]

    sector = sector.reindex(symbols) if sector is not None else pd.Series(dtype=object)
    panel = Panel(
        dates=calendar,
        symbols=symbols,
        score=score,
        lexicon=lexicon,
        n_reports=n_reports,
        n_users=n_users,
        close_ret=close_ret,
        adj_open=adj_open,
        sector=sector,
        calls=calls,
        label=label,
    )
    attach_graph(panel)
    return panel


def _as_frames(table: pd.DataFrame, value: str) -> pd.DataFrame:
    frame = table.pivot(index="day", columns="symbol", values=value)
    frame.index = pd.to_datetime(frame.index)
    frame = frame.sort_index()
    return frame


def load_panel(db_path, *, external: bool = False) -> Panel:
    """Read sentiment and prices from an existing Ladybug graph. Does not rebuild it.

    The default read is the live ledger: ``use_in_analysis`` is true.
    ``external=True`` reads only rows whose ``source_class`` starts with
    ``external:``. Those rows stay out of the live result.
    """
    import ladybug as lb

    from augraph.resources import buffer_pool_bytes

    log.info("opening %s external=%s", db_path, external)
    database = lb.Database(str(db_path), buffer_pool_size=buffer_pool_bytes())
    conn = lb.Connection(database)
    if external:
        where = "hs.source_class STARTS WITH 'external:' AND hs.score IS NOT NULL"
    else:
        where = "hs.use_in_analysis = true AND hs.score IS NOT NULL"
    sentiment = conn.execute(
        f"""
        MATCH (c:Contributor)-[hs:HAS_SENTIMENT]->(t:Ticker)
        WHERE {where}
        RETURN t.symbol AS symbol,
               hs.day AS day,
               c.username AS username,
               hs.score AS score,
               hs.lexicon_score AS lexicon
        """
    ).get_as_df()
    log.info("sentiment rows %s", len(sentiment))
    prices = conn.execute(
        """
        MATCH (t:Ticker)-[tr:TRADED]->(d:Day)
        RETURN t.symbol AS symbol,
               d.session_date AS day,
               tr.open AS open,
               tr.close AS close,
               tr.adj_close AS adj_close
        """
    ).get_as_df()
    log.info("price rows %s", len(prices))
    sectors = conn.execute(
        """
        MATCH (t:Ticker)-[:IN_SECTOR]->(s:Sector)
        RETURN t.symbol AS symbol, s.name AS sector
        """
    ).get_as_df()

    sentiment["day"] = pd.to_datetime(sentiment["day"])
    prices["day"] = pd.to_datetime(prices["day"])
    grouped = sentiment.groupby(["symbol", "day"], sort=False)
    agg = grouped.agg(
        score=("score", "mean"),
        lexicon=("lexicon", "mean"),
        n_reports=("score", "size"),
        n_users=("username", "nunique"),
    ).reset_index()
    calls = sentiment.loc[sentiment["score"].abs() >= 0.20, ["username", "symbol", "day", "score"]]
    sector = pd.Series(dtype=object)
    if not sectors.empty:
        sector = sectors.drop_duplicates("symbol").set_index("symbol")["sector"]

    user_counts = sentiment.groupby("username").size().sort_values(ascending=False)
    panel = assemble(
        score=_as_frames(agg, "score"),
        lexicon=_as_frames(agg, "lexicon"),
        n_reports=_as_frames(agg, "n_reports"),
        n_users=_as_frames(agg, "n_users"),
        open_px=_as_frames(prices, "open"),
        close_px=_as_frames(prices, "close"),
        adj_close=_as_frames(prices, "adj_close"),
        sector=sector,
        calls=calls,
    )
    panel.notes = {
        "report_rows": int(len(sentiment)),
        "n_contributors": int(user_counts.size),
        "top_contributor": None if user_counts.empty else str(user_counts.index[0]),
        "top_contributor_reports": int(user_counts.iloc[0]) if not user_counts.empty else 0,
        "data_class": "external" if external else "ledger",
    }
    log.info(
        "panel %s sessions, %s symbols, graph universe %s, %s to %s",
        len(panel.dates),
        len(panel.symbols),
        len(panel.graph_names),
        panel.dates.min().date(),
        panel.dates.max().date(),
    )
    return panel
