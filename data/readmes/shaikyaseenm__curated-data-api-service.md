# Curated Data API Service

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/API-FastAPI%20%2B%20Pydantic%20v2-009688?logo=fastapi&logoColor=white)
![SQLite](https://img.shields.io/badge/Warehouse-SQLite%203.45-003B57?logo=sqlite&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)

## 1. Overview

`curated-data-api-service` is a versioned RESTful analytics data service built with FastAPI, Pydantic v2, and SQLite for pharmaceutical manufacturing and distribution operations. It loads curated plant, production-batch, and inventory datasets into a relational SQLite warehouse and exposes paginated, filterable, RBAC-protected REST endpoints with constant-time API-key authentication, SQL KPI aggregations, strict payload validation, and non-sensitive request audit logging.

## 2. Objectives

- Expose curated warehouse datasets and SQL-aggregated KPIs over a clean, OpenAPI-documented REST API (`/api/v1/*`).
- Enforce role-based access control (`viewer`, `analyst`, `admin`) without storing or logging credentials.
- Validate ingested batch payloads via Pydantic v2 cross-field rules before persisting to SQLite.

## 3. Key Features

- **Constant-Time API-Key Authentication (`security.py`):** Accepts `X-API-Key` or `Authorization: Bearer` headers using `hmac.compare_digest` against env-configured keys.
- **Role-Based Access Control (RBAC):** Enforces hierarchical access across `viewer` (plant & batch queries), `analyst` (plant yield & unit-cost KPIs), and `admin` (validated batch ingestion & audit logs).
- **Paginated Filtering (`routes/v1.py`):** Standard `PaginatedResponse` envelope (`items`, `total`, `limit`, `offset`, `has_more`) with query filters (`region`, `status`, `plant_id`, `qa_status`, `date_from`, `date_to`).
- **Pydantic v2 Domain Validation (`schemas.py`):** Enforces regex formats and cross-field rules (`units_defective <= units_produced`), returning structured `422` validation errors.
- **Request Audit Middleware (`app.py`):** Records `requested_at`, `actor_role`, `method`, `path`, `status_code`, and `latency_ms` in `api_audit_log` while strictly excluding API keys.

## 4. Technologies and Tools Used

| Component | Technology | Role |
| --------- | ---------- | ---- |
| Web API & Docs | FastAPI, Uvicorn | Versioned `/api/v1` REST endpoints, OpenAPI schema, middleware |
| Validation & Envelopes | Pydantic v2 | Strict request/response typing and paginated responses |
| Warehouse & Audit Sink | SQLite 3 (`sqlite3`) | Curated relational tables, SQL yield KPIs, audit table |
| HTTP Test Runner | `httpx`, `TestClient` | Automated endpoint, auth, and RBAC test suite |
| Quality & CI | `pytest`, `flake8`, GitHub Actions | Automated testing and PEP 8 linting |

## 5. System Architecture & Data Flow

1. **Warehouse Seeding (`etl_seed.py`):** Loads `plants.csv`, `production_batches.csv`, and `inventory_snapshots.csv` idempotently into SQLite.
2. **Auth & RBAC Middleware (`security.py`, `app.py`):** Authenticates requests, assigns `actor_role`, enforces route permissions (`401`/`403`), and records latency/status into `api_audit_log`.
3. **Curated Query & KPI Layer (`routes/v1.py`):** Executes parameterized SQL queries and plant yield aggregations (`yield_rate_pct`, `defect_rate_pct`, `cost_per_good_unit_usd`).

## 6. Project Architecture Diagram

```mermaid
flowchart LR
    C["API Consumers<br/>(BI / Downstream Apps)"] --> MW["Audit Middleware<br/>(Logs Role, Status, Latency)"]
    MW --> AUTH["Auth & RBAC Gate<br/>(viewer < analyst < admin)"]
    AUTH -->|viewer+| R1["GET /api/v1/plants & /batches"]
    AUTH -->|analyst+| R2["GET /api/v1/kpis/plant-yield"]
    AUTH -->|admin| R3["POST /api/v1/admin/batches<br/>GET /api/v1/admin/audit-logs"]
    R1 --> DB["SQLite Curated Warehouse"]
    R2 --> DB
    R3 --> DB
    MW --> AUD["SQLite api_audit_log"]
```

## 7. Repository Structure

```text
curated-data-api-service/
├── .github/workflows/ci.yml
├── data/sample/
│   ├── inventory_snapshots.csv
│   ├── plants.csv
│   └── production_batches.csv
├── src/data_api/
│   ├── __init__.py
│   ├── __main__.py
│   ├── app.py
│   ├── cli.py
│   ├── config.py
│   ├── db.py
│   ├── etl_seed.py
│   ├── routes/
│   │   ├── __init__.py
│   │   └── v1.py
│   ├── schemas.py
│   └── security.py
├── tests/
│   └── test_data_api.py
├── .env.example
├── .gitignore
├── LICENSE
├── pyproject.toml
├── README.md
└── requirements.txt
```

## 8. Dataset Information and Source

`data/sample/` contains **synthetic pharmaceutical manufacturing datasets**:
- `plants.csv`: 4 regional formulation, sterile injectable, biologics, and packaging plants (`PLT-01`..`PLT-04`).
- `production_batches.csv`: 8 production batches (`BCH-1001`..`BCH-1008`) with produced units, defect counts, batch costs, and QA release status.
- `inventory_snapshots.csv`: 4 SKU safety-stock snapshots across all plants.

## 9. Prerequisites

- Python `3.11+` (verified locally on Python `3.13.0` and SQLite `3.45.3`)
- `pip` and `git`

## 10. Installation and Setup

```bash
git clone https://github.com/shaikyaseenm/curated-data-api-service.git
cd curated-data-api-service
python -m venv .venv
python -m pip install -r requirements.txt pytest flake8
```

## 11. Configuration

Copy `.env.example` to `.env` for local runs (never commit `.env`):
- `DATA_API_DB_PATH`: SQLite file path (default: `runtime/pharma_analytics.db`)
- `DATA_API_VIEWER_KEY`, `DATA_API_ANALYST_KEY`, `DATA_API_ADMIN_KEY`: API keys mapped to RBAC roles (local development fallback strings are strictly for local testing).

## 12. Database Setup

Initialize and seed the SQLite database:

```bash
PYTHONPATH=src python -m data_api seed --data-dir data/sample --db runtime/pharma_analytics.db
```

## 13. Step-by-Step Execution Instructions

```bash
# 1. Seed warehouse
PYTHONPATH=src python -m data_api seed --data-dir data/sample --db runtime/pharma_analytics.db

# 2. Start local FastAPI server (interactive Swagger UI at http://127.0.0.1:8000/docs)
PYTHONPATH=src python -m data_api serve --host 127.0.0.1 --port 8000 --db runtime/pharma_analytics.db
```

## 14. Usage Examples

Querying endpoints with `curl`:

```bash
# Public health check
curl -s http://127.0.0.1:8000/api/v1/health

# Viewer paginated plant list
curl -s -H "X-API-Key: dev-viewer-key-local" "http://127.0.0.1:8000/api/v1/plants?limit=2&offset=0"

# Analyst plant yield KPIs
curl -s -H "Authorization: Bearer dev-analyst-key-local" http://127.0.0.1:8000/api/v1/kpis/plant-yield
```

## 15. Data Processing and Transformation Logic

- `GET /api/v1/kpis/plant-yield` joins `plants` and `production_batches` to compute:
  - `yield_rate_pct = (SUM(units_produced) - SUM(units_defective)) * 100.0 / SUM(units_produced)`
  - `cost_per_good_unit_usd = SUM(batch_cost_usd) / (SUM(units_produced) - SUM(units_defective))`

## 16. Testing and Validation

```bash
python -m flake8 src tests --max-line-length=100
PYTHONPATH=src python -m pytest -v
```

Verified local test results:
- `flake8`: exited `0` (0 warnings/errors)
- `pytest`: `4 passed` (`test_health_and_authentication`, `test_rbac_authorization_and_pagination`, `test_admin_ingest_validation_and_audit_log`, `test_cli_seed_command`)

## 17. Expected Results

Verified CLI seed and `TestClient` API smoke output:

```text
Seeded curated warehouse at runtime/pharma_analytics.db: {'plants': 4, 'production_batches': 8, 'inventory_snapshots': 4}
HEALTH: {'status': 'ok', 'service': 'curated-data-api-service', 'version': '0.1.0', 'database_ready': True}
```

## 18. Workflow & Output Examples

Actual verified JSON payload returned by `GET /api/v1/kpis/plant-yield`:

```json
[
  {
    "plant_id": "PLT-03",
    "plant_name": "Austin Biologics Facility",
    "region": "North America",
    "batch_count": 2,
    "total_units_produced": 13200,
    "total_units_defective": 102,
    "yield_rate_pct": 99.23,
    "defect_rate_pct": 0.77,
    "total_cost_usd": 246000.0,
    "cost_per_good_unit_usd": 18.78
  },
  {
    "plant_id": "PLT-01",
    "plant_name": "Hyderabad Formulation Unit",
    "region": "APAC",
    "batch_count": 3,
    "total_units_produced": 38000,
    "total_units_defective": 320,
    "yield_rate_pct": 99.16,
    "defect_rate_pct": 0.84,
    "total_cost_usd": 149000.0,
    "cost_per_good_unit_usd": 3.95
  }
]
```

## 19. Troubleshooting

- **`401 Unauthorized`:** Include either `X-API-Key` or `Authorization: Bearer <key>` header.
- **`403 Forbidden`:** Verify your API key's role meets the endpoint requirement (`analyst` for KPIs, `admin` for `POST` ingestion and audit logs).

## 20. Future Improvements

- Replace static API keys with OAuth2 / OIDC JWT verification for enterprise SSO integration.
- Add rate limiting (`slowapi`) and Redis response caching for high-traffic KPI endpoints.

## 21. License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.
