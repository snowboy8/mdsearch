from __future__ import annotations

import re
import sqlite3
from dataclasses import dataclass
from pathlib import Path


@dataclass
class SearchResult:
    path: str
    title: str
    snippet: str
    rank: float


class Searcher:
    def __init__(self, db_path: Path) -> None:
        self.conn = sqlite3.connect(str(db_path), check_same_thread=False)
        self.conn.row_factory = sqlite3.Row

    def search(self, query: str, limit: int = 50) -> list[SearchResult]:
        query = query.strip()
        if not query:
            return []
        fts_query = self._prepare_query(query)
        if not fts_query:
            return []
        try:
            rows = self.conn.execute(
                """
                SELECT
                    path,
                    title,
                    snippet(notes_fts, 1, '<<<', '>>>', '...', 32) AS snippet,
                    bm25(notes_fts, 5.0, 1.0) AS rank
                FROM notes_fts
                WHERE notes_fts MATCH ?
                ORDER BY rank
                LIMIT ?
                """,
                (fts_query, limit),
            ).fetchall()
        except sqlite3.OperationalError:
            return []
        return [
            SearchResult(
                path=row["path"],
                title=row["title"],
                snippet=row["snippet"],
                rank=row["rank"],
            )
            for row in rows
        ]

    def get_file_content(self, rel_path: str) -> str:
        row = self.conn.execute(
            "SELECT content FROM notes_fts WHERE path = ?", (rel_path,)
        ).fetchone()
        if row is None:
            return ""
        return row["content"]

    @staticmethod
    def _prepare_query(raw: str) -> str:
        tokens: list[str] = []
        for tok in raw.split():
            cleaned = re.sub(r'["\'\*\(\)\{\}\[\]^~:!@#$%&]', " ", tok).strip()
            if cleaned:
                tokens.append(f'"{cleaned}"')
        if not tokens:
            return ""
        tokens[-1] = tokens[-1] + " *"
        return " ".join(tokens)

    def close(self) -> None:
        self.conn.close()
