"""Textual TUI application for mdsearch."""

import sqlite3
from pathlib import Path

from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Vertical, Horizontal, VerticalScroll
from textual.reactive import reactive
from textual.timer import Timer
from textual.widgets import Header, Footer, Input, ListView, ListItem, Static
from textual import work
from textual.message import Message

from .db import search_fts, get_file_content, SearchResult
from .editor import open_in_editor, get_default_editor
from .highlight import markdown_to_rich


class ResultRow(Static):
    """Render a single search result item (title + path + snippet).

    Using pure text (no rich markup) so file names that contain
    bracket characters don't break rendering.
    """

    DEFAULT_CSS = """
    ResultRow {
        height: auto;
        padding: 0 1;
    }
    """

    def __init__(
        self, title: str, path_str: str, snippet: str, **kwargs
    ) -> None:
        super().__init__(**kwargs)
        self._title = title
        self._path = path_str
        self._snippet = snippet or ""

    def render(self) -> str:
        # Plain-text concat avoids rich markup parsing issues with file paths
        # like "[2024]foo/notes.md".
        snippet_line = self._snippet.replace("**", "")  # strip FTS markers
        if snippet_line:
            return f"{self._title}\n  {self._path}\n  {snippet_line}"
        return f"{self._title}\n  {self._path}"


class MDSearchApp(App[None]):
    """Textual TUI application for searching markdown notes."""

    TITLE = "mdsearch"
    SUB_TITLE = "Markdown notes search"
    CSS_PATH = "app.tcss"

    BINDINGS = [
        Binding("escape", "quit", "Quit", show=False, priority=True),
        Binding("ctrl+c", "quit", "Quit", show=False, priority=True),
        Binding("enter", "open_editor", "Open", show=False),
        Binding("j", "cursor_down", "Down", show=False),
        Binding("k", "cursor_up", "Up", show=False),
        Binding("tab", "focus_next", "Focus next", show=False),
    ]

    current_results: reactive[list[SearchResult]] = reactive([], layout=True)
    selected_index: reactive[int] = reactive(0)

    def __init__(self, notes_path: Path, db_conn: sqlite3.Connection):
        super().__init__()
        self._notes_path = notes_path
        self._db = db_conn
        self._editor = get_default_editor()
        self._search_timer: Timer | None = None
        self._current_query: str = ""

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        yield Input(
            placeholder="Search (full-text across all markdown files)...",
            id="search-bar",
        )
        yield Horizontal(
            Vertical(
                ListView(id="results-list"),
                id="sidebar",
            ),
            VerticalScroll(
                Static(id="preview", expand=True),
                id="preview-pane",
            ),
            id="body",
        )
        yield Footer()

    def on_mount(self) -> None:
        self.query_one("#search-bar", Input).focus()
        self._update_preview_placeholder()
        self.sub_title = f"Notes: {self._notes_path}"

    def on_input_changed(self, event: Input.Changed) -> None:
        if event.input.id != "search-bar":
            return
        query = event.value.strip()
        self._current_query = query

        if self._search_timer is not None:
            self._search_timer.stop()
            self._search_timer = None

        if not query:
            self.current_results = []
            self.selected_index = 0
            self._update_preview_placeholder()
            self._refresh_results_list()
            return

        self._search_timer = self.set_timer(0.12, self._run_search)

    def _run_search(self) -> None:
        query = self._current_query
        if not query:
            return
        results = search_fts(self._db, query)
        if self._current_query != query:
            return
        self.current_results = results
        self.selected_index = 0 if results else -1

    def watch_current_results(self, results: list[SearchResult]) -> None:
        self._refresh_results_list()
        self._update_preview()

    def watch_selected_index(self, _index: int) -> None:
        self._update_preview()

    def _refresh_results_list(self) -> None:
        list_view = self.query_one("#results-list", ListView)
        list_view.clear()
        for result in self.current_results:
            item = ListItem(
                ResultRow(
                    result.title,
                    str(result.file_path),
                    result.snippet,
                )
            )
            list_view.append(item)

        if self.current_results and 0 <= self.selected_index < len(
            self.current_results
        ):
            try:
                list_view.index = self.selected_index
            except Exception:
                pass

    def _update_preview_placeholder(self) -> None:
        from rich.text import Text

        preview = self.query_one("#preview", Static)
        msg = Text(
            "Type a search term above to begin.\n\n"
            "Tips:\n"
            "  • j/k or arrow keys to navigate results\n"
            "  • Enter to open the file in your editor\n"
            "  • Esc / Ctrl+C to quit",
            style="dim italic",
        )
        preview.update(msg)

    def _update_preview(self) -> None:
        from rich.console import Group
        from rich.text import Text

        preview = self.query_one("#preview", Static)

        if not self.current_results or self.selected_index < 0:
            if not self.current_results and self._current_query:
                msg = Text(
                    f'No results for "{self._current_query}"',
                    style="yellow italic",
                )
                preview.update(msg)
            elif not self._current_query:
                self._update_preview_placeholder()
            return

        if self.selected_index >= len(self.current_results):
            return

        result = self.current_results[self.selected_index]

        abs_path = self._notes_path / result.file_path
        try:
            content = abs_path.read_text(encoding="utf-8")
        except Exception:
            db_content = get_file_content(self._db, str(result.file_path))
            content = db_content or result.content or ""

        rendered = markdown_to_rich(content, self._current_query)
        header = Text(f"--- {result.file_path} ---", style="bold")
        preview.update(Group(header, "\n", rendered))

    def on_list_view_highlighted(self, event: ListView.Highlighted) -> None:
        """Sync our selected_index when ListView's highlight moves."""
        # textual 0.90+ exposes event.item / event.list_view rather than
        # event.index. We look up index from the list view itself.
        list_view = event.list_view
        if list_view is not None and list_view.index is not None:
            self.selected_index = list_view.index

    def on_list_view_selected(self, _event: ListView.Selected) -> None:
        """Open editor when an item is clicked (mouse double-click)."""
        self.action_open_editor()

    def action_cursor_down(self) -> None:
        if not self.current_results:
            return
        self.selected_index = (self.selected_index + 1) % len(self.current_results)
        list_view = self.query_one("#results-list", ListView)
        try:
            list_view.action_cursor_down()
        except Exception:
            pass

    def action_cursor_up(self) -> None:
        if not self.current_results:
            return
        self.selected_index = (self.selected_index - 1) % len(self.current_results)
        list_view = self.query_one("#results-list", ListView)
        try:
            list_view.action_cursor_up()
        except Exception:
            pass

    def action_open_editor(self) -> None:
        if not self.current_results or self.selected_index < 0:
            return
        if self.selected_index >= len(self.current_results):
            return

        result = self.current_results[self.selected_index]
        abs_path = self._notes_path / result.file_path

        if not abs_path.is_file():
            self.notify(f"File not found: {abs_path}", severity="error")
            return

        self._open_editor(abs_path)

    @work(thread=True, exclusive=True, group="editor")
    def _open_editor(self, abs_path: Path) -> None:
        try:
            # In headless / non-PTY environments (CI, test harness), opening a
            # real editor may fail or hang. Surface a message for visibility
            # but don't crash the app.
            open_in_editor(abs_path, self._editor)
        except Exception as e:
            self.call_from_thread(
                self.notify,
                f"Failed to open editor: {e}",
                severity="error",
                timeout=10,
            )
