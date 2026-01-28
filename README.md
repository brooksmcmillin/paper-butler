# Paper Butler

A lightweight FastAPI service to browse, search, and send Paperlib PDFs to Remarkable.

## Features

- **Full-text search** - SQLite FTS5 indexes paper titles, authors, and first-page text
- **PDF viewing** - View papers directly in your browser
- **Send to Remarkable** - One-click transfer to your Remarkable tablet
- **Auto-indexing** - Extracts metadata from PDFs using PyMuPDF
- **Simple UI** - HTMX-powered interface, no JavaScript framework required
- **Docker-ready** - Single container deployment

## Architecture

```
┌──────────────┐     ┌──────────────────────────────┐
│   Paperlib   │────▶│  Shared PDF Folder           │
│  (Desktop)   │     │  /papers/                    │
└──────────────┘     └──────────────┬───────────────┘
                                    │
                     ┌──────────────▼───────────────┐
                     │  Paper Butler Service        │
                     │  (FastAPI + SQLite)          │
                     │                              │
                     │  GET  /           - browse   │
                     │  GET  /papers/:id - view     │
                     │  POST /papers/:id/remarkable │
                     └──────────────┬───────────────┘
                                    │
                     ┌──────────────▼───────────────┐
                     │  send-to-remarkable.sh       │
                     └──────────────────────────────┘
```

## Quick Start

### 1. Configure your PDF folder

Edit `docker-compose.yml` to mount your Paperlib PDF directory:

```yaml
volumes:
  - /path/to/your/papers:/papers:ro  # Change this path
```

### 2. Configure Remarkable upload

Edit `scripts/send-to-remarkable.sh` with your upload tool:

```bash
# Example using rmapi
rmapi put "$PDF_PATH"

# Or remarkable-cloud-upload
remarkable-cloud-upload "$PDF_PATH"
```

### 3. Run

```bash
docker-compose up --build
```

### 4. Index your papers

Visit `http://localhost:8080` and click **Reindex Papers**, or:

```bash
curl -X POST http://localhost:8080/reindex
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Web UI - browse and search papers |
| `GET` | `/papers/{id}/view` | View PDF in browser |
| `POST` | `/papers/{id}/remarkable` | Send PDF to Remarkable |
| `POST` | `/reindex` | Rescan PDF folder and update index |
| `GET` | `/health` | Health check |

## Development

### Run locally (without Docker)

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
export PAPERS_DIR=/path/to/your/papers
export DATABASE_PATH=./data/papers.db
export REMARKABLE_SCRIPT=./scripts/send-to-remarkable.sh

# Run
cd app
uvicorn main:app --reload --port 8080
```

### Project Structure

```
paper-butler/
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── app/
│   ├── main.py           # FastAPI application
│   ├── database.py       # SQLite models with FTS5
│   ├── indexer.py        # PDF metadata extraction
│   ├── remarkable.py     # Remarkable integration
│   └── templates/
│       └── index.html    # Web UI
├── data/
│   └── papers.db         # SQLite database (generated)
└── scripts/
    └── send-to-remarkable.sh
```

## Configuration

Environment variables:

| Variable | Default | Description |
|----------|---------|-------------|
| `PAPERS_DIR` | `/papers` | Path to PDF folder |
| `DATABASE_PATH` | `/data/papers.db` | SQLite database location |
| `REMARKABLE_SCRIPT` | `/scripts/send-to-remarkable.sh` | Upload script path |

## License

MIT
