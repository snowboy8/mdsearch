"""Utility functions for editor detection and file operations."""

import os
import shutil
import subprocess
import sys
from pathlib import Path


def find_editor() -> list[str]:
    """Find the best available editor command.

    Priority: $VISUAL > $EDITOR > code (VS Code) > notepad (Windows) / nano (Unix)
    Returns a list of command args, e.g. ["code"] or ["notepad.exe"]
    """
    # Check environment variables first
    for env_var in ("VISUAL", "EDITOR"):
        editor = os.environ.get(env_var, "").strip()
        if editor:
            parts = editor.split()
            if shutil.which(parts[0]):
                return parts

    # Try known editors
    if sys.platform == "win32":
        candidates = [
            ["code"],           # VS Code
            ["code-insiders"],  # VS Code Insiders
            ["notepad.exe"],    # Windows Notepad
        ]
    else:
        candidates = [
            ["code"],
            ["nano"],
            ["vi"],
        ]

    for cmd in candidates:
        if shutil.which(cmd[0]):
            return cmd

    # Ultimate fallback on Windows
    if sys.platform == "win32":
        return ["notepad.exe"]
    return ["vi"]


def open_file_in_editor(filepath: str | Path) -> None:
    """Open a file in the detected editor (non-blocking)."""
    filepath = Path(filepath).resolve()
    if not filepath.exists():
        return

    editor_cmd = find_editor()

    # On Windows, if using notepad.exe, we can also use os.startfile as fallback
    if sys.platform == "win32" and editor_cmd == ["notepad.exe"]:
        try:
            os.startfile(str(filepath))  # type: ignore[attr-defined]
            return
        except Exception:
            pass

    try:
        subprocess.Popen(
            [*editor_cmd, str(filepath)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except FileNotFoundError:
        # Editor not found, try os.startfile on Windows
        if sys.platform == "win32":
            try:
                os.startfile(str(filepath))  # type: ignore[attr-defined]
            except Exception:
                pass
