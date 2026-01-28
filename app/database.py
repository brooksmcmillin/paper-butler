"""SQLite database for paper metadata and full-text search."""

import os
import sqlite3
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional

DB_PATH = Path(os.environ.get("DATA_DIR", "/data")) / "papers.db"


@dataclass
class Paper:
    """Represents a paper in the database."""

    id: int
    title: str
    author: str
    filename: str
    filepath: str
    text_snippet: str
    modified: float


class PaperDB:
    """Database interface for paper storage and search."""

    def __init__(self):
        DB_PATH.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(DB_PATH, check_same_thread=False)
        self._init_schema()

    def _init_schema(self):
        """Initialize database schema with FTS5 for full-text search."""
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS papers (
                id INTEGER PRIMARY KEY,
                title TEXT,
                author TEXT,
                filename TEXT UNIQUE,
                filepath TEXT,
                text_snippet TEXT,
                modified REAL
            )
        """)
        self.conn.execute("""
            CREATE VIRTUAL TABLE IF NOT EXISTS papers_fts
            USING fts5(title, author, text_snippet, content=papers, content_rowid=id)
        """)
        self.conn.commit()

    def upsert(self, meta: dict):
        """Insert or update a paper record."""
        self.conn.execute(
            """
            INSERT INTO papers (title, author, filename, filepath, text_snippet, modified)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(filename) DO UPDATE SET
                title=excluded.title,
                author=excluded.author,
                filepath=excluded.filepath,
                text_snippet=excluded.text_snippet,
                modified=excluded.modified
        """,
            (
                meta["title"],
                meta["author"],
                meta["filename"],
                meta["filepath"],
                meta["text_snippet"],
                meta["modified"],
            ),
        )
        self.conn.commit()
        # Update FTS index
        self.conn.execute("INSERT INTO papers_fts(papers_fts) VALUES('rebuild')")
        self.conn.commit()

    def search(self, query: str) -> List[Paper]:
        """Search papers using full-text search."""
        cursor = self.conn.execute(
            """
            SELECT p.* FROM papers p
            JOIN papers_fts fts ON p.id = fts.rowid
            WHERE papers_fts MATCH ?
            ORDER BY rank
            LIMIT 100
        """,
            (query,),
        )
        return [Paper(*row) for row in cursor.fetchall()]

    def list_recent(self, limit: int = 50) -> List[Paper]:
        """List most recently modified papers."""
        cursor = self.conn.execute(
            """
            SELECT * FROM papers ORDER BY modified DESC LIMIT ?
        """,
            (limit,),
        )
        return [Paper(*row) for row in cursor.fetchall()]

    def get(self, paper_id: int) -> Optional[Paper]:
        """Get a single paper by ID."""
        cursor = self.conn.execute("SELECT * FROM papers WHERE id = ?", (paper_id,))
        row = cursor.fetchone()
        return Paper(*row) if row else None


_db: Optional[PaperDB] = None


def get_db() -> PaperDB:
    """Get or create the database singleton."""
    global _db
    if _db is None:
        _db = PaperDB()
    return _db
