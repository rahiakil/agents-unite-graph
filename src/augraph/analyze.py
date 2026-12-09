"""Price edges, forward returns, correlation, lead/lag, and clusters.

Return math uses adjusted closes from the market source. The sentiment day is
the anchor. The next-session return is close[day+1] / close[day] - 1, and the
five-session return is close[day+5] / close[day] - 1, counting trading sessions
in the fetched bars. The same-session move is stored separately and is not the
forecast target.
"""

from __future__ import annotations

import logging
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import date

import numpy as np
import pandas as pd

from augraph.bulk import copy_frame, load_frame, rollback as _rollback
from augraph.models import Bar, Issue
from augraph.resources import release_memory

log = logging.getLogger("augraph.analyze")

MIN_OBS = 30
WINDOW = 60
LEAD_LAGS = (1, 2, 5)
LEAD_MIN_ABS = 0.30
CLUSTER_DISTANCE = 0.55
CORR_METHOD = "pearson_adj_close"
BENCHMARKS = {"SPY"}
# Row block for the n-by-n products. A full 1508-by-1508 cross product is
# small, but each call allocates several of those matrices, and the symbol
# count keeps growing with the ledger.
CORR_BLOCK = 256
# Above this many eligible pairs, weak correlations are not stored.
# 20_000 pairs is about 200 symbols. The nightly universe is past 1,500.
CORR_STORE_ALL_BELOW = 20_000
CORR_KEEP_ABS = 0.50
# The report prints these tails from the full matrix. Always store them,
# even when they fall below CORR_KEEP_ABS, so the highest and lowest tables
# stay the same as a full pair store.
CORR_TAIL_HIGH = 15
CORR_TAIL_LOW = 10
# Bound the frame passed to one COPY. Successive copies into an empty
# CORRELATED_WITH table stay under a second each at this size.
EDGE_WRITE_CHUNK = 200_000


@dataclass
class AnalysisSummary:
    window: str | None = None
    window_end: date | None = None
    sessions: int = 0
    symbols: list[str] = field(default_factory=list)
    median_rho: float | None = None
    cluster_threshold: float = CLUSTER_DISTANCE
    notes: list[str] = field(default_factory=list)
    # corr_pairs counts every eligible pair. corr_edges is how many were stored.
    # corr_min_abs is set only when at least one eligible pair was omitted.
    corr_pairs: int = 0
    corr_edges: int = 0
    corr_min_abs: float | None = None


def bar_price(bar: Bar) -> float | None:
    if bar.adj_close not in (None, 0):
        return float(bar.adj_close)
    if bar.close not in (None, 0):
        return float(bar.close)
    return None


def return_on(bars: list[Bar]) -> dict[date, float]:
    ordered = sorted(bars, key=lambda bar: bar.session_date)
    out: dict[date, float] = {}
    prev: float | None = None
    for bar in ordered:
        price = bar_price(bar)
        if prev is not None and price is not None:
            out[bar.session_date] = price / prev - 1.0
        if price is not None:
            prev = price
    return out


def forward_from(bars: list[Bar], session: date, horizon: int) -> tuple[float, date] | None:
    ordered = [bar for bar in sorted(bars, key=lambda bar: bar.session_date) if bar_price(bar) is not None]
    dates = [bar.session_date for bar in ordered]
    if session not in dates:
        return None
    start_at = dates.index(session)
    end_at = start_at + horizon
    if end_at >= len(ordered):
        return None
    start_px = bar_price(ordered[start_at])
    end_px = bar_price(ordered[end_at])
    if start_px in (None, 0) or end_px is None:
        return None
    return end_px / start_px - 1.0, ordered[end_at].session_date


def session_return(bars: list[Bar], session: date) -> float | None:
    series = return_on(bars)
    return series.get(session)


def load_prices(conn, bars: list[Bar], ledger_symbols: set[str], names: dict[str, str] | None = None) -> None:
    grouped: dict[str, list[Bar]] = defaultdict(list)
    for bar in bars:
        grouped[bar.symbol].append(bar)
    names = names or {}
    log.info("loading %s price bars for %s symbols", len(bars), len(grouped))
    conn.execute("BEGIN TRANSACTION")
    try:
        ticker_symbol: list[str] = []
        ticker_asset: list[str] = []
        ticker_ledger: list[bool] = []
        ticker_name: list[str | None] = []
        bench: list[str] = []
        days: set[date] = set()
        traded_from: list[str] = []
        traded_to: list[date] = []
        traded_open: list[float | None] = []
        traded_high: list[float | None] = []
        traded_low: list[float | None] = []
        traded_close: list[float | None] = []
        traded_adj: list[float | None] = []
        traded_volume: list[int | None] = []
        traded_source: list[str] = []
        for symbol, rows in grouped.items():
            in_ledger = symbol in ledger_symbols
            asset = "benchmark" if symbol in BENCHMARKS and not in_ledger else "equity"
            ticker_symbol.append(symbol)
            ticker_asset.append(asset)
            ticker_ledger.append(in_ledger)
            ticker_name.append(names.get(symbol))
            if symbol in BENCHMARKS and not in_ledger:
                bench.append(symbol)
            for bar in rows:
                days.add(bar.session_date)
                traded_from.append(symbol)
                traded_to.append(bar.session_date)
                traded_open.append(bar.open)
                traded_high.append(bar.high)
                traded_low.append(bar.low)
                traded_close.append(bar.close)
                traded_adj.append(bar.adj_close)
                traded_volume.append(bar.volume)
                traded_source.append(bar.source)
        load_frame(
            conn,
            """
            LOAD FROM $df
            MERGE (t:Ticker {symbol: symbol})
            ON CREATE SET t.asset_type = asset_type, t.in_ledger = in_ledger, t.name = name
            """,
            pd.DataFrame({
                "symbol": ticker_symbol,
                "asset_type": ticker_asset,
                "in_ledger": ticker_ledger,
                "name": ticker_name,
            }),
            primary_key="symbol",
            table_name="Ticker",
        )
        if bench:
            load_frame(
                conn,
                """
                LOAD FROM $df
                MATCH (t:Ticker {symbol: symbol})
                SET t.asset_type = 'benchmark'
                """,
                pd.DataFrame({"symbol": bench}),
                primary_key="symbol",
                table_name="Ticker",
            )
        load_frame(
            conn,
            """
            LOAD FROM $df
            MERGE (d:Day {session_date: session_date})
            """,
            pd.DataFrame({"session_date": sorted(days)}),
            primary_key="session_date",
            table_name="Day",
        )
        copy_frame(
            conn,
            "TRADED",
            pd.DataFrame({
                "from": traded_from,
                "to": traded_to,
                "open": traded_open,
                "high": traded_high,
                "low": traded_low,
                "close": traded_close,
                "adj_close": traded_adj,
                "volume": traded_volume,
                "source": traded_source,
            }),
        )
        conn.execute("COMMIT")
    except Exception:
        _rollback(conn)
        raise
    log.info("loaded price bars")


def attach_forward_returns(conn, bars: list[Bar], issues: list[Issue]) -> None:
    views = _symbol_views(bars)
    frame = _query_frame(
        conn,
        """
        MATCH (c:Contributor)-[s:HAS_SENTIMENT]->(t:Ticker)
        MATCH (r:Report {report_id: s.report_id})
        RETURN s.report_id AS report_id, t.symbol AS symbol, s.day AS day,
               r.reported_close AS reported_close, r.synthetic AS synthetic,
               s.use_in_analysis AS use_in_analysis
        """,
    )
    if frame is None or frame.empty:
        return
    log.info("attaching forward returns on %s sentiment rows", len(frame))
    report_ids: list[str] = []
    session_values: list[float | None] = []
    fwd1_values: list[float | None] = []
    fwd5_values: list[float | None] = []
    fwd1_dates: list[date | None] = []
    fwd5_dates: list[date | None] = []
    for row in frame.itertuples(index=False):
        symbol = row.symbol
        session = _as_date(row.day)
        view = views.get(symbol)
        sess = view["session"].get(session) if view and session else None
        fwd1 = _forward_view(view, session, 1) if view and session else None
        fwd5 = _forward_view(view, session, 5) if view and session else None
        if not _is_true(getattr(row, "synthetic", False)):
            _note_close_mismatch(view, symbol, session, row.reported_close, issues)
        if _is_true(getattr(row, "use_in_analysis", False)) and session is not None:
            sessions = view["sessions"] if view else set()
            if session not in sessions:
                issues.append(
                    Issue(
                        "no_session_bar",
                        f"{symbol} {session.isoformat()}",
                        "The report date is not a trading session in the fetched bars, so the next-session and 5-session returns were left empty.",
                        view["source"] if view else "market",
                    )
                )
        report_ids.append(row.report_id)
        session_values.append(sess)
        fwd1_values.append(None if fwd1 is None else fwd1[0])
        fwd5_values.append(None if fwd5 is None else fwd5[0])
        fwd1_dates.append(None if fwd1 is None else fwd1[1])
        fwd5_dates.append(None if fwd5 is None else fwd5[1])
    conn.execute("BEGIN TRANSACTION")
    try:
        # Report.report_id is the primary key. Updating HAS_SENTIMENT by a
        # property scans every edge once per row and does not finish at this size.
        load_frame(
            conn,
            """
            LOAD FROM $df
            MATCH (r:Report {report_id: report_id})
            SET r.session_return = session_return,
                r.fwd_1d = fwd_1d,
                r.fwd_5d = fwd_5d,
                r.fwd_1d_date = CAST(fwd_1d_date AS DATE),
                r.fwd_5d_date = CAST(fwd_5d_date AS DATE)
            """,
            pd.DataFrame({
                "report_id": report_ids,
                "session_return": pd.Series(session_values, dtype="float64"),
                "fwd_1d": pd.Series(fwd1_values, dtype="float64"),
                "fwd_5d": pd.Series(fwd5_values, dtype="float64"),
                "fwd_1d_date": [None if day is None else day.isoformat() for day in fwd1_dates],
                "fwd_5d_date": [None if day is None else day.isoformat() for day in fwd5_dates],
            }),
            primary_key="report_id",
            table_name="Report",
        )
        conn.execute("COMMIT")
    except Exception:
        _rollback(conn)
        raise
    log.info("attached forward returns")


def _symbol_views(bars: list[Bar]) -> dict[str, dict]:
    grouped: dict[str, list[Bar]] = defaultdict(list)
    for bar in bars:
        grouped[bar.symbol].append(bar)
    views: dict[str, dict] = {}
    for symbol, rows in grouped.items():
        ordered = sorted(rows, key=lambda bar: bar.session_date)
        priced = [bar for bar in ordered if bar_price(bar) is not None]
        closes: dict[date, float] = {}
        for bar in ordered:
            if bar.session_date not in closes and bar.close not in (None, 0):
                closes[bar.session_date] = float(bar.close)
        views[symbol] = {
            "index": {bar.session_date: pos for pos, bar in enumerate(priced)},
            "priced": priced,
            "closes": closes,
            "session": return_on(ordered),
            "sessions": {bar.session_date for bar in ordered},
            "source": ordered[0].source if ordered else "market",
        }
    return views


def _forward_view(view: dict | None, session: date | None, horizon: int) -> tuple[float, date] | None:
    if view is None or session is None:
        return None
    start_at = view["index"].get(session)
    if start_at is None:
        return None
    end_at = start_at + horizon
    priced: list[Bar] = view["priced"]
    if end_at >= len(priced):
        return None
    start_px = bar_price(priced[start_at])
    end_px = bar_price(priced[end_at])
    if start_px in (None, 0) or end_px is None:
        return None
    return end_px / start_px - 1.0, priced[end_at].session_date


def _note_close_mismatch(view: dict | None, symbol: str, session: date | None, reported, issues: list[Issue]) -> None:
    if view is None or session is None or reported is None:
        return
    try:
        if isinstance(reported, float) and np.isnan(reported):
            return
        raw = float(reported)
    except (TypeError, ValueError):
        return
    market = view["closes"].get(session)
    if market is None:
        return
    gap = abs(raw - float(market)) / abs(float(market))
    if gap > 0.01:
        source = view["source"]
        issues.append(
            Issue(
                "close_mismatch",
                f"{symbol} {session.isoformat()}",
                f"Report close {raw:.4f} and {source} close {float(market):.4f} differ by {gap:.1%}. Returns use the market bar.",
                source,
            )
        )


def build_relationships(conn, bars: list[Bar]) -> AnalysisSummary:
    """Write correlation, lead/lag, and cluster edges.

    The bars list is cleared after returns are reduced to a session matrix,
    so the Bar objects can be freed before the edge writes.
    """
    summary = AnalysisSummary()
    grouped: dict[str, list[Bar]] = defaultdict(list)
    for bar in bars:
        grouped[bar.symbol].append(bar)
    series = {symbol: return_on(rows) for symbol, rows in grouped.items()}
    del grouped
    _drop_bars(bars)
    calendar = _calendar(series)
    if len(calendar) < MIN_OBS:
        summary.notes.append(
            f"Price history has {len(calendar)} return sessions. Correlation and lead/lag need {MIN_OBS}, so those edges were not written."
        )
        summary.sessions = len(calendar)
        series.clear()
        release_memory()
        return summary
    window_dates = calendar[-WINDOW:]
    end = window_dates[-1]
    window = f"{len(window_dates)}d_ending_{end.isoformat()}"
    summary.window = window
    summary.window_end = end
    summary.sessions = len(window_dates)

    usable = []
    matrix_rows = []
    for symbol, values in series.items():
        row = [values.get(day, np.nan) for day in window_dates]
        present = int(np.sum(~np.isnan(row)))
        if present >= MIN_OBS:
            usable.append(symbol)
            matrix_rows.append(row)
    series.clear()
    release_memory()
    summary.symbols = sorted(usable)
    if len(usable) < 2:
        summary.notes.append("Fewer than two symbols have a long enough price window, so correlation edges were not written.")
        return summary

    data = np.array(matrix_rows, dtype=float)
    del matrix_rows
    log.info("correlating %s symbols over %s sessions", len(usable), len(window_dates))
    rho, counts = _pairwise_corr(data)
    upper = np.triu_indices(len(usable), k=1)
    pair_rho = rho[upper]
    pair_n = counts[upper]
    finite = np.isfinite(pair_rho)
    finite_rho = pair_rho[finite]
    summary.corr_pairs = int(finite_rho.size)
    if finite_rho.size:
        summary.median_rho = float(np.median(finite_rho))
    keep = correlation_keep_mask(pair_rho)
    summary.corr_edges = int(keep.sum())
    omitted = summary.corr_pairs - summary.corr_edges
    if omitted > 0:
        summary.corr_min_abs = CORR_KEEP_ABS
        summary.notes.append(
            f"Stored {summary.corr_edges} of {summary.corr_pairs} eligible correlation pairs. "
            f"Pairs with absolute rho below {CORR_KEEP_ABS:.2f} are omitted, "
            f"except the {CORR_TAIL_HIGH} highest and {CORR_TAIL_LOW} lowest. "
            f"The median uses every eligible pair. Clusters use the full matrix."
        )
    log.info(
        "keeping %s of %s correlation pairs",
        summary.corr_edges,
        summary.corr_pairs,
    )
    left_idx = upper[0][keep]
    right_idx = upper[1][keep]
    edge_from, edge_to = _ordered_symbols(usable, left_idx, right_idx)
    edge_rho = pair_rho[keep]
    edge_n = np.asarray(pair_n[keep], dtype=np.int64)

    conn.execute("BEGIN TRANSACTION")
    try:
        _copy_chunks(
            conn,
            "CORRELATED_WITH",
            ["from", "to", "window", "rho", "n", "method"],
            {
                "from": edge_from,
                "to": edge_to,
                "window": window,
                "rho": edge_rho,
                "n": edge_n,
                "method": CORR_METHOD,
            },
        )
        del edge_from, edge_to, edge_rho, edge_n, left_idx, right_idx, keep, pair_rho, pair_n
        _clusters(conn, usable, rho, window, summary)
        del rho, counts
        _lead_edges(conn, usable, data, window)
        del data
        conn.execute("COMMIT")
    except Exception:
        _rollback(conn)
        raise
    release_memory()
    return summary


def _drop_bars(bars: list[Bar]) -> None:
    if hasattr(bars, "clear"):
        bars.clear()


def correlation_keep_mask(pair_rho: np.ndarray) -> np.ndarray:
    """Pairs to store, aligned with the upper triangle of the correlation matrix.

    Finite values are eligible (at least ``MIN_OBS`` overlapping sessions).
    When there are ``CORR_STORE_ALL_BELOW`` or fewer eligible pairs, every
    eligible pair is stored. Above that, store pairs with absolute rho of at
    least ``CORR_KEEP_ABS``, and always the highest ``CORR_TAIL_HIGH`` and
    lowest ``CORR_TAIL_LOW`` eligible pairs.
    """
    finite = np.isfinite(pair_rho)
    eligible = int(finite.sum())
    if eligible == 0:
        return np.zeros(pair_rho.shape, dtype=bool)
    if eligible <= CORR_STORE_ALL_BELOW:
        return finite
    keep = finite & (np.abs(pair_rho) >= CORR_KEEP_ABS)
    eligible_idx = np.flatnonzero(finite)
    order = eligible_idx[np.argsort(pair_rho[eligible_idx], kind="mergesort")]
    low_n = min(CORR_TAIL_LOW, int(order.size))
    high_n = min(CORR_TAIL_HIGH, int(order.size))
    if low_n:
        keep[order[:low_n]] = True
    if high_n:
        keep[order[-high_n:]] = True
    return keep


def _ordered_symbols(symbols: list[str], left_idx: np.ndarray, right_idx: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Point each undirected pair from the symbol that sorts first."""
    table = np.asarray(symbols, dtype=object)
    src = table[left_idx]
    dst = table[right_idx]
    swap = src > dst
    return np.where(swap, dst, src), np.where(swap, src, dst)


def _copy_chunks(conn, table: str, order: list[str], columns: dict) -> None:
    """COPY rows in chunks. ``order`` is the table's column order.

    Ladybug matches COPY columns by position. Scalars are repeated for the
    chunk. Arrays are sliced.
    """
    total = 0
    for value in columns.values():
        if isinstance(value, np.ndarray):
            total = len(value)
            break
    if total == 0:
        log.info("writing 0 %s edges", table)
        return
    log.info("writing %s %s edges", total, table)
    for start in range(0, total, EDGE_WRITE_CHUNK):
        end = min(start + EDGE_WRITE_CHUNK, total)
        frame = {}
        for name in order:
            value = columns[name]
            frame[name] = value[start:end] if isinstance(value, np.ndarray) else value
        copy_frame(conn, table, pd.DataFrame(frame))
        del frame


def _lead_edges(conn, symbols: list[str], data: np.ndarray, window: str) -> None:
    size = len(symbols)
    if size < 2 or data.shape[1] == 0:
        return
    best_abs = np.zeros((size, size))
    best_rho = np.zeros((size, size))
    best_lag = np.zeros((size, size), dtype=int)
    best_n = np.zeros((size, size), dtype=int)
    chosen = np.zeros((size, size), dtype=bool)
    for lag in LEAD_LAGS:
        if lag >= data.shape[1]:
            continue
        left = data[:, :-lag]
        right = data[:, lag:]
        for start in range(0, size, CORR_BLOCK):
            end = min(start + CORR_BLOCK, size)
            rho, counts = _cross_corr(left[start:end], right)
            take = (counts >= MIN_OBS) & np.isfinite(rho) & (np.abs(rho) >= LEAD_MIN_ABS) & (np.abs(rho) > best_abs[start:end])
            for offset, row in enumerate(range(start, end)):
                take[offset, row] = False
            block = slice(start, end)
            best_abs[block] = np.where(take, np.abs(rho), best_abs[block])
            best_rho[block] = np.where(take, rho, best_rho[block])
            best_lag[block] = np.where(take, lag, best_lag[block])
            best_n[block] = np.where(take, counts, best_n[block])
            chosen[block] = chosen[block] | take
            del rho, counts, take
    leaders, followers = np.nonzero(chosen)
    if len(leaders) == 0:
        log.info("no lead/lag edges cleared %.2f", LEAD_MIN_ABS)
        return
    table = np.asarray(symbols, dtype=object)
    columns = {
        "from": table[leaders],
        "to": table[followers],
        "lag": best_lag[leaders, followers].astype(np.int64, copy=False),
        "strength": best_rho[leaders, followers],
        "n": best_n[leaders, followers].astype(np.int64, copy=False),
    }
    del best_abs, best_rho, best_lag, best_n, chosen, leaders, followers
    columns["window"] = window
    columns["method"] = "pearson_lead"
    _copy_chunks(
        conn,
        "LEADS",
        ["from", "to", "lag", "strength", "n", "window", "method"],
        columns,
    )


def _clusters(conn, symbols: list[str], rho: np.ndarray, window: str, summary: AnalysisSummary) -> None:
    try:
        from scipy.cluster.hierarchy import fcluster, linkage
        from scipy.spatial.distance import squareform
    except ImportError:
        summary.notes.append("scipy is not installed, so cluster nodes were not written. Pairwise correlations are still in the graph.")
        return
    size = len(symbols)
    filled = np.where(np.isnan(rho), 0.0, rho)
    np.fill_diagonal(filled, 1.0)
    distance = np.clip(1.0 - filled, 0.0, 2.0)
    np.fill_diagonal(distance, 0.0)
    condensed = squareform(distance, checks=False)
    if size < 3:
        labels = np.ones(size, dtype=int)
    else:
        linked = linkage(condensed, method="average")
        labels = fcluster(linked, t=CLUSTER_DISTANCE, criterion="distance")
    counts: dict[int, int] = {}
    for label in labels:
        counts[int(label)] = counts.get(int(label), 0) + 1
    order = sorted(counts, key=lambda label: (-counts[label], label))
    remap = {old: f"C{index:02d}" for index, old in enumerate(order, start=1)}
    cluster_ids: list[str] = []
    cluster_windows: list[str] = []
    cluster_sizes: list[int] = []
    for old, cluster_id in remap.items():
        cluster_ids.append(f"{window}:{cluster_id}")
        cluster_windows.append(window)
        cluster_sizes.append(counts[old])
    copy_frame(
        conn,
        "Cluster",
        pd.DataFrame({
            "cluster_id": cluster_ids,
            "window": cluster_windows,
            "method": ["average_linkage"] * len(cluster_ids),
            "threshold": [CLUSTER_DISTANCE] * len(cluster_ids),
            "size": cluster_sizes,
        }),
        primary_key="cluster_id",
    )
    member_symbol: list[str] = []
    member_cluster: list[str] = []
    for symbol, label in zip(symbols, labels):
        member_symbol.append(symbol)
        member_cluster.append(f"{window}:{remap[int(label)]}")
    copy_frame(
        conn,
        "IN_CLUSTER",
        pd.DataFrame({
            "from": member_symbol,
            "to": member_cluster,
            "window": [window] * len(member_symbol),
        }),
    )


def _pairwise_corr(data: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Pearson r and overlapping counts for every row pair.

    NaNs are dropped per pair. The diagonal of rho is 1. Products are taken
    in row blocks so the temporary matrices stay at ``CORR_BLOCK`` rows.
    """
    n = data.shape[0]
    rho = np.full((n, n), np.nan, dtype=np.float64)
    counts = np.zeros((n, n), dtype=np.float64)
    if n == 0:
        return rho, counts
    for start in range(0, n, CORR_BLOCK):
        end = min(start + CORR_BLOCK, n)
        part_rho, part_counts = _cross_corr(data[start:end], data)
        rho[start:end] = part_rho
        counts[start:end] = part_counts
        del part_rho, part_counts
    np.fill_diagonal(rho, 1.0)
    return rho, counts


def _cross_corr(left: np.ndarray, right: np.ndarray, diagonal: float | None = None) -> tuple[np.ndarray, np.ndarray]:
    valid_left = np.nan_to_num(left, nan=0.0)
    valid_right = np.nan_to_num(right, nan=0.0)
    mask_left = (~np.isnan(left)).astype(np.float64)
    mask_right = (~np.isnan(right)).astype(np.float64)
    counts = mask_left @ mask_right.T
    sum_left = valid_left @ mask_right.T
    sum_right = mask_left @ valid_right.T
    sum_prod = valid_left @ valid_right.T
    sum_left_sq = (valid_left * valid_left) @ mask_right.T
    sum_right_sq = mask_left @ (valid_right * valid_right).T
    with np.errstate(invalid="ignore", divide="ignore"):
        numer = counts * sum_prod - sum_left * sum_right
        den_left = counts * sum_left_sq - sum_left * sum_left
        den_right = counts * sum_right_sq - sum_right * sum_right
        rho = numer / np.sqrt(den_left * den_right)
    rho = np.where((counts >= MIN_OBS) & (den_left > 0) & (den_right > 0) & np.isfinite(rho), rho, np.nan)
    if diagonal is not None and rho.shape[0] == rho.shape[1]:
        np.fill_diagonal(rho, diagonal)
    return rho, counts


def _pearson(left: np.ndarray, right: np.ndarray) -> tuple[float | None, int]:
    mask = ~np.isnan(left) & ~np.isnan(right)
    n_obs = int(mask.sum())
    if n_obs < MIN_OBS:
        return None, n_obs
    x = left[mask]
    y = right[mask]
    if float(np.std(x)) == 0.0 or float(np.std(y)) == 0.0:
        return None, n_obs
    value = float(np.corrcoef(x, y)[0, 1])
    if np.isnan(value):
        return None, n_obs
    return value, n_obs


def _calendar(series: dict[str, dict[date, float]]) -> list[date]:
    if "SPY" in series and series["SPY"]:
        return sorted(series["SPY"])
    days: set[date] = set()
    for values in series.values():
        days.update(values)
    return sorted(days)


def _is_true(value) -> bool:
    if value is None:
        return False
    if isinstance(value, float) and np.isnan(value):
        return False
    return bool(value)


def _as_date(value) -> date | None:
    if value is None:
        return None
    if isinstance(value, date) and not hasattr(value, "hour"):
        return value
    if hasattr(value, "date"):
        try:
            return value.date()
        except Exception:
            return None
    return None


def _query_frame(conn, text: str, params: dict | None = None):
    result = conn.execute(text, params) if params else conn.execute(text)
    try:
        return result.get_as_df()
    except Exception:
        return None
