"""Editor detection and launching for mdsearch."""

import os
import subprocess
from pathlib import Path


def get_default_editor() -> str:
    """Detect the default text editor for the current platform.

    Returns:
        Command to launch the editor.
    """
    # Check environment variables first
    for var in ["EDITOR", "VISUAL"]:
        editor = os.environ.get(var)
        if editor:
            return editor

    # Windows-specific defaults
    if os.name == "nt":
        # Try VS Code first
        try:
            result = subprocess.run(
                ["where", "code"],
                capture_output=True,
                timeout=2,
            )
            if result.returncode == 0:
                return "code"
        except Exception:
            pass

        # Fall back to notepad
        return "notepad"

    # Unix/Linux/macOS
    for editor in ["vim", "vi", "nano"]:
        try:
            result = subprocess.run(
                ["which", editor],
                capture_output=True,
                timeout=2,
            )
            if result.returncode == 0:
                return editor
        except Exception:
            continue

    return "vi"


def open_in_editor(file_path: Path, editor: str | None = None) -> None:
    """Open a file in the default text editor.

    Args:
        file_path: Path to the file to open.
        editor: Editor command (if None, auto-detect).
    """
    if editor is None:
        editor = get_default_editor()

    try:
        subprocess.run([editor, str(file_path)])
    except Exception:
        # If subprocess fails, try shell command
        if os.name == "nt":
            os.system(f'start "" "{file_path}"')
        else:
            os.system(f'{editor} "{file_path}"')
