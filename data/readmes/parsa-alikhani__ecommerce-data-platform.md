# E-Commerce Data Platform: Transaction Processing and Analytics

## Project Overview

A Python and PostgreSQL platform for transactional commerce and reproducible sales analytics. It addresses concrete consistency problems: preventing overselling, making retries safe, preserving historical prices, allocating partial refunds exactly, and publishing analytical batches without losing late changes or exposing partial results.

The repository combines an operational relational database, a CLI, a synthetic-data generator, analytical SQL and a recoverable batch pipeline. Demonstration data is synthetic and payments are simulated.

## Key Features

- Normalized products/SKUs, brands/categories, users/roles, carts, orders, discounts, shipments, reviews and inventory movements.
- Atomic checkout, trusted price calculation, immutable order-item snapshots and integer EUR cents.
- Explicit row-lock hierarchy, stock constraints, operation-scoped idempotency and tested request replay.
- Successful payment simulation, cancellation restocking and quantity-based partial/full returns.
- Twenty named SQL reports covering sales, customer cohorts, repeat purchases, discounts, inventory and fulfillment.
- Full/incremental batches with retained staging, current dimensions, separate item/payment/refund facts and a transactional change queue.
- Sixteen data-quality gates, deterministic Faker profiles, pytest integration and configured CI.

## Tech Stack

| Component | Role |
|---|---|
| Python 3.11 | CLI, transactions, data generation and orchestration |
| PostgreSQL 18.6 | Relational constraints, locks, analytical SQL and batch publication |
| SQLAlchemy 2.x Core + psycopg | Explicit, parameterized database access |
| Alembic | Three versioned SQL migrations; current head `0003` |
| Faker | Seeded synthetic fixtures with configurable reference time |
| pytest + Ruff | PostgreSQL integration tests, lint and formatting |
| Docker Compose + GitHub Actions | Reproducible database configuration and CI workflow |

Exact runtime, test and build versions are in [requirements.lock](requirements.lock). The Python distribution is `ecommerce-data-platform`; internal imports remain `shop` and the CLI remains `shop`.

## System Architecture

```mermaid
flowchart LR
  CLI[Python CLI / services] --> O[(PostgreSQL commerce)]
  G[Deterministic synthetic data] --> O
  O --> Q[Transactional change queue]
  O --> R[Canonical SQL reports]
  Q --> S[Repeatable-read staging]
  O --> S
  S --> T[Reusable SQL transformations]
  T --> DQ[Quality / reconciliation]
  DQ --> A[(Analytics dimensions / facts)]
  DQ --> ACK[Atomic event acknowledgement]
```

SQL migrations are the schema source of truth. SQLAlchemy Core keeps lock acquisition, transaction boundaries and analytical grains explicit without maintaining a second ORM model. Operational and analytical schemas share PostgreSQL so extraction, publish and event acknowledgement can commit atomically.

## Database Design

The schema separates selections from purchases and current catalog prices from historical order-item snapshots. Products have SKU variants and multiple category memberships; discounts have explicit SKU eligibility. Captures and refunds use separate event grains, and every supported stock effect has a signed ledger reference.

```mermaid
erDiagram
  users ||--o{ carts : selects
  carts ||--o{ cart_items : contains
  brands ||--o{ products : groups
  products ||--o{ skus : variants
  products ||--o{ product_categories : classified
  categories ||--o{ product_categories : includes
  skus ||--o| inventory : balances
  users ||--o{ orders : purchases
  orders ||--|{ order_items : snapshots
  skus ||--o{ order_items : purchased
  discounts ||--o{ discount_skus : eligible
  skus ||--o{ discount_skus : scoped
  order_items ||--o{ applied_discounts : allocates
  orders ||--o| payments : captures
  payments ||--o{ refunds : reverses
  refunds ||--o{ refund_items : contains
  order_items ||--o{ refund_items : returns
  orders ||--o| shipments : fulfills
  skus ||--o{ inventory_movements : audits
```

This is the core relationship overview. The [complete ER diagram](docs/er-diagram.md) and [data dictionary](docs/data-dictionary.md) are generated from actual PostgreSQL columns, foreign keys, optionality and uniqueness constraints. Money is integer EUR cents; event times use `timestamptz` with UTC sessions. Checks, retained-history FKs and deferred financial reconciliation supplement service validation.

## Transaction Processing & Inventory Management

Checkout uses one READ COMMITTED transaction. It serializes the request key, locks the user before the cart, then locks products by product ID (`FOR SHARE`), SKUs by SKU ID (`FOR UPDATE`) and inventory by SKU ID (`FOR UPDATE`). Shared parent locks permit simultaneous purchases of different variants while preserving catalog eligibility. A SKU reparented outside the locked set causes a clean abort for retry.

Prices come from the database. Applied promotions use explicit scope, half-open validity windows, a minimum subtotal and deterministic sequential HALF_UP rounding. Checkout snapshots quantities/prices/discounts and decreases stock. Failure rolls back orders, ledger writes and request receipts together.

Finalization by user checks its receipt before obtaining or creating a cart; replay leaves subsequent carts untouched. Captures are simulated and unique per order. Unshipped cancellation restores inventory once and reverses captured money when present. Returns require confirmed delivery and allocate cumulative refunded quantities so the final return restores every cent exactly. Inactive cart items can still be removed with quantity zero. [Transaction design](docs/transaction-design.md) and [business rules](docs/business-rules.md) explain lifecycle and metric semantics.

## Data Engineering & Analytics Pipeline

Full refresh extracts all orders; incremental runs replace affected order facts using visible unacknowledged change events. Source changes and their notifications commit together. The pipeline acquires its runner lock before its repeatable-read snapshot and acknowledges exact selected event IDs with successful publication, avoiding unsafe MAX(timestamp)/sequence cursors.

Staging retains source keys and item snapshots. Current customer/SKU dimensions and a weighted category bridge support item facts; captures and refunds remain separate facts. A failed batch rolls back analytical changes and retains the queue, while independently committed run metadata records the failure. Sixteen quality gates check source/fact equality, financial allocations, references, accepted values, stock reconciliation, category weights and reference-time freshness.

The twenty [curated SQL reports](docs/analytics.md) query canonical operational metrics and run independently of warehouse publication. AOV is computed at order grain; returned sales restate the original order date, while cash flow uses payment/refund event dates. Multi-category revenue is fractionally attributed. See [pipeline behavior and limits](docs/pipeline.md) and [sample outputs](evidence/sample-reports.json).

## Testing & Performance Evaluation

The integration suite contains **57 PostgreSQL cases**, including simultaneous variant purchases, last-unit contention, rollback after writes, idempotent replay/conflicts, refund limits/rounding, shipment chronology, inactive-item removal, hand-calculated SQL, failed-batch recovery, out-of-commit-order events and incremental/full equivalence. Tests create isolated `commerce_test_*` databases and clean them up; they do not truncate an application database.

A recorded deterministic dataset contains **100,000 orders and 199,921 items**. Retained local warm-cache measurements on PostgreSQL 18.6 show:

| Selective query | Rows returned | Before median | After median |
|---|---:|---:|---:|
| Customer order history | 3 | 5.836 ms | 0.006 ms |
| Purchases of one SKU | 77 | 2.424 ms | 0.011 ms |

Each variant used a warmup and five `EXPLAIN (ANALYZE, BUFFERS)` runs; ordered results were checked for equality. Planning, network, index construction and concurrent writes are excluded. These are local selective-query observations, not application throughput or guaranteed performance. [Raw plans](evidence/benchmark/results.json), [method and tradeoffs](docs/performance.md), and the [verification record](docs/verification.md) distinguish retained measurements from newly executed checks. Docker/remote CI success is not inferred from configuration.

## Installation & Setup

Run from the repository root. Requires Python 3.11 and either Docker Compose or an existing PostgreSQL instance. Database URL passwords must be URL-encoded when they contain reserved characters.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.lock
pip install --no-deps --no-build-isolation -e .
cp .env.example .env
# Choose a local password and matching DATABASE_URL in .env.
set -a
. ./.env
set +a
docker compose up -d --wait
shop migrate
```

The Compose service exposes localhost port 55432. For native PostgreSQL, set `DATABASE_URL=postgresql+psycopg://.../commerce` and start at `shop migrate`. The CLI reads environment variables; it does not implicitly load `.env`. `shop migrate` is repeatable. The local role needs CREATEDB only for isolated validation helpers/tests, not ordinary operations.

## Running the Project

```bash
shop seed --profile small --seed 42 --reference-at 2026-11-17T00:00:00+00:00
shop demo --reference-at 2026-11-17T00:00:00+00:00
shop pipeline --mode full --reference-at 2026-11-17T00:00:00+00:00
shop pipeline --mode incremental --reference-at 2026-11-17T00:00:00+00:00
shop report customer_summary
shop report monthly_sales
shop report cart_abandonment --days 7 --reference-at 2026-11-17T00:00:00+00:00
shop runs
TEST_DATABASE_URL="$DATABASE_URL" pytest -q
ruff check .
ruff format --check .
python scripts/check_repository.py
```

The small profile has 30 customers, 20 SKUs and 120 orders. `--profile performance` defaults to 10,000 customers, 1,000 SKUs and 100,000 orders; `--orders`, `--seed` and `--reference-at` are configurable. Seeding requires an empty database. `demo` performs a complete walkthrough once per seeded database and reports its existing checkout on replay. Use the same explicit reference time for synthetic-data freshness checks.

The service CLI prints actual IDs. These example IDs are illustrative; use those returned by your own database:

```bash
shop cart-create 3
shop cart-set 9 2 3
shop checkout 9 --key demo-checkout --code WELCOME10 --code EXTRA5
shop pay 123 --key demo-payment
shop ship-assign 123 PostNL TRACK-123 2026-11-25T12:00:00+00:00
shop ship-update 123 dispatched
shop ship-update 123 delivered
shop refund 123 --key demo-return --items '{"240":1}'
shop cancel 124 --key demo-cancellation
```

Refund items are order-item IDs, not SKU IDs. Identical keys/payloads replay their result; changed logical contents under the same operation/key fail. The [demonstration walkthrough](docs/demo-walkthrough.md) and [troubleshooting guide](docs/troubleshooting.md) provide operational details.

To execute SQL independently, use a normal `postgresql://` libpq URL:

```bash
psql "$PGURL" -v ON_ERROR_STOP=1 -v limit=10 -v days=7 \
  -v reference_at="'2026-11-17T00:00:00Z'::timestamptz" \
  -f src/shop/sql/reports.sql
```

For measured optimization, prepare a **separate empty database**, migrate it and seed the performance profile, then run:

```bash
shop benchmark --output evidence/benchmark --reference-at 2026-11-17T00:00:00+00:00
```

The comparison temporarily changes indexes inside rolled-back transactions and should not run against an active application database. Test/CLI verification can use `TEST_DATABASE_URL="$DATABASE_URL" python scripts/verify_quickstart.py`; the helper creates and drops `commerce_quickstart_*` databases.

## Project Structure

```text
src/shop/           Transaction services, CLI, generator, reports and pipeline
src/shop/sql/       Schema, canonical metrics, report collection and transformations
migrations/         Alembic revisions 0001 through 0003
tests/              PostgreSQL integration, transaction concurrency and deterministic fixtures
scripts/            Generic validation, audit and optional documentation/package tools
docs/               Architecture, dictionary, rules, metrics and operating guides
evidence/           Actual execution outputs and retained PostgreSQL plans
.github/workflows/  Configured PostgreSQL CI
```

Local source databases, environments, generated packages and private development metadata are excluded from public source inventory and Git. Optional `scripts/export_source.py` writes a plain-text source document; `scripts/package_release.py` explicitly creates one archive under `dist/`. Neither is part of setup or test execution.

## Limitations & Future Improvements

Single EUR currency, successful simulated captures, resellable quantity-based returns and one shipment per order. Taxes, shipping fees, external providers, authentication/public authorization, split fulfillment, pending-order expiry, SCD2 dimensions, automated retention and production deployment are not implemented. There are no real customers or production-use claims.

Current type-1 labels may change historic grouping. Incremental fact rewriting is selective, while quality reconciliation scans the dataset. The transactional queue is local PostgreSQL coordination, not cross-database CDC. Future scaling should preserve equivalent financial controls before introducing distributed infrastructure. The project is licensed under the [MIT License](LICENSE). Third-party dependencies retain their respective licenses.
