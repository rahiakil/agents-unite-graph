"""Run the Cypher files under queries/."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from augraph.paths import queries_dir


def query_text(name: str) -> str:
    path = queries_dir() / name
    lines = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("//"):
            continue
        lines.append(line)
    return "\n".join(lines).strip()


def run_query(conn, name: str, params: dict | None = None) -> pd.DataFrame:
    text = query_text(name)
    used = {}
    for key, value in (params or {}).items():
        if f"${key}" in text:
            used[key] = value
    result = conn.execute(text, used) if used else conn.execute(text)
    frame = result.get_as_df()
    if frame is None:
        return pd.DataFrame()
    return frame
