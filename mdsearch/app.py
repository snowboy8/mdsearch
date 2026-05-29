from __future__ import annotations

import os
import re
import sys
from pathlib import Path

from rich.text import Text
from textual import work
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, VerticalScroll
from textual.timer import Timer
from textual.widgets import Footer, Header, Input, OptionList, Static
from textual.widgets.option_list import Option

from mdsearch.indexer import Indexer
from mdsearch.searcher import SearchResult, Searcher


class MdSearchApp(App):
    TITLE = "mdsearch"

    CSS = """
    #search-input {
        dock: top;
        height: 3;
        margin: 0 1;
    }
    #main-content {
        height: 1fr;
    }
    #result-list {
        width: 2fr;
        min-width: 20;
        border-right: solid $primary;
    }
    #preview-panel {
        width: 3fr;
        padding: 0 1;
    }
    #preview-content {
        width: 1fr;
    }
    #status-label {
        dock: top;
        height: 1;
        text-align: center;
        color: $text-muted;
    }
    """

    BINDINGS = [
        Binding("escape", "handle_escape", "Quit", show=True),
        Binding("ctrl+c", "quit", "Quit", show=False, priority=True),
    ]

    def __init__(self, notes_path: Path, reindex: bool = False) -> None:
        super().__init__()
        self.notes_path = notes_path
        self.reindex = reindex
        self.searcher: Searcher | None = None
        self._debounce_timer: Timer | None = None
        self._current_results: list[SearchResult] = []
        self._current_query: str = ""

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        yield Input(placeholder="Search notes...", id="search-input")
        with Horizontal(id="main-content"):
            yield OptionList(id="result-list")
            with VerticalScroll(id="preview-panel"):
                yield Static(id="preview-content")
        yield Footer()

    def on_mount(self) -> None:
        self.query_one("#search-input", Input).focus()
        self._run_index()

    @work(thread=True, exclusive=True, group="indexing")
    def _run_index(self) -> None:
        indexer = Indexer(self.notes_path)
        stats = indexer.build_index(force=self.reindex)
        indexer.close()
        self.searcher = Searcher(self.notes_path / ".mdsearch.db")
        self.call_from_thread(
            self.notify,
            f"Indexed {stats.total} notes ({stats.added} new, {stats.updated} updated, {stats.deleted} removed)",
        )

    def on_input_changed(self, event: Input.Changed) -> None:
        if self._debounce_timer is not None:
            self._debounce_timer.stop()
        query = event.value.strip()
        if not query:
            self._clear_results()
            return
        self._debounce_timer = self.set_timer(
            0.15,
            lambda: self._do_search(query),
        )

    @work(exclusive=True, group="search", thread=True)
    def _do_search(self, query: str) -> None:
        if self.searcher is None:
            return
        results = self.searcher.search(query, limit=100)
        self.call_from_thread(self._update_results, query, results)

    def _update_results(
        self, query: str, results: list[SearchResult]
    ) -> None:
        self._current_query = query
        self._current_results = results
        option_list = self.query_one("#result-list", OptionList)
        option_list.clear_options()
        for i, r in enumerate(results):
            label = self._format_result_option(r)
            option_list.add_option(Option(label, id=str(i)))
        if results:
            option_list.highlighted = 0
            self._show_preview(results[0])

    def _format_result_option(self, result: SearchResult) -> Text:
        text = Text()
        text.append(result.title, style="bold")
        text.append(f"  {result.path}", style="dim")
        text.append("\n")
        parts = re.split(r"(<<<.*?>>>)", result.snippet, flags=re.DOTALL)
        for part in parts:
            if part.startswith("<<<") and part.endswith(">>>"):
                text.append(part[3:-3], style="bold yellow")
            else:
                text.append(part, style="dim")
        return text

    def _clear_results(self) -> None:
        self._current_results = []
        self._current_query = ""
        self.query_one("#result-list", OptionList).clear_options()
        self.query_one("#preview-content", Static).update("")

    def on_option_list_option_highlighted(
        self, event: OptionList.OptionHighlighted
    ) -> None:
        if event.option is None or event.option_id is None:
            return
        idx = int(event.option_id)
        if idx >= len(self._current_results):
            return
        self._show_preview(self._current_results[idx])

    def _show_preview(self, result: SearchResult) -> None:
        full_path = self.notes_path / result.path
        try:
            content = full_path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            content = "(Unable to read file)"
        preview = self.query_one("#preview-content", Static)
        query = self._current_query
        if query:
            highlighted = self._highlight_content(content, query)
            preview.update(highlighted)
        else:
            preview.update(content)
        scroll = self.query_one("#preview-panel", VerticalScroll)
        scroll.scroll_home(animate=False)

    @staticmethod
    def _highlight_content(content: str, query: str) -> Text:
        text = Text(content)
        for term in query.split():
            if term:
                text.highlight_regex(
                    re.escape(term),
                    style="bold yellow on #333333",
                )
        return text

    def on_option_list_option_selected(
        self, event: OptionList.OptionSelected
    ) -> None:
        if event.option_id is None:
            return
        idx = int(event.option_id)
        if idx >= len(self._current_results):
            return
        result = self._current_results[idx]
        full_path = self.notes_path / result.path
        self._open_in_editor(full_path)

    def _open_in_editor(self, path: Path) -> None:
        import shutil
        import subprocess

        editor = os.environ.get("EDITOR") or os.environ.get("VISUAL")
        if editor:
            with self.suspend():
                subprocess.run([editor, str(path)])
        elif sys.platform == "win32":
            os.startfile(str(path))  # type: ignore[attr-defined]
        else:
            for candidate in ("nano", "vi", "vim"):
                if shutil.which(candidate):
                    with self.suspend():
                        subprocess.run([candidate, str(path)])
                    return
            self.notify("No editor found. Set $EDITOR.", severity="error")

    def on_input_submitted(self, event: Input.Submitted) -> None:
        result_list = self.query_one("#result-list", OptionList)
        if result_list.option_count > 0:
            result_list.focus()

    def action_handle_escape(self) -> None:
        focused = self.focused
        if focused and focused.id != "search-input":
            self.query_one("#search-input", Input).focus()
        else:
            self.exit()
