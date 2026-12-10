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
    
    # Export metadata
    metadata = _export_metadata(conn)
    (out_dir / "metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    
    # Export ticker nodes
    tickers = _export_tickers(conn)
    (out_dir / "tickers.json").write_text(json.dumps(tickers, indent=2), encoding="utf-8")
    
    # Export sectors mapping
    sectors = _export_sectors(conn)
    (out_dir / "sectors.json").write_text(json.dumps(sectors, indent=2), encoding="utf-8")
    
    # Export correlations (top 5000 by absolute strength)
    correlations = _export_correlations(conn, limit=5000)
    (out_dir / "correlations.json").write_text(json.dumps(correlations, indent=2), encoding="utf-8")
    
    # Export lead/lag relationships
    lead_lag = _export_lead_lag(conn)
    (out_dir / "lead_lag.json").write_text(json.dumps(lead_lag, indent=2), encoding="utf-8")
    
    # Export sentiment time series for top 100 tickers by report count
    sentiment_series = _export_sentiment_series(conn, top_n=100)
    (out_dir / "sentiment_series.json").write_text(json.dumps(sentiment_series, indent=2), encoding="utf-8")
    
    # Export daily market-wide sentiment
    daily_market = _export_daily_market(conn)
    (out_dir / "daily_market.json").write_text(json.dumps(daily_market, indent=2), encoding="utf-8")
    
    log.info(
        "Exported %d tickers, %d correlations, %d lead/lag edges, %d sentiment series, %d daily market records",
        len(tickers),
        len(correlations),
        len(lead_lag),
        len(sentiment_series),
        len(daily_market)
    )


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
    min_date = None
    max_date = None
    if not rows.empty:
        min_date = str(rows["min_date"].iloc[0]) if rows["min_date"].iloc[0] else None
        max_date = str(rows["max_date"].iloc[0]) if rows["max_date"].iloc[0] else None
    
    return {
        "window": window,
        "date_range": {
            "start": min_date,
            "end": max_date
        },
        "generated_at": str(date.today())
    }


def _export_tickers(conn: lb.Connection) -> list[dict]:
    """Export ticker nodes with sector and report counts."""
    query = """
    MATCH (t:Ticker)
    OPTIONAL MATCH (t)-[:IN_SECTOR]->(s:Sector)
    OPTIONAL MATCH (c:Contributor)-[hs:HAS_SENTIMENT]->(t)
    WITH t, s.name AS sector, 
         count(DISTINCT hs.report_id) AS report_count,
         avg(hs.score) AS avg_sentiment
    RETURN t.symbol AS symbol,
           t.name AS name,
           t.in_ledger AS in_ledger,
           sector,
           report_count,
           avg_sentiment
    ORDER BY report_count DESC
    """
    result = conn.execute(query)
    df = result.get_as_df()
    
    tickers = []
    for _, row in df.iterrows():
        ticker = {
            "symbol": row["symbol"],
            "name": row.get("name"),
            "sector": row.get("sector"),
            "report_count": int(row.get("report_count", 0)),
            "avg_sentiment": float(row["avg_sentiment"]) if row.get("avg_sentiment") is not None else None,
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


def _export_lead_lag(conn: lb.Connection) -> list[dict]:
    """Export lead/lag relationships."""
    query = """
    MATCH (a:Ticker)-[l:LEADS]->(b:Ticker)
    RETURN a.symbol AS leader,
           b.symbol AS follower,
           l.lag AS lag,
           l.strength AS strength,
           l.n AS n,
           l.window AS window
    ORDER BY abs(l.strength) DESC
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


def _export_sentiment_series(conn: lb.Connection, top_n: int = 100) -> dict[str, list[dict]]:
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
    WITH t.symbol AS symbol,
         hs.day AS date,
         avg(hs.score) AS avg_score,
         count(*) AS report_count
    ORDER BY symbol, date
    RETURN symbol, date, avg_score, report_count
    """
    result = conn.execute(series_query)
    df = result.get_as_df()
    
    series = {}
    for symbol in top_tickers:
        ticker_data = df[df["symbol"] == symbol]
        points = []
        for _, row in ticker_data.iterrows():
            points.append({
                "date": str(row["date"]),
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
    WITH hs.day AS date,
         avg(hs.score) AS avg_score,
         count(DISTINCT t.symbol) AS ticker_count,
         count(*) AS report_count
    ORDER BY date
    RETURN date, avg_score, ticker_count, report_count
    """
    result = conn.execute(query)
    df = result.get_as_df()
    
    daily = []
    for _, row in df.iterrows():
        daily.append({
            "date": str(row["date"]),
            "avg_score": float(row["avg_score"]),
            "ticker_count": int(row["ticker_count"]),
            "report_count": int(row["report_count"])
        })
    
    return daily
