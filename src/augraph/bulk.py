"""Copy and merge pandas frames into Ladybug in chunks."""

from __future__ import annotations

import gc
import logging

import pandas as pd

log = logging.getLogger("augraph.bulk")


def copy_frame(conn, table: str, frame: pd.DataFrame | None, chunk: int = 25_000) -> None:
    if frame is None or len(frame) == 0:
        return
    if len(frame) <= chunk:
        conn.execute(f"COPY {table} FROM $df", {"df": frame})
        return
    total = len(frame)
    for start in range(0, total, chunk):
        end = min(start + chunk, total)
        log.info("copy %s %s chunk %s-%s/%s", len(frame.iloc[start:end]), table, start, end, total)
        conn.execute(f"COPY {table} FROM $df", {"df": frame.iloc[start:end]})
        gc.collect()


def rollback(conn) -> None:
    """Undo an open transaction. A failed statement may already have closed it."""
    try:
        conn.execute("ROLLBACK")
    except Exception:
        return


def load_frame(conn, query: str, frame: pd.DataFrame | None, chunk: int = 100_000) -> None:
    if frame is None or len(frame) == 0:
        return
    if len(frame) <= chunk:
        conn.execute(query, {"df": frame})
        return
    for start in range(0, len(frame), chunk):
        conn.execute(query, {"df": frame.iloc[start : start + chunk]})
