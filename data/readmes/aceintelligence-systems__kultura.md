# Kultura

Kultura is a self-hosted AI inference gateway that puts a single OpenAI-compatible
API, a Next.js chat UI, and live GPU/VRAM telemetry in front of five local inference
engines (Ollama, llama.cpp, KoboldCpp, LM Studio, Jan), coordinating which one is
allowed to hold the GPU at any given moment. It persists sessions, metrics, and an
energy/cost ledger to PostgreSQL, and ships with optional sidecars for voice,
RAG, and MCP tool access.

## Architecture

```mermaid
flowchart TD
    U[Browser / API client] -->|HTTP + JWT cookie| AUTH[Auth middleware]
    AUTH --> PRE[preflight_check_provider]
    PRE -->|provider offline| ERR[SSE error event]
    PRE -->|provider online| AUG{RAG or web search requested?}
    AUG -->|yes| RETR[Retrieve context: pgvector / SearxNG / Tavily / Brave]
    AUG -->|no| ADAPT
    RETR --> ADAPT[Provider adapter: chat_completion_stream]
    ADAPT --> NORM[stream_normalizer: splits reasoning/content, builds SSE]
    NORM --> U
    NORM --> DB[(PostgreSQL: messages, metrics, traces)]
    JOULE[joule_meter: 10 Hz NVML sampling] -.->|independent loop| DB

    LOADREQ[POST /api/providers/-provider-/load] --> LOCK[orchestrator.load_model - asyncio.Lock]
    LOCK --> VRAM[vram_manager: estimate + plan evictions]
    VRAM --> BOOT[Start/recreate container or host bridge]
    BOOT --> READY[Mark model ready in ModelStateTracker]
```

The chat request path (top) and the model-load path (bottom) are separate:
there is no mutual-exclusion lock on the per-message chat route itself. The
lock lives specifically in `orchestrator.load_model()`, serializing
concurrent load/unload calls so two requests can never fight over VRAM while
a model is swapping in or out. `joule_meter.py` samples GPU power at 10 Hz on
its own background task, independent of any single chat request, and writes
idle/active energy accounting into the same PostgreSQL instance.

## Supported Engines

| Engine | Kind | Vision | Notes |
| :--- | :--- | :---: | :--- |
| Ollama | Docker-managed | No (adapter default) | Native `/api/chat`; always started by `docker compose up -d` |
| llama.cpp | Docker-managed | Yes | GPU profile; recreated per model swap |
| KoboldCpp | Docker-managed | Yes | GPU profile; recreated per model swap |
| LM Studio | External host bridge | Yes | Runs on the host, not in a container; reached via `LMSTUDIO_BASE_URL` or the Host Bridge |
| Jan | External host bridge | Yes | Same as LM Studio |
| Mock (contributor mode) | In-process, simulated | Yes | No GPU/Docker/network required; see "Zero-GPU Contributor Mode" below |

`llama.cpp` and `koboldcpp` are in the `on-demand` and `all` Compose profiles,
not started by a bare `docker compose up -d`. `ollama` has no profile and
starts by default.

## Optional Sidecars

| Sidecar | Compose profile | Purpose |
| :--- | :--- | :--- |
| Whisper (`faster-whisper`) | `voice` | OpenAI-compatible speech-to-text |
| Kokoro | `voice` | OpenAI-compatible text-to-speech |
| Embeddings (`bge-small-en-v1.5`) | `rag` | `/v1/embeddings` for document retrieval |
| Docling | `rag` | PDF/DOCX/XLSX/HTML to Markdown parsing |
| MCP tool gateway | `mcp` | Model Context Protocol JSON-RPC 2.0 tool server |

Start everything, including every sidecar: `docker compose --profile all up -d`.

## Quickstart: Docker Compose

PostgreSQL is required; there is no SQLite or in-memory fallback. A GPU is
optional if you only use LM Studio, Jan, or the mock contributor-mode engine.

```bash
git clone https://github.com/aceintelligence-systems/kultura.git
cd kultura
cp .env.example .env
docker compose up -d
```

Open `http://localhost:3000`. If `ADMIN_PASS` was left empty, a random
password was generated and printed once to the gateway's startup logs:

```bash
docker compose logs gateway | grep "Generated random Admin password" -A 2
```

Set or reset it at any time via the CLI:

```bash
docker compose exec gateway python scripts/admin_cli.py set-password \
  --email admin@example.com --password "YourNewSecurePassword123!"
```

Create additional accounts the same way (`create-admin`), or via the Users
page in the web UI once logged in as Admin.

## Quickstart: Local Development (No Docker for the Gateway)

Postgres still needs to be running somewhere reachable from `DATABASE_URL`;
the simplest way is `docker compose up -d db`.

```bash
docker compose up -d db
cp .env.example .env   # set DATABASE_URL to point at 127.0.0.1:5434 (see POSTGRES_HOST_PORT)

cd server
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

cd ../client
npm install
npm run dev
```

## Zero-GPU Contributor Mode

To work on the orchestrator, the UI, or telemetry without a GPU, Docker
engines, or any local model, set `ENABLE_MOCK_PROVIDER=true` in `.env` (or
export it before starting the gateway) and restart. A sixth provider,
`mock`, appears alongside the five real engines: it answers health checks
immediately, "loads" and "unloads" in a few hundred milliseconds, and
streams a simulated response with both reasoning and content tokens through
the exact same `stream_normalizer.py` path real engines use. It exercises
`orchestrator.load_model()`'s lock, VRAM accounting, and eviction planning
like any other provider. See `docs/adding-an-engine-adapter.md` for how it
is implemented and how to add a real engine the same way.

An optional, additive seed script populates the observability and ledger
views with a small batch of synthetic rows tagged `provider="mock"`:

```bash
cd server
python scripts/seed_demo_telemetry.py --confirm
```

It never modifies or deletes existing data; see the script's docstring for
how to remove the rows it adds.

## API Reference

Interactive OpenAPI docs: `http://localhost:8000/docs` (Swagger) and
`http://localhost:8000/redoc`.

- `GET /healthz` - liveness probe.
- `GET /readyz` - readiness probe (database connectivity, offline status, active chat template).
- `GET /api/providers` - status of all providers and their containers.
- `GET /api/providers/vram` - live VRAM telemetry.
- `GET /api/providers/{provider}/models` - models available for a provider.
- `POST /api/providers/{provider}/load` - SSE stream of model-load progress.
- `POST /api/providers/unload` - evict all loaded models.
- `POST /api/chat/completions` - unified streaming chat endpoint with multimodal vision.
- `POST /v1/chat/completions` - OpenAI-compatible endpoint for coding agents and other tools.
- `GET/POST/PATCH/DELETE /api/sessions` - chat history management.
- `GET /api/observability/overview` - latency, throughput, token and cost telemetry.

Minimal example against the OpenAI-compatible endpoint, using a self-service
API key generated from the web UI:

```bash
curl -N http://localhost:8000/v1/chat/completions \
  -H "Authorization: Bearer kult_..." \
  -H "Content-Type: application/json" \
  -d '{
        "model": "qwen3.5:4b",
        "messages": [{"role": "user", "content": "Say hello in one sentence."}],
        "stream": true
      }'
```

## Baseline Security

- In `ENVIRONMENT=production`, the gateway refuses to start with a default or
  weak admin password (see `server/database.py`), or with a missing/insecure
  `JWT_SECRET_KEY` (see `server/config.py`).
- The gateway does not mount `/var/run/docker.sock` directly; it talks to
  Docker through `docker-socket-proxy`, scoped to container start/stop/inspect
  only (no exec, volumes, or secrets access).
- Postgres is bound to `127.0.0.1` by default (`POSTGRES_BIND_HOST`); it is
  not reachable from outside the host unless you deliberately change that.
- `server/Dockerfile` and `client/Dockerfile` both drop to a dedicated
  non-root user; the root all-in-one `Dockerfile` does not yet (tracked as a
  "help wanted" issue - it bundles Postgres, Ollama, and supervisord, and
  needs the change verified against a real boot, not just read).
- CORS defaults to the local dev frontend origin only; override `CORS_ORIGINS`
  (comma-separated) for any other deployment.
- Cookie-based HttpOnly JWT sessions with double-submit CSRF protection.

Report a security issue privately; see `SECURITY.md`.

## Known Limitations

- **No schema migration tool.** `server/database.py`'s `init_db()` runs
  `Base.metadata.create_all()` plus a hand-written list of idempotent
  `ALTER TABLE ... ADD COLUMN IF NOT EXISTS` statements. There is no Alembic
  (or equivalent) migration history; adding a new column means hand-writing
  another `ADD COLUMN IF NOT EXISTS` line, and there is no supported way to
  roll a schema change back. Tracked as a "help wanted" issue.
- **PostgreSQL is a hard dependency.** There is no SQLite or in-memory mode;
  the gateway will not start without a reachable Postgres (it retries briefly
  on startup, then fails with a clear error - see `main.py`).
- **No automated benchmark numbers in this repository.** Token-per-second,
  latency, and VRAM figures depend entirely on your GPU, model, and quant;
  none are published here as a general claim.
- `routers/chat.py` and `services/stream_normalizer.py` are large, single-purpose
  modules that were deliberately left unsplit for this release to avoid
  destabilizing the request path; both are tracked as "help wanted" issues.

## Troubleshooting

- **Gateway exits immediately on `docker compose up`**: almost always Postgres
  not yet healthy. Check `docker compose logs db` and `docker compose logs gateway`;
  the gateway retries `init_db()` a few times before giving up.
- **A provider shows "Offline" in the UI**: Docker-managed engines (Ollama,
  llama.cpp, KoboldCpp) must be started/toggled from the provider menu; LM
  Studio and Jan must have their own local server running and reachable at
  the configured `*_BASE_URL`.
- **Login works but immediately loads no providers**: check `GET /api/providers/health`
  directly; a stopped `docker-socket-proxy` container will make every Docker-managed
  provider report as unreachable even if the underlying container is running.
- **Nothing happens and there's no error at all**: this usually means
  `ENABLE_MOCK_PROVIDER` is off and no real engine is reachable; enable the
  mock provider (see "Zero-GPU Contributor Mode") to confirm the rest of the
  stack works before debugging a specific engine.

## Contributing

See `CONTRIBUTING.md` for the development workflow, and
`docs/adding-an-engine-adapter.md` to add a new inference engine.

## License

Apache License 2.0 - see `LICENSE` and `NOTICE`. Copyright 2026 Ace Intelligence Systems.

## Maintainers

See `MAINTAINERS.md`. For security reports, see `SECURITY.md`.
