<p align="center">
  <img src="./public/sg-logo.png" alt="SentinelGraph — Ethereum Wallet Intelligence" width="120" style="border-radius: 22px;" />
</p>

<h1 align="center">SentinelGraph</h1>

<p align="center">
  <strong>AI-Native Ethereum Wallet Intelligence &amp; Suspicious Activity Detection Infrastructure — REST API, MCP Streamable HTTP Server, Grounded AI Investigator &amp; Next.js Analyst Cockpit</strong>
</p>

<p align="center">
  <a href="https://sentinelgraph.joshuatochinwachi.online"><img src="https://img.shields.io/badge/🌐%20Web%20UI-sentinelgraph.joshuatochinwachi.online-00ff88?style=for-the-badge&labelColor=0a0a0a" alt="Web UI" /></a>&nbsp;
  <a href="https://sentinelgraph-mcp.joshuatochinwachi.online"><img src="https://img.shields.io/badge/🤖%20MCP%20Server-Streamable%20HTTP-00ff88?style=for-the-badge&labelColor=0a0a0a" alt="MCP Server" /></a>&nbsp;
  <a href="https://sentinelgraph.joshuatochinwachi.online/docs"><img src="https://img.shields.io/badge/📖%20Live%20Docs-User%20Guide-00ff88?style=for-the-badge&labelColor=0a0a0a" alt="Live Docs" /></a>&nbsp;
  <a href="./docs/SENTINELGRAPH_DOCUMENTATION.md"><img src="https://img.shields.io/badge/📐%20Full%20Spec-Architecture-00ff88?style=for-the-badge&labelColor=0a0a0a" alt="Specification" /></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-0.168-009688?style=flat-square&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/MCP-2.3.0-00ff88?style=flat-square" />
  <img src="https://img.shields.io/badge/Next.js-15-black?style=flat-square&logo=next.js&logoColor=white" />
  <img src="https://img.shields.io/badge/React-19-61DAFB?style=flat-square&logo=react&logoColor=black" />
  <img src="https://img.shields.io/badge/TypeScript-5-3178C6?style=flat-square&logo=typescript&logoColor=white" />
  <img src="https://img.shields.io/badge/PostgreSQL-16-4169E1?style=flat-square&logo=postgresql&logoColor=white" />
  <img src="https://img.shields.io/badge/dbt-Core-FF694B?style=flat-square&logo=dbt&logoColor=white" />
  <img src="https://img.shields.io/badge/Railway%20+%20Vercel-Deployed-0B0D0E?style=flat-square" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" />
</p>

---

> **SentinelGraph** (Analytic Sages Data Engineering Capstone — Project 06) is an auditable, read-only **Ethereum mainnet wallet intelligence and suspicious activity detection platform**. It extracts real on-chain transactions from Etherscan V2 and official U.S. Treasury sanctions lists (OFAC SDN), transforms and validates them through a 4-schema PostgreSQL + dbt warehouse with 12 automated Data Quality checks, evaluates 8 deterministic risk rules (`R-01`–`R-08`) with row-level `tx_hash` evidence, and exposes the entire intelligence stack across a **FastAPI REST API**, a **Streamable HTTP MCP Server**, a **Grounded Multi-Provider AI Investigator**, and a **Next.js 15 Analyst Cockpit**.

---

## 📖 Table of Contents

- [🌐 Live Production Endpoints](#-live-production-endpoints)
- [🧭 Plain-English Overview (For Non-Technical Readers)](#-plain-english-overview-for-non-technical-readers)
- [🔍 Verifiable Evidence & Zero-Fabrication Guarantees](#-verifiable-evidence--zero-fabrication-guarantees)
- [🏛️ Grand System Architecture](#️-grand-system-architecture)
- [✨ Feature Highlights](#-feature-highlights)
- [⚙️ Backend — Explicit ETL Pipeline & Intelligence Engine](#️-backend--explicit-etl-pipeline--intelligence-engine)
  - [1. Extraction Layer (`extract/`)](#1-extraction-layer-extract)
  - [2. Transformation Layer (`transform/` & `dbt/`)](#2-transformation-layer-transform--dbt)
  - [3. Loading Layer (`load/`)](#3-loading-layer-load)
  - [4. Data Quality Suite (`dq/`)](#4-data-quality-suite-dq)
  - [5. Deterministic Risk & Graph Engine (`engine/`)](#5-deterministic-risk--graph-engine-engine)
  - [6. Multi-Provider AI Cascade & Grounding Verifier (`ai_client/`)](#6-multi-provider-ai-cascade--grounding-verifier-ai_client)
  - [7. FastAPI REST Gateway & 1-Hour Auto-Refresh (`api/` & `services/`)](#7-fastapi-rest-gateway--1-hour-auto-refresh-api--services)
- [🤖 Model Context Protocol (MCP) Server (`mcp_server/`)](#-model-context-protocol-mcp-server-mcp_server)
- [🖥️ Frontend — Next.js Analyst Cockpit (`web/`)](#️-frontend--nextjs-analyst-cockpit-web)
- [🗄️ Database Schema & ERD](#️-database-schema--erd)
- [📂 Project Structure & Module Mapping](#-project-structure--module-mapping)
- [🔧 Complete Tech Stack](#-complete-tech-stack)
- [🌐 Deployment Topology](#-deployment-topology)
- [⚙️ Environment Variables Reference](#️-environment-variables-reference)
- [🚀 Setup & Running Locally](#-setup--running-locally)
- [🧪 Testing, Quality Gates & Live Smoke Suite](#-testing-quality-gates--live-smoke-suite)
- [📚 Documentation Library](#-documentation-library)
- [🗺️ Roadmap](#-roadmap)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)
- [👤 Developer](#-developer)

---

## 🌐 Live Production Endpoints

| Surface | Live URL | Purpose |
| --- | --- | --- |
| **Next.js Analyst UI (Vercel)** | https://sentinelgraph.joshuatochinwachi.online | Watchlist dashboard, wallet inspection, evidence tables, AI chat, live `/docs` |
| **MCP Server (Railway)** | https://sentinelgraph-mcp.joshuatochinwachi.online/mcp | Remote `streamable-http` MCP endpoint for Claude, Cursor &amp; AI agents |

---

## 🧭 Plain-English Overview (For Non-Technical Readers)

Blockchain transactions are public, yet investigating whether an Ethereum wallet exhibits unusual or high-risk activity is surprisingly hard for three reasons:

1. **Raw block explorers** show thousands of hexadecimal rows without summarizing velocity, counterparty concentration, or multi-hop relationships.
2. **Black-box risk scores** often output a bare number (`82/100`) without showing *which* transactions caused it or what data was missing.
3. **Generic AI chatbots** frequently invent transaction hashes, balances, or dates when asked about a wallet.

**SentinelGraph solves all three by separating facts, deterministic math, and AI explanation:**

- **100% Real Mainnet & Sanctions Data:** Every transaction comes from Ethereum mainnet (Etherscan V2) and every sanctions label comes from official U.S. Treasury **OFAC SDN** XML files. Nothing in the live database is ever fabricated.
- **Evidence-First Scoring:** A transparent rule engine evaluates 8 clearly defined rules (`R-01`–`R-08`). Every finding links directly to the exact `tx_hash` rows and Etherscan URLs that triggered it.
- **Observed vs. Inferred Separation:** Direct on-chain transfers and official OFAC matches are tagged **`OBSERVED`**. Multi-hop paths and clustered wallet groups are tagged **`INFERRED`**, so analysts never confuse direct proof with graph proximity.
- **Neutral, Non-Accusatory Language:** SentinelGraph reports **review priority** (`LOW`, `MODERATE`, `ELEVATED`, `HIGH`, or `INSUFFICIENT_DATA`) using neutral phrasing (*"pattern consistent with"*, *"warrants review"*), never legal determinations of criminal guilt.
- **Any Random Wallet On-Demand:** Paste any `0x...` Ethereum address into the search bar and SentinelGraph automatically fetches its history from Etherscan, normalizes it into PostgreSQL, runs the rules, and opens a full investigative report in seconds.

---

## 🔍 Verifiable Evidence & Zero-Fabrication Guarantees

Every risk score and AI response produced by SentinelGraph is independently auditable:

1. **Immutable Raw Capture (`raw.provider_records`):** Every raw JSON record returned by Etherscan V2 is stored with a SHA-256 response digest (`raw.api_fetches`) and a deterministic natural key so `core.*` tables can be wiped and rebuilt identically (`sg rebuild-core`).
2. **Cryptographic Scoring Lineage (`risk.scoring_runs`):** Every scoring run hashes both its canonical `WalletWindow` input (`input_hash`) and its resulting findings (`output_hash`) along with the `ruleset_version` (`2026.12.0`).
3. **Row-Level Transaction Evidence (`risk.finding_evidence`):** Every finding stores concrete `(tx_hash, address_from, address_to, amount_display, block_time)` rows linking directly to `https://etherscan.io/tx/<tx_hash>`.
4. **Honest `INSUFFICIENT_DATA` Handling:** Wallets with fewer than 10 movements in the scoring window (or intentionally capped high-volume DeFi routers) display `INSUFFICIENT_DATA` (`N/A`) rather than an invented score.
5. **Deterministic AI Grounding (`grounding.py`):** After the AI generates a response, a deterministic post-processor checks every `0x` transaction hash and `0x` address in the text against the turn's tool outputs (`grounded: true`, `ungrounded: 0`).

---

## 🏛️ Grand System Architecture

SentinelGraph is architected as a decoupled, multi-layer data engineering platform where raw blockchain data flows through explicit **Extract → Transform → Load → dbt Marts → Risk Engine → API / MCP / AI / UI** layers.

```mermaid
flowchart LR
  subgraph Sources["1. External Data Sources"]
    ES["Etherscan V2 API\n(txlist, txlistinternal, tokentx, eth_getCode)"]
    BS["Blockscout PRO\n(DQ-05 Reconciliation)"]
    OFAC["OFAC SDN_ADVANCED.XML\n(Official U.S. Treasury List)"]
  end

  subgraph ETL["2. Python ETL Pipeline"]
    E["extract/\nRate Limiter · Adaptive Bisection\nEtherscan · Blockscout · OFAC XML"]
    T["transform/\nSanitization · uint256 Validation\nQuarantine · Raw Replay"]
    L["load/\nIdempotent Raw Store\nCoverage · OFAC Snapshot Loader"]
    E --> T --> L
  end

  subgraph DB["3. PostgreSQL 16 (4 Schemas + dbt Marts)"]
    OPS["ops.*\nruns · jobs · dq_results · chat_traces"]
    RAW["raw.*\napi_fetches · provider_records"]
    CORE["core.*\naddresses · transactions · token_transfers · labels"]
    MARTS["marts.* (dbt)\nint_value_movements · mart_wallet_* · mart_counterparty_stats"]
    RISK["risk.*\nscoring_runs · findings · finding_evidence"]
    L --> RAW
    L --> OPS
    T --> CORE
    CORE --> MARTS
  end

  subgraph Intel["4. Intelligence & Serving"]
    ENG["engine/\nDeterministic Rules R-01..R-08\nNetworkX Ego Graph · Scoring"]
    API["api/\nFastAPI REST Gateway\nAuth · Rate Limit · 1h Auto-Refresh"]
    AI["ai_client/\nGroq -> Gemini -> OpenRouter\n+ Grounding Verifier"]
    CORE --> ENG
    MARTS --> ENG
    ENG --> RISK
    RISK --> API
    CORE --> API
    MARTS --> API
    API --> AI
  end

  subgraph Clients["5. Clients"]
    MCP["mcp_server/\n11 Tools · 8 Resources · 4 Prompts\n(Streamable HTTP / stdio)"]
    UI["web/\nNext.js 15 Analyst Cockpit\n(Vercel)"]
    EXT["External MCP Clients\n(Claude · Cursor · Antigravity)"]
    API --> MCP
    API --> UI
    MCP --> EXT
  end

  ES --> E
  BS --> E
  OFAC --> E
```

---

## ✨ Feature Highlights

| Feature | Description |
| --- | --- |
| ⏱️ **1-Hour Automatic Refresh** | Background watchdog checks every 5 minutes and automatically syncs watchlist wallets, runs DQ checks, and refreshes scores whenever data reaches 1 hour old. |
| ⚡ **Auto-Ingest Any Random Wallet** | Paste any `0x...` address in the UI (or call `POST /api/v1/wallets/{addr}/ingestion`) to automatically extract, normalize, and score its Ethereum history in seconds. |
| 🧱 **Explicit ETL Package Layout** | Clean separation into `extract/`, `transform/`, `load/`, `dq/`, `engine/`, `services/`, `api/`, `mcp_server/`, and `ai_client/`. |
| 🛡️ **Rate-Limit & Reorg Safety** | Token-bucket rate limiter, daily call budget tracker, exponential backoff, 64-block finality buffer, and adaptive block-range bisection on dense wallets. |
| 🧪 **12 Automated Data Quality Checks** | Python `DQ-01`–`DQ-12` suite (address regex, non-negative amounts, Etherscan-vs-Blockscout `DQ-05` reconciliation, freshness SLA) + 16 dbt schema tests. |
| ⚖️ **Deterministic Explainable Scoring** | 8 versioned rules (`R-01`–`R-08`) with `OBSERVED` vs. `INFERRED` tagging, infrastructure hub exclusion, and canonical `input_hash`/`output_hash`. |
| 🤖 **MCP Server (`2026-07-28`)** | 11 tools, 8 resources, and 4 prompts over Streamable HTTP (`/mcp`) and `stdio`, cleanly backed by the REST API. |
| 🧠 **Grounded Multi-Provider AI** | Cascades across `Groq` → `Gemini` → `OpenRouter` with 7 live investigation tools, a live Tool Trace panel, and a deterministic Grounding Verifier. |
| 🎨 **YieldSage-Inspired Dark Cockpit** | `#050505` pitch-black canvas with interactive `#00ff88` cursor spotlight, Lenis smooth scroll, mobile cards/drawer, and a 10-section `/docs` hub. |

---

## ⚙️ Backend — Explicit ETL Pipeline & Intelligence Engine

All backend Python code lives in `src/sentinelgraph/` and is organized into single-responsibility packages.

### 1. Extraction Layer (`extract/`)

Handles all external API communication, rate-limit protection, retries, and resumable block-window planning:

| Module | Responsibility |
| --- | --- |
| `extract/limiter.py` | `TokenBucketLimiter` (deterministic injectable clock/sleeper) + `DailyBudgetTracker` (`80,000` calls/day cap) |
| `extract/etherscan.py` | `EtherscanClient` for V2 `txlist`, `txlistinternal`, `tokentx`, `eth_getCode`, `eth_blockNumber`; `redact_params`; SHA-256 `compute_token_transfer_keys` surrogate keys |
| `extract/blockscout.py` | `BlockscoutClient` (`/v2/api`) + `reconcile_wallet_tokentx` for independent `DQ-05` cross-provider verification |
| `extract/ofac.py` | Streaming `download_ofac_xml` and `ET.iterparse` `parse_ofac_xml` extractor for `SDN_ADVANCED.XML` (extracts unique EVM addresses without loading 120+ MB XML into RAM) |
| `extract/planner.py` | `compute_safe_to_block` (64-block finality buffer), `compute_missing_ranges` gap planner, and `ingest_wallet_feed_resumable` adaptive block-range bisection |

```mermaid
sequenceDiagram
    autonumber
    participant P as extract/planner.py
    participant DB as ops.wallet_ingestion_coverage
    participant ES as extract/etherscan.py
    participant L as load/raw_store.py

    P->>DB: get_covered_ranges(wallet, feed)
    DB-->>P: Previously completed [from_block, to_block]
    P->>P: compute_missing_ranges() -> gaps[]
    loop Each missing block gap
        P->>ES: fetch page (rate-limited + retried)
        ES-->>P: records + response_sha256 + redacted_params
        alt records >= page_size and range splittable
            P->>P: Bisect [start, mid] & [mid+1, end]
        else Fits within page / cap
            P->>L: record_api_fetch() -> raw.api_fetches
            P->>L: insert_raw_records() -> raw.provider_records
            P->>L: record_wallet_coverage() -> COMPLETE | TRUNCATED
        end
    end
```

---

### 2. Transformation Layer (`transform/` & `dbt/`)

Converts untrusted raw provider JSON into validated, type-safe relational tables and analytical marts:

| Module | Responsibility |
| --- | --- |
| `transform/tx_normalizer.py` | Lowercase `0x` address/tx_hash regex validation, `Decimal` `parse_uint256` (never `float`), `sanitize_untrusted_text` (strips ASCII control & Unicode bidi chars for `*_untrusted` columns), `ops.rejected_records` quarantine, stablecoin allowlist matching, and `detect_address_kinds` (`EOA` vs. `CONTRACT`) |
| `transform/rebuild.py` | `rebuild_core_from_raw` — wipes `core.*` transfer tables and reconstructs them identically from immutable `raw.provider_records` |
| `dbt/models/` | 7 SQL models (`int_value_movements`, `int_activity_events`, `mart_wallet_daily_activity`, `mart_wallet_hourly_activity`, `mart_wallet_edges_daily`, `mart_counterparty_stats`, `mart_label_matches`) + 16 schema tests |

---

### 3. Loading Layer (`load/`)

Handles idempotent persistence into PostgreSQL `raw`, `ops`, and `core` schemas:

| Module | Responsibility |
| --- | --- |
| `load/raw_store.py` | `start_ingestion_run`, `finish_ingestion_run`, `record_api_fetch`, `insert_raw_records` (`ON CONFLICT DO NOTHING` deduplication), and `record_wallet_coverage` |
| `load/ofac_loader.py` | `load_ofac_snapshot` — SHA-256 snapshot deduplication (`changed: False` no-op if unchanged) and non-destructive deactivation (`is_active = FALSE`) for addresses removed from newer OFAC releases |

---

### 4. Data Quality Suite (`dq/`)

`dq/checks.py` runs **12 automated checks (`DQ-01`–`DQ-12`)** and persists results into `ops.dq_results`:
- Address & `tx_hash` regex validation (`DQ-01`, `DQ-02`)
- Non-negative wei/token amounts (`DQ-03`)
- Orphaned `raw` / `core` referential integrity (`DQ-04`)
- Cross-provider Etherscan vs. Blockscout `tokentx` reconciliation (`DQ-05`)
- Label snapshot currency, coverage gaps, freshness SLA (`36h`), and scoring determinism checks (`DQ-06`–`DQ-12`)

---

### 5. Deterministic Risk & Graph Engine (`engine/`)

Pure, side-effect-free Python modules operating on a `WalletWindow` dataclass:

| Rule | Name | Category | Evidence Kind | Max Points |
| --- | --- | --- | --- | :---: |
| `R-01` | Newly Active / Low-Age High-Value | Behavioral | `OBSERVED` | 12 |
| `R-02` | High-Frequency Burst Activity | Behavioral | `OBSERVED` | 15 |
| `R-03` | Large Value Transfer Outlier | Value | `OBSERVED` | 15 |
| `R-04` | Direct Sanctioned Counterparty Touch (OFAC) | Sanctions | `OBSERVED` | 45 |
| `R-05` | Indirect (2-Hop) Sanctioned Exposure | Graph | `INFERRED` | 25 |
| `R-06` | Rapid Pass-Through / Forwarding | Behavioral | `OBSERVED` | 20 |
| `R-07` | High Fan-Out / Fan-In Concentration | Graph | `OBSERVED` | 15 |
| `R-08` | Novel Counterparty Spike | Behavioral | `OBSERVED` | 12 |

- **Review Priority Bands:** `INSUFFICIENT_DATA` (`< 10` movements or capped) · `LOW` (`0–19`) · `MODERATE` (`20–44`) · `ELEVATED` (`45–69`) · `HIGH` (`70–100`).
- **Hub Dampening (`engine/graph.py`):** Known high-volume routers (`HIGH_VOLUME_ENTITY`, `KNOWN_INFRASTRUCTURE` in `config/protocol_registry.yaml`) are excluded as bridge nodes in multi-hop graph traversal so legitimate DeFi usage never causes false-positive transitive guilt.

---

### 6. Multi-Provider AI Cascade & Grounding Verifier (`ai_client/`)

```mermaid
flowchart TD
    Q([Analyst Question]) --> Loop["run_agent_turn()\n7 Backend Tools · Up to 8 Iterations"]
    Loop --> P1{Try Groq}
    P1 -->|OK| Tools
    P1 -->|429 / 503 / Error| P2{Try Gemini}
    P2 -->|OK| Tools
    P2 -->|429 / 503 / Error| P3{Try OpenRouter}
    P3 -->|OK| Tools
    P3 -->|All Failed| Fail[Return explicit 503 PROVIDER_UNAVAILABLE]
    Tools["Execute Backend Tool(s)\n(get_wallet_risk_score, profile, relationships...)"] --> Answer[Draft Neutral Answer]
    Answer --> Ground["check_grounding()\nVerify every 0x tx_hash & 0x address\nagainst tool outputs"]
    Ground --> Trace["Persist to ops.chat_traces\nReturn answer + tool_trace + grounding badge"]
```

---

### 7. FastAPI REST Gateway & 1-Hour Auto-Refresh (`api/` & `services/`)

`api/main.py` manages the FastAPI app lifespan, CORS, `X-API-Key` SHA-256 auth (`api/auth.py`), sliding-window rate limiting, structured `structlog` logging (`logging_config.py`), and background tasks:

- **1-Hour Auto-Refresh Watchdog (`_auto_refresh_loop` + `services/refresh_service.py`):** Wakes every 5 minutes, seeds `ops.dq_results` on startup if empty, and checks U.S. Treasury's live `SDN_ADVANCED.XML` for OFAC updates while refreshing all 12 benchmark watchlist wallets + DQ + scores whenever latest coverage reaches `1 hour` old.
- **Fast On-Demand Ingestion (`services/job_worker.py`):** `POST /api/v1/wallets/{address}/ingestion` (default daily limit `100` per key) queues a `WALLET_INGEST` job in `ops.jobs`, runs it immediately via FastAPI `BackgroundTasks`, and emits live milestone progress (`percent`, `stage`, `label`, `records_fetched`) to `GET /api/v1/jobs/{job_id}`.

| Endpoint Group | Routes |
| --- | --- |
| **Root & Probes** | `GET /`, `GET /favicon.ico`, `GET /health`, `GET /ready`, `GET /api/v1/status` |
| **Wallets & Profiles** | `GET /api/v1/wallets`, `GET /api/v1/wallets/{address}`, `GET /api/v1/wallets/{address}/profile`, `GET /api/v1/wallets/{address}/activity`, `GET /api/v1/wallets/{address}/transactions`, `GET /api/v1/wallets/{address}/counterparties` |
| **Risk & Evidence** | `GET /api/v1/wallets/{address}/risk`, `GET /api/v1/wallets/{address}/risk-interactions`, `GET /api/v1/evidence/{finding_id}` |
| **Graph & Paths** | `GET /api/v1/wallets/{address}/relationships`, `GET /api/v1/wallets/{a}/common-counterparties/{b}`, `GET /api/v1/paths` |
| **Ingestion & Jobs** | `POST /api/v1/wallets/{address}/ingestion`, `GET /api/v1/jobs/{job_id}` |
| **Methodology & DQ** | `GET /api/v1/ruleset`, `GET /api/v1/rules`, `GET /api/v1/rules/{rule_id}`, `GET /api/v1/labels/sources`, `GET /api/v1/labels/{address}`, `GET /api/v1/data-quality/latest` |
| **AI Investigator** | `POST /api/v1/chat` |

---

## 🤖 Model Context Protocol (MCP) Server (`mcp_server/`)

SentinelGraph exposes a first-class **MCP server** (`src/sentinelgraph/mcp_server/server.py`) built with `mcp==2.3.0` over **Streamable HTTP**.

- **Production Streamable HTTP:** `https://sentinelgraph-mcp.joshuatochinwachi.online/mcp`
- **Local `stdio`:** `python -m sentinelgraph.mcp_server.server`
- **API-Backed:** Every tool calls the versioned FastAPI REST API (`SG_API_BASE_URL`) over `httpx` with structured timing/error logs—never bypassing validation or querying Postgres directly.

### 16 MCP Tools (Full Frontend Parity)

| Tool Name | Annotations | Description |
| --- | --- | --- |
| `list_watchlist_wallets` | `read_only` | List covered/watchlist wallets with optional band or address filter |
| `get_wallet_profile` | `read_only` | Behavioural metrics `M-01`..`M-18`, labels, and coverage |
| `get_wallet_risk_score` | `read_only` | Deterministic score (`0–100`), band, ruleset version, and findings |
| `detect_suspicious_transactions` | `read_only` | Rule findings with concrete `tx_hash` evidence rows and Etherscan URLs |
| `explain_wallet_risk_factors` | `read_only` | Neutral score explanation, breakdown, and rule limitations |
| `identify_high_risk_interactions` | `read_only` | Direct (`R-04`, `OBSERVED`) and 2-hop (`R-05`, `INFERRED`) sanctions exposure |
| `get_wallet_relationships` | `read_only` | Bounded 1–3 hop ego graph (`OBSERVED` edges + `INFERRED` groups) |
| `get_wallet_counterparties` | `read_only` | Top counterparties ranked by `distinct_tx_count` and native ETH value |
| `get_common_counterparties` | `read_only` | Shared counterparties and Jaccard similarity between two wallets |
| `get_wallet_transactions` | `read_only` | Cursor-paginated normalized ETH, internal, and ERC-20 transfers |
| `find_connection_paths` | `read_only` | Bounded shortest observed transfer paths (up to 4 hops) |
| `request_wallet_ingestion` | `budgeted` | Queue full-history (`days=365`) ingestion + normalization + scoring into Postgres (with optional `wait_seconds` up to 25s) |
| `get_job_status` | `read_only` | Poll status, percent progress, stage label, and `records_fetched` for a `job_id` |
| `get_data_status` | `read_only` | System freshness, OFAC snapshot date, and core transaction counts |
| `get_data_quality_checks` | `read_only` | Latest automated Data Quality suite results (`DQ-01`..`DQ-12`) |
| `get_ruleset_and_rules` | `read_only` | Active deterministic ruleset version, SHA-256, and `R-01`–`R-08` definitions |

### 8 MCP Resources & 4 Prompts

- **Resources:** `sentinelgraph://methodology/scoring`, `sentinelgraph://methodology/rules`, `sentinelgraph://methodology/vocabulary`, `sentinelgraph://labels/sources`, `sentinelgraph://status/freshness`, `sentinelgraph://status/dq`, `sentinelgraph://wallets/{address}/summary`, `sentinelgraph://wallets/{address}/evidence`.
- **Prompts:** `investigate_wallet`, `compare_wallets`, `sanctions_exposure_check`, `explain_finding`.

> See [`docs/MCP_CONNECT.md`](./docs/MCP_CONNECT.md) or [`/docs#mcp`](https://sentinelgraph.joshuatochinwachi.online/docs#mcp) for Claude Connectors & Cursor JSON setup.

---

## 🖥️ Frontend — Next.js Analyst Cockpit (`web/`)

Built with **Next.js 15 (App Router)**, **React 19**, **TypeScript 5**, **Tailwind CSS**, **Framer Motion**, and **Lenis**:

| Route | Purpose |
| --- | --- |
| `/` | **Cinematic Landing Page** — Animated radar/graph hero, live telemetry strip, instant `0x` address search, interactive 3-mode showcase (`Risk & Graph`, `AI Chat`, `MCP`), audience breakdown & animated mascot promise |
| `/watchlist` | **Watchlist & Coverage Dashboard** — KPI cards, address search/auto-ingest, expanded-by-default Metrics & Plain-English Acronym Glossary, 6-step guide, band filter pills, mobile cards + desktop table |
| `/wallet/[address]` | **Wallet Investigation Report** — 30d/90d/180d window toggle, real-time ingestion progress bar with ETA & 30s animated patience banner, dense 30/90/180-bar Daily Activity + 24h UTC charts, 6-column Top Counterparties + 1-hop/2-hop Observed Graph Edges, Findings & Transactions |
| `/investigate` | **Investigator AI & Live MCP Simulator** — Continuous-loop macOS-framed MCP simulator (auto-collapsed when arriving from `?wallet=`), animated pointer to live chatbox, 6 starter prompts, multi-turn `session_id` memory, Tool Trace panel & Grounded badge |
| `/methodology` | **Risk Methodology & Rule Catalogue** — Live `R-01`–`R-08` rules, scoring bands, and neutral language policy |
| `/docs` | **Interactive 10-Section User & Developer Docs** — Sticky sidebar + mobile pills, expandable metric cards, plain-English terminology (`OFAC`, `User Wallet`, `High-Volume Router`), and copyable MCP setup |
| `/status` | **System & Data Quality Status** — Live coverage count, core transactions, OFAC snapshot SHA-256 + Treasury publish date note, and `DQ` check results |

---

## 🗄️ Database Schema & ERD

PostgreSQL 16 organized into 4 core schemas (`ops`, `raw`, `core`, `risk`) plus dbt analytical `marts`:

```mermaid
erDiagram
    INGESTION_RUNS ||--o{ API_FETCHES : "tracks"
    API_FETCHES ||--o{ PROVIDER_RECORDS : "contains"
    PROVIDER_RECORDS ||--o{ TRANSACTIONS : "normalizes"
    PROVIDER_RECORDS ||--o{ TOKEN_TRANSFERS : "normalizes"
    LABEL_SOURCES ||--o{ ADDRESS_LABELS : "versions"
    SCORING_RUNS ||--o{ FINDINGS : "produces"
    FINDINGS ||--o{ FINDING_EVIDENCE : "cites"

    ADDRESSES {
        bigint address_id PK
        int chain_id
        text address
        text address_kind "EOA|CONTRACT|UNKNOWN"
        text entity_class "NONE|HIGH_VOLUME_ENTITY"
        boolean is_watched
    }
    TRANSACTIONS {
        int chain_id PK
        text tx_hash PK
        bigint block_number
        timestamptz block_time
        text from_address
        text to_address
        numeric value_wei
        text status
    }
    LABEL_SOURCES {
        int source_id PK
        text name "OFAC_SDN"
        text snapshot_sha256
        int record_count
        boolean is_current
    }
    SCORING_RUNS {
        uuid scoring_run_id PK
        text address
        numeric score
        text band
        text input_hash
        text output_hash
        timestamptz computed_at
    }
    FINDINGS {
        uuid finding_id PK
        uuid scoring_run_id FK
        text rule_id
        text evidence_kind "OBSERVED|INFERRED"
        numeric score_contribution
    }
```

---

## 📂 Project Structure & Module Mapping

```text
SentinelGraph/
│
├── src/sentinelgraph/                      # Python Backend, ETL & MCP Monorepo
│   ├── __init__.py                         # Package version
│   ├── config.py                           # Pydantic Settings (DB URL normalization, 1h auto-refresh, API/MCP config)
│   ├── db.py                               # SQLAlchemy engine factory & assert_safe_test_db() guard
│   ├── logging_config.py                   # Structured non-spammy structlog config + /health probe suppression
│   ├── cli.py                              # Typer CLI (`sg ingest-ofac`, `ingest-watchlist`, `dq`, `calibrate`, `rebuild`)
│   │
│   ├── extract/                            # [E] Extraction Layer
│   │   ├── __init__.py
│   │   ├── limiter.py                      # TokenBucketLimiter + DailyBudgetTracker
│   │   ├── etherscan.py                    # Etherscan V2 client (`txlist`, `txlistinternal`, `tokentx`, `eth_getCode`)
│   │   ├── blockscout.py                   # Blockscout PRO `/v2/api` client + DQ-05 reconciliation
│   │   ├── ofac.py                         # OFAC SDN_ADVANCED.XML streaming downloader & parser
│   │   └── planner.py                      # Finality buffer, gap planner & adaptive block-range bisection
│   │
│   ├── transform/                          # [T] Transformation Layer
│   │   ├── __init__.py
│   │   ├── tx_normalizer.py                # Address/uint256 validation, *_untrusted sanitization, quarantine, EOA/Contract
│   │   └── rebuild.py                      # Deterministic `core.*` replay from `raw.provider_records`
│   │
│   ├── load/                               # [L] Loading Layer
│   │   ├── __init__.py
│   │   ├── raw_store.py                    # Idempotent `raw.provider_records`, `raw.api_fetches`, `ops.wallet_ingestion_coverage`
│   │   └── ofac_loader.py                  # Versioned SHA-256 OFAC snapshot loader (`core.label_sources`, `core.address_labels`)
│   │
│   ├── dq/                                 # Data Quality Validation
│   │   └── checks.py                       # DQ-01..DQ-12 persisted to `ops.dq_results`
│   │
│   ├── engine/                             # Deterministic Risk & Graph Engine
│   │   ├── models.py                       # `WalletWindow`, `MovementRecord`, `FindingResult`, ruleset/vocab loaders
│   │   ├── profile.py                      # Behavioural metrics M-01..M-18
│   │   ├── rules.py                        # Rules R-01..R-08 with skip conditions & neutral limitations
│   │   ├── graph.py                        # NetworkX ego graph, hub exclusion, common counterparties, bounded paths
│   │   ├── scoring.py                      # Additive 0–100 scoring, bands, canonical `input_hash` / `output_hash`
│   │   ├── explain.py                      # Structured score formula & plain-English explanation renderer
│   │   └── r04.py                          # Direct OFAC match evaluator
│   │
│   ├── services/                           # Orchestration & Query Services
│   │   ├── risk_service.py                 # `load_wallet_window`, `get_wallet_risk`, `get_system_status`, meta builder
│   │   ├── api_service.py                  # Cursor pagination, live `int_value_movements` counterparties, job creation
│   │   ├── job_worker.py                   # Async `ops.jobs` executor + live progress_cb milestones for on-demand ingestion
│   │   └── refresh_service.py              # Startup DQ seeding + 1-hour OFAC SDN & watchlist auto-refresh pipeline
│   │
│   ├── api/                                # FastAPI REST Gateway
│   │   ├── auth.py                         # SHA-256 `X-API-Key` validation + proxy-aware X-Forwarded-For rate limiter
│   │   └── main.py                         # FastAPI app, lifespan scheduler, CORS, middleware, 20+ `/api/v1/*` routes
│   │
│   ├── mcp_server/                         # Model Context Protocol Server
│   │   └── server.py                       # Streamable HTTP: 16 tools, 8 resources, 4 prompts, input guards & IP rate limiter
│   │
│   └── ai_client/                          # Grounded AI Investigator
│       ├── loop.py                         # 7-tool cascade across Groq -> Gemini -> OpenRouter + multi-turn history
│       └── grounding.py                    # Deterministic tx_hash & address grounding verifier
│
├── dbt/                                    # SQL Transformation & Analytical Marts
│   ├── dbt_project.yml
│   ├── profiles.yml
│   └── models/
│       ├── staging/sources.yml
│       └── marts/                          # `int_value_movements`, `int_activity_events`, `mart_*` + `schema.yml`
│
├── migrations/                             # Alembic Schema Migrations
│   ├── env.py
│   └── versions/0001_initial_schemas_ops_core_risk.py
│
├── config/                                 # Versioned YAML Rules & Registries
│   ├── ruleset.yaml                        # Ruleset `2026.12.0` thresholds & weights
│   ├── vocabulary.yaml                     # Neutral language policy terms
│   ├── watchlist.yaml                      # 12 curated benchmark wallets
│   ├── stablecoins.yaml                    # Allowlisted stablecoin contracts (USDC, USDT, DAI)
│   ├── protocol_registry.yaml              # High-volume DeFi routers excluded from transitive guilt
│   └── llm_providers.yaml                  # Verified free-tier LLM cascade models
│
├── web/                                    # Next.js 15 Analyst UI (Vercel)
│   ├── package.json
│   ├── public/sg-logo.png
│   └── src/
│       ├── app/
│       │   ├── layout.tsx                  # Root layout + MouseGradientBackground + LenisProvider
│       │   ├── icon.svg                    # Vector favicon
│       │   ├── error.tsx                   # Client error recovery boundary
│       │   ├── page.tsx                    # Watchlist & Coverage dashboard
│       │   ├── wallet/[address]/page.tsx   # Wallet detail 5-tab cockpit, ingestion progress bar & dense 30/90/180 bars
│       │   ├── investigate/page.tsx        # AI Investigator chat, animated pointer, ?wallet= prefill & MCP simulator
│       │   ├── methodology/page.tsx        # Rules & scoring bands page
│       │   ├── docs/page.tsx               # 10-section docs hub + iPhone 14 Pro Claude MCP setup demo
│       │   └── status/page.tsx             # Pipeline & Data Quality status page
│       ├── components/
│       │   ├── ui.tsx                      # Chips, badges, UTC formatters, SentinelLogo, NavHeader
│       │   ├── MouseGradientBackground.tsx # Interactive cursor-following emerald/amber glow canvas
│       │   ├── LenisProvider.tsx           # Smooth wheel scrolling
│       │   ├── MotionPrimitives.tsx        # Framer Motion `Reveal` + smart wheel scroll chaining
│       │   ├── InvestigatorWalkthrough.tsx # Continuous-loop MCP & AI walkthrough simulator
│       │   ├── McpPhoneDemo.tsx            # Looping iPhone 14 Pro Claude + SentinelGraph MCP typing demo
│       │   ├── OnboardingGuide.tsx         # Dismissible contextual guides
│       │   ├── WatchlistGlossary.tsx       # Expanded-by-default column, 90d window & plain-English acronym glossary
│       │   └── MarkdownMessage.tsx         # Clean AI response markdown renderer
│       └── lib/
│           ├── api.ts                      # Typed REST API client
│           └── types.ts                    # TypeScript interfaces matching live backend schemas
│
├── scripts/
│   ├── smoke_prod.py                       # 24-check live production verification (REST, Chat, MCP)
│   └── spikes/                             # Phase 0 provider, OFAC, Blockscout & MCP spikes
│
├── tests/                                  # Unit & Integration Tests (`pytest`)
│   ├── unit/
│   └── integration/
│
├── docs/                                   # Architecture, Data Model, Methodology & Study Guides
├── public/sg-logo.png                      # Brand Logo
├── pyproject.toml                          # Hatchling package metadata & tool config
├── requirements.txt                        # Pinned Railway production dependencies
├── alembic.ini                             # Alembic configuration
└── README.md                               # ← You are here
```

---

## 🔧 Complete Tech Stack

| Layer | Technology | Role |
| --- | --- | --- |
| **Backend & ETL** | Python 3.11, FastAPI, Uvicorn, Pydantic v2, httpx, structlog | Extraction, transformation, loading, REST API & structured logging |
| **Database & Marts** | PostgreSQL 16, SQLAlchemy 2.0, psycopg3, Alembic, dbt-core | 4-schema relational warehouse, migrations & SQL marts |
| **Graph & Scoring** | NetworkX, PyYAML, Decimal | Bounded ego graphs, shortest paths & deterministic scoring |
| **MCP & AI** | `mcp==2.3.0` (`2026-07-28`), Groq, Gemini, OpenRouter | Streamable HTTP / stdio MCP server + multi-provider AI cascade |
| **Frontend** | Next.js 15, React 19, TypeScript 5, Tailwind CSS, Framer Motion, Lenis | Responsive dark-mode analyst cockpit & live docs |
| **Hosting & CI** | Railway (Postgres, API, MCP), Vercel (Web), GitHub Actions (`ruff`, `mypy`, `pytest`) | Live production deployment & automated CI gates |

---

## 🌐 Deployment Topology

```mermaid
graph TD
    subgraph Vercel ["Vercel (Custom Domain)"]
        UI["Next.js 15 Web UI\nsentinelgraph.joshuatochinwachi.online"]
    end

    subgraph Railway ["Railway (3-Service Layout)"]
        API["sentinelgraph-api\nsentinelgraph-api.joshuatochinwachi.online\nFastAPI + 1h Refresh + Bg Jobs"]
        MCP["sentinelgraph-mcp\nsentinelgraph-mcp.joshuatochinwachi.online/mcp\nStreamable HTTP MCP"]
        PG[("PostgreSQL 16\nops · raw · core · marts · risk")]
    end

    subgraph External ["External Providers"]
        ES["Etherscan V2"]
        OFAC["OFAC SDN XML"]
        LLM["Groq · Gemini · OpenRouter"]
    end

    UI <-->|HTTPS REST| API
    MCP <-->|HTTPS httpx| API
    API <--> PG
    API <--> ES
    API <--> OFAC
    API <--> LLM
```

---

## ⚙️ Environment Variables Reference

See [`.env.example`](./.env.example) and [`web/.env.example`](./web/.env.example). Never commit `.env` or secrets.

```bash
# ─── Core & Database ────────────────────────────────────────────────────────
SG_ENV=local                                  # local | test | prod
DATABASE_URL=postgresql+psycopg://postgres:<password>@localhost:5432/sentinelgraph_dev
PYTHONPATH=/app/src                           # Required on Railway Railpack

# ─── Blockchain & Sanctions Data ────────────────────────────────────────────
ETHERSCAN_API_KEY=...
BLOCKSCOUT_API_KEY=...

# ─── AI Investigator Cascade ──────────────────────────────────────────────────
GROQ_API_KEY=...
GEMINI_API_KEY=...
OPENROUTER_API_KEY=...

# ─── API & MCP ──────────────────────────────────────────────────────────────
CORS_ORIGINS=https://sentinelgraph.joshuatochinwachi.online
MCP_TRANSPORT=streamable-http
SG_API_BASE_URL=https://<your-private-api-host>

# ─── Frontend (web/.env.local) ──────────────────────────────────────────────
NEXT_PUBLIC_API_BASE_URL=https://<your-private-api-host>
```

---

## 🚀 Setup & Running Locally

```powershell
# 1. Virtual environment & dependencies
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"

# 2. Migrate & seed real Ethereum + OFAC data
alembic upgrade head
sg ingest-ofac
sg ingest-watchlist --block-lookback 200000 --page-size 100
dbt build --project-dir dbt --profiles-dir dbt --target dev
sg dq
sg calibrate

# 3. Start REST API & MCP Server
uvicorn sentinelgraph.api.main:app --reload --port 8000
python -m sentinelgraph.mcp_server.server

# 4. Start Next.js Frontend
cd web
npm install
npm run dev
```

---

## 🧪 Testing, Quality Gates & Live Smoke Suite

```powershell
# Python lint, typecheck & unit/integration suite
ruff format --check src tests
ruff check src tests
mypy src
$env:SG_ENV = "test"
$env:DATABASE_URL = "postgresql+psycopg://postgres:<password>@localhost:5432/sentinelgraph_test"
pytest -q
Remove-Item Env:SG_ENV, Env:DATABASE_URL

# Frontend typecheck & production build
cd web; npm run typecheck; npm run build; cd ..

# Live production smoke test (24 checks across API, AI Chat & MCP)
python scripts/smoke_prod.py
```

---

## 📚 Documentation Library

| Document | Description |
| --- | --- |
| 🌐 [Live Interactive Docs](https://sentinelgraph.joshuatochinwachi.online/docs) | 10-section user & developer guide (plain English + MCP setup) |
| 🎓 [Defense Study Guide](./docs/DEFENSE_STUDY_GUIDE.md) | Grading rubric mapping, visual sketches, glossary & live demo script |
| 📐 [Full Technical Specification](./docs/SENTINELGRAPH_DOCUMENTATION.md) | Complete engineering spec & acceptance criteria |
| 🗄️ [Data Model](./docs/data-model.md) | 4-schema PostgreSQL + dbt marts & lineage |
| ⚖️ [Risk Scoring Methodology](./docs/methodology.md) | Rules `R-01`–`R-08`, bands & limitations |
| 🤖 [MCP Connection Guide](./docs/MCP_CONNECT.md) | Claude, Cursor & `stdio` / `streamable-http` setup |
| 🚀 [Deployment Guide](./docs/DEPLOYMENT.md) | Railway 3-service + Vercel deployment reference |

---

## 🗺️ Roadmap

- [x] Resumable Etherscan V2 + OFAC SDN XML + Blockscout PRO ETL (`extract/`, `transform/`, `load/`)
- [x] 7-model dbt warehouse + 16 schema tests + 12 Python DQ checks
- [x] Deterministic risk & NetworkX graph engine (`R-01`–`R-08`)
- [x] FastAPI REST API + 1-hour auto-refresh (with live OFAC SDN sync) + real-time on-demand ingestion progress
- [x] Live Streamable HTTP MCP Server (11 tools, 8 resources, 4 prompts)
- [x] Grounded multi-provider AI Investigator (`/investigate` + `grounding.py` + multi-turn session history)
- [x] YieldSage-inspired Next.js 15 UI + 10-section `/docs` + custom domains
- [ ] Multi-chain expansion (Base, Arbitrum, Optimism)
- [ ] Real-time ERC-20 fiat price oracle integration

---

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "feat: add your feature"`
4. Push to the branch and open a Pull Request

---

## 📄 License

MIT License — see [`LICENSE`](./LICENSE).

---

## 👤 Developer

**Joshua Tochukwu Nwachukwu** ([@joshuatochinwachi](https://github.com/joshuatochinwachi))

<p align="center">
  Built for verifiable on-chain intelligence ·
  <a href="https://sentinelgraph.joshuatochinwachi.online">sentinelgraph.joshuatochinwachi.online</a> ·
  <a href="https://sentinelgraph.joshuatochinwachi.online/docs">User &amp; MCP Docs</a> ·
  <a href="https://sentinelgraph-mcp.joshuatochinwachi.online">MCP Server</a>
</p>
