"""Command line entry point."""

from __future__ import annotations

import argparse
import json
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


def build_parser() -> argparse.ArgumentParser:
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
    run_parser.add_argument(
        "--include-external",
        action="store_true",
        help="Also load external parquet. Off by default. Nightly does not set this.",
    )
    run_parser.add_argument(
        "--external-parquet",
        type=Path,
        nargs="*",
        default=[],
        help="Parquet files used only when --include-external is set.",
    )
    back = sub.add_parser("backtest", help="Backtest sentiment strategies on an existing graph database.")
    back.add_argument("--db", type=Path, required=True)
    back.add_argument("--out", type=Path, required=True)
    back.add_argument("--random-seeds", type=int, default=300)
    external = sub.add_parser("external", help="Ingest or load external history. Separate from the live ledger.")
    external_sub = external.add_subparsers(dest="external_command", required=True)
    load = external_sub.add_parser("load", help="Load external parquet into a Ladybug database.")
    load.add_argument("--db", type=Path, required=True)
    load.add_argument("--parquet", type=Path, nargs="+", required=True)
    load.add_argument("--comention", type=Path, nargs="*", default=[])
    load.add_argument("--grain", choices=["auto", "row", "daily"], default="auto")
    load.add_argument("--no-fresh", action="store_true", help="Load into an existing database instead of replacing it.")
    ext_back = external_sub.add_parser("backtest", help="Backtest external scores only. Does not replace the live result.")
    ext_back.add_argument("--db", type=Path, required=True)
    ext_back.add_argument("--out", type=Path, required=True)
    ext_back.add_argument("--random-seeds", type=int, default=300)
    viewer = external_sub.add_parser("viewer", help="Write the monthly external catalog for the viewer toggle.")
    viewer.add_argument("--parquet", type=Path, nargs="+", required=True)
    viewer.add_argument("--out", type=Path, default=Path("viewer/data/external/catalog.json"))
    viewer.add_argument("--manifest", type=Path, default=None)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    _configure_logging()
    if args.command == "run":
        return run(
            Settings(
                repo=args.repo,
                out=args.out,
                cache=args.cache,
                ledger_path=args.ledger_path,
                include_external=args.include_external,
                external_parquet=tuple(args.external_parquet or []),
            )
        )
    if args.command == "backtest":
        from augraph.backtest.run import run_backtest

        run_backtest(args.db, args.out, random_seeds=args.random_seeds)
        return 0
    if args.command == "external":
        return _external(args)
    parser.error(f"Unknown command {args.command}")
    return 2


def _external(args) -> int:
    if args.external_command == "load":
        from augraph.external.load import load_parquet

        summary = load_parquet(
            args.db,
            list(args.parquet),
            grain=args.grain,
            fresh=not args.no_fresh,
            comention_paths=list(args.comention or []),
        )
        print(json.dumps(summary, default=str))
        return 0
    if args.external_command == "backtest":
        from augraph.external.commands import run_external_backtest

        summary = run_external_backtest(args.db, args.out, random_seeds=args.random_seeds)
        print(json.dumps(summary, default=str))
        return 0
    if args.external_command == "viewer":
        import json as json_mod

        from augraph.external.viewer_data import build_catalog, write_catalog

        meta = {}
        if args.manifest and Path(args.manifest).exists():
            meta = json_mod.loads(Path(args.manifest).read_text(encoding="utf-8"))
            meta = {"sources": meta.get("files") or [], "generated_at": meta.get("generated_at"), "window": meta.get("window")}
        catalog = build_catalog(list(args.parquet), meta)
        write_catalog(args.out, catalog)
        print(f"Wrote {args.out} series={len(catalog['series'])} market={len(catalog['market'])}")
        return 0
    return 2
