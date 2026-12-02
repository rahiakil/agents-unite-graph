"""Copy and merge pandas frames into Ladybug in chunks."""

from __future__ import annotations

import gc
import logging
import time

import pandas as pd

from augraph.validate import sanitize_frame

log = logging.getLogger("augraph.bulk")

# One COPY per table. Every COPY into a relationship table that already holds
# rows gets slower as the table grows: 2.6M MENTIONED_IN rows in 10k chunks
# took 28.6 minutes on the runner (run 46950013327), while a single COPY takes
# about 5 seconds. The old chunking was a workaround for the segfault that
# ladybug_frame fixes (pandas 3 text columns typed as DOUBLE).
_COPY_CHUNK: int | None = None


def _drop_bad_primary_keys(frame: pd.DataFrame, primary_key: str | None) -> pd.DataFrame:
    if not primary_key or primary_key not in frame.columns:
        return frame
    key = frame[primary_key]
    keep = key.notna() & (key != "")
    if not bool(keep.all()):
        frame = frame.loc[keep]
    return frame.drop_duplicates(subset=[primary_key], keep="first")


def ladybug_frame(frame: pd.DataFrame) -> pd.DataFrame:
    """Give Ladybug columns it can type without guessing wrong.

    pandas 3 stores text as StringDtype with NaN for missing values. Ladybug
    scans those columns like object columns and infers the type from the first
    1000 values. When those are all missing it sees NaN floats, picks DOUBLE,
    then reads the later Python strings as doubles. Small frames get garbage
    such as 'nan' and '0.000000'; the full ledger segfaulted inside the Report
    COPY (rows 270393 to 271393, where synthetic_reason starts after 1000
    missing values). Object columns that hold None for missing values are
    typed correctly, so every text or object column is converted to that form.
    """
    if frame is None or len(frame) == 0:
        return frame
    out = frame.copy()
    for col in out.columns:
        series = out[col]
        if pd.api.types.is_string_dtype(series.dtype) or pd.api.types.is_object_dtype(series.dtype):
            values = series.astype(object).to_numpy(dtype=object, copy=True)
            missing = pd.isna(values)
            if missing.any():
                values[missing] = None
            out[col] = pd.Series(values, index=out.index, dtype=object)
    return out


def copy_frame(conn, table: str, frame: pd.DataFrame | None, chunk: int | None = _COPY_CHUNK, primary_key: str | None = None) -> None:
    if frame is None or len(frame) == 0:
        return
    frame = _drop_bad_primary_keys(frame, primary_key)
    if len(frame) == 0:
        log.warning("copy %s: all rows were dropped during sanitization", table)
        return
    total = len(frame)
    step = total if not chunk or chunk >= total else chunk
    started = time.perf_counter()
    log.info("copy %s start: %s rows", table, total)
    copied = 0
    for start in range(0, total, step):
        end = min(start + step, total)
        piece = ladybug_frame(sanitize_frame(frame.iloc[start:end], table, primary_key))
        if len(piece) == 0:
            continue
        if step < total:
            log.info("copy %s %s chunk %s-%s/%s", len(piece), table, start, end, total)
        conn.execute(f"COPY {table} FROM $df", {"df": piece})
        copied += len(piece)
        del piece
        if step < total:
            conn.execute("COMMIT")
            conn.execute("BEGIN TRANSACTION")
            gc.collect()
    if copied == 0:
        log.warning("copy %s: all rows were dropped during sanitization", table)
    log.info("copy %s done: %s rows in %.1fs", table, copied, time.perf_counter() - started)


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
    started = time.perf_counter()
    log.info("load %s start: %s rows", table_name, total)
    loaded = 0
    for start in range(0, total, chunk):
        piece = ladybug_frame(sanitize_frame(frame.iloc[start : start + chunk], table_name, primary_key))
        if len(piece) == 0:
            continue
        conn.execute(query, {"df": piece})
        loaded += len(piece)
        del piece
        if total > chunk:
            gc.collect()
    if loaded == 0:
        log.warning("load %s: all rows were dropped during sanitization", table_name)
    log.info("load %s done: %s rows in %.1fs", table_name, loaded, time.perf_counter() - started)
