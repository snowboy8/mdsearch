"""Textual TUI for mdsearch."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

from textual import work
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical
from textual.reactive import reactive
from textual.widgets import Footer, Header, Input, ListItem, ListView, Static

from .db import Index

_MARKDOWN_CSS = """
Screen {
    layout: vertical;
}

#search-box {
    dock: top;
    height: 3;
    margin: 0 1;
}

#main-area {
    layout: horizontal;
    height: 1fr;
}

#result-list {
    width: 1fr;
    min-width: 24;
    border-right: solid $primary;
}

#preview {
    width: 2fr;
    padding: 0 1;
    overflow-y: auto;
}

.snippet {
    color: $text-muted;
}

ListItem {
    padding: 0 1;
}

ListItem :hover {
    background: $primary 20%;
}
"""


def _highlight_text(text: str, keyword: str) -> str:
    """Return rich markup with keyword highlighted (case-insensitive)."""
    if not keyword:
        return text
    import re

    pattern = re.compile(re.escape(keyword), re.IGNORECASE)
    parts: list[str] = []
    last = 0
    for m in pattern.finditer(text):
        parts.append(text[last : m.start()])
        parts.append(f"[bold yellow]{m.group()}[/bold yellow]")
        last = m.end()
    parts.append(text[last:])
    return "".join(parts)


def _snippet_highlight(snippet: str) -> str:
    """Convert FTS5 snippet markers (>>>/< <<) to rich markup."""
    return (
        snippet.replace(">>>", "[bold yellow]")
        .replace("<<<", "[/bold yellow]")
        .replace("...", "[dim]...[/dim]")
    )


def _which(cmd: str) -> bool:
    return shutil.which(cmd) is not None


class MdSearchApp(App):
    """Interactive markdown search TUI."""

    TITLE = "mdsearch"

    CSS = _MARKDOWN_CSS

    BINDINGS = [
        Binding("escape", "quit", "Quit"),
    ]

    root_dir: reactive[Path] = reactive(Path("."))
    index: Index | None = None
    results: reactive[list[tuple[str, str]]] = reactive([])

    def __init__(self, root_dir: Path, **kwargs):
        super().__init__(**kwargs)
        self.root_dir = root_dir
        self._query = ""

    def compose(self) -> ComposeResult:
        yield Header()
        yield Input(placeholder="Type to search...", id="search-box")
        with Horizontal(id="main-area"):
            with Vertical(id="result-list"):
                yield ListView(id="list-view")
            yield Static(id="preview", markup=True)
        yield Footer()

    def on_mount(self) -> None:
        db_path = Path.home() / ".mdsearch" / "index.db"
        db_path.parent.mkdir(parents=True, exist_ok=True)
        self.index = Index(db_path)
        self.index.rebuild(self.root_dir)
        self.query_one("#search-box", Input).focus()

    def on_input_changed(self, event: Input.Changed) -> None:
        self._query = event.value.strip()
        self._do_search()

    @work(exclusive=True, thread=True)
    def _do_search(self) -> None:
        if self.index is None or not self._query:
            self.call_from_thread(self._update_results, [])
            return
        results = self.index.search(self._query)
        self.call_from_thread(self._update_results, results)

    def _update_results(self, results: list[tuple[str, str]]) -> None:
        self.results = results
        lv = self.query_one("#list-view", ListView)
        lv.clear()
        for rel_path, snippet in results:
            display = f"{rel_path}\n  {_snippet_highlight(snippet)}"
            lv.append(ListItem(Static(display, markup=True, classes="snippet")))
        if results:
            lv.index = 0
            self._show_preview(0)
        else:
            self.query_one("#preview", Static).update("[dim]No results[/dim]")

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        idx = event.list_view.index
        if idx is not None and 0 <= idx < len(self.results):
            self._show_preview(idx)

    def on_list_view_highlighted(self, event: ListView.Highlighted) -> None:
        idx = event.list_view.index
        if idx is not None and 0 <= idx < len(self.results):
            self._show_preview(idx)

    def _show_preview(self, idx: int) -> None:
        if not self.index or idx >= len(self.results):
            return
        rel_path, _ = self.results[idx]
        content = self.index.read_content(rel_path, self.root_dir)
        if content is None:
            self.query_one("#preview", Static).update("[red]File not found[/red]")
            return
        highlighted = _highlight_text(content, self._query)
        preview = self.query_one("#preview", Static)
        preview.update(highlighted)
        preview.scroll_home(animate=False)

    def on_key(self, event) -> None:
        if event.key == "enter":
            lv = self.query_one("#list-view", ListView)
            idx = lv.index
            if idx is not None and 0 <= idx < len(self.results):
                rel_path, _ = self.results[idx]
                full = self.root_dir.resolve() / rel_path
                self._open_editor(full)
            event.prevent_default()

    def _open_editor(self, path: Path) -> None:
        editor = os.environ.get("EDITOR") or os.environ.get("VISUAL")
        if not editor:
            # Windows fallback: try common editors
            for candidate in ["code", "notepad++", "notepad"]:
                if _which(candidate):
                    editor = candidate
                    break
            else:
                editor = "notepad"
        self.exit(result=None, message=f"Opening {path} with {editor}")
        subprocess.Popen([editor, str(path)])
        sys.exit(0)

    def action_quit(self) -> None:
        if self.index:
            self.index.close()
        self.exit()
