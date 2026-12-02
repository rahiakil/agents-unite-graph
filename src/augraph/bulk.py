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


def _drop_bad_primary_keys(frame: pd.DataFrame, primary_key: str | None) -> pd.DataFrame:
    if not primary_key or primary_key not in frame.columns:
        return frame
    key = frame[primary_key]
    keep = key.notna() & (key != "")
    if not bool(keep.all()):
        frame = frame.loc[keep]
    return frame.drop_duplicates(subset=[primary_key], keep="first")


def copy_frame(conn, table: str, frame: pd.DataFrame | None, chunk: int = _COPY_CHUNK, primary_key: str | None = None) -> None:
    if frame is None or len(frame) == 0:
        return
    frame = _drop_bad_primary_keys(frame, primary_key)
    if len(frame) == 0:
        log.warning("copy %s: all rows were dropped during sanitization", table)
        return
    total = len(frame)
    # Sanitize each chunk. A full-frame copy of 300k Report rows with long
    # text columns doubled RAM and still left Ladybug to hold the growing
    # table. Nightly run 46933677223 segfaulted at chunk 260000-270000
    # after that full-frame sanitizer finished.
    copied = 0
    for start in range(0, total, chunk):
        end = min(start + chunk, total)
        piece = sanitize_frame(frame.iloc[start:end], table, primary_key)
        if len(piece) == 0:
            continue
        if total > chunk:
            log.info("copy %s %s chunk %s-%s/%s", len(piece), table, start, end, total)
        conn.execute(f"COPY {table} FROM $df", {"df": piece})
        copied += len(piece)
        del piece
        if total > chunk:
            conn.execute("COMMIT")
            conn.execute("BEGIN TRANSACTION")
            gc.collect()
    if copied == 0:
        log.warning("copy %s: all rows were dropped during sanitization", table)


def rollback(conn) -> None:
    """Undo an open transaction. A failed statement may already have closed it."""
    try:
        conn.execute("ROLLBACK")
    except Exception:
        return


def load_frame(conn, query: str, frame: pd.DataFrame | None, chunk: int = 100_000, primary_key: str | None = None, table_name: str = "LOAD") -> None:
    if frame is None or len(frame) == 0:
        return
    frame = _drop_bad_primary_keys(frame, primary_key)
    if len(frame) == 0:
        log.warning("load %s: all rows were dropped during sanitization", table_name)
        return
    total = len(frame)
    loaded = 0
    for start in range(0, total, chunk):
        piece = sanitize_frame(frame.iloc[start : start + chunk], table_name, primary_key)
        if len(piece) == 0:
            continue
        conn.execute(query, {"df": piece})
        loaded += len(piece)
        del piece
        if total > chunk:
            gc.collect()
    if loaded == 0:
        log.warning("load %s: all rows were dropped during sanitization", table_name)
