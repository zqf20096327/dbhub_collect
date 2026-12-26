# ExecutionOps — AI-Assisted Incident Intelligence Platform

[![CI](https://github.com/aadithyagit/executionops/actions/workflows/ci.yml/badge.svg)](https://github.com/aadithyagit/executionops/actions/workflows/ci.yml)
![Tests](https://img.shields.io/badge/tests-177%20passed-2ea44f)
![Coverage](https://img.shields.io/badge/coverage-87%25%20(src)-blue)
![Python](https://img.shields.io/badge/python-3.11%20%7C%203.12-3776AB)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

> **Disclaimer:** Independently developed student portfolio project by **Aadithya Sreekaant P**. It is not affiliated with or endorsed by Myridius or any employer. All incidents, topologies, runbooks, and telemetry samples are **simulated** for demonstration.

---

## 1. Overview & Problem Statement

Engineering teams triage ambiguous incidents under pressure with incomplete metrics. Thin LLM wrappers can hallucinate root causes or trigger unsafe actions.

**ExecutionOps** combines a **deterministic NLU triage engine** (plus optional LLM narrative summarization with deterministic fallback), transparent **0–100 dynamic risk scoring** with missing-metric weight redistribution, **explainable hypotheses**, **local runbook/historical retrieval**, **incident correlation**, **simulated dependency blast-radius graphs**, **idempotent webhook/telemetry ingestion**, and a **role-gated Human-in-the-Loop (HITL) remediation workflow** — all running locally with **\$0 paid API cost**.

## 2. Screenshots (Captured from Live Docker Stack)

| Executive Overview | AI Reliability & Evaluation | FastAPI OpenAPI Docs |
|:---:|:---:|:---:|
| ![ExecutionOps Overview](docs/screenshots/executive_overview.png) | ![ExecutionOps AI Evaluation](docs/screenshots/ai_evaluation.png) | ![ExecutionOps FastAPI Docs](docs/screenshots/fastapi_docs.png) |

## 3. Key Features

- **Two Core Triage Modes:** Mode A (Quick Free-Text Explanation, zero auto-persistence) and Mode B (Detailed Metric Analysis with provisional risk scoring & SQLite/PostgreSQL persistence).
- **Explainable Intelligence Panel (`src/explainability.py`):** Shows classification rationale, supporting vs. contradictory/negated evidence, missing data, per-factor risk contributions, rejected alternative rules, uncertainty notes, and next actions (never claims hypotheses are verified root causes).
- **Historical KB & Runbooks (`src/knowledge_base.py`):** Local `scikit-learn` TF-IDF cosine retrieval with automatic keyword-overlap fallback and source attribution.
- **Incident Correlation (`src/correlation.py`):** Groups related alerts by service, shared dependency, category, time window, and symptom overlap (with stated heuristic limits).
- **Service Dependency Graph (`src/dependencies.py`):** Interactive NetworkX + Plotly blast-radius view over a simulated topology.
- **6-Scenario Replay Simulator (`src/simulator.py`):** DB exhaustion, API latency spike, memory pressure, network failure, external gateway outage, and deployment regression.
- **7-Stage HITL Remediation (`src/remediation_workflow.py`):** `Detect → Analyse → Recommend → Approve → Simulate Action → Verify → Audit` with dry-run rollback simulation.
- **FastAPI Service Layer (`src/api.py`) + RBAC (`src/auth.py`):** PBKDF2-HMAC-SHA256 hashing, HS256 JWT tokens, `viewer` / `operator` / `approver` roles, `/health`, `/ready`, request correlation IDs, structured JSON logs.
- **Database Portability (`src/db_models.py`, `src/migrations.py`):** Zero-config SQLite WAL default + PostgreSQL option via `DATABASE_URL` and versioned `schema_migrations`.
- **Idempotent Ingestion (`src/ingestion.py`):** Alertmanager/generic webhook deduplication + Prometheus exposition text and OpenTelemetry JSON sample parsers.
- **Operational Analytics & AI Eval Dashboard (`src/analytics.py`, `scripts/evaluate_nlu.py`):** Measured accuracy/P/R/F1/latency comparisons and MTTD/MTTA/MTTR views explicitly labelled simulated.

## 3. Architecture Diagram

```mermaid
flowchart LR
    UI["Streamlit UI (app.py + ui/*)"] --> Core["Intelligence Engine (src/)"]
    CLI["CLI (cli.py)"] --> Core
    Hook["Webhooks / Prom / OTel"] --> API["FastAPI Layer (src/api.py)"]
    API --> Auth["RBAC & JWT (src/auth.py)"] --> Core
    Core --> DB["SQLite WAL / PostgreSQL (SQLAlchemy)"]
```

See [ARCHITECTURE.md](ARCHITECTURE.md) for the full diagram and scaling notes.

## 4. Tech Stack

- **Intelligence / Data:** Python 3.11/3.12, deterministic NLU, `scikit-learn` (TF-IDF + LogReg eval baseline), `networkx`, `pandas`, `numpy`, `plotly`
- **API & UI:** FastAPI, Uvicorn, Pydantic v2, modular Streamlit (`ui/`)
- **Persistence:** SQLite (WAL + FKs, default) & PostgreSQL-ready SQLAlchemy 2.0 + versioned migrations
- **Security:** PBKDF2-HMAC-SHA256, HS256 JWT, RBAC (`viewer`/`operator`/`approver`), parameterized queries
- **Quality & DevOps:** `pytest`, `pytest-cov`, multi-stage `Dockerfile`, `docker-compose.yml`, GitHub Actions CI

## 5. Installation & Usage

```bash
git clone https://github.com/aadithyagit/executionops.git
cd executionops
python -m pip install -r requirements.txt
cp .env.example .env   # optional; runs with zero API keys
```

### Run Streamlit Dashboard
```bash
streamlit run app.py
# http://localhost:8501
```

### Run FastAPI Service
```bash
uvicorn src.api:app --host 0.0.0.0 --port 8000 --reload
# Interactive API docs: http://localhost:8000/docs
```

### CLI Analyzer
```bash
python cli.py analyze "Database connection pool exhausted during peak checkout" --severity High --error-rate 15.0
python cli.py analyze "Pod memory limits exceeded" --json
python cli.py summary
```

### Docker Compose
```bash
docker compose up --build
# Optional PostgreSQL profile:
docker compose --profile postgres up --build
```

## 6. Testing & Verification (Exact Verified Command & Output)

```bash
pytest --cov=src --cov-report=term-missing -q
```

Verified on `2026-12-26` (Python 3.11.0, Windows): **`177 passed in 32.17s`**, **`87%` total statement coverage across `src/`**.

Run end-to-end startup verification:
```bash
python verify_startup.py
```

Run reproducible NLU & retrieval evaluation:
```bash
python scripts/evaluate_nlu.py
```

## 7. Verified Evaluation Metrics (`n = 168` Synthetic SRE Incidents)

| Model | Accuracy | Macro-F1 | Mean Latency |
|---|---|---|---|
| Naive Keyword Baseline | 63.46% | 0.6870 | 0.011 ms |
| Deterministic NLU (before failure-analysis fixes) | 50.64% | 0.6048 | 0.109 ms |
| **Deterministic NLU (after fixes)** | **89.74%** | **0.9172** | **0.154 ms** |
| TF-IDF + LogisticRegression (5-fold CV) | 73.72% | 0.7348 | 0.385 ms |

- Vague-input refusal (`n=12`): **100.0% (12/12)** (up from 25.0% baseline).
- Negation handling (`n=12`): **100.0% category accuracy**, **100.0% contradiction flagged**.
- Full breakdown & all 16 residual failures: [docs/EVALUATION.md](docs/EVALUATION.md).

> **Intelligence Honesty:** Core triage uses deterministic layered rules (NOT a fine-tuned LLM). Optional OpenAI/Gemini summarization is strictly secondary and never required. Post-refinement eval scores reflect fixes guided by the initial failure log — not an untouched production holdout.

## 8. Documentation Index

- [ARCHITECTURE.md](ARCHITECTURE.md) — System design & scaling roadmap
- [docs/EVALUATION.md](docs/EVALUATION.md) — Full benchmark, per-category metrics & 16 failure cases
- [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md) — Local, Docker, PostgreSQL profile & free-tier hosting notes
- [SECURITY.md](SECURITY.md) — Security controls & boundaries
- [INTERVIEW_PREPARATION.md](INTERVIEW_PREPARATION.md) — Pitches, 20+ Q&A & demo walkthrough
- [docs/ADR/](docs/ADR/) — Architecture Decision Records
- [CONTRIBUTING.md](CONTRIBUTING.md) | [CHANGELOG.md](CHANGELOG.md) | [LICENSE](LICENSE)

## 9. Security, Trade-Offs & Known Limitations

- **Demo auth defaults:** Seeded RBAC accounts (`viewer`, `operator`, `approver`) exist only when `EXECUTIONOPS_DEMO_MODE=true`; rotate `EXECUTIONOPS_AUTH_SECRET` and disable demo mode outside local evaluation.
- **No live destructive actions:** Remediation execution and rollback are simulated dry-runs only.
- **PostgreSQL 16 Docker verification (`2026-12-26`):** Verified live against `postgres:16-alpine` via `docker compose --profile postgres up -d` — `/ready` reported `"dialect":"postgresql"`, `"migrations_applied":["001","002","003"]`, all 10 tables created, and SQLAlchemy ORM write/read/delete round-trip succeeded. (Fix applied in `src/config.py` normalizing `postgresql://` → `postgresql+psycopg2://` for SQLAlchemy 2.1 compatibility.)
- **Webhook signatures:** Alertmanager/generic webhooks use idempotency keys but not yet HMAC signature verification.
- **Static topology:** Service dependency graph uses simulated JSON topology rather than live OpenTelemetry trace discovery.
