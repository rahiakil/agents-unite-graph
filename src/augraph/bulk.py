"""Copy and merge pandas frames into Ladybug in chunks."""

from __future__ import annotations

import pandas as pd


def copy_frame(conn, table: str, frame: pd.DataFrame | None, chunk: int = 400_000) -> None:
    if frame is None or len(frame) == 0:
        return
    if len(frame) <= chunk:
        conn.execute(f"COPY {table} FROM $df", {"df": frame})
        return
    for start in range(0, len(frame), chunk):
        conn.execute(f"COPY {table} FROM $df", {"df": frame.iloc[start : start + chunk]})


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
