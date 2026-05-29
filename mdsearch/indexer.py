from __future__ import annotations

import os
import re
import sqlite3
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class IndexStats:
    added: int = 0
    updated: int = 0
    deleted: int = 0
    unchanged: int = 0

    @property
    def total(self) -> int:
        return self.added + self.updated + self.unchanged


class Indexer:
    def __init__(self, notes_root: Path) -> None:
        self.notes_root = notes_root
        self.db_path = notes_root / ".mdsearch.db"
        self.conn = sqlite3.connect(str(self.db_path))
        self.conn.execute("PRAGMA journal_mode=WAL")
        self._ensure_schema()

    def _ensure_schema(self) -> None:
        self.conn.executescript("""
            CREATE TABLE IF NOT EXISTS file_meta (
                path  TEXT PRIMARY KEY,
                mtime REAL NOT NULL,
                size  INTEGER NOT NULL
            );
            CREATE VIRTUAL TABLE IF NOT EXISTS notes_fts USING fts5(
                title,
                content,
                path UNINDEXED,
                tokenize='unicode61'
            );
        """)

    def build_index(self, force: bool = False) -> IndexStats:
        if force:
            self.conn.executescript("""
                DROP TABLE IF EXISTS file_meta;
                DROP TABLE IF EXISTS notes_fts;
            """)
            self._ensure_schema()

        disk_files = self._scan_files()
        db_files = {
            row[0]: (row[1], row[2])
            for row in self.conn.execute(
                "SELECT path, mtime, size FROM file_meta"
            ).fetchall()
        }

        stats = IndexStats()
        disk_paths = set(disk_files.keys())
        db_paths = set(db_files.keys())

        to_add = disk_paths - db_paths
        to_delete = db_paths - disk_paths
        to_check = disk_paths & db_paths

        with self.conn:
            for rel in to_delete:
                self._delete_file(rel)
                stats.deleted += 1

            for rel in to_add:
                st = disk_files[rel]
                self._add_file(rel, st.st_mtime, st.st_size)
                stats.added += 1

            for rel in to_check:
                st = disk_files[rel]
                old_mtime, old_size = db_files[rel]
                if st.st_mtime != old_mtime or st.st_size != old_size:
                    self._update_file(rel, st.st_mtime, st.st_size)
                    stats.updated += 1
                else:
                    stats.unchanged += 1

        return stats

    def _scan_files(self) -> dict[str, os.stat_result]:
        result: dict[str, os.stat_result] = {}
        for entry in self._walk(self.notes_root):
            if entry.name.lower().endswith(".md"):
                rel = os.path.relpath(entry.path, self.notes_root).replace(
                    "\\", "/"
                )
                try:
                    result[rel] = entry.stat()
                except OSError:
                    pass
        return result

    def _walk(self, root: Path):
        try:
            entries = list(os.scandir(root))
        except OSError:
            return
        for entry in entries:
            if entry.name.startswith("."):
                continue
            if entry.is_dir(follow_symlinks=False):
                yield from self._walk(Path(entry.path))
            elif entry.is_file(follow_symlinks=False):
                yield entry

    def _read_file(self, rel_path: str) -> tuple[str, str]:
        full = self.notes_root / rel_path
        try:
            content = full.read_text(encoding="utf-8", errors="replace")
        except OSError:
            content = ""
        title = self._extract_title(content, rel_path)
        return title, content

    @staticmethod
    def _extract_title(content: str, rel_path: str) -> str:
        for line in content.splitlines()[:20]:
            m = re.match(r"^#\s+(.+)", line)
            if m:
                return m.group(1).strip()
        return Path(rel_path).stem

    def _add_file(self, rel: str, mtime: float, size: int) -> None:
        title, content = self._read_file(rel)
        self.conn.execute(
            "INSERT INTO file_meta (path, mtime, size) VALUES (?, ?, ?)",
            (rel, mtime, size),
        )
        self.conn.execute(
            "INSERT INTO notes_fts (title, content, path) VALUES (?, ?, ?)",
            (title, content, rel),
        )

    def _update_file(self, rel: str, mtime: float, size: int) -> None:
        self._delete_file(rel)
        self._add_file(rel, mtime, size)

    def _delete_file(self, rel: str) -> None:
        self.conn.execute("DELETE FROM file_meta WHERE path = ?", (rel,))
        self.conn.execute("DELETE FROM notes_fts WHERE path = ?", (rel,))

    def close(self) -> None:
        self.conn.close()
