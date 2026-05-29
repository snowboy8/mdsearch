"""SQLite FTS5-backed index for markdown files."""

import sqlite3
from pathlib import Path

_SCHEMA = """
CREATE TABLE IF NOT EXISTS files (
    path TEXT PRIMARY KEY,
    mtime REAL NOT NULL
);
CREATE VIRTUAL TABLE IF NOT EXISTS fts USING fts5(
    path,
    content,
    tokenize='porter unicode61'
);
"""


class Index:
    def __init__(self, db_path: Path):
        self.conn = sqlite3.connect(str(db_path), check_same_thread=False)
        self.conn.execute("PRAGMA journal_mode=WAL")
        self.conn.executescript(_SCHEMA)

    def rebuild(self, root: Path) -> None:
        """Full re-index: remove stale entries, upsert changed files."""
        root = root.resolve()
        cur = self.conn.execute("SELECT path, mtime FROM files")
        indexed = {row[0]: row[1] for row in cur.fetchall()}

        disk: dict[str, float] = {}
        for p in root.rglob("*.md"):
            rp = str(p.relative_to(root))
            disk[rp] = p.stat().st_mtime

        # Delete removed files from both tables
        stale = set(indexed) - set(disk)
        for s in stale:
            self.conn.execute("DELETE FROM fts WHERE path = ?", (s,))
            self.conn.execute("DELETE FROM files WHERE path = ?", (s,))

        # Upsert new/changed files
        for rp, mtime in disk.items():
            if rp not in indexed or indexed[rp] < mtime:
                full = root / rp
                content = full.read_text(encoding="utf-8", errors="replace")
                # Remove old FTS entry if exists
                self.conn.execute("DELETE FROM fts WHERE path = ?", (rp,))
                self.conn.execute(
                    "INSERT OR REPLACE INTO files (path, mtime) VALUES (?, ?)",
                    (rp, mtime),
                )
                self.conn.execute(
                    "INSERT INTO fts (path, content) VALUES (?, ?)",
                    (rp, content),
                )

        self.conn.commit()

    def search(self, query: str, limit: int = 200) -> list[tuple[str, str]]:
        """Return [(relative_path, snippet), ...] matching *query*."""
        if not query.strip():
            return []
        safe = query.replace('"', '""')
        fts_query = f'"{safe}"'
        try:
            cur = self.conn.execute(
                """
                SELECT path, snippet(fts, 1, '>>>', '<<<', '...', 32) AS snippet
                FROM fts
                WHERE fts MATCH ?
                ORDER BY rank
                LIMIT ?
                """,
                (fts_query, limit),
            )
            return cur.fetchall()
        except sqlite3.OperationalError:
            # Bad FTS query syntax — fall back to LIKE
            like = f"%{query}%"
            cur = self.conn.execute(
                "SELECT path, '' FROM fts WHERE content LIKE ? LIMIT ?",
                (like, limit),
            )
            return cur.fetchall()

    def read_content(self, rel_path: str, root: Path) -> str | None:
        full = root.resolve() / rel_path
        try:
            return full.read_text(encoding="utf-8", errors="replace")
        except FileNotFoundError:
            return None

    def close(self) -> None:
        self.conn.close()
