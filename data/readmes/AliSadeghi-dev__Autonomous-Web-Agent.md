# Autonomous Web Agent

**Research on trusted sites. Bring back links, not checkout.**

An autonomous browser assistant that navigates **allowlisted** publishers and stores, plans steps with an LLM, streams a **live preview**, and returns structured **recommendation links** — with no cart, payment, or booking flows.

<p align="center">
  <img src="apps/web/public/landing.png" alt="Landing page — research on trusted sites, links only, workspace preview" width="920" />
</p>

---

## Overview

| Surface | Path | Role |
| -------- | ------ | ------ |
| Marketing | `/` | Product story, curated sources, CTA to workspace |
| Workspace | `/app` | Prompt, workflows, live SSE timeline, results & export |
| History | `/history` | Past runs (SQLite) |
| API | `/docs` (FastAPI) | Tasks, workflows, settings, debug |

**Stack:** Next.js · FastAPI · LangGraph · Playwright · Groq · SQLite · SSE

---

## Screenshots

### Workspace — categories, live preview, results

Pick a **category** (Wikipedia, BBC, Amazon, …), describe your goal in plain language, and watch the agent browse while recommendations appear.

<p align="center">
  <img src="apps/web/public/pic1.png" alt="App workspace with category sidebar, live Wikipedia preview, and completed links" width="920" />
</p>

### Live preview during a run

The stream updates with step progress and a screenshot of the current page — useful for demos and for spotting when a site needs human help.

<p align="center">
  <img src="apps/web/public/pic2.png" alt="Marketplace workflow with live Amazon search preview and progress bar" width="920" />
</p>

---

## How it works

```text
You (prompt + workflow)
        │
        ▼
   Next.js /app  ──SSE──►  FastAPI  ──►  LangGraph loop
        │                      │              │
        │                      │              ├─ observe (snapshot + refs)
        │                      │              ├─ plan / act (Groq)
        │                      │              └─ execute (Playwright)
        ▼                      ▼
   Links + export         SQLite history
```

1. You choose a **workflow** (knowledge, news, marketplace, …) and a **prompt**.
2. The API queues an async **task**; the UI opens an **EventSource** on `/tasks/{id}/stream`.
3. Each step: snapshot → structured **action** → browser execution on allowlisted URLs only.
4. On success: **RecommendationItem** list (title, url, summary, …) plus **JSON / CSV / Markdown** export.
5. On CAPTCHA or login: status **paused** → you fix the page → **Continue search** (resume).

---

## Features

- **Curated workflows** — eight intent categories mapped to allowlisted start URLs
- **Live progress** — thoughts, actions, and viewport screenshots over SSE
- **Structured output** — links validated against the same allowlist as navigation
- **Task history** — persistent runs in SQLite; refresh-safe `/history`
- **Export** — download task results as JSON, CSV, or Markdown
- **Human-in-the-loop** — pause on `need_human`; cooperative resume
- **Runtime settings** — max steps and headless/visible browser from the sidebar (API keys stay in env)
- **Optional LangSmith** — trace graph and LLM calls when env tracing is enabled

---

## Quick start

### Prerequisites

- **Node.js 20+**
- **Python 3.11+**
- **[Groq API key](https://console.groq.com)** (required)
- **[LangSmith](https://smith.langchain.com)** (optional)

### 1. Agent API

```bash
cd services/agent
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e .
playwright install chromium
cp ../../.env.example .env    # set GROQ_API_KEY
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

```bash
curl -s http://localhost:8000/health | python3 -m json.tool
# expect: "status": "ok", "browser": "up"
```

### 2. Web app

```bash
cd apps/web
npm install
cp .env.example .env.local   # NEXT_PUBLIC_AGENT_URL=http://localhost:8000
npm run dev
```

Open **[http://localhost:3000/app](http://localhost:3000/app)**.

---

## Configuration

| Variable | Service | Description |
| ---------- | --------- | ------------- |
| `GROQ_API_KEY` | Agent | LLM for planning and extraction |
| `GROQ_MODEL` | Agent | Default `openai/gpt-oss-20b` |
| `AGENT_MAX_STEPS` | Agent | Default step cap (overridable in UI) |
| `HEADLESS` | Agent | `false` = visible Chromium in live preview |
| `DATABASE_PATH` | Agent | SQLite file (default `data/agent_tasks.db`) |
| `CORS_ORIGINS` | Agent | Comma-separated frontend URLs (production) |
| `LANGSMITH_*` | Agent | Optional tracing |
| `NEXT_PUBLIC_AGENT_URL` | Web | Agent base URL |

Copy [`.env.example`](./.env.example) → `services/agent/.env` and [`apps/web/.env.example`](./apps/web/.env.example) → `apps/web/.env.local`. Never commit real secrets.

---

## Deployment (monorepo)

This repo is a **monorepo** — one Git remote, two deploy targets:

| Target | Root directory | Notes |
| -------- | ---------------- | ------- |
| **Vercel** | `apps/web` | Set `NEXT_PUBLIC_AGENT_URL` to your Render API URL |
| **Render** | `services/agent` | Playwright + Chromium; persist `DATABASE_PATH` on disk; set `CORS_ORIGINS` to your Vercel origin |

Run `playwright install chromium` in the agent build step (or use a Dockerfile with browsers preinstalled).

---

## Allowlist & safety

Navigation is limited to hosts in [`config/allowed_hosts.yaml`](./config/allowed_hosts.yaml). Subdomains are allowed when they belong to a listed registrable domain (e.g. `en.wikipedia.org` → `wikipedia.org`).

The agent is a **research layer**: it does not complete checkout, payments, or reservations. Respect each site’s terms of use.

Product details: [`ai_browser_agent_specification.md`](./ai_browser_agent_specification.md).

---

## Limitations

- **Groq quotas** — rate limits and daily caps may return 429; wait and retry.
- **Stale data** — prices, availability, and headlines change; verify before you act.
- **Site friction** — CAPTCHA, paywalls, and logins may pause the run.
- **Snapshot-based LLM** — heavy JavaScript pages may not fully appear in text snapshots.
- **Single active browser job** — one queued run at a time by design (MVP).

API smoke examples: [`services/agent/README.md`](./services/agent/README.md).

---

## Repository layout

```text
apps/web/           Next.js UI (landing, /app, /history)
services/agent/     FastAPI + LangGraph + Playwright
config/             Shared allowlist (allowed_hosts.yaml)
```

---

## License

TBD