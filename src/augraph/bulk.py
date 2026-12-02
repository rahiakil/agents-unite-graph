"""Copy and merge pandas frames into Ladybug in chunks."""

from __future__ import annotations

import gc
import logging

import pandas as pd

log = logging.getLogger("augraph.bulk")

# Ladybug COPY buffers the whole open transaction. 50k Report rows still
# segfaulted at 300k ledger size, so each chunk is committed before the next.
_COPY_CHUNK = 10_000


def copy_frame(conn, table: str, frame: pd.DataFrame | None, chunk: int = _COPY_CHUNK) -> None:
    if frame is None or len(frame) == 0:
        return
    if len(frame) <= chunk:
        try:
            conn.execute(f"COPY {table} FROM $df", {"df": frame})
        except Exception as e:
            log.error("COPY failed for %s (single chunk, %s rows): %s", table, len(frame), e)
            raise
        return
    total = len(frame)
    for start in range(0, total, chunk):
        end = min(start + chunk, total)
        piece = frame.iloc[start:end].copy()
        log.info("copy %s %s chunk %s-%s/%s", len(piece), table, start, end, total)
        try:
            conn.execute(f"COPY {table} FROM $df", {"df": piece})
        except Exception as e:
            log.error("COPY failed for %s chunk %s-%s/%s: %s", table, start, end, total, e)
            log.error("First few rows of failed chunk: %s", piece.head(3).to_dict())
            raise RuntimeError(f"COPY failed for {table} chunk {start}-{end}/{total}") from e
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


def load_frame(conn, query: str, frame: pd.DataFrame | None, chunk: int = 100_000) -> None:
    if frame is None or len(frame) == 0:
        return
    if len(frame) <= chunk:
        conn.execute(query, {"df": frame})
        return
    for start in range(0, len(frame), chunk):
        piece = frame.iloc[start : start + chunk].copy()
        conn.execute(query, {"df": piece})
        del piece
        gc.collect()
