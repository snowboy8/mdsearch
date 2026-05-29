"""CLI entry point for mdsearch."""

import sys
from pathlib import Path
import argparse

from .db import init_db, scan_and_index
from .app import MDSearchApp


def main() -> None:
    """Main entry point for the mdsearch CLI."""
    parser = argparse.ArgumentParser(
        description="Search markdown notes with a TUI interface"
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Path to the notes root directory (default: current directory)",
    )

    args = parser.parse_args()
    notes_path = Path(args.path).resolve()

    # Validate path
    if not notes_path.exists():
        print(f"Error: Path does not exist: {notes_path}", file=sys.stderr)
        sys.exit(1)

    if not notes_path.is_dir():
        print(f"Error: Path is not a directory: {notes_path}", file=sys.stderr)
        sys.exit(1)

    # Initialize database
    conn = init_db(notes_path)

    # Scan and index files
    print("Scanning markdown files...")
    stats = scan_and_index(notes_path, conn)
    print(f"Indexed {stats['indexed']} new/updated files (total: {stats['total']} files)")

    # Launch TUI
    try:
        app = MDSearchApp(notes_path, conn)
        app.run()
    finally:
        conn.close()


if __name__ == "__main__":
    main()
