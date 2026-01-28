"""PDF metadata extraction and indexing."""

from pathlib import Path

import fitz  # PyMuPDF

from database import get_db


def extract_metadata(pdf_path: Path) -> dict:
    """Extract title, authors, and text snippet from a PDF file."""
    try:
        doc = fitz.open(pdf_path)
        meta = doc.metadata

        # Try to get title from metadata, fall back to filename
        title = meta.get("title") or pdf_path.stem
        author = meta.get("author") or "Unknown"

        # Extract first page text for search indexing
        first_page_text = ""
        if doc.page_count > 0:
            first_page_text = doc[0].get_text()[:2000]

        doc.close()

        return {
            "title": title,
            "author": author,
            "filename": pdf_path.name,
            "filepath": str(pdf_path),
            "text_snippet": first_page_text,
            "modified": pdf_path.stat().st_mtime,
        }
    except Exception:
        # Fallback for corrupted or unreadable PDFs
        return {
            "title": pdf_path.stem,
            "author": "Unknown",
            "filename": pdf_path.name,
            "filepath": str(pdf_path),
            "text_snippet": "",
            "modified": pdf_path.stat().st_mtime,
        }


def index_directory(papers_dir: Path) -> int:
    """Index all PDFs in a directory recursively."""
    db = get_db()
    count = 0

    for pdf_path in papers_dir.rglob("*.pdf"):
        meta = extract_metadata(pdf_path)
        db.upsert(meta)
        count += 1

    return count
