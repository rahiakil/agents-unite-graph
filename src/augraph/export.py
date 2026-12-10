"""Export compact JSON files for the web viewer."""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import ladybug as lb

log = logging.getLogger("augraph.export")


@dataclass
class WebExport:
    """Compact data for the web viewer."""
    
    tickers: list[dict]
    correlations: list[dict]
    lead_lag: list[dict]
    sentiment_series: dict[str, list[dict]]
    daily_market: list[dict]
    sectors: dict[str, list[str]]
    metadata: dict


def export_web_data(db_path: Path, out_dir: Path) -> None:
    """Export graph data as compact JSON files for the web viewer.
    
    Exports:
    - ticker nodes with sector, report counts
    - strongest correlation edges (capped for browser performance)
    - lead/lag edges
    - daily sentiment time series for top tickers by report count
    - market-wide daily sentiment
    - sector groupings
    """
    log.info("Exporting web viewer data")
    out_dir.mkdir(parents=True, exist_ok=True)
    
    db = lb.Database(str(db_path))
    conn = lb.Connection(db)
    
    # Export metadata. Counts are filled in after the other queries.
    metadata = _export_metadata(conn)
    
    tickers = _export_tickers(conn)
    _dump(out_dir / "tickers.json", tickers)
    
    sectors = _export_sectors(conn)
    _dump(out_dir / "sectors.json", sectors)
    
    # Top 5000 correlation edges by absolute strength.
    correlations = _export_correlations(conn, limit=5000)
    _dump(out_dir / "correlations.json", correlations)
    
    # Top 1000 lead/lag edges by absolute strength.
    lead_lag = _export_lead_lag(conn, limit=1000)
    _dump(out_dir / "lead_lag.json", lead_lag)
    
    # One small file per ticker so the first page load stays light.
    sentiment_series = _export_sentiment_series(conn, top_n=40)
    _write_series(out_dir, sentiment_series)
    
    daily_market = _export_daily_market(conn)
    _dump(out_dir / "daily_market.json", daily_market)

    metadata["ticker_count"] = len(tickers)
    metadata["report_count"] = int(sum(row["report_count"] for row in daily_market))
    _dump(out_dir / "metadata.json", metadata)
    
    log.info(
        "Exported %d tickers, %d correlations, %d lead/lag edges, %d sentiment series, %d daily market records",
        len(tickers),
        len(correlations),
        len(lead_lag),
        len(sentiment_series),
        len(daily_market)
    )


def _dump(path: Path, payload) -> None:
    path.write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")


def _write_series(out_dir: Path, series: dict[str, list[dict]]) -> None:
    series_dir = out_dir / "series"
    series_dir.mkdir(parents=True, exist_ok=True)
    index = []
    for symbol, points in series.items():
        safe = "".join(ch for ch in symbol if ch.isalnum() or ch in ".-")
        if not safe:
            continue
        _dump(series_dir / f"{safe}.json", points)
        index.append({"symbol": symbol, "days": len(points)})
    _dump(out_dir / "series_index.json", index)
    # Kept so older pages and tests still find a file. The charts load series/ instead.
    _dump(out_dir / "sentiment_series.json", {})


def _export_metadata(conn: lb.Connection) -> dict:
    """Export metadata about the graph."""
    # Get window and date range
    result = conn.execute(
        "MATCH (a:Ticker)-[c:CORRELATED_WITH]->(b:Ticker) "
        "RETURN c.window AS window LIMIT 1"
    )
    window = None
    rows = result.get_as_df()
    if not rows.empty and "window" in rows.columns:
        window = rows["window"].iloc[0]
    
    # Get date range from reports
    result = conn.execute(
        "MATCH (r:Report) "
        "RETURN min(r.session_date) AS min_date, max(r.session_date) AS max_date"
    )
    rows = result.get_as_df()
    import pandas as pd
    min_date = None
    max_date = None
    if not rows.empty:
        min_val = rows["min_date"].iloc[0]
        max_val = rows["max_date"].iloc[0]
        if min_val and not pd.isna(min_val):
            min_date = min_val.strftime('%Y-%m-%d') if hasattr(min_val, 'strftime') else str(min_val).split()[0]
        if max_val and not pd.isna(max_val):
            max_date = max_val.strftime('%Y-%m-%d') if hasattr(max_val, 'strftime') else str(max_val).split()[0]
    
    return {
        "window": window,
        "date_range": {
            "start": min_date,
            "end": max_date
        },
        "generated_at": date.today().strftime('%Y-%m-%d')
    }


def _export_tickers(conn: lb.Connection) -> list[dict]:
    """Export ticker nodes with sector, cluster, and report counts."""
    query = """
    MATCH (t:Ticker)
    OPTIONAL MATCH (t)-[:IN_SECTOR]->(s:Sector)
    OPTIONAL MATCH (t)-[:IN_CLUSTER]->(cl:Cluster)
    OPTIONAL MATCH (c:Contributor)-[hs:HAS_SENTIMENT]->(t)
    WITH t, s.name AS sector, cl.cluster_id AS cluster_id,
         count(DISTINCT hs.report_id) AS report_count,
         avg(hs.score) AS avg_sentiment
    RETURN t.symbol AS symbol,
           t.name AS name,
           t.in_ledger AS in_ledger,
           sector,
           cluster_id,
           report_count,
           avg_sentiment
    ORDER BY report_count DESC
    """
    result = conn.execute(query)
    df = result.get_as_df()
    
    tickers = []
    for _, row in df.iterrows():
        import pandas as pd
        name_val = row.get("name")
        sector_val = row.get("sector")
        cluster_val = row.get("cluster_id")
        avg_sent = row.get("avg_sentiment")
        
        ticker = {
            "symbol": row["symbol"],
            "name": None if pd.isna(name_val) else str(name_val),
            "sector": None if pd.isna(sector_val) else str(sector_val),
            "cluster": None if pd.isna(cluster_val) else str(cluster_val),
            "report_count": int(row.get("report_count", 0)),
            "avg_sentiment": None if pd.isna(avg_sent) else float(avg_sent),
            "in_ledger": bool(row.get("in_ledger", False))
        }
        tickers.append(ticker)
    
    return tickers


def _export_sectors(conn: lb.Connection) -> dict[str, list[str]]:
    """Export sector to tickers mapping."""
    query = """
    MATCH (t:Ticker)-[:IN_SECTOR]->(s:Sector)
    RETURN s.name AS sector, collect(t.symbol) AS tickers
    """
    result = conn.execute(query)
    df = result.get_as_df()
    
    sectors = {}
    for _, row in df.iterrows():
        sector = row["sector"]
        tickers = row["tickers"]
        if sector and tickers:
            sectors[sector] = sorted(tickers)
    
    return sectors


def _export_correlations(conn: lb.Connection, limit: int = 5000) -> list[dict]:
    """Export top correlation edges by absolute strength."""
    query = f"""
    MATCH (a:Ticker)-[c:CORRELATED_WITH]->(b:Ticker)
    WITH a.symbol AS source,
         b.symbol AS target,
         c.rho AS rho,
         c.n AS n,
         c.window AS window,
         abs(c.rho) AS abs_rho
    ORDER BY abs_rho DESC
    LIMIT {limit}
    RETURN source, target, rho, n, window
    """
    result = conn.execute(query)
    df = result.get_as_df()
    
    correlations = []
    for _, row in df.iterrows():
        corr = {
            "source": row["source"],
            "target": row["target"],
            "rho": float(row["rho"]),
            "n": int(row["n"]),
            "window": row["window"]
        }
        correlations.append(corr)
    
    return correlations


def _export_lead_lag(conn: lb.Connection, limit: int = 1000) -> list[dict]:
    """Export top lead/lag relationships by strength."""
    query = f"""
    MATCH (a:Ticker)-[l:LEADS]->(b:Ticker)
    WITH a.symbol AS leader,
         b.symbol AS follower,
         l.lag AS lag,
         l.strength AS strength,
         l.n AS n,
         l.window AS window,
         abs(l.strength) AS abs_strength
    ORDER BY abs_strength DESC
    LIMIT {limit}
    RETURN leader, follower, lag, strength, n, window
    """
    result = conn.execute(query)
    df = result.get_as_df()
    
    lead_lag = []
    for _, row in df.iterrows():
        edge = {
            "leader": row["leader"],
            "follower": row["follower"],
            "lag": int(row["lag"]),
            "strength": float(row["strength"]),
            "n": int(row["n"]),
            "window": row["window"]
        }
        lead_lag.append(edge)
    
    return lead_lag


def _export_sentiment_series(conn: lb.Connection, top_n: int = 40) -> dict[str, list[dict]]:
    """Export daily sentiment time series for top N tickers by report count."""
    # First get top tickers
    top_query = f"""
    MATCH (c:Contributor)-[hs:HAS_SENTIMENT]->(t:Ticker)
    WITH t.symbol AS symbol, count(DISTINCT hs.report_id) AS report_count
    ORDER BY report_count DESC
    LIMIT {top_n}
    RETURN symbol
    """
    result = conn.execute(top_query)
    top_tickers = result.get_as_df()["symbol"].tolist()
    
    if not top_tickers:
        return {}
    
    # Get daily sentiment for these tickers
    tickers_str = ", ".join(f"'{t}'" for t in top_tickers)
    series_query = f"""
    MATCH (c:Contributor)-[hs:HAS_SENTIMENT]->(t:Ticker)
    WHERE t.symbol IN [{tickers_str}] AND hs.use_in_analysis = true
    RETURN t.symbol AS symbol,
           hs.day AS date,
           avg(hs.score) AS avg_score,
           count(*) AS report_count
    ORDER BY symbol, date
    """
    result = conn.execute(series_query)
    df = result.get_as_df()
    
    series = {}
    for symbol in top_tickers:
        ticker_data = df[df["symbol"] == symbol]
        points = []
        for _, row in ticker_data.iterrows():
            date_val = row["date"]
            if hasattr(date_val, 'strftime'):
                date_str = date_val.strftime('%Y-%m-%d')
            else:
                date_str = str(date_val).split()[0]  # Take date part only
            points.append({
                "date": date_str,
                "avg_score": float(row["avg_score"]),
                "count": int(row["report_count"])
            })
        if points:
            series[symbol] = points
    
    return series


def _export_daily_market(conn: lb.Connection) -> list[dict]:
    """Export market-wide daily sentiment."""
    query = """
    MATCH (c:Contributor)-[hs:HAS_SENTIMENT]->(t:Ticker)
    WHERE hs.use_in_analysis = true
    RETURN hs.day AS date,
           avg(hs.score) AS avg_score,
           count(DISTINCT t.symbol) AS ticker_count,
           count(*) AS report_count
    ORDER BY date
    """
    result = conn.execute(query)
    df = result.get_as_df()
    
    daily = []
    for _, row in df.iterrows():
        date_val = row["date"]
        if hasattr(date_val, 'strftime'):
            date_str = date_val.strftime('%Y-%m-%d')
        else:
            date_str = str(date_val).split()[0]  # Take date part only
        daily.append({
            "date": date_str,
            "avg_score": float(row["avg_score"]),
            "ticker_count": int(row["ticker_count"]),
            "report_count": int(row["report_count"])
        })
    
    return daily
