# TODO

## Features from Original Design

- [ ] **Watch mode** - Use `watchdog` to auto-reindex when new PDFs appear in the folder
- [ ] **Folder/tag filtering** - If Paperlib organizes into subfolders, reflect that hierarchy in the UI
- [ ] **Read Paperlib database directly** - Parse Paperlib's Realm database to import tags, notes, and collections
- [ ] **Abstract extraction** - Use an LLM to extract/summarize abstracts for better search results
- [ ] **Citation export** - Add BibTeX export button for papers

## Infrastructure

- [ ] **Add tests** - Unit tests for database, indexer, and API endpoints
- [ ] **CI/CD pipeline** - GitHub Actions for linting, testing, and Docker builds
- [ ] **Configurable port** - Allow setting the port via environment variable
- [ ] **Logging** - Structured logging with configurable log levels
- [ ] **Error handling** - More robust error handling and user-friendly error messages

## UI Enhancements

- [ ] **Pagination** - Add pagination for large paper collections
- [ ] **Sort options** - Sort by date, title, author
- [ ] **Dark mode** - Add dark mode toggle
- [ ] **Keyboard shortcuts** - Navigate and search with keyboard
- [ ] **PDF preview** - Thumbnail previews in the paper list
- [ ] **Reading progress** - Track which papers have been read/sent to Remarkable
- [ ] **Favorites/starred** - Mark papers as favorites

## Search Improvements

- [ ] **Advanced search** - Filter by author, date range, folder
- [ ] **Search highlighting** - Highlight matching terms in results
- [ ] **Fuzzy matching** - Handle typos and partial matches
- [ ] **Search history** - Remember recent searches

## Remarkable Integration

- [ ] **Folder selection** - Choose which Remarkable folder to upload to
- [ ] **Batch upload** - Send multiple papers at once
- [ ] **Upload status tracking** - Track which papers have been sent
- [ ] **Two-way sync** - Download annotations back from Remarkable

## API

- [ ] **OpenAPI documentation** - Auto-generated API docs at `/docs`
- [ ] **Authentication** - Optional API key or basic auth
- [ ] **Rate limiting** - Prevent abuse of reindex endpoint
- [ ] **Webhook support** - Notify external services on paper events
