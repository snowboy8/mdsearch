"""CLI entry point for mdsearch."""

import argparse
import sys
from pathlib import Path

from .app import MdSearchApp


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="mdsearch",
        description="Full-text search TUI for markdown notes",
    )
    parser.add_argument("path", type=Path, help="Root directory of markdown notes")
    args = parser.parse_args()

    root = args.path.resolve()
    if not root.is_dir():
        print(f"Error: {root} is not a directory", file=sys.stderr)
        sys.exit(1)

    app = MdSearchApp(root_dir=root)
    app.run()


if __name__ == "__main__":
    main()
