"""Load processed external parquet into a Ladybug graph.

Live efficacy reads require use_in_analysis. These rows are false, and
source_class is external:<name>@<version>. Pass grain='daily' when the
article-level file is large. The release parquet stays at article level.
"""

from __future__ import annotations

import hashlib
import logging
from pathlib import Path

import ladybug as lb
import pandas as pd
import pyarrow.parquet as pq

from augraph.bulk import copy_frame, load_frame
from augraph.resources import buffer_pool_bytes
from augraph.schema import apply_schema

log = logging.getLogger("augraph.external.load")

ROW_GRAIN_LIMIT = 250_000


def read_sentiment(path: Path) -> pd.DataFrame:
    frame = pq.read_table(path).to_pandas()
    if frame.empty:
        return frame
    frame["session_date"] = pd.to_datetime(frame["session_date"]).dt.date
    return frame


def aggregate_daily(frame: pd.DataFrame) -> pd.DataFrame:
    if frame.empty:
        return frame
    scored = frame[frame["sentiment_score"].notna()].copy()
    if scored.empty:
        return scored

    def fold(hashes: pd.Series) -> str:
        digest = hashlib.sha256()
        for item in hashes:
            digest.update(str(item).encode("utf-8"))
            digest.update(b"\n")
        return digest.hexdigest()

    grouped = scored.groupby(["source_class", "ticker", "session_date"], sort=False)
    rows = grouped.agg(
        sentiment_score=("sentiment_score", "mean"),
        lexicon_score=("lexicon_score", "mean"),
        article_count=("article_count", "sum"),
        license=("license", "first"),
        retrieval_date=("retrieval_date", "first"),
        provenance_url=("provenance_url", "first"),
        score_source=("score_source", "first"),
        row_hash=("row_hash", fold),
    ).reset_index()
    rows["report_id"] = [
        hashlib.sha256(f"{src}|{ticker}|{day}".encode("utf-8")).hexdigest()[:32]
        for src, ticker, day in zip(rows["source_class"], rows["ticker"], rows["session_date"])
    ]
    rows["publisher"] = None
    rows["cohort"] = "external"
    rows["use_in_analysis"] = False
    rows["provisional"] = False
    rows["synthetic"] = False
    rows["score_source"] = rows["score_source"].astype(str) + "_daily_mean"
    return rows


def choose_grain(frame: pd.DataFrame, grain: str) -> tuple[pd.DataFrame, str]:
    if grain == "daily":
        return aggregate_daily(frame), "daily"
    if grain == "row":
        return frame, "row"
    if len(frame) > ROW_GRAIN_LIMIT:
        log.info("external grain auto: %s rows, loading daily means", len(frame))
        return aggregate_daily(frame), "daily"
    return frame, "row"


def load_sentiment_frame(conn, frame: pd.DataFrame) -> dict:
    if frame.empty:
        return {"reports": 0, "sentiment_edges": 0, "tickers": 0}
    tickers = sorted(set(frame["ticker"]))
    days = sorted(set(frame["session_date"]))
    contributors = sorted(set(frame["source_class"]))
    load_frame(
        conn,
        """
        LOAD FROM $df
        MERGE (t:Ticker {symbol: symbol})
        ON CREATE SET t.asset_type = 'equity', t.in_ledger = true
        """,
        pd.DataFrame({"symbol": tickers}),
        primary_key="symbol",
        table_name="Ticker",
    )
    load_frame(
        conn,
        """
        LOAD FROM $df
        MERGE (d:Day {session_date: session_date})
        """,
        pd.DataFrame({"session_date": days}),
        primary_key="session_date",
        table_name="Day",
    )
    load_frame(
        conn,
        """
        LOAD FROM $df
        MERGE (c:Contributor {username: username})
        """,
        pd.DataFrame({"username": contributors}),
        primary_key="username",
        table_name="Contributor",
    )

    reports = pd.DataFrame({
        "report_id": frame["report_id"],
        "path": frame["provenance_url"],
        "ticker": frame["ticker"],
        "session_date": frame["session_date"],
        "username": frame["source_class"],
        "sentiment_score": frame["sentiment_score"],
        "lexicon_score": frame["lexicon_score"],
        "score_source": frame["score_source"],
        "rationale": [None] * len(frame),
        "reported_close": [None] * len(frame),
        "reported_prev_close": [None] * len(frame),
        "reported_change_pct": [None] * len(frame),
        "reported_volume": [None] * len(frame),
        "harness": "external",
        "method": frame["score_source"],
        "collected_at": frame["retrieval_date"],
        "source_ref": frame["provenance_url"],
        "source_kind": frame["source_class"],
        "provisional": False,
        "synthetic": False,
        "synthetic_reason": [None] * len(frame),
        "pr_number": [None] * len(frame),
        "pr_url": [None] * len(frame),
        "cohort": "external",
        "use_in_analysis": False,
        "source_class": frame["source_class"],
        "license": frame["license"],
        "retrieval_date": frame["retrieval_date"],
        "row_hash": frame["row_hash"],
        "provenance_url": frame["provenance_url"],
        "session_return": [None] * len(frame),
        "fwd_1d": [None] * len(frame),
        "fwd_5d": [None] * len(frame),
        "fwd_1d_date": [None] * len(frame),
        "fwd_5d_date": [None] * len(frame),
    })
    copy_frame(conn, "Report", reports, primary_key="report_id")
    copy_frame(conn, "ABOUT", pd.DataFrame({"from": frame["report_id"], "to": frame["ticker"]}))
    copy_frame(conn, "ON_DAY", pd.DataFrame({"from": frame["report_id"], "to": frame["session_date"]}))
    copy_frame(conn, "WROTE", pd.DataFrame({"from": frame["source_class"], "to": frame["report_id"]}))

    scored = frame[frame["sentiment_score"].notna()]
    if not scored.empty:
        copy_frame(conn, "HAS_SENTIMENT", pd.DataFrame({
            "from": scored["source_class"],
            "to": scored["ticker"],
            "report_id": scored["report_id"],
            "day": scored["session_date"],
            "score": scored["sentiment_score"],
            "lexicon_score": scored["lexicon_score"],
            "score_source": scored["score_source"],
            "provisional": False,
            "synthetic": False,
            "use_in_analysis": False,
            "source_kind": scored["source_class"],
            "source_ref": scored["provenance_url"],
            "cohort": "external",
            "source_class": scored["source_class"],
            "license": scored["license"],
            "retrieval_date": scored["retrieval_date"],
            "row_hash": scored["row_hash"],
            "provenance_url": scored["provenance_url"],
        }))
    return {
        "reports": int(len(reports)),
        "sentiment_edges": int(len(scored)),
        "tickers": len(tickers),
    }


def load_comentions(conn, path: Path) -> int:
    frame = pq.read_table(path).to_pandas()
    if frame.empty:
        return 0
    frame["session_date"] = pd.to_datetime(frame["session_date"]).dt.date
    copy_frame(conn, "CO_MENTIONED", pd.DataFrame({
        "from": frame["ticker_a"],
        "to": frame["ticker_b"],
        "day": frame["session_date"],
        "evidence": frame["evidence"],
        "detail": frame["source_class"],
        "directed": False,
    }))
    return int(len(frame))


def open_database(path: Path, fresh: bool) -> lb.Connection:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if fresh and path.exists():
        path.unlink()
    database = lb.Database(str(path), buffer_pool_size=buffer_pool_bytes())
    conn = lb.Connection(database)
    if fresh or _empty(conn):
        apply_schema(conn)
    return conn


def _empty(conn) -> bool:
    try:
        frame = conn.execute("MATCH (t:Ticker) RETURN count(t) AS n").get_as_df()
    except Exception:
        return True
    if frame.empty:
        return True
    return int(frame.iloc[0]["n"]) == 0


def load_into(
    conn,
    sentiment_paths: list[Path],
    *,
    grain: str = "auto",
    comention_paths: list[Path] | None = None,
) -> dict:
    """Insert external rows into an open database that already has the schema."""

    frames = [read_sentiment(path) for path in sentiment_paths]
    present = [item for item in frames if not item.empty]
    frame = pd.concat(present, ignore_index=True) if present else pd.DataFrame()
    loaded, used = choose_grain(frame, grain)
    conn.execute("BEGIN TRANSACTION")
    try:
        summary = load_sentiment_frame(conn, loaded)
        comention = 0
        for path in comention_paths or []:
            if Path(path).exists():
                comention += load_comentions(conn, Path(path))
        conn.execute("COMMIT")
    except Exception:
        try:
            conn.execute("ROLLBACK")
        except Exception:
            pass
        raise
    summary["grain"] = used
    summary["input_rows"] = int(len(frame))
    summary["comention_edges"] = comention
    log.info("loaded external graph %s", summary)
    return summary


def load_parquet(
    db_path: Path,
    sentiment_paths: list[Path],
    *,
    grain: str = "auto",
    fresh: bool = True,
    comention_paths: list[Path] | None = None,
) -> dict:
    conn = open_database(db_path, fresh=fresh)
    summary = load_into(
        conn,
        sentiment_paths,
        grain=grain,
        comention_paths=comention_paths,
    )
    summary["db"] = str(db_path)
    return summary
