"""Database operations for mdsearch using SQLite FTS5."""

import re
import hashlib
import sqlite3
from pathlib import Path
from typing import Optional
from dataclasses import dataclass


@dataclass
class SearchResult:
    """Represents a search result."""

    file_path: Path
    title: str
    snippet: str
    content: str


def init_db(notes_path: Path) -> sqlite3.Connection:
    """Initialize the SQLite database with FTS5 index.

    Args:
        notes_path: Path to the notes directory.

    Returns:
        Database connection.
    """
    db_path = notes_path / ".mdsearch.db"
    conn = sqlite3.connect(str(db_path))

    # Enable foreign keys
    conn.execute("PRAGMA foreign_keys = ON")

    # Create tables
    conn.execute("""
        CREATE TABLE IF NOT EXISTS files (
            id INTEGER PRIMARY KEY,
            path TEXT UNIQUE NOT NULL,
            mtime REAL,
            content_hash TEXT
        )
    """)

    # Create FTS5 virtual table for full-text search
    # Use unicode61 tokenizer for better CJK support
    try:
        conn.execute("""
            CREATE VIRTUAL TABLE IF NOT EXISTS contents_fts USING fts5(
                path UNINDEXED,
                content,
                tokenize='unicode61'
            )
        """)
    except sqlite3.OperationalError:
        # FTS5 might not be available, fall back to basic search
        conn.execute("""
            CREATE TABLE IF NOT EXISTS contents_fts (
                path TEXT,
                content TEXT
            )
        """)
        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_contents_path ON contents_fts(path)
        """)

    conn.commit()
    return conn


def scan_and_index(notes_path: Path, conn: sqlite3.Connection) -> dict:
    """Scan and index all markdown files in the directory.

    Args:
        notes_path: Root directory to scan.
        conn: Database connection.

    Returns:
        Dictionary with indexing statistics.
    """
    indexed = 0
    total = 0

    # Find all markdown files
    for md_file in notes_path.rglob("*.md"):
        # Skip the database file itself
        if md_file.name.startswith("."):
            continue

        total += 1
        rel_path = str(md_file.relative_to(notes_path))

        # Check if file needs reindexing
        mtime = md_file.stat().st_mtime
        content = md_file.read_text(encoding="utf-8")
        content_hash = hashlib.md5(content.encode()).hexdigest()

        # Check if file exists in database
        cursor = conn.execute(
            "SELECT mtime, content_hash FROM files WHERE path = ?",
            (rel_path,)
        )
        row = cursor.fetchone()

        if row and row[0] == mtime and row[1] == content_hash:
            # File hasn't changed, skip
            continue

        # Update or insert file record
        if row:
            conn.execute(
                "UPDATE files SET mtime = ?, content_hash = ? WHERE path = ?",
                (mtime, content_hash, rel_path)
            )
        else:
            conn.execute(
                "INSERT INTO files (path, mtime, content_hash) VALUES (?, ?, ?)",
                (rel_path, mtime, content_hash)
            )

        # Update FTS index
        conn.execute("DELETE FROM contents_fts WHERE path = ?", (rel_path,))
        conn.execute(
            "INSERT INTO contents_fts (path, content) VALUES (?, ?)",
            (rel_path, content)
        )

        indexed += 1

    conn.commit()
    return {"indexed": indexed, "total": total}


def build_fts_query(query: str) -> Optional[str]:
    """Build a safe FTS5 query from user input.

    Args:
        query: Raw search query.

    Returns:
        FTS5 query string, or None if query is empty.
    """
    # Extract alphanumeric words (including CJK characters)
    tokens = re.findall(r"[\w一-鿿]+", query.lower())
    if not tokens:
        return None

    # Add prefix matching (*) to last token for autocomplete feel
    # For earlier tokens, use exact match for better precision
    fts_tokens = []
    for i, token in enumerate(tokens):
        if i == len(tokens) - 1:
            # Last token: prefix match
            fts_tokens.append(f'"{token}"*')
        else:
            # Earlier tokens: exact match
            fts_tokens.append(f'"{token}"')

    return " ".join(fts_tokens)


def search_fts(conn: sqlite3.Connection, query: str) -> list[SearchResult]:
    """Search the FTS5 index.

    Args:
        conn: Database connection.
        query: Search query.

    Returns:
        List of search results.
    """
    fts_query = build_fts_query(query)
    if not fts_query:
        return []

    try:
        cursor = conn.execute("""
            SELECT path, content, snippet(contents_fts, 1, '**', '**', '...', 64)
            FROM contents_fts
            WHERE contents_fts MATCH ?
            ORDER BY rank
            LIMIT 50
        """, (fts_query,))

        results = []
        for row in cursor:
            path, content, snippet = row
            title = Path(path).stem.replace("-", " ").replace("_", " ").title()

            results.append(
                SearchResult(
                    file_path=Path(path),
                    title=title,
                    snippet=snippet or "",
                    content=content or "",
                )
            )

        return results

    except sqlite3.OperationalError:
        # FTS query failed, return empty results
        return []


def get_file_content(conn: sqlite3.Connection, file_path: str) -> Optional[str]:
    """Get the content of a specific file from the database.

    Args:
        conn: Database connection.
        file_path: Relative path to the file.

    Returns:
        File content as string, or None if not found.
    """
    cursor = conn.execute(
        "SELECT content FROM contents_fts WHERE path = ?",
        (file_path,)
    )
    row = cursor.fetchone()
    return row[0] if row else None
