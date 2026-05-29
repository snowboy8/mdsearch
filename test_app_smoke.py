"""Smoke test: verify the TUI app works end-to-end through textual's pilot."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent / "src"))

from mdsearch.db import init_db, scan_and_index
from mdsearch.app import MDSearchApp


@pytest.fixture(scope="module")
def sample_dir():
    """Prepare sample-notes directory with a fresh index."""
    d = Path(__file__).parent / "sample-notes"
    db_path = d / ".mdsearch.db"
    if db_path.exists():
        db_path.unlink()
    conn = init_db(d)
    scan_and_index(d, conn)
    conn.close()
    return d


@pytest.mark.asyncio
async def test_app_smoke(sample_dir):
    """Verify the TUI app boots, renders, and responds to search input."""
    conn = init_db(sample_dir)

    try:
        app = MDSearchApp(sample_dir, conn)

        async with app.run_test() as pilot:
            # App should boot and have the search bar focused
            search_bar = app.query_one("#search-bar")
            assert search_bar is not None
            print(f"✓ App booted; search bar id: {search_bar.id}")

            # Results list should exist (empty until we type)
            results_list = app.query_one("#results-list")
            assert results_list is not None
            print("✓ Results list rendered")

            # Preview pane should exist
            preview = app.query_one("#preview")
            assert preview is not None
            print("✓ Preview pane rendered")

            # Type a search query
            search_bar.value = "Python"
            await pilot.pause()
            # The app uses set_timer() for debouncing; in headless tests
            # textual's internal clock doesn't advance with pilot.pause,
            # so we manually trigger the search.
            app._run_search()
            await pilot.pause()
            print(f"✓ Typed 'Python'; query dispatched")

            # Results should populate
            assert len(app.current_results) >= 1, (
                f"Expected >=1 results for 'Python', got {len(app.current_results)}; "
                f"current_query={app._current_query!r}"
            )
            print(f"✓ Got {len(app.current_results)} result(s) for 'Python'")

            # First result should be the Python notes file
            first = app.current_results[0]
            assert "README" in str(first.file_path).upper() or "python" in str(
                first.file_path
            ).lower()
            print(f"✓ First result: {first.file_path}")

            # Navigation should work
            app.action_cursor_down()
            app.action_cursor_up()
            print("✓ j/k navigation works")

            # Empty query should clear results
            search_bar.value = ""
            await pilot.pause()
            assert len(app.current_results) == 0
            print("✓ Empty query clears results")

            # Chinese search should work
            search_bar.value = "意大利"
            await pilot.pause()
            app._run_search()
            await pilot.pause()
            assert len(app.current_results) >= 1, (
                f"Expected >=1 results for '意大利', got {len(app.current_results)}"
            )
            assert "carbonara" in str(app.current_results[0].file_path).lower()
            print(f"✓ Chinese search works: {app.current_results[0].file_path}")

            # Preview should render without crashing
            rendered_preview = app.query_one("#preview")
            assert rendered_preview is not None
            print("✓ Preview rendered for selected result")

    finally:
        conn.close()


if __name__ == "__main__":
    sys.exit(pytest.main([__file__, "-xvs", "-W", "ignore::DeprecationWarning"]))
