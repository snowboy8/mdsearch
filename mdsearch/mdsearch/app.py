"""Textual TUI application for mdsearch."""

import re
from pathlib import Path

from rich.style import Style
from rich.text import Text
from textual import on, work
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical
from textual.message import Message
from textual.widgets import (
    Footer,
    Header,
    Input,
    Label,
    ListItem,
    ListView,
    Static,
)

from .indexer import NoteIndexer, SearchResult
from .utils import open_file_in_editor

# Match highlight style
HIGHLIGHT_STYLE = Style(color="yellow", bold=True)
MATCH_BG_STYLE = Style(color="black", bgcolor="yellow", bold=True)


class ResultItem(ListItem):
    """A single result in the list."""

    def __init__(self, result: SearchResult, index: int):
        super().__init__()
        self.result = result
        self.result_index = index

    def compose(self) -> ComposeResult:
        label = Label(self._make_label())
        yield label

    def _make_label(self) -> Text:
        text = Text()
        text.append(f"{self.result.title}", style="bold cyan")
        text.append(f"  ({self.result.match_count} matches)", style="dim")
        text.append(f"\n{self.result.path}", style="dim green")
        return text


class SearchResultsUpdated(Message):
    """Posted when search results are updated."""

    def __init__(self, results: list[SearchResult]):
        self.results = results
        super().__init__()


class IndexingProgress(Message):
    """Posted during indexing progress."""

    def __init__(self, current: int, total: int):
        self.current = current
        self.total = total
        super().__init__()


class IndexingComplete(Message):
    """Posted when indexing is done."""

    def __init__(self, count: int):
        self.count = count
        super().__init__()


class PreviewPane(Static):
    """Right-side preview pane showing file content with match highlighting."""

    def show_file(self, content: str, query: str) -> None:
        """Display file content with search terms highlighted."""
        if not query:
            self.update(Text(content))
            return

        highlighted = self._highlight_matches(content, query)
        self.update(highlighted)

    def _highlight_matches(self, content: str, query: str) -> Text:
        """Create a Rich Text with search terms highlighted."""
        text = Text(content)

        # Build regex for search terms
        words = [
            w.strip()
            for w in query.split()
            if w.strip()
        ]
        if not words:
            return text

        # Escape regex special chars
        pattern = "|".join(re.escape(w) for w in words)
        try:
            regex = re.compile(pattern, re.IGNORECASE)
        except re.error:
            return text

        for match in regex.finditer(content):
            text.stylize(MATCH_BG_STYLE, match.start(), match.end())

        return text


class MdSearchApp(App):
    """Main mdsearch TUI application."""

    TITLE = "mdsearch"
    SUB_TITLE = "Markdown Notes Search"

    CSS = """
    Screen {
        layout: vertical;
    }

    #search-container {
        dock: top;
        height: 3;
        padding: 0 1;
    }

    #search-input {
        width: 100%;
    }

    #main-content {
        height: 1fr;
    }

    #results-panel {
        width: 1fr;
        min-width: 30;
        max-width: 50;
        border-right: solid $accent;
    }

    #results-list {
        height: 1fr;
    }

    #results-count {
        dock: bottom;
        height: 1;
        background: $surface;
        color: $text-muted;
        padding: 0 1;
    }

    #preview-panel {
        width: 2fr;
        min-width: 40;
        padding: 0 1;
    }

    #preview-content {
        height: 1fr;
        overflow-y: auto;
    }

    #status-bar {
        dock: bottom;
        height: 1;
        background: $primary;
        color: $text;
        padding: 0 1;
    }

    #indexing-status {
        color: $warning;
    }
    """

    BINDINGS = [
        Binding("escape", "quit", "Quit", show=True),
        Binding("ctrl+c", "quit", "Quit", show=False),
        Binding("enter", "open_file", "Open in Editor", show=True),
        Binding("ctrl+r", "reindex", "Re-index", show=True),
    ]

    def __init__(self, root_path: str | Path):
        super().__init__()
        self.root_path = Path(root_path).resolve()
        self.indexer: NoteIndexer | None = None
        self.current_results: list[SearchResult] = []
        self.current_query = ""
        self._debounce_timer = None
        self._selected_index = -1

    def compose(self) -> ComposeResult:
        yield Header()
        yield Horizontal(
            Vertical(
                ListView(id="results-list"),
                Label("No results", id="results-count"),
                id="results-panel",
            ),
            Vertical(
                PreviewPane(id="preview-content"),
                id="preview-panel",
            ),
            id="main-content",
        )
        yield Input(
            placeholder="Type to search markdown notes...",
            id="search-input",
        )
        yield Label("Indexing...", id="indexing-status")
        yield Footer()

    def on_mount(self) -> None:
        """Start indexing on mount."""
        self.query_one("#search-input", Input).focus()
        self.run_indexing()

    @work(thread=True, exclusive=True, group="indexing")
    def run_indexing(self) -> None:
        """Run the indexing in a background thread."""
        try:
            self.indexer = NoteIndexer(self.root_path)

            def progress(current: int, total: int) -> None:
                self.call_from_thread(
                    self.post_message, IndexingProgress(current, total)
                )

            count = self.indexer.scan_and_index(progress_callback=progress)
            self.call_from_thread(self.post_message, IndexingComplete(count))
        except Exception as e:
            self.call_from_thread(
                self._update_status, f"Error: {e}"
            )

    def on_indexing_progress(self, message: IndexingProgress) -> None:
        """Update status bar during indexing."""
        self._update_status(
            f"Indexing... {message.current}/{message.total} files"
        )

    def on_indexing_complete(self, message: IndexingComplete) -> None:
        """Handle indexing completion."""
        self._update_status(
            f"Ready — {message.count} files processed. Type to search."
        )
        # If there's a pending query, run it now
        if self.current_query:
            self._do_search(self.current_query)

    def _update_status(self, text: str) -> None:
        """Update the status bar."""
        try:
            status = self.query_one("#indexing-status", Label)
            status.update(text)
        except Exception:
            pass

    @on(Input.Changed, "#search-input")
    def on_search_changed(self, event: Input.Changed) -> None:
        """Handle search input changes with debounce."""
        query = event.value.strip()
        self.current_query = query

        # Cancel previous debounce timer
        if self._debounce_timer:
            self._debounce_timer.stop()
            self._debounce_timer = None

        if not query:
            self._clear_results()
            self._update_status("Type to search markdown notes.")
            return

        # Debounce: wait 300ms before searching
        self._debounce_timer = self.set_timer(
            0.3, lambda: self._do_search(query)
        )

    def _do_search(self, query: str) -> None:
        """Execute the search (called after debounce)."""
        if not self.indexer:
            return

        self._update_status(f"Searching for '{query}'...")

        results = self.indexer.search(query)
        self.current_results = results

        # Update results list
        results_list = self.query_one("#results-list", ListView)
        results_list.clear()

        for i, result in enumerate(results):
            item = ResultItem(result, i)
            results_list.append(item)

        # Update count
        count_label = self.query_one("#results-count", Label)
        if results:
            count_label.update(f" {len(results)} results found")
        else:
            count_label.update(" No results")

        self._update_status(
            f"{len(results)} results for '{query}'"
        )

        # Clear preview
        preview = self.query_one("#preview-content", PreviewPane)
        preview.show_file("", query)

        # Auto-select first result
        if results:
            self._selected_index = 0
            self._show_preview(0)

    def _clear_results(self) -> None:
        """Clear all results and preview."""
        self.current_results = []
        results_list = self.query_one("#results-list", ListView)
        results_list.clear()
        count_label = self.query_one("#results-count", Label)
        count_label.update(" No results")
        preview = self.query_one("#preview-content", PreviewPane)
        preview.show_file("", "")

    @on(ListView.Selected, "#results-list")
    def on_result_selected(self, event: ListView.Selected) -> None:
        """Handle result selection — show preview."""
        if isinstance(event.item, ResultItem):
            self._show_preview(event.item.result_index)

    @on(ListView.Highlighted, "#results-list")
    def on_result_highlighted(self, event: ListView.Highlighted) -> None:
        """Handle result highlighting (arrow keys)."""
        if isinstance(event.item, ResultItem):
            self._selected_index = event.item.result_index
            self._show_preview(event.item.result_index)

    def _show_preview(self, index: int) -> None:
        """Show the preview for a result."""
        if not self.indexer or index < 0 or index >= len(self.current_results):
            return

        result = self.current_results[index]
        content = self.indexer.get_content(result.path)
        preview = self.query_one("#preview-content", PreviewPane)
        preview.show_file(content, self.current_query)

    def action_open_file(self) -> None:
        """Open the selected file in the editor."""
        if not self.indexer:
            return

        # Get the currently highlighted item
        results_list = self.query_one("#results-list", ListView)
        highlighted = results_list.highlighted_child
        if isinstance(highlighted, ResultItem):
            full_path = self.root_path / highlighted.result.path
            open_file_in_editor(full_path)
            self._update_status(
                f"Opened: {highlighted.result.path}"
            )

    def action_reindex(self) -> None:
        """Force a full re-index."""
        self._update_status("Re-indexing...")
        self.run_indexing()

    def on_unmount(self) -> None:
        """Clean up on exit."""
        if self._debounce_timer:
            self._debounce_timer.stop()
        if self.indexer:
            try:
                self.indexer.close()
            except Exception:
                pass
