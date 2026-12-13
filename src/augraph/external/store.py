"""Parquet writer and SHA-256 manifest for processed external rows."""

from __future__ import annotations

import hashlib
import json
from datetime import date, datetime
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

from augraph.external.records import PARQUET_COLUMNS

ARROW_SCHEMA = pa.schema(
    [
        ("report_id", pa.string()),
        ("ticker", pa.string()),
        ("session_date", pa.date32()),
        ("sentiment_score", pa.float64()),
        ("lexicon_score", pa.float64()),
        ("score_source", pa.string()),
        ("source_class", pa.string()),
        ("license", pa.string()),
        ("retrieval_date", pa.string()),
        ("row_hash", pa.string()),
        ("provenance_url", pa.string()),
        ("publisher", pa.string()),
        ("cohort", pa.string()),
        ("use_in_analysis", pa.bool_()),
        ("provisional", pa.bool_()),
        ("synthetic", pa.bool_()),
        ("article_count", pa.int64()),
    ]
)


class ParquetSink:
    def __init__(self, path: Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._writer: pq.ParquetWriter | None = None
        self.rows = 0

    def write(self, batch: list[dict]) -> None:
        if not batch:
            return
        columns = {name: [] for name in PARQUET_COLUMNS}
        for row in batch:
            for name in PARQUET_COLUMNS:
                columns[name].append(row[name])
        table = pa.Table.from_pydict(columns, schema=ARROW_SCHEMA)
        if self._writer is None:
            self._writer = pq.ParquetWriter(self.path, ARROW_SCHEMA, compression="zstd")
        self._writer.write_table(table)
        self.rows += len(batch)

    def close(self) -> None:
        if self._writer is not None:
            self._writer.close()
            self._writer = None
        elif not self.path.exists():
            empty = pa.Table.from_pydict({name: [] for name in PARQUET_COLUMNS}, schema=ARROW_SCHEMA)
            pq.write_table(empty, self.path, compression="zstd")


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_manifest(path: Path, payload: dict) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, default=_json_default) + "\n", encoding="utf-8")


def _json_default(value):
    if isinstance(value, (date, datetime)):
        return value.isoformat()
    raise TypeError(type(value).__name__)
