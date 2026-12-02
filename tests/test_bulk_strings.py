"""Regression: text columns whose first 1000 values are missing.

Ladybug infers a column type from the first 1000 values. With pandas 3 text
columns those values are NaN floats, so the column was read as DOUBLE and the
full ledger COPY segfaulted (Report chunk 270000-280000).
"""

import ladybug as lb
import pandas as pd

from augraph.bulk import copy_frame, ladybug_frame


def _rows(n: int) -> pd.DataFrame:
    return pd.DataFrame({
        "id": [f"r{i}" for i in range(n)],
        "s": [None] * (n - 1) + ["hello"],
    })


def test_ladybug_frame_uses_object_none():
    frame = ladybug_frame(_rows(5))
    assert frame["s"].dtype == object
    assert frame["s"].iloc[0] is None
    assert frame["s"].iloc[-1] == "hello"


def test_copy_text_after_1000_missing(tmp_path):
    conn = lb.Connection(lb.Database(str(tmp_path / "db")))
    conn.execute("CREATE NODE TABLE T(id STRING PRIMARY KEY, s STRING)")
    conn.execute("BEGIN TRANSACTION")
    copy_frame(conn, "T", _rows(2500), chunk=1001, primary_key="id")
    conn.execute("COMMIT")
    got = conn.execute("MATCH (t:T) WHERE t.s IS NOT NULL RETURN t.s").get_all()
    assert got == [["hello"]]
    nulls = conn.execute("MATCH (t:T) WHERE t.s IS NULL RETURN count(*)").get_all()
    assert nulls == [[2499]]


class _CountingConn:
    def __init__(self):
        self.statements: list[str] = []

    def execute(self, query, params=None):
        self.statements.append(query.split()[0])


def test_copy_frame_uses_one_copy_by_default():
    """Chunked COPY into a growing rel table took 28.6 min for MENTIONED_IN."""
    conn = _CountingConn()
    copy_frame(conn, "T", _rows(25_000), primary_key="id")
    assert conn.statements == ["COPY"]
