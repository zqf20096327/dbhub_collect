<img src="assets/logo.svg" width="64" height="64" alt="Bloodgres">

# Bloodgres

**PostgreSQL semantics, inside your process — a clean-room, embeddable PostgreSQL-dialect database written in [Blood](https://github.com/anomalyco/blood) with zero `unsafe` in its core.**

[Website & Guides](https://bloodgres.github.io/bloodgres/) · [Reference Docs (`llms.txt`)](https://bloodgres.github.io/bloodgres/llms.txt) · [crates.io](https://crates.io/crates/bloodgres) · [npm](https://www.npmjs.com/package/@bloodgres/bloodgres) · [JSR](https://jsr.io/@bloodgres/bloodgres) · [PyPI](https://pypi.org/project/bloodgres/) · [Go](https://pkg.go.dev/github.com/bloodgres/bloodgres/connectors/go) · [Releases](https://github.com/bloodgres/bloodgres/releases/tag/v0.5.0)

Bloodgres is not a fork and contains no PostgreSQL code. Link it **in-process** (Rust, C11, C++20), ship it to browsers and edge workers as a **freestanding `< 1 MiB` gzipped WebAssembly module** with zero host imports (`@bloodgres/bloodgres`), or run `bloodgres serve` behind a standard **PostgreSQL v3.0 wire URL** so unmodified drivers and frameworks—including **Laravel for Rust (`0.5.0+`, with the AI SDK & `pgvector`)**, `tokio-postgres`, `sqlx`, `psycopg 3`, `asyncpg`, `pgx/v5`, JDBC, Prisma Client, Drizzle, `psql`, and `pg_dump`/`pg_restore`—connect directly.

---

## Why Bloodgres?

Legacy PostgreSQL's 1986 process-per-connection (`fork()`) and append-only heap architecture imposes massive overhead on embedded, local-first, edge, and CI test workloads.

### Live Head-to-Head Duel vs. PostgreSQL 16.16 + `pgvector 0.6.0` (`cargo run --release --example bench_vs_pg16`)

*Measured on Linux x86_64 (16 CPUs, ext4, Blood `0.0.23`, Rust `1.100.1`, PostgreSQL `16.16` with `shared_buffers=128MB`, `fsync=on`, `synchronous_commit=on`, `tokio-postgres` over Unix sockets):*

| Metric | Bloodgres `:memory:` | Bloodgres durable | PG 16.16 + `pgvector` | vs. PG 16 |
|---|---:|---:|---:|---:|
| **Cold Boot (new DB → `SELECT 1`)** | **0.95 ms** (in-proc) / **2.05 ms** (proc) | **10.72 ms** | 2,941.36 ms (`initdb`+start) | **274× – 3,111× faster** |
| **Warm Restart (`SELECT 1`)** | — | **24.11 ms** | 176.07 ms | **7.3× faster** |
| **Test DB Branch (2,000 rows)** | **0.69 ms** | **0.49 ms** (in-mem branch) | 69.89 ms (`CREATE DB TEMPLATE`) | **101× – 143× faster** |
| **50 Concurrent Sessions Memory** | **10.65 MB** RSS / **7.08 MB** PSS | **10.66 MB** RSS / **7.09 MB** PSS | 749.39 MB RSS / 79.92 MB PSS (56 procs) | **70.3× less RSS / 11.3× less PSS** |
| **PK Lookup Latency (UDS, prepared)** | **28.1 µs** p50 / **59.8 µs** p99 | **26.6 µs** p50 / **50.0 µs** p99 | 47.5 µs p50 / 86.4 µs p99 | **1.69× – 1.79× faster** |
| **WAL / Indexed 2-Col `UPDATE`** | **263.0 B** (200B bio) | **263.0 B** (200B bio) | 392.5 B (steady) / 665.6 B (post-ckpt) | **1.49× – 2.53× less WAL** |
| **HNSW Top-10 (`2,000×64`, beam 128)** | **0.242 ms** p50 (`1.000` recall@10) | **0.415 ms** p50 (`1.000` recall@10) | 0.907 ms p50 (`0.998` recall@10) | **2.19× – 3.76× faster** (+ higher recall) |
| **Exact Vector Scan (unindexed top-k)** | **0.220 ms** | **0.220 ms** | 0.390 ms | **1.77× faster** |
| **HNSW Insert (`2,000×64`)** | **406 ms** | **463 ms** | 2,667 ms | **5.76× – 6.57× faster** |
| **`SKIP LOCKED` Queue (500 jobs, 8 workers)** | **2,489 jobs/s** (`200.9 ms`) | **1,185 jobs/s** *(WAL group commit)* | 1,113 jobs/s (`449.3 ms`) | **1.06× – 2.24× faster** |
| **Single Durable `UPDATE` (fsync)** | **0.051 ms** | **3.217 ms** *(prealloc + `fdatasync`)* | 3.358 ms | **1.04× – 65.4× faster** |
| **Staticlib / WASM Artifact** | **8.87 MB** `.a` (`2.54 MB` `.text`, compacted) / **1,015 KiB** gz WASM (0 imports) | **8.87 MB** `.a` | 10.55 MB `postgres` (~45 MB install) / ~3 MB gz PGlite | **~3× smaller WASM** |

*Verified end-to-end against unmodified **Laravel for Rust `v0.5.0`** (`database-postgres`, `ai`, `search`), including the full production **ActaZ** Laravel Rust 0.5.0 SaaS suite (**176/176 migrations** in `2.18 s` durable, `db:seed` in `1.80 s`, `513 KB` checkpoint + reopen, `migrate:fresh --seed`, and **3,114/3,114 (100%) database integration tests** across all 6 area suites: `filing` 379, `crm` 435, `agents` 498, `law` 638, `platform` 524, `finance` 640), plus **522/522 Blood tests** (`--asan` clean, **1,290+ simulated power-cut crashes**, **0 `unsafe`/FFI** in 71 core files), **108/108 Rust tests** (including live **82/82 PostgreSQL 16.16 Differential Oracle**, Jepsen `SERIALIZABLE` bank/Elle soak, live `/usr/bin/pg_dump` 16.16 & `/usr/bin/pg_restore` 16.16 round-trips, PITR, physical/logical streaming replication, TLS 1.3 & `SCRAM-SHA-256-PLUS`), **45/45 Node + 47/47 Deno WASM tests**, and **5/5 live connector suites**.*

---

## Core Architectural Improvements Over Legacy PostgreSQL

1. **In-Process Multi-Session MVCC:** Lightweight ~16 KB `Session` state machines sharing a single `Catalog`, `PlanCache`, and `Engine`—supporting concurrent transactions, `FOR UPDATE SKIP LOCKED`, and Laravel's `outside_transaction()` without `fork()` bloat or PGlite's `--single` connection bottleneck.
2. **Undo-Log MVCC + 64-Bit Monotonic XIDs:** Latest committed rows live in-place in clustered primary-key order; uncommitted/historical versions live in a compact undo chain. Zero 32-bit XID wraparound, zero CLOG/SLRU, zero `VACUUM FREEZE`, and dramatically lower write amplification.
3. **Redo-Only Compact WAL:** Uncommitted writes stay out of the WAL; `COMMIT` flushes only compact changed-column deltas (no 8 KiB Full-Page-Image storms).
4. **Built-In `pgvector` + SIMD Cosine/L2 Distance:** Native `vector(N)` type (`OID 16385`), `CREATE EXTENSION IF NOT EXISTS vector`, binary `pgvector` wire encoding, and `<=>` / `<->` distance operators built straight into the core—zero external extension installs for Laravel Rust 0.5.0 AI apps.
5. **Protocol-Bytes C ABI (`--rt-prefix bloodgres`):** A minimal, trap-safe C ABI (`bloodgres_session_feed`) where Rust owns sockets (short `0700` Unix domain sockets + loopback TCP), dedicated per-session OS threads, and multi-process directory locks, with zero leaked internal Blood runtime symbols.
6. **Sub-Millisecond COW Test Branching:** `server.snapshot()` / `server.branch_server(snap)` clones migrated databases in <1 ms for parallel `#[laravel::test]` isolation.

---

## What Ships in `v0.5.0` (and Current Limits)

- **SQL, Transactions & Indexes:** Joins, CTEs (`WITH` / `WITH RECURSIVE`, data-modifying CTEs), window functions, `LATERAL`, `ON CONFLICT`, `MERGE`, `JSONB`, exact `NUMERIC`, arrays, range types + `EXCLUDE`, `COPY` (text/CSV/binary), `LISTEN`/`NOTIFY`, PL/pgSQL functions & triggers, materialized views, declarative partitioning, cost-based planner (`ANALYZE`, `EXPLAIN ANALYZE`), true `SERIALIZABLE` (SSI) & `REPEATABLE READ`, multi-column B-trees, GIN, and persisted HNSW vector indexes.
- **Storage, Security & Operations:** Out-of-core 8 KiB CRC32C slotted pages behind a bounded `shared_buffers` CLOCK pool, LZ4 TOAST compression, `work_mem` disk-spilling sorts & hash joins, `VACUUM`/autovacuum, roles & `GRANT`/`REVOKE`, Row-Level Security (`CREATE POLICY`), TLS 1.3, `SCRAM-SHA-256` / `SCRAM-SHA-256-PLUS`, live PostgreSQL 16 `pg_dump`/`pg_restore`, continuous WAL archiving + Point-in-Time Recovery (PITR), and physical/logical streaming replication.
- **Not Yet (Planned for Phases 14–18 / `v1.0`):** Single `public` schema per database (`CREATE SCHEMA` lands in Phase 14), no third-party loadable C extensions (built-in `vector`/`unaccent`/`pg_trgm` work today; contrib extensions land in Phase 17), no automatic replica failover (manual `Server::promote()`), and remaining SQL/type/collation parity (window frames, composite types/domains, ICU collations, FDWs, 2PC). If you use Bloodgres to test an app deployed to production PostgreSQL, keep at least one real PostgreSQL instance in CI for query plans, extensions, and locale collations.

See the full [Capabilities Matrix](https://bloodgres.github.io/bloodgres/roadmap.html#capabilities) and [Architecture & Comparison](https://bloodgres.github.io/bloodgres/architecture.html#choose).

---

## Quick Start

### Install `v0.5.0` from Registries (No Blood Compiler Required)

```bash
# Rust library or standalone CLI
# (0.5.0 auto-links prebuilt crates on Linux x86_64/arm64 glibc & Apple Silicon;
#  aarch64-musl & Windows x86_64 MSVC prebuilt crates are also on crates.io and wired on main)
cargo add bloodgres
cargo install bloodgres --locked

# TypeScript / JavaScript / WebAssembly (Browser + OPFS, Node 18+, Deno, Edge Workers)
npm install @bloodgres/bloodgres
deno add jsr:@bloodgres/bloodgres

# Python connector (FastAPI, SQLAlchemy 2, Django, psycopg 3, asyncpg, pytest)
pip install bloodgres

# Go connector (pgx/v5, database/sql, GORM, sqlc)
go get github.com/bloodgres/bloodgres/connectors/go@v0.5.0
```

Official **C11** (`connectors/c`), **C++20** (`connectors/cpp`), **Java 11+ / Spring Boot** (`connectors/java`), **Kotlin** (`connectors/kotlin`), and **JS/TS ORM** (`connectors/js-frameworks`) connectors—plus recipes for **.NET, PHP, Ruby, and Elixir**—are in [`connectors/`](connectors/README.md) (Maven Central publishing for Java/Kotlin is pending). Prebuilt native archives and `bloodgres.oz.wasm` are attached to [GitHub Releases](https://github.com/bloodgres/bloodgres/releases/tag/v0.5.0).

### Prerequisites (Building From Source)
- **Blood `0.0.23`** (`~/.blood/bin/blood`)
- **Rust `1.88+`** (`cargo`, edition 2024)
- **Clang `16+`** (and optional `wasm-ld` + `wasm-opt` for WebAssembly builds)

### Build & Test

```bash
# 1. Run native Blood tests & build the compacted, prefix-verified staticlib
(cd blood && blood test .)
./scripts/build-native.sh

# 2. Run Rust/Tokio integration tests & live PG-16 comparison benchmarks
cargo test --release -- --nocapture --test-threads=1

# Optional: build the freestanding zero-import WebAssembly module
./scripts/build-wasm.sh
```

### Usage via Standalone CLI (`bloodgres`)

```bash
# Ephemeral in-memory PostgreSQL v3.0 server (0700 Unix socket + authenticated loopback TCP)
bloodgres serve --memory --db app --ready-file /tmp/bg.env

# Durable server, checksummed snapshots, SQL dumps, and PITR restore
bloodgres serve --dir ./data --db app --archive-dir ./wal-archive
bloodgres snapshot --dir ./data --out backup.bgimg && bloodgres verify backup.bgimg
bloodgres dump --dir ./data --db app > dump.sql
```

### Usage in Laravel for Rust (`0.5.0+`)

```rust
// In-memory (sub-millisecond startup & COW test branching for #[laravel::test])
use bloodgres::Server;
let server = Server::in_memory()?;
let url = server.url("app"); // 0700 Unix socket on Linux/macOS, auth-protected loopback TCP on Windows

// Persistent + multi-process shared directory (web server + queue worker + Artisan CLI)
let handle = bloodgres::shared("storage/bloodgres")?;
let url = handle.url("app");
```

### Usage in TypeScript / JavaScript (`npm` & `JSR` — `@bloodgres/bloodgres`)

```ts
import { Bloodgres } from "@bloodgres/bloodgres";

const db = await Bloodgres.create(); // ~1 MiB gz zero-import WASM (~19 ms cold start, 11–14 µs PK lookup!)
db.exec(`
  CREATE EXTENSION IF NOT EXISTS vector;
  CREATE TABLE docs (id BIGSERIAL PRIMARY KEY, title TEXT, embedding vector(4));
  CREATE INDEX docs_emb ON docs USING hnsw (embedding vector_cosine_ops);
`);
db.query("INSERT INTO docs (title, embedding) VALUES ($1, $2::vector)", ["Napa", "[1,0,0,0]"]);
const hits = db.query("SELECT title FROM docs ORDER BY embedding <=> $1::vector LIMIT 5", ["[0.9,0.1,0,0]"]);

// Multi-session concurrency (FOR UPDATE SKIP LOCKED), COW branching & CRC32C image persistence:
const s2 = db.openSession();
const snap = db.snapshot();
const branch = db.branch(snap);
const bytes = db.dumpImage(); // Save to OPFS / IndexedDB / fs; restore with Bloodgres.fromImage(bytes)
```

See [docs/PACKAGING.md](docs/PACKAGING.md) for zero-Blood Cargo prebuilt crate distribution, platform support matrix, and CI release packaging.

---

## Repository Structure

```text
bloodgres/
├── blood/
│   ├── workspace.blood              # Pinned Blood 0.0.23 workspace
│   └── pkg/
│       ├── bloodgres/               # Pure-Blood core (0 unsafe, 0 FFI)
│       ├── bloodgres_cabi/          # Native @export("bloodgres_*") C ABI (--rt-prefix bloodgres)
│       └── bloodgres_wasm/          # Freestanding zero-import wasm32-unknown ABI
├── crates/
│   ├── bloodgres-sys/               # Raw C-ABI bindings + prebuilt/offline/from-source build.rs
│   └── bloodgres/                   # Safe Rust API, UDS/TCP PG v3.0 server, flock owner, pure-std `bloodgres` CLI
├── js/                              # @bloodgres/bloodgres (npm & JSR, Node 18+ / Deno / Browser + OPFS)
├── connectors/                      # C11, C++20, Python (FastAPI/SQLAlchemy/Django), Java/Spring, Kotlin, Go, JS frameworks
├── site/                            # GitHub Pages site, reference docs (`site/src/docs/`), `llms.txt` (`node site/build.mjs`)
├── assets/                          # Dot-matrix logo & lockup SVGs (`logo.svg`, `logo-mark.svg`, `logo-lockup.svg`)
├── scripts/                         # build-native.sh, build-wasm.sh, package-prebuilt.sh, test-connectors.sh
├── docs/PACKAGING.md                # Cargo prebuilt distribution, CI matrix & WASM packaging guide
├── corpus/
│   └── laravel_050_ai_corpus.sql    # Frozen SQL corpus captured from Laravel Rust 0.5.0 + AI SDK
├── AGENT.md                         # Engineering handbook & Blood 0.0.23 laws for agents/contributors
└── REVIEW.md                        # Adversarial review, ACID, security & density checklist
```

---

## Roadmap

- [x] **Phase 0:** Blood `0.0.23` staticlib (`--rt-prefix bloodgres`), trap containment, PG v3.0 binary wire + OID-0 inference, `pgvector` `<=>`, transactional DDL rollback, `SKIP LOCKED`, `READ COMMITTED` lock-wait recheck, COW snapshots, and unmodified Laravel Rust 0.5.0 + AI SDK (43/43 queries) verification.
- [x] **Phase 1:** Full joins, CTEs (`WITH` / `WITH RECURSIVE`), aggregates/`GROUP BY`/`HAVING`, `ON CONFLICT DO UPDATE`, real MVCC `pg_catalog` & Laravel `refresh_database()` / `drop_all` (`POSTGRES_OBJECTS`), exact base-10000 binary `NUMERIC` & 1-D arrays, `JSONB` operators & `jsonb_set`, full-text search (`to_tsvector`/`ts_rank`), secondary B-tree indexes, in-engine HNSW vector index, and `40P01` deadlock detection.
- [x] **Phase 2:** Durable 2-file storage (`db.bg` + `wal.bg`) over `std.sys.Fs`, CRC32C v2 salted redo WAL replay & atomic checkpointing, 708 simulated power-cut crash tests, authenticated loopback TCP, and multi-process `flock` directory ownership (`bloodgres::shared`).
- [x] **Phase 3:** O(1) MVCC visibility watermark, O(touched-tables) rollback/savepoints, prepared-statement PK fast path (`24.9 µs` UDS p50 / `0.52 µs` in-engine), zero-alloc HNSW layer search, −97 KB `.text` code-density trim, and reproducible live head-to-head duel (`examples/bench_vs_pg16.rs`) vs. PostgreSQL 16.16 + `pgvector 0.6.0`.
- [x] **Phase 4:** Zero-Blood Cargo prebuilt distribution (`crates/bloodgres-sys/build.rs`, `DOCS_RS` & musl verified), GitHub Actions CI & release workflows, and freestanding zero-import WASM (`@bloodgres/bloodgres` for npm & JSR, verified on Node 18 & Deno).
- [x] **Phase 5:** Leader/follower WAL group commit & 1 MiB WAL preallocation (durable `SKIP LOCKED` queue `1,273 jobs/s` and single durable commit `3.36 ms` beating PG 16.16; 1,290 simulated power-cut crashes), full foreign-key enforcement (`CASCADE`/`RESTRICT`/`SET NULL [(cols)]`), `DEFERRABLE` + `SET CONSTRAINTS`, partial & expression unique indexes + `NULLS NOT DISTINCT` + partial `ON CONFLICT WHERE`, custom session/tx GUCs, `COMMIT AND CHAIN`, savepoint lock release, `INTERVAL` + 73 IANA time zones + `AT TIME ZONE`/`EXTRACT`/`date_trunc`/`to_char`, POSIX regex (`~`/`regexp_replace`), Unicode case-folding + `unaccent` + `pg_trgm` (`similarity`) + Portuguese FTS, JSONB `-`/`||`/`jsonb_build_object`/`jsonb_path_query_array`, typed arrays, and table-free `DEFAULT` expressions.
- [x] **Phase 6:** Full `LANGUAGE sql` & `LANGUAGE plpgsql` stored functions (including `RETURNS TABLE` / `RETURNS SETOF` implicitly `LATERAL` SRFs in `FROM`), `DO $$` blocks, `BEFORE`/`AFTER` row & statement & `DEFERRABLE CONSTRAINT` triggers, `GENERATED ALWAYS AS (...) STORED`, `nextval`/`setval`/`txid_current`/`hashtext`/live `clock_timestamp()`/subtransaction `SAVEPOINT` `xmin`, `UPDATE ... FROM`, `DELETE ... USING`, data-modifying `WITH` CTEs, row constructors & tuple comparisons, `LATERAL` & built-in SRFs (`generate_series`, multi-arg `unnest`, `jsonb_array_elements[_text]`, `WITH ORDINALITY`), window functions, 4-mode row locks (`KEY SHARE`/`SHARE`/`NO KEY UPDATE`/`UPDATE`) + multi-table `FOR UPDATE OF` + locking subqueries, `jsonb_agg`/`row_to_json`/`to_jsonb(rel)`/`jsonb_populate_record` + `(expr).*`, `JOIN ... USING`, `EXPLAIN [ANALYZE]`, `query_to_xml`/`xpath`, `COMMENT ON`, PG 16+ numeric literal underscores, seeded hash joins & single-table `WHERE` pushdown, standalone `serve_bloodgres` example, and full **100% ActaZ Laravel Rust 0.5.0 crucible pass** (176/176 migrations, 3,114/3,114 DB integration tests).
- [x] **Phase 7:** Real wall-clock `statement_timeout` (`57014`) & `lock_timeout` (`55P03`), lock-free `CancelRequest` (`80877102`) + `BackendKeyData` + fast `SIGTERM` cancel-all, O(1) hash-chain row-lock indexing, `Engine::dump_image`/`from_image`/`restore_image_to_dir[_force]`, pure-std `bloodgres` CLI (`serve`/`snapshot`/`restore`/`verify`), dual-slot CRC32C browser OPFS persistence (`@bloodgres/bloodgres/opfs`), and full Opus 5.6 adversarial audit fixes (296/296 Blood+ASAN, 48/48 Rust, 32/32 Node, 33/33 Deno, `deno publish --dry-run` clean).
- [x] **Phase 8:** Official multi-language & backend framework connectors under `connectors/` (in-process C-ABI + PG v3.0 wire, adversarially audited & live-verified): **C11** (`connectors/c/`, 10/10 live checks + ASan/UBSan), **C++20** (`connectors/cpp/`, 8/8 + CMake/CTest), **Python** (`connectors/python/` — FastAPI, SQLAlchemy 2, Django, `psycopg 3`, `asyncpg`, pytest, 14/14 live tests), **Java 11+ & Spring Boot** (`connectors/java/`, 10/10 live tests), **Kotlin** (`connectors/kotlin/` — Ktor, Exposed, Spring Boot, JUnit 5), **Go 1.22+** (`connectors/go/` — `pgx/v5`, `database/sql`, GORM, sqlc, Gin/Echo/Fiber), **JS/TS Frameworks** (`connectors/js-frameworks/` — Prisma, Drizzle, NestJS, TypeORM, 8/8 live Node PG-wire tests), plus polyglot guides for **.NET** (Npgsql/EF Core), **PHP** (Laravel/`pdo_pgsql`), **Ruby** (Rails/ActiveRecord), and **Elixir** (Phoenix/Ecto).
- [x] **Phase 9:** Cost-based query optimizer (`ANALYZE` / `pg_statistic` / `pg_stats` / `pg_class.reltuples`, costed `EXPLAIN` & `EXPLAIN (FORMAT JSON)`, cost-based join ordering & index selection), multi-column B-tree prefix/range/`IN`/ordered (`ASC`/`DESC` `LIMIT`)/index-only scans, GIN inverted indexes (`jsonb_ops`, `jsonb_path_ops`, `tsvector_ops`, `array_ops`, `gin_trgm_ops`), backwards-compatible persisted HNSW graphs (`"BGHS"` trailer — 14.5×–24.5× faster HNSW warm restart), and 8-wide unrolled top-K unindexed vector scans (**`0.220 ms` vs PG 16 `0.390 ms` — 1.77× faster than PG 16**, flipping the previous 3.19× deficit; 332/332 Blood+ASAN, 48/48 Rust, 32/32 Node, 33/33 Deno, 0 unsafe/FFI in 49 core files).
- [x] **Phase 10:** `COPY ... FROM/TO STDIN/STDOUT` (text, CSV, binary `PGCOPY` — 200K durable rows in 0.66s), transactional `LISTEN`/`NOTIFY`/`UNLISTEN`/`pg_notify` with real-time async `NotificationResponse ('A')` over Rust UDS/TCP (`20ms` idle poll + `write_all_checked` stall guard) and JS/WASM `onNotification`/`pollNotifications`, true `SERIALIZABLE` (SSI rw-conflict tracking, 0 violations across 9,000 randomized 3-tx histories) & `REPEATABLE READ` `40001`, `MERGE INTO` (full MVCC EPQ + triggers), `MATERIALIZED VIEW` (`REFRESH [CONCURRENTLY]`, `pg_matviews`), built-in range types (`int4range`/`int8range`/`numrange`/`daterange`/`tstzrange`) + `EXCLUDE USING` (`23P01`) + `inet`/`cidr`, PL/pgSQL cursors/`OUT`/`INOUT`/`VARIADIC`/`FOREACH`, and CI connector runner (`scripts/test-connectors.sh`) — all 42 Phase 10A+10B and 8 Phase 10C+10D audit findings fixed (`388/388` Blood+ASAN, `57/57` Rust, `40/40` Node, `42/42` Deno, 5/5 live connector suites, `0 unsafe/FFI` in 56 core files).
- [x] **Phase 11:** Full role & privilege system (`CREATE`/`ALTER`/`DROP ROLE|USER`, `GRANT`/`REVOKE` table/sequence/schema/function & role membership, `SET [LOCAL] ROLE` / `SESSION AUTHORIZATION`, `has_*_privilege`/`pg_has_role`, `pg_roles`/`pg_authid`/`pg_auth_members`), real RFC 5802/7677 `SCRAM-SHA-256` & RFC 5929 `SCRAM-SHA-256-PLUS` + TLS 1.3 (`SSLRequest` → `'S'`, `rustls`, `--auth`/`--tls-cert`/`--tls-key`/`--require-tls`), Row-Level Security (`CREATE`/`ALTER`/`DROP POLICY`, `PERMISSIVE` + `RESTRICTIVE`, `ENABLE`/`FORCE ROW LEVEL SECURITY`, `pg_policies`, enforced across `SELECT`/`INSERT`/`UPDATE`/`DELETE`/`ON CONFLICT`/`MERGE`/`COPY` & partitioned tables), `SECURITY DEFINER` / `SECURITY INVOKER` functions, declarative table partitioning (`RANGE`/`LIST`/`HASH`/sub-partitioning, `ATTACH`/`DETACH`, cross-partition `UPDATE`, `EXPLAIN` `Append` pruning, `pg_inherits`/`pg_partitioned_table`), `pg_stat_*` observability views (`pg_stat_user_tables`, `pg_stat_user_indexes`, `pg_stat_activity`, `pg_stat_database`, `pg_stat_reset()`), and full Opus 5.6 + Neon XHigh cross-model audits (all 71 findings closed: `457/457` Blood+ASAN, `84/84` Rust incl. live TLS 1.3 + `SCRAM-SHA-256-PLUS` + RLS×Partitions, `43/43` Node, `45/45` Deno, 5/5 live connectors, `0 unsafe/FFI` in 60 core files).
- [x] **Phase 12:** Out-of-core 8 KiB CRC32C slotted-page & clustered-PK B-tree disk storage (`pages.bg` `"BGPG0001"` v1) with bounded-RAM CLOCK buffer pool (`shared_buffers`, `pg_statio_user_tables`/`pg_statio_all_tables`), pure-Blood LZ4-block TOAST compression (`toast_tuple_target`, `pg_column_size`, inline LZ4 for `:memory:`/WASM + out-of-line `toast.bg` `"BGTS0001"` v1), `work_mem`-driven disk-spilling external merge-sorts (`ORDER BY`/`DISTINCT`/`GROUP BY`/`CREATE INDEX`) & Grace partitioned hash joins (`EXPLAIN ANALYZE` disk telemetry, `defer` + startup spill cleanup), incremental micro-batch checkpointing & MVCC `VACUUM [FULL] [ANALYZE]` / `autovacuum`, and ELF `.rodata` staticlib compaction (`-2.2 MB`, `8.32 MB` compacted `.a`) — all 45 audit findings fixed (`503/503` Blood+ASAN, `87/87` Rust, `44/44` Node, `46/46` Deno, 5/5 live connector suites, `0 unsafe/FFI` in 66 core files).
- [x] **Phase 13 (`v0.5.0`):** Continuous WAL v3 archiving (`<timeline>-<first>-<last>.bgwal`) & Point-in-Time Recovery (`PitrTarget::{Latest, Xid, TimestampUs}`, inclusive/exclusive, timeline bumps, atomic sibling CLI staging), physical & logical streaming replication over PG v3 Streaming Replication wire protocol (`replication=true|database`, `IDENTIFY_SYSTEM`, `TIMELINE_HISTORY`, `CREATE/DROP_REPLICATION_SLOT`, `START_REPLICATION` physical & logical, `CopyBoth`/`XLogData`/keepalive `'k'`/status `'r'`, fail-closed TLS & mutual-auth SCRAM `walrecv`, standby read-only `25006` + `Server::promote()`, logical CDC slots `test_decoding` & `pgoutput`, `pg_replication_slots` & `pg_stat_replication`), full PostgreSQL 16 `pg_dump` (plain, `-s`, `-a`, `-t`/`-T`/`-n`, `-Fc`) & `pg_restore --exit-on-error` catalog/wire parity (40+ `pg_catalog` tables, persistent `COMMENT ON` + `"BGCM"` section, real `LOCK TABLE` 8-mode conflict matrix, SQL `PREPARE`/`EXECUTE`/`DEALLOCATE`/`DISCARD ALL`, `ALTER SEQUENCE ... OWNED BY`), pure-`std` `bloodgres dump` / `restore --sql` / `restore --wal-archive --pitr-xid|--pitr-time` / `serve --archive-dir|--replica-of` CLI, 82-query live PostgreSQL 16.16 differential oracle & Jepsen `SERIALIZABLE` bank/Elle soak (caught & fixed P0 ACID G1a bug), and full adversarial audits (`522/522` Blood+ASAN, `108/108` Rust, `45/45` Node, `47/47` Deno, 5/5 live connectors, `8.87 MB` `.a`, `1,015 KiB` gz WASM, `0 unsafe/FFI` in 71 core files) — ships as **`v0.5.0`**.
- [ ] **Phase 14:** Multi-schema databases (`CREATE`/`ALTER`/`DROP SCHEMA`, `search_path`, per-schema privileges), column-level `GRANT`/`REVOKE`, `ALTER ROLE ... SET`, and remaining DDL (`CREATE TABLE ... LIKE`, `ALTER COLUMN ... TYPE ... USING`, `ALTER TYPE ... ADD VALUE BEFORE/AFTER`, full sequence options `INCREMENT`/`MINVALUE`/`MAXVALUE`/`CYCLE`, table `INHERITS`, and `CREATE RULE`).
- [ ] **Phase 15:** SQL query, window & expression parity — window frame clauses (`ROWS`/`RANGE`/`GROUPS BETWEEN`) & named `WINDOW` clauses, `NATURAL JOIN` & parenthesized join trees, multi-column `UPDATE ... SET (a, b) = (...)`, `MERGE ... WHEN NOT MATCHED BY SOURCE`, `BETWEEN SYMMETRIC`, multidimensional arrays, array slices & custom lower bounds, numeric `to_char`, and regex backreferences & lookarounds.
- [ ] **Phase 16:** Types, collations & index methods — composite types (`CREATE TYPE ... AS (...)`), `CREATE DOMAIN`, custom ranges & multiranges, `money`/`bit`/`varbit`/`macaddr`/geometric types; real locale & ICU `COLLATE` support (`text_pattern_ops` & expanded full-text stemmer languages); `HASH` & `BRIN` indexes, real `GiST`/`SP-GiST`/`IVFFlat` implementations, and `INCLUDE` covering index columns.
- [ ] **Phase 17:** PL/pgSQL, triggers & extensions — `INSTEAD OF` triggers on views, `REFERENCING` transition tables, `FOR EACH ROW` triggers on partitioned tables, PL/pgSQL set-returning functions (`RETURN NEXT`/`RETURN QUERY`), named function arguments (`fn(a => 1)`), `CREATE PROCEDURE`/`CALL`, strict `CREATE EXTENSION` validation, and core contrib extensions (`pgcrypto`, `citext`, `hstore`, `ltree`, `btree_gist`, `uuid-ossp`).
- [ ] **Phase 18 (`v1.0`):** Foreign Data Wrappers (`CREATE SERVER`/`CREATE FOREIGN TABLE`/FDW API), Large Objects (`lo_*`), two-phase commit (`PREPARE TRANSACTION`/`COMMIT PREPARED`/`ROLLBACK PREPARED`), full PostgreSQL differential parity certification, wire/C-ABI/on-disk format freeze, and `v1.0` stability guarantees.

## License

MIT
