"""CLI entry point for mdsearch."""

import sys
from pathlib import Path


def main() -> None:
    """Main entry point: mdsearch <path>"""
    if len(sys.argv) < 2:
        print("Usage: mdsearch <notes-directory>")
        print("       mdsearch --help")
        print()
        print("A TUI for searching markdown notes with full-text search.")
        print()
        print("Arguments:")
        print("  <notes-directory>  Path to the root directory of your markdown notes")
        sys.exit(1)

    if sys.argv[1] in ("-h", "--help"):
        print("mdsearch — Markdown Notes Search TUI")
        print()
        print("Usage: mdsearch <notes-directory>")
        print()
        print("Arguments:")
        print("  <notes-directory>  Path to the root directory of your markdown notes")
        print()
        print("Controls:")
        print("  Type        Full-text search across all .md files")
        print("  ↑/↓         Navigate results")
        print("  Enter       Open selected file in editor")
        print("  Ctrl+R      Force re-index")
        print("  Esc/Ctrl+C  Quit")
        print()
        print("The editor is detected in this order:")
        print("  $VISUAL > $EDITOR > VS Code > notepad (Windows)")
        sys.exit(0)

    root_path = Path(sys.argv[1])

    if not root_path.exists():
        print(f"Error: Path does not exist: {root_path}", file=sys.stderr)
        sys.exit(1)

    if not root_path.is_dir():
        print(f"Error: Not a directory: {root_path}", file=sys.stderr)
        sys.exit(1)

    # Resolve to absolute path
    root_path = root_path.resolve()

    from .app import MdSearchApp

    app = MdSearchApp(root_path)
    app.run()


if __name__ == "__main__":
    main()
