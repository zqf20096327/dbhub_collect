# MI-Memory — Persistent Memory Infrastructure for AI Agents

MI-Memory is a local-first memory layer that lets multiple AI coding agents (and LLM apps)
share durable project knowledge: architecture, decisions, experiences, conventions and
verified solutions. It stores structured memories in SQLite, retrieves them with a hybrid
scorer, and exposes the same store through a REST API, a Python SDK, a CLI and an MCP server.

**Learn once. Remember across sessions. Reuse knowledge intelligently.**

## What it does

- Gives every connected agent the same durable project memory instead of a fresh context.
- Stores structured memories (architecture, decisions, experiences, conventions, knowledge)
  with source references, confidence, verification state and review policies.
- Blocks duplicates, links contradictions, and supersedes the losing claim instead of deleting it.
- Retrieves with hybrid search and returns the scoring evidence and provenance for every hit.
- Serves the same store through REST, Python SDK, CLI and an MCP server for AI coding agents.
- Runs fully offline: local SQLite, local embeddings, no account and no mandatory AI API.

```
┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│  MCP server │  │  REST API   │  │   Python    │  │     CLI     │
│    stdio    │  │  (FastAPI)  │  │     SDK     │  │  mi-memory  │
└──────┬──────┘  └──────┬──────┘  └──────┬──────┘  └──────┬──────┘
       └────────────────┴────────────────┴────────────────┘
                                  │
                    ┌─────────────▼─────────────┐
                    │   MemoryEngine (engine.py)│
                    │ dedupe · contradictions   │
                    │ consolidation · lifecycle │
                    └─────────────┬─────────────┘
              ┌───────────────────┼───────────────────┐
     ┌────────▼────────┐ ┌────────▼────────┐ ┌────────▼────────┐
     │ RetrievalEngine │ │  Extraction     │ │  SQLite storage │
     │ FTS5 + keyword  │ │ deterministic / │ │ memories, links │
     │ + embeddings    │ │ optional LLM    │ │ embeddings, log │
     └─────────────────┘ └─────────────────┘ └─────────────────┘
```

## Install

```bash
cd "D:/. MI-Memory — Permanent AI Memory Engine"
python -m venv .venv
.venv/Scripts/activate        # Windows
python -m pip install -e ".[dev]"
```

Requires Python 3.11+. The default install needs no cloud account, no API key and no
network access.

## Quick start

```bash
# 1. Run the API + dashboard (http://127.0.0.1:8788)
mi-memory serve

# 2. Create a project space
mi-memory project create demo --description "My service" --root "D:/code/demo"

# 3. Save knowledge from a real session
mi-memory remember demo "SQLite is the primary store" \
  "We chose SQLite because the tool must run fully offline; Postgres was rejected for ops cost." \
  --type decision --confidence 0.85 --source note --verified

# 4. Retrieve later (hybrid retrieval)
mi-memory search "why sqlite rather than postgres" --project demo

# 5. Context bundle for an agent at session start
mi-memory context demo
```

Close the process, reopen it, and the same memory is returned — the database lives in
`~/.mi-memory/memory.db` (override with `MI_MEMORY_HOME` or `--db`).

## MCP integration (Claude Code, Cursor, any MCP client)

```json
{
  "mcpServers": {
    "mi-memory": {
      "command": "mi-memory",
      "args": ["mcp"],
      "env": { "MI_MEMORY_HOME": "C:/Users/you/.mi-memory" }
    }
  }
}
```

Tools exposed: `search_memory`, `save_memory`, `update_memory`,
`retrieve_project_context`, `get_project_history`, `record_experience`,
`get_architecture_decisions`. The server speaks MCP over stdio (JSON-RPC 2.0) and has no
third-party dependency, so it runs on a bare Python install.

## REST API

`GET /api/health`, `GET|POST /api/projects`, `POST|GET /api/memories`,
`GET|PATCH|DELETE /api/memories/{id}`, `POST /api/memories/{id}/archive`,
`POST /api/memories/{id}/merge`, `POST /api/memories/{id}/links`,
`POST /api/contradictions/resolve`, `POST /api/retrieve`, `GET /api/search`,
`POST /api/extract`, `GET /api/context/{project}`, `GET /api/history/{project}`,
`GET /api/decisions/{project}`, `GET /api/experiences/{project}`, `GET /api/reviews`,
`GET /api/graph`, `GET /api/stats`, `GET /api/activity`, `GET /api/export`,
`POST /api/import`, `POST /api/backup`, `POST /api/restore`.

Interactive docs at `/docs`. The dashboard is served at `/`.

## Python SDK

```python
from mi_memory.sdk import MemoryClient

with MemoryClient("http://127.0.0.1:8788") as client:
    client.remember("demo", "Use WAL mode", "WAL improves concurrent reads.", type="decision")
    hits = client.search("concurrency", project="demo")
    print(hits["hits"][0]["memory"]["title"])
```

For in-process use, skip HTTP entirely:

```python
from mi_memory import MemoryEngine, MemoryCreate, RetrievalEngine, SearchQuery

engine = MemoryEngine()
engine.create_memory(MemoryCreate(project="demo", title="...", content="..."))
results = RetrievalEngine(engine).search(SearchQuery(query="...", project="demo"))
```

## Memory model

| Category | Purpose |
|---|---|
| `project` | architecture, structure, technologies, dependencies, conventions, key files |
| `decision` | decisions, reasons, rejected alternatives, constraints |
| `experience` | bugs, failed fixes, working solutions, regressions, lessons |
| `conversation` | user instructions, progress, unresolved tasks |
| `knowledge` | reusable patterns, documentation, verified explanations |

Every memory carries `source_kind`, `source_ref`, `confidence`, `importance`, `status`
(`proposed` / `confirmed` / `archived` / `rejected` / `superseded`), `verified`,
`review_after`, timestamps and free-form metadata. Unverified agent output is stored as
`proposed` — the engine never silently upgrades it to a confirmed fact.

## Quality mechanisms

- **Duplicate detection** at write time (content hash + token Jaccard + embedding cosine,
  threshold `MI_MEMORY_DUPLICATE_THRESHOLD`, default 0.82). Duplicates return HTTP 409 with
  the existing id, or can be forced with `allow_duplicate`.
- **Contradiction detection** via a normalised `subject` plus `stance` (`affirm` / `deny`);
  contradictory pairs are linked and can be resolved by superseding the loser.
- **Consolidation** by merging memories into a primary (weighted confidence, provenance
  kept in `metadata.merged_from`).
- **Importance scoring** from type weight, signal vocabulary, length and confidence.
- **Retrieval scoring** (0.45 relevance, 0.20 importance, 0.15 confidence, 0.12 recency,
  0.08 usage) with every component returned for auditability.

## Configuration

| Variable | Default | Meaning |
|---|---|---|
| `MI_MEMORY_HOME` | `~/.mi-memory` | data directory |
| `MI_MEMORY_DB` | `$HOME/memory.db` | database file |
| `MI_MEMORY_HOST` / `MI_MEMORY_PORT` | `127.0.0.1` / `8788` | API bind |
| `MI_MEMORY_API_KEY` | unset | if set, all API routes except `/api/health` require a bearer token |
| `MI_MEMORY_EMBEDDINGS` | `local` | `local`, `openai` or `none` |
| `MI_MEMORY_DUPLICATE_THRESHOLD` | `0.82` | duplicate similarity cut-off |
| `MI_MEMORY_RETENTION_DAYS` | unset | archive stale `proposed` memories |
| `MI_MEMORY_LLM_MODEL` + `OPENAI_API_KEY` | unset | optional LLM extraction |

## Tests and benchmark

```bash
python -m pytest -q
python scripts/benchmark.py
```

The suite covers creation, dedupe, contradiction resolution, merge, source attribution,
project isolation, persistence across restarts, backup/restore, export/import, API auth,
retrieval precision/recall on a labelled corpus, and MCP protocol behaviour.

## Docker

```bash
docker build -t mi-memory .
docker run --rm -p 8788:8788 -v "$PWD/data:/data" -e MI_MEMORY_HOME=/data mi-memory
```

## Limitations (known and intentional)

- The dashboard is a single static HTML page (no build step) rather than a React/Vite SPA,
  chosen so the tool installs offline with zero Node dependency. It uses only real API data.
- Semantic search uses a deterministic hashing embedder by default — good for fuzzy lexical
  matching, not a substitute for a trained embedding model. Configure `openai` for that.
- SQLite is single-writer; very high concurrent write volume is out of scope.
- No web UI authentication: bind to loopback, or set `MI_MEMORY_API_KEY` if exposed.

## Author

Built by **محمد حسام العزام (Muhammad Husam Al-Azzam)**.

## License

MIT — Copyright (c) 2026 محمد حسام العزام (Muhammad Husam Al-Azzam).
See `LICENSE`, `SECURITY.md` and `CONTRIBUTING.md`.
