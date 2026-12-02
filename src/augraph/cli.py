"""Command line entry point."""

from __future__ import annotations

import argparse
import logging
from pathlib import Path

from augraph.pipeline import Settings, run


class _FlushHandler(logging.StreamHandler):
    def emit(self, record: logging.LogRecord) -> None:
        super().emit(record)
        self.flush()


def _configure_logging() -> None:
    handler = _FlushHandler()
    handler.setFormatter(logging.Formatter("%(levelname)s %(name)s: %(message)s"))
    root = logging.getLogger()
    root.handlers.clear()
    root.addHandler(handler)
    root.setLevel(logging.INFO)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="augraph", description="Build the Agents Unite Ladybug graph and report.")
    sub = parser.add_subparsers(dest="command", required=True)
    run_parser = sub.add_parser("run", help="Rebuild the graph and write a markdown report.")
    run_parser.add_argument("--repo", default="rahiakil/agents-unite")
    run_parser.add_argument("--out", type=Path, default=Path("reports/latest"))
    run_parser.add_argument("--cache", type=Path, default=Path(".cache"))
    run_parser.add_argument(
        "--ledger-path",
        type=Path,
        default=None,
        help="Read data/ from a local checkout instead of fetching main and open batch/ refs.",
    )
    args = parser.parse_args(argv)
    _configure_logging()
    if args.command == "run":
        return run(
            Settings(
                repo=args.repo,
                out=args.out,
                cache=args.cache,
                ledger_path=args.ledger_path,
            )
        )
    parser.error(f"Unknown command {args.command}")
    return 2
