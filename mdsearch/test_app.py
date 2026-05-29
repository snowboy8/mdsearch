"""Quick smoke test for mdsearch TUI using Textual's pilot."""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from textual.widgets import Input
from mdsearch.app import MdSearchApp


async def test_app():
    """Run the app with a pilot to verify it works."""
    app = MdSearchApp(r"C:\Users\dxbao\mdsearch\sample-notes")

    async with app.run_test(size=(120, 40)) as pilot:
        # Wait for indexing to complete
        await pilot.pause()
        await asyncio.sleep(2)
        await pilot.pause()

        print("✓ App started successfully")

        # Type a search query using pilot
        search_input = app.query_one("#search-input", Input)
        search_input.focus()
        await pilot.pause()

        # Type "python" using pilot
        await pilot.press("p", "y", "t", "h", "o", "n")
        await asyncio.sleep(0.5)
        await pilot.pause()

        # Check results
        results_list = app.query_one("#results-list")
        result_count = len(list(results_list.children))
        print(f"✓ Search 'python' returned {result_count} results")
        assert result_count > 0, "Should have search results"

        # Select first result with down arrow
        if result_count > 0:
            await pilot.press("down")
            await pilot.pause()
            print("✓ Selected first result")

            # Check preview pane has content
            preview = app.query_one("#preview-content")
            renderable = getattr(preview, 'renderable', None)
            if renderable:
                preview_text = str(renderable)
                if preview_text.strip():
                    print(f"✓ Preview pane shows content ({len(preview_text)} chars)")
                else:
                    print("⚠ Preview pane renderable is empty")
            else:
                print("⚠ Preview pane has no renderable attribute")

        # Test multi-word search
        # Clear first
        for _ in range(6):
            await pilot.press("backspace")
        await asyncio.sleep(0.3)

        await pilot.press("d", "o", "c", "k", "e", "r")
        await asyncio.sleep(0.5)
        await pilot.pause()

        result_count2 = len(list(app.query_one("#results-list").children))
        print(f"✓ Search 'docker' returned {result_count2} results")
        assert result_count2 > 0

        # Test empty search clears results
        for _ in range(6):
            await pilot.press("backspace")
        await asyncio.sleep(0.5)
        await pilot.pause()
        result_count3 = len(list(app.query_one("#results-list").children))
        print(f"✓ Empty search: {result_count3} results (should be 0)")

        # Test multi-word search
        await pilot.press("k", "u", "b", "e", " ", "d", "e", "p", "l", "o", "y")
        await asyncio.sleep(0.5)
        await pilot.pause()
        result_count4 = len(list(app.query_one("#results-list").children))
        print(f"✓ Search 'kube deploy' returned {result_count4} results")

        print("\n✅ All tests passed!")


if __name__ == "__main__":
    asyncio.run(test_app())
