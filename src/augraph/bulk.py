"""Copy and merge pandas frames into Ladybug in chunks."""

from __future__ import annotations

import gc
import logging

import pandas as pd

from augraph.validate import sanitize_frame

log = logging.getLogger("augraph.bulk")

# Ladybug COPY buffers the whole open transaction. 50k Report rows still
# segfaulted at 300k ledger size, so each chunk is committed before the next.
_COPY_CHUNK = 10_000


def copy_frame(conn, table: str, frame: pd.DataFrame | None, chunk: int = _COPY_CHUNK, primary_key: str | None = None) -> None:
    if frame is None or len(frame) == 0:
        return
    
    # Sanitize the full frame once before chunking
    frame = sanitize_frame(frame, table, primary_key)
    if len(frame) == 0:
        log.warning("copy %s: all rows were dropped during sanitization", table)
        return
    
    if len(frame) <= chunk:
        conn.execute(f"COPY {table} FROM $df", {"df": frame})
        return
    total = len(frame)
    for start in range(0, total, chunk):
        end = min(start + chunk, total)
        piece = frame.iloc[start:end].copy()
        log.info("copy %s %s chunk %s-%s/%s", len(piece), table, start, end, total)
        conn.execute(f"COPY {table} FROM $df", {"df": piece})
        del piece
        conn.execute("COMMIT")
        conn.execute("BEGIN TRANSACTION")
        gc.collect()


def rollback(conn) -> None:
    """Undo an open transaction. A failed statement may already have closed it."""
    try:
        conn.execute("ROLLBACK")
    except Exception:
        return


def load_frame(conn, query: str, frame: pd.DataFrame | None, chunk: int = 100_000, primary_key: str | None = None, table_name: str = "LOAD") -> None:
    if frame is None or len(frame) == 0:
        return
    
    # Sanitize the full frame once before chunking
    frame = sanitize_frame(frame, table_name, primary_key)
    if len(frame) == 0:
        log.warning("load %s: all rows were dropped during sanitization", table_name)
        return
    
    if len(frame) <= chunk:
        conn.execute(query, {"df": frame})
        return
    for start in range(0, len(frame), chunk):
        piece = frame.iloc[start : start + chunk].copy()
        conn.execute(query, {"df": piece})
        del piece
        gc.collect()
