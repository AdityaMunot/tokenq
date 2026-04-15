"""Command line interface for tokenq."""

from __future__ import annotations

import argparse
from typing import Optional

from . import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tokenq",
        description="Queue and route token-aware LLM work.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    subparsers = parser.add_subparsers(dest="command")

    add_parser = subparsers.add_parser("add", help="add a task to the queue")
    add_parser.add_argument("task", help="task, question, or request to queue")
    add_parser.add_argument(
        "--mode",
        choices=("local", "premium", "hybrid"),
        default="hybrid",
        help="model routing mode to use",
    )

    subparsers.add_parser("list", help="list queued tasks")

    run_parser = subparsers.add_parser("run", help="run queued tasks")
    run_parser.add_argument(
        "--mode",
        choices=("local", "premium", "hybrid"),
        default="hybrid",
        help="model routing mode to use",
    )

    subparsers.add_parser("status", help="show queue status")

    return parser


def main(argv: Optional[list[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0

    print("tokenq is still in the planning stage.")
    print(f"Received command: {args.command}")
    return 0
