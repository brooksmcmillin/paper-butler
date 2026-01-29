"""Paper Browser Service - FastAPI application."""

import os
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.templating import Jinja2Templates

from database import get_db
from indexer import index_directory
from remarkable import RemarkableError, send_to_remarkable

app = FastAPI(
    title="Paper Browser",
    description="Browse and search your Paperlib PDF collection",
    version="0.1.0",
)

templates = Jinja2Templates(directory="templates")

PAPERS_DIR = Path(os.environ.get("PAPERS_DIR", "/papers"))


@app.get("/", response_class=HTMLResponse)
async def index(request: Request, q: str | None = None):
    """Main page - list or search papers."""
    db = get_db()
    if q:
        papers = db.search(q)
    else:
        papers = db.list_recent(limit=50)
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "papers": papers,
            "query": q,
        },
    )


@app.get("/papers/{paper_id}/view")
async def view_paper(paper_id: int):
    """View a PDF file in the browser."""
    db = get_db()
    paper = db.get(paper_id)
    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")

    filepath = Path(paper.filepath)
    if not filepath.exists():
        raise HTTPException(status_code=404, detail="PDF file not found on disk")

    return FileResponse(filepath, media_type="application/pdf", filename=paper.filename)


@app.post("/papers/{paper_id}/remarkable")
async def send_paper_to_remarkable(paper_id: int):
    """Send a paper to Remarkable device."""
    db = get_db()
    paper = db.get(paper_id)
    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")

    try:
        result = send_to_remarkable(paper.filepath, title=paper.title)
        return {"status": "sent", "paper": paper.title, "message": result["message"]}
    except RemarkableError as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/reindex")
async def reindex():
    """Rescan the papers directory and update the index."""
    if not PAPERS_DIR.exists():
        raise HTTPException(
            status_code=500,
            detail=f"Papers directory not found: {PAPERS_DIR}. "
            "Make sure to mount your Paperlib folder.",
        )

    count = index_directory(PAPERS_DIR)
    return {"indexed": count, "directory": str(PAPERS_DIR)}


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy"}
