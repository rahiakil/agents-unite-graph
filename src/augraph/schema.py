"""Apply schema/graph.cypher to an empty Ladybug database."""

from __future__ import annotations

from pathlib import Path

from augraph.paths import schema_path


def statements(text: str) -> list[str]:
    kept: list[str] = []
    for line in text.splitlines():
        if line.strip().startswith("//"):
            continue
        kept.append(line)
    body = "\n".join(kept)
    return [part.strip() for part in body.split(";") if part.strip()]


def apply_schema(conn, path: Path | None = None) -> None:
    cypher = (path or schema_path()).read_text(encoding="utf-8")
    for statement in statements(cypher):
        try:
            conn.execute(statement)
        except Exception as exc:
            preview = " ".join(statement.split())[:180]
            raise RuntimeError(f"Schema statement failed: {preview}") from exc
