"""Price edges, forward returns, correlation, lead/lag, and clusters.

Return math uses adjusted closes from the market source. The sentiment day is
the anchor. The next-session return is close[day+1] / close[day] - 1, and the
five-session return is close[day+5] / close[day] - 1, counting trading sessions
in the fetched bars. The same-session move is stored separately and is not the
forecast target.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from datetime import date

import numpy as np

from augraph.models import Bar, Issue

MIN_OBS = 30
WINDOW = 60
LEAD_LAGS = (1, 2, 5)
LEAD_MIN_ABS = 0.30
CLUSTER_DISTANCE = 0.55
CORR_METHOD = "pearson_adj_close"
BENCHMARKS = {"SPY"}


@dataclass
class AnalysisSummary:
    window: str | None = None
    window_end: date | None = None
    sessions: int = 0
    symbols: list[str] = field(default_factory=list)
    median_rho: float | None = None
    cluster_threshold: float = CLUSTER_DISTANCE
    notes: list[str] = field(default_factory=list)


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
    conn.execute("BEGIN TRANSACTION")
    try:
        for symbol, rows in grouped.items():
            in_ledger = symbol in ledger_symbols
            asset = "benchmark" if symbol in BENCHMARKS and not in_ledger else "equity"
            conn.execute(
                """
                MERGE (t:Ticker {symbol: $symbol})
                ON CREATE SET t.asset_type = $asset_type, t.in_ledger = $in_ledger, t.name = $name
                """,
                {
                    "symbol": symbol,
                    "asset_type": asset,
                    "in_ledger": in_ledger,
                    "name": names.get(symbol),
                },
            )
            if symbol in BENCHMARKS and not in_ledger:
                conn.execute(
                    "MATCH (t:Ticker {symbol: $symbol}) SET t.asset_type = 'benchmark'",
                    {"symbol": symbol},
                )
            for bar in rows:
                conn.execute("MERGE (d:Day {session_date: $d})", {"d": bar.session_date})
                conn.execute(
                    """
                    MATCH (t:Ticker {symbol: $symbol}), (d:Day {session_date: $d})
                    CREATE (t)-[:TRADED {
                        open: $open, high: $high, low: $low, close: $close,
                        adj_close: $adj_close, volume: $volume, source: $source
                    }]->(d)
                    """,
                    {
                        "symbol": symbol,
                        "d": bar.session_date,
                        "open": bar.open,
                        "high": bar.high,
                        "low": bar.low,
                        "close": bar.close,
                        "adj_close": bar.adj_close,
                        "volume": bar.volume,
                        "source": bar.source,
                    },
                )
        conn.execute("COMMIT")
    except Exception:
        conn.execute("ROLLBACK")
        raise


def attach_forward_returns(conn, bars: list[Bar], issues: list[Issue]) -> None:
    grouped: dict[str, list[Bar]] = defaultdict(list)
    for bar in bars:
        grouped[bar.symbol].append(bar)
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
    conn.execute("BEGIN TRANSACTION")
    try:
        for row in frame.itertuples(index=False):
            symbol = row.symbol
            session = _as_date(row.day)
            symbol_bars = grouped.get(symbol, [])
            sess = session_return(symbol_bars, session) if session else None
            fwd1 = forward_from(symbol_bars, session, 1) if session else None
            fwd5 = forward_from(symbol_bars, session, 5) if session else None
            if not _is_true(getattr(row, "synthetic", False)):
                _note_close_mismatch(symbol_bars, symbol, session, row.reported_close, issues)
            if _is_true(getattr(row, "use_in_analysis", False)) and session is not None:
                sessions = {bar.session_date for bar in symbol_bars}
                if session not in sessions:
                    issues.append(
                        Issue(
                            "no_session_bar",
                            f"{symbol} {session.isoformat()}",
                            "The report date is not a trading session in the fetched bars, so the next-session and 5-session returns were left empty.",
                            symbol_bars[0].source if symbol_bars else "market",
                        )
                    )
            conn.execute(
                """
                MATCH (c:Contributor)-[s:HAS_SENTIMENT]->(t:Ticker)
                WHERE s.report_id = $report_id
                SET s.session_return = $session_return,
                    s.fwd_1d = $fwd_1d,
                    s.fwd_5d = $fwd_5d,
                    s.fwd_1d_date = $fwd_1d_date,
                    s.fwd_5d_date = $fwd_5d_date
                """,
                {
                    "report_id": row.report_id,
                    "session_return": sess,
                    "fwd_1d": None if fwd1 is None else fwd1[0],
                    "fwd_5d": None if fwd5 is None else fwd5[0],
                    "fwd_1d_date": None if fwd1 is None else fwd1[1],
                    "fwd_5d_date": None if fwd5 is None else fwd5[1],
                },
            )
        conn.execute("COMMIT")
    except Exception:
        conn.execute("ROLLBACK")
        raise


def _note_close_mismatch(bars: list[Bar], symbol: str, session: date | None, reported, issues: list[Issue]) -> None:
    if session is None or reported is None:
        return
    try:
        if isinstance(reported, float) and np.isnan(reported):
            return
        raw = float(reported)
    except (TypeError, ValueError):
        return
    market = next((bar.close for bar in bars if bar.session_date == session and bar.close not in (None, 0)), None)
    if market is None:
        return
    gap = abs(raw - float(market)) / abs(float(market))
    if gap > 0.01:
        source = bars[0].source if bars else "market"
        issues.append(
            Issue(
                "close_mismatch",
                f"{symbol} {session.isoformat()}",
                f"Report close {raw:.4f} and {source} close {float(market):.4f} differ by {gap:.1%}. Returns use the market bar.",
                source,
            )
        )


def build_relationships(conn, bars: list[Bar]) -> AnalysisSummary:
    summary = AnalysisSummary()
    grouped: dict[str, list[Bar]] = defaultdict(list)
    for bar in bars:
        grouped[bar.symbol].append(bar)
    series = {symbol: return_on(rows) for symbol, rows in grouped.items()}
    calendar = _calendar(series)
    if len(calendar) < MIN_OBS:
        summary.notes.append(
            f"Price history has {len(calendar)} return sessions. Correlation and lead/lag need {MIN_OBS}, so those edges were not written."
        )
        summary.sessions = len(calendar)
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
    summary.symbols = sorted(usable)
    if len(usable) < 2:
        summary.notes.append("Fewer than two symbols have a long enough price window, so correlation edges were not written.")
        return summary

    data = np.array(matrix_rows, dtype=float)
    rhos: list[float] = []
    edges: list[tuple[str, str, float, int]] = []
    for i, left in enumerate(usable):
        for j in range(i + 1, len(usable)):
            right = usable[j]
            rho, n_obs = _pearson(data[i], data[j])
            if rho is None:
                continue
            rhos.append(rho)
            edges.append((left, right, rho, n_obs))
    if rhos:
        summary.median_rho = float(np.median(rhos))

    conn.execute("BEGIN TRANSACTION")
    try:
        for left, right, rho, n_obs in edges:
            a, b = (left, right) if left < right else (right, left)
            signed = rho if (left, right) == (a, b) else rho
            conn.execute(
                """
                MATCH (a:Ticker {symbol: $a}), (b:Ticker {symbol: $b})
                CREATE (a)-[:CORRELATED_WITH {window: $window, rho: $rho, n: $n, method: $method}]->(b)
                """,
                {"a": a, "b": b, "window": window, "rho": signed, "n": n_obs, "method": CORR_METHOD},
            )
        _lead_edges(conn, usable, data, window)
        _clusters(conn, usable, data, window, summary)
        conn.execute("COMMIT")
    except Exception:
        conn.execute("ROLLBACK")
        raise
    return summary


def _lead_edges(conn, symbols: list[str], data: np.ndarray, window: str) -> None:
    for i, leader in enumerate(symbols):
        for j, follower in enumerate(symbols):
            if i == j:
                continue
            best: tuple[float, int, int] | None = None
            for lag in LEAD_LAGS:
                if lag >= len(data[i]):
                    continue
                rho, n_obs = _pearson(data[i, :-lag], data[j, lag:])
                if rho is None or abs(rho) < LEAD_MIN_ABS:
                    continue
                if best is None or abs(rho) > abs(best[0]):
                    best = (rho, lag, n_obs)
            if best is None:
                continue
            conn.execute(
                """
                MATCH (a:Ticker {symbol: $a}), (b:Ticker {symbol: $b})
                CREATE (a)-[:LEADS {lag: $lag, strength: $strength, n: $n, window: $window, method: $method}]->(b)
                """,
                {
                    "a": leader,
                    "b": follower,
                    "lag": best[1],
                    "strength": best[0],
                    "n": best[2],
                    "window": window,
                    "method": "pearson_lead",
                },
            )


def _clusters(conn, symbols: list[str], data: np.ndarray, window: str, summary: AnalysisSummary) -> None:
    try:
        from scipy.cluster.hierarchy import fcluster, linkage
        from scipy.spatial.distance import squareform
    except ImportError:
        summary.notes.append("scipy is not installed, so cluster nodes were not written. Pairwise correlations are still in the graph.")
        return
    size = len(symbols)
    rho = np.eye(size)
    for i in range(size):
        for j in range(i + 1, size):
            value, _n = _pearson(data[i], data[j])
            if value is None:
                value = 0.0
            rho[i, j] = rho[j, i] = value
    distance = np.clip(1.0 - rho, 0.0, 2.0)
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
    for old, cluster_id in remap.items():
        conn.execute(
            """
            CREATE (c:Cluster {cluster_id: $id, window: $window, method: 'average_linkage', threshold: $threshold, size: $size})
            """,
            {
                "id": f"{window}:{cluster_id}",
                "window": window,
                "threshold": CLUSTER_DISTANCE,
                "size": counts[old],
            },
        )
    for symbol, label in zip(symbols, labels):
        cluster_id = remap[int(label)]
        conn.execute(
            """
            MATCH (t:Ticker {symbol: $symbol}), (c:Cluster {cluster_id: $id})
            CREATE (t)-[:IN_CLUSTER {window: $window}]->(c)
            """,
            {"symbol": symbol, "id": f"{window}:{cluster_id}", "window": window},
        )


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
