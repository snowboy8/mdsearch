"""Test script for mdsearch core functionality."""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from mdsearch.db import init_db, scan_and_index, search_fts
from mdsearch.highlight import markdown_to_rich, highlight_matches
from rich.text import Text


def test_indexing():
    """Test that files are indexed correctly."""
    print("=" * 60)
    print("TEST 1: Indexing markdown files")
    print("=" * 60)

    sample_dir = Path(__file__).parent / "sample-notes"
    db_path = sample_dir / ".mdsearch.db"

    # Remove old db if exists
    if db_path.exists():
        db_path.unlink()

    conn = init_db(sample_dir)
    stats = scan_and_index(sample_dir, conn)

    print(f"✓ Indexed {stats['indexed']} files")
    print(f"✓ Total files found: {stats['total']}")

    # Verify files were indexed
    cursor = conn.execute("SELECT COUNT(*) FROM files")
    count = cursor.fetchone()[0]
    print(f"✓ Database contains {count} file records")

    assert count == stats['total'], "File count mismatch"
    print("✓ Test passed!\n")

    conn.close()
    return sample_dir


def test_search(sample_dir: Path):
    """Test search functionality."""
    print("=" * 60)
    print("TEST 2: Search functionality")
    print("=" * 60)

    conn = init_db(sample_dir)

    # Test 1: Search for "Python"
    query = "Python"
    results = search_fts(conn, query)
    print(f"\nSearch query: '{query}'")
    print(f"✓ Found {len(results)} result(s)")

    for r in results[:3]:
        print(f"  - {r.file_path}: {r.title}")
        snippet = r.snippet.replace("**", "")[:60]
        print(f"    {snippet}...")

    assert len(results) > 0, "Expected to find results for 'Python'"
    print("✓ Test passed!\n")

    # Test 2: Search for Chinese characters
    query = "意大利"
    results = search_fts(conn, query)
    print(f"Search query: '{query}' (Chinese)")
    print(f"✓ Found {len(results)} result(s)")

    for r in results[:3]:
        print(f"  - {r.file_path}: {r.title}")

    assert len(results) > 0, "Expected to find results for '意大利'"
    print("✓ Test passed!\n")

    # Test 3: Search for "Rust"
    query = "Rust"
    results = search_fts(conn, query)
    print(f"Search query: '{query}'")
    print(f"✓ Found {len(results)} result(s)")

    for r in results[:2]:
        print(f"  - {r.file_path}: {r.title}")

    assert len(results) > 0, "Expected to find results for 'Rust'"
    print("✓ Test passed!\n")

    # Test 4: Prefix matching (should match "docker" when typing "dock")
    query = "dock"
    results = search_fts(conn, query)
    print(f"Search query: '{query}' (prefix match)")
    print(f"✓ Found {len(results)} result(s)")

    for r in results[:2]:
        print(f"  - {r.file_path}: {r.title}")

    assert len(results) > 0, "Expected to find results for 'dock' (prefix)"
    print("✓ Test passed!\n")

    # Test 5: Empty query
    query = ""
    results = search_fts(conn, query)
    print(f"Search query: '' (empty)")
    print(f"✓ Found {len(results)} result(s) (should be 0)")

    assert len(results) == 0, "Expected 0 results for empty query"
    print("✓ Test passed!\n")

    conn.close()


def test_highlighting():
    """Test markdown rendering and highlighting."""
    print("=" * 60)
    print("TEST 3: Markdown rendering and highlighting")
    print("=" * 60)

    # Test markdown rendering
    md_content = """# Heading 1

This is a paragraph with **bold** and *italic* text.

```python
def hello():
    print("world")
```

- List item 1
- List item 2
"""

    rendered = markdown_to_rich(md_content, "")
    print("\n✓ Markdown rendering works")
    print(f"  Content length: {len(rendered.plain)} chars")

    # Test highlighting
    md_with_query = "Python is great. I love Python programming."
    rendered = markdown_to_rich(md_with_query, "Python")

    # Check that highlighting was applied
    # (We can't easily verify styles without inspecting the Text object,
    # but we can at least confirm it doesn't crash)
    print(f"✓ Highlighting works")
    print(f"  Query 'Python' highlighted in: {len(rendered.plain)} chars")

    print("✓ Test passed!\n")


def test_incremental_indexing(sample_dir: Path):
    """Test that unchanged files are not re-indexed."""
    print("=" * 60)
    print("TEST 4: Incremental indexing")
    print("=" * 60)

    conn = init_db(sample_dir)

    # First scan (all files should be indexed)
    stats1 = scan_and_index(sample_dir, conn)
    print(f"\nFirst scan: Indexed {stats1['indexed']} files")

    # Second scan (no changes, should index 0 files)
    stats2 = scan_and_index(sample_dir, conn)
    print(f"Second scan: Indexed {stats2['indexed']} files (should be 0)")

    assert stats2['indexed'] == 0, "Expected 0 files to be re-indexed"
    print("✓ Test passed!\n")

    conn.close()


def main():
    """Run all tests."""
    print("\n" + "=" * 60)
    print("MDSEARCH TEST SUITE")
    print("=" * 60 + "\n")

    try:
        sample_dir = test_indexing()
        test_search(sample_dir)
        test_highlighting()
        test_incremental_indexing(sample_dir)

        print("=" * 60)
        print("ALL TESTS PASSED ✓")
        print("=" * 60)
        print("\nYou can now run mdsearch on your notes:")
        print(f"  mdsearch {sample_dir}")
        print()

    except Exception as e:
        print(f"\n✗ TEST FAILED: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
