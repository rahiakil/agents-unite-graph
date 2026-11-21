"""Locate repository files when the package is installed editable from this repo."""

from __future__ import annotations

from pathlib import Path


def repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in [here, *here.parents]:
        if (candidate / "pyproject.toml").is_file() and (candidate / "schema").is_dir():
            return candidate
    return Path.cwd()


def schema_path() -> Path:
    return repo_root() / "schema" / "graph.cypher"


def queries_dir() -> Path:
    return repo_root() / "queries"
