from __future__ import annotations

import argparse
import sys
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="mdsearch",
        description="Full-text search TUI for Markdown notes.",
    )
    parser.add_argument(
        "path",
        type=Path,
        help="Root directory of your Markdown notes.",
    )
    parser.add_argument(
        "--reindex",
        action="store_true",
        help="Force a full re-index, discarding existing database.",
    )
    args = parser.parse_args()

    notes_path: Path = args.path.resolve()
    if not notes_path.is_dir():
        print(f"Error: {notes_path} is not a directory.", file=sys.stderr)
        sys.exit(1)

    from mdsearch.app import MdSearchApp

    app = MdSearchApp(notes_path=notes_path, reindex=args.reindex)
    app.run()
