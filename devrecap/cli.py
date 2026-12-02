"""Command-line entry point for devrecap."""

from __future__ import annotations

import argparse
from pathlib import Path
import shutil
import sys

from . import __version__
from .collector import build_scan_report
from .formatter import format_report


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="devrecap",
        description="Local-first multi-repo Git daily standup & weekly brag-doc generator.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    scan = sub.add_parser("scan", help="Scan one or more Git repos/directories and render a recap.")
    scan.add_argument(
        "--root",
        action="append",
        dest="roots",
        default=[],
        help="Git repo or parent directory to scan (repeatable; defaults to current directory).",
    )
    scan.add_argument("--days", type=int, default=1, help="Lookback window in days (default: 1).")
    scan.add_argument("--since", type=str, default=None, help="Explicit git --since expression (overrides --days).")
    scan.add_argument("--until", type=str, default=None, help="Explicit git --until expression.")
    scan.add_argument("--author", type=str, default=None, help="Filter commits by git author name/email.")
    scan.add_argument("--depth", type=int, default=2, help="Directory discovery depth (default: 2).")
    scan.add_argument("--no-dirty", action="store_true", help="Skip reporting uncommitted working-tree changes.")
    scan.add_argument(
        "--note",
        action="append",
        dest="notes",
        default=[],
        help="Optional local Markdown/text note file to include (repeatable).",
    )
    scan.add_argument(
        "--style",
        choices=("standup", "brag", "json"),
        default="standup",
        help="Output format (default: standup).",
    )
    scan.add_argument(
        "--lang",
        choices=("en", "zh"),
        default="en",
        help="Output language (default: en).",
    )
    scan.add_argument("--out", type=str, default=None, help="Write output to file path instead of stdout.")

    sub.add_parser("doctor", help="Check local environment readiness (Python & Git).")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command == "doctor":
        git_bin = shutil.which("git")
        print(f"devrecap: {__version__}")
        print(f"python:   {sys.version.split()[0]}")
        print(f"git:      {git_bin or 'NOT FOUND'}")
        return 0 if git_bin else 1

    roots = [Path(p) for p in (args.roots or ["."])]
    notes = [Path(n) for n in args.notes]
    report = build_scan_report(
        roots=roots,
        days=args.days,
        since=args.since,
        until=args.until,
        author=args.author,
        max_depth=args.depth,
        include_dirty=not args.no_dirty,
        note_files=notes,
    )
    rendered = format_report(report, style=args.style, lang=args.lang)
    if args.out:
        out_path = Path(args.out).expanduser()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(rendered, encoding="utf-8")
        print(f"Wrote recap to {out_path}")
    else:
        sys.stdout.write(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
