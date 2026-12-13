"""Compact monthly JSON for the viewer toggle.

The file is an aggregate. Article text is not included. The checkbox in
the viewer stays off until a person turns it on.
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import pyarrow.parquet as pq


def build_catalog(paths: list[Path], meta: dict | None = None) -> dict:
    frames = []
    for path in paths:
        frame = pq.read_table(
            path,
            columns=["ticker", "session_date", "sentiment_score", "article_count", "source_class"],
        ).to_pandas()
        if not frame.empty:
            frames.append(frame)
    catalog = {
        "label": "External history",
        "disclaimer": (
            "External history from FNSPID (CC BY-NC 4.0), GDELT, and SEC EDGAR. "
            "Not Agents Unite ledger claims. The switch is off until you turn it on."
        ),
        "default_on": False,
        "sources": (meta or {}).get("sources") or [],
        "generated_at": (meta or {}).get("generated_at"),
        "window": (meta or {}).get("window"),
        "market": [],
        "series": {},
    }
    if not frames:
        return catalog
    frame = pd.concat(frames, ignore_index=True)
    frame = frame[frame["sentiment_score"].notna()].copy()
    if frame.empty:
        return catalog
    frame["session_date"] = pd.to_datetime(frame["session_date"])
    frame["month"] = frame["session_date"].dt.to_period("M").dt.to_timestamp()
    frame["article_count"] = frame["article_count"].fillna(1).astype(int)

    ticker_month = frame.groupby(["ticker", "month"], as_index=False, sort=False).agg(
        avg_score=("sentiment_score", "mean"),
        count=("article_count", "sum"),
    )
    series: dict[str, list[dict]] = {}
    for ticker, part in ticker_month.groupby("ticker", sort=True):
        points = []
        for row in part.sort_values("month").itertuples(index=False):
            points.append({
                "date": row.month.strftime("%Y-%m-%d"),
                "avg_score": round(float(row.avg_score), 4),
                "count": int(row.count),
            })
        series[str(ticker)] = points
    catalog["series"] = series

    market_rows = ticker_month.groupby("month", as_index=False, sort=True).agg(
        avg_score=("avg_score", "mean"),
        ticker_count=("ticker", "nunique"),
        report_count=("count", "sum"),
    )
    catalog["market"] = [
        {
            "date": row.month.strftime("%Y-%m-%d"),
            "avg_score": round(float(row.avg_score), 4),
            "ticker_count": int(row.ticker_count),
            "report_count": int(row.report_count),
        }
        for row in market_rows.itertuples(index=False)
    ]
    return catalog


def write_catalog(path: Path, catalog: dict) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(catalog, separators=(",", ":")), encoding="utf-8")
