"""SQLite FTS5-based markdown note indexer."""

import hashlib
import os
import sqlite3
from dataclasses import dataclass
from pathlib import Path


@dataclass
class SearchResult:
    """A single search result."""
    path: str
    title: str
    snippet: str
    match_count: int
    score: float


class NoteIndexer:
    """Manages the FTS5 index of markdown files."""

    def __init__(self, root: str | Path):
        self.root = Path(root).resolve()
        if not self.root.is_dir():
            raise FileNotFoundError(f"Directory not found: {self.root}")

        # Database lives next to the notes root (in a hidden dir)
        db_dir = self.root / ".mdsearch"
        db_dir.mkdir(exist_ok=True)
        self.db_path = db_dir / "index.db"

        self.conn = sqlite3.connect(str(self.db_path), check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self._init_db()

    def _init_db(self) -> None:
        """Create tables if they don't exist."""
        self.conn.executescript("""
            CREATE TABLE IF NOT EXISTS file_meta (
                path TEXT PRIMARY KEY,
                mtime REAL NOT NULL,
                size INTEGER NOT NULL,
                title TEXT NOT NULL DEFAULT ''
            );

            CREATE VIRTUAL TABLE IF NOT EXISTS notes_fts USING fts5(
                path,
                title,
                content,
                tokenize='unicode61'
            );
        """)
        self.conn.commit()

    def scan_and_index(self, progress_callback=None) -> int:
        """Scan the root directory and index all .md files.

        Uses mtime to skip unchanged files (incremental indexing).
        Returns the number of files indexed.
        """
        # Collect all .md files
        md_files: list[Path] = []
        for dirpath, dirnames, filenames in os.walk(self.root):
            # Skip hidden directories and .mdsearch
            dirnames[:] = [
                d for d in dirnames
                if not d.startswith(".") and d != ".mdsearch"
            ]
            for fname in filenames:
                if fname.lower().endswith(".md"):
                    md_files.append(Path(dirpath) / fname)

        total = len(md_files)
        indexed = 0

        # Get existing files from DB
        existing = {}
        for row in self.conn.execute("SELECT path, mtime, size FROM file_meta"):
            existing[row["path"]] = (row["mtime"], row["size"])

        # Track which paths we've seen (to detect deletions)
        seen_paths = set()

        for i, fpath in enumerate(md_files):
            rel_path = str(fpath.relative_to(self.root))
            seen_paths.add(rel_path)

            stat = fpath.stat()
            current_mtime = stat.st_mtime
            current_size = stat.st_size

            # Skip if unchanged
            if rel_path in existing:
                old_mtime, old_size = existing[rel_path]
                if old_mtime == current_mtime and old_size == current_size:
                    continue

            # Read and index the file
            try:
                content = fpath.read_text(encoding="utf-8", errors="replace")
            except (OSError, IOError):
                continue

            title = self._extract_title(content, fpath.stem)

            # Update or insert
            if rel_path in existing:
                self.conn.execute(
                    "DELETE FROM notes_fts WHERE path = ?", (rel_path,)
                )
                self.conn.execute(
                    "UPDATE file_meta SET mtime = ?, size = ?, title = ? WHERE path = ?",
                    (current_mtime, current_size, title, rel_path),
                )
            else:
                self.conn.execute(
                    "INSERT INTO file_meta (path, mtime, size, title) VALUES (?, ?, ?, ?)",
                    (rel_path, current_mtime, current_size, title),
                )

            self.conn.execute(
                "INSERT INTO notes_fts (path, title, content) VALUES (?, ?, ?)",
                (rel_path, title, content),
            )
            indexed += 1

            if progress_callback:
                progress_callback(i + 1, total)

        # Remove deleted files from index
        deleted = set(existing.keys()) - seen_paths
        for del_path in deleted:
            self.conn.execute("DELETE FROM notes_fts WHERE path = ?", (del_path,))
            self.conn.execute("DELETE FROM file_meta WHERE path = ?", (del_path,))
            indexed += 1  # count deletions too

        self.conn.commit()
        return indexed

    def _extract_title(self, content: str, fallback: str) -> str:
        """Extract the first H1 heading as the title, or use filename."""
        for line in content.split("\n", 20):
            line = line.strip()
            if line.startswith("# "):
                return line[2:].strip()
            if line.startswith("## "):
                return line[3:].strip()
        return fallback

    def search(self, query: str, limit: int = 100) -> list[SearchResult]:
        """Search the index using FTS5.

        Returns results ranked by BM25 relevance.
        """
        query = query.strip()
        if not query:
            return []

        # Build FTS5 query - escape special chars and add wildcards
        fts_query = self._build_fts_query(query)
        if not fts_query:
            return []

        results = []
        try:
            cursor = self.conn.execute(
                """
                SELECT
                    f.path,
                    f.title,
                    snippet(notes_fts, 2, '<<B>>', '<</B>>', '...', 32) as snippet,
                    notes_fts.rank as score
                FROM notes_fts
                JOIN file_meta f ON f.path = notes_fts.path
                WHERE notes_fts MATCH ?
                ORDER BY notes_fts.rank
                LIMIT ?
                """,
                (fts_query, limit),
            )

            for row in cursor:
                snippet = row["snippet"]
                # Count match markers in snippet
                match_count = snippet.count("<<B>>") if snippet else 0
                # Clean up markers for display
                snippet = (
                    snippet.replace("<<B>>", "")
                    .replace("<</B>>", "")
                )
                results.append(SearchResult(
                    path=row["path"],
                    title=row["title"],
                    snippet=snippet or "",
                    match_count=max(match_count, 1),
                    score=row["score"],
                ))
        except sqlite3.OperationalError:
            # If FTS query is invalid, try a simpler approach
            try:
                # Fall back to prefix matching on individual words
                words = query.split()
                fts_safe = " OR ".join(
                    f'"{w}"' for w in words if w.strip()
                )
                if fts_safe:
                    cursor = self.conn.execute(
                        """
                        SELECT
                            f.path,
                            f.title,
                            snippet(notes_fts, 2, '<<B>>', '<</B>>', '...', 32) as snippet,
                            notes_fts.rank as score
                        FROM notes_fts
                        JOIN file_meta f ON f.path = notes_fts.path
                        WHERE notes_fts MATCH ?
                        ORDER BY notes_fts.rank
                        LIMIT ?
                        """,
                        (fts_safe, limit),
                    )
                    for row in cursor:
                        snippet = row["snippet"]
                        match_count = snippet.count("\x00BOLD\x00") if snippet else 0
                        snippet = (
                            snippet.replace("\x00BOLD\x00", "")
                            .replace("\x00/BOLD\x00", "")
                        )
                        results.append(SearchResult(
                            path=row["path"],
                            title=row["title"],
                            snippet=snippet or "",
                            match_count=max(match_count, 1),
                            score=row["score"],
                        ))
            except sqlite3.OperationalError:
                pass

        return results

    def _build_fts_query(self, query: str) -> str:
        """Build a valid FTS5 query string from user input.

        Uses prefix matching so partial words still find results.
        E.g. "pyth" matches "python", "kube" matches "kubernetes".
        """
        # Split into words, remove FTS special chars
        words = []
        for word in query.split():
            # Remove FTS5 special characters
            clean = "".join(
                c for c in word
                if c.isalnum() or c in ("_", "-")
            )
            if clean and len(clean) >= 2:
                # Use prefix matching: "word"* matches any token starting with "word"
                words.append(f'"{clean}"*')

        if not words:
            return ""

        # Use implicit AND between words
        return " ".join(words)

    def get_content(self, rel_path: str) -> str:
        """Read the full content of a file by its relative path."""
        full_path = self.root / rel_path
        try:
            return full_path.read_text(encoding="utf-8", errors="replace")
        except (OSError, IOError):
            return f"[Error reading file: {rel_path}]"

    def close(self) -> None:
        """Close the database connection."""
        self.conn.close()
