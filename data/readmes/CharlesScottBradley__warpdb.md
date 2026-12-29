# WarpDB

WarpDB is an in-process C++23 JIT analytical SQL engine built around Rysana's **FTLC** (`0.5.0`) and **[warpcc](https://github.com/CharlesScottBradley/warpcc)** (`v0.2.0`, an independent MIT fork of FTLC `0.5.0` adding `libwarpcc` zero-disk in-process W^X JIT loading, 10 built-in compile-time plugins including DFA regex and the `[[warpdb::udf]]` capability gate, OpenMP 4.5, and dynamic library linking), with automatic `clang++` and `g++` fallback.

Vectorized interpreters (`DuckDB`, `Polars`) avoid compile lag by interpreting row batches through fixed operators, paying for intermediate vector materialization and slow Python/FFI UDF boundaries. LLVM JIT engines (`HyPer`, `SingleStore`) fuse loops into CPU registers at the cost of `500` to `2,000 ms` compile times. WarpDB v2.0 uses a pre-warmed `~15 ms` single-pass C++23 compiler zygote and in-process `WJIT0001` loading (`MAP_JIT` on macOS ARM64, W^X `mmap` on Linux) to compile SQL queries, inline C++23 UDFs/UDAFs, and filtered SIMD vector top-K scans directly into memory with zero subprocess spawns and zero temporary `.cpp` files, while routing small tables (`<= 8,192` rows) to an in-process evaluator (`0.13 ms` cold, `0` compiles).

**Version:** `2.0.0` | **License:** `MITNC-1.0` (source-available, SPDX `LicenseRef-MITNC-1.0`) | **Author:** Charles Scott Bradley (Copyright 2026)

![WarpDB v2.0 Benchmark Overview](docs/warpdb_v2_0_benchmarks.png)

Interactive 3-architecture benchmark explorer (100% JSON-driven, with cold ad-hoc, symmetric end-to-end, and kernel `exec_ms` toggles): [docs/benchmarks.html](docs/benchmarks.html).

---

## Benchmarks (Cold + Warm Symmetric End-to-End `.fetchall()`, Verified Parity vs. DuckDB 2.0.1, Polars 2.2.0, and NumPy 2.5.5)

All `v2.0.0` headline benchmarks run on `warpcc v0.2.0` (`libwarpcc` in-process JIT) and `FTLC 0.5.0` on idle hosts and time full end-to-end `.fetchall()` result materialization symmetrically for both WarpDB and warm in-memory `DuckDB 2.0.1` (`Polars 2.2.0` timed via `.collect()` in RAM), with in-worker `exec_ms` and empty-cache cold e2e reported alongside. WarpDB scans compressed `.warpdb` v3 mmap tables (`3.67 GiB` at SF10, `3.04x` smaller than uncompressed v2), verified to `<= 2.17e-16` max relative numeric diff across all 22 TPC-H queries. All locked JSON artifacts live in [results/](results/).

| Workload | Platform | WarpDB v2.0 Warm E2E (Kernel Exec) | WarpDB v2.0 Cold E2E / Compile | DuckDB 2.0.1 | Polars 2.2.0 / NumPy | Speedup (E2E) |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| **TPC-H SF10 (60M rows, 22 queries)** | Apple Silicon M5 Max (18c, idle) | **350.4 ms** (`328.9 ms` exec, `warpcc-jit`) / **408.7 ms** (`FTLC` subproc) / **337.6 ms** (`clang`) | **747.8 ms** cold (`15.5 ms` med compile, `43.7x` vs. Clang) | 875.6 ms (warm RAM) | 1,146.4 ms | **2.61x** warm vs. DuckDB (`21/22` e2e; **22/22** exec), **3.14x** vs. Polars, **7.24x** faster cold than subproc (cold beats warm DuckDB) |
| **TPC-H SF10 (60M rows, 22 queries)** | ARM64 Linux (20c, idle) | **438.7 ms** (`411.9 ms` exec, `warpcc-jit`) / **521.2 ms** (`FTLC` subproc) / **558.7 ms** (`gcc`) | **983.6 ms** cold (`20.3 ms` med compile, `55.7x` vs. GCC) | 1,325.3 ms (warm RAM) | 2,038.3 ms | **3.27x** warm vs. DuckDB (**22/22** sweep), **4.66x** vs. Polars (**22/22** sweep), beats `GCC -O3` by `21.5%`, cold beats warm DuckDB |
| **TPC-H SF1 (6M rows, 22 queries)** | Mac 18c / ARM64 Linux 20c (idle) | **79.6 ms** (`64.8 ms` exec) / **116.9 ms** (`96.5 ms` exec) | **437.3 ms** (`14.2 ms` comp) / **590.3 ms** (`19.9 ms` comp) | 166.2 ms / 269.3 ms | 165.5 ms / 376.6 ms | **2.72x** / **3.13x** warm vs. DuckDB (`21/22`), **9.91x** faster cold than macOS subproc (`11.38x` less overhead) |
| **TPC-H SF1 (6M rows, 22 queries)** | x86_64 Linux AVX2 (4c CI, `FTLC 0.5.0`) | **281.2 ms** (`254.0 ms` exec, `FTLC 0.5.0`) / **264.6 ms** (`gcc`) | `53.8 ms` median compile (`26.6x` vs. GCC) | 606.4 ms | 689.4 ms | **2.44x** e2e (`2.97x` exec) vs. DuckDB (`21/22`), **2.74x** vs. Polars (`21/22`) |
| **Filtered SIMD `VEC_TOPK` (100K x 128d)** | Mac 18c / ARM64 Linux 20c | **0.56 ms** cos / **0.51 ms** L2 (Mac) · **0.84 ms** cos / **0.72 ms** L2 (Linux) | `18.9` to `22.9 ms` cold Mac (`0.15` to `0.20 ms` exec) | 4.20 / 3.51 ms Mac · 6.56 / 6.07 ms Linux (`FLOAT[128]`) | 1.71 / 1.44 ms Mac · 2.05 / 1.84 ms Linux (NumPy) | **7.45x** cos / **6.89x** L2 Mac (`7.85x` / **8.38x** Linux) vs. DuckDB, **3.04x** / **2.84x** Mac vs. NumPy |
| **20M-Row Inline C++23 UDAF `risk_wavg`** | Mac 18c / ARM64 Linux 20c (1-pass CTE) | **4.80 ms** (`4.17B rows/s`) / **6.20 ms** (`3.22B rows/s`) | `16.2 ms` / `15.8 ms` compile | 8.87 ms SQL / 1,031 ms PyArrow / 1,322 ms Py (Mac) | N/A | **1.85x** / **1.89x** vs. 1-pass SQL, **215x** / **263x** vs. PyArrow, **276x** / **478x** vs. Python |
| **10M-Row Compile-Time DFA Regex** | Mac 18c / ARM64 Linux 20c | **8.36 ms** (`8.18 ms` exec) / **11.50 ms** (`11.01 ms` exec, `warpcc` `re`) | `19.7 ms` / `16.6 ms` compile | 29.91 ms / 48.89 ms | 25.41 ms / 36.27 ms | **3.58x** / **4.25x** vs. DuckDB RE2, **3.04x** / **3.15x** vs. Polars, **17.2x** / **17.8x** vs. `std::regex` |
| **10 Small-Table Cold Queries (`<= 4,096` rows)** | Mac 18c / ARM64 Linux 20c | **4.24 ms** / **4.41 ms** (`eval`, `0` compiles) | **4.24 ms** / **4.41 ms** cold e2e | 7.82 ms / 15.43 ms | N/A | **1.84x** macOS (`9/10`) / **3.50x** Linux (**10/10** sweep) cold vs. DuckDB |
| **10M-Row Zero-Disk SHM Arrow Scan** | Mac 18c / ARM64 Linux 20c (`0 B` disk) | **1.51 ms** (`1.12 ms` exec) / **2.88 ms** (`2.59 ms` exec) | `0 B` written in `db_dir` | 8.61 ms / 16.61 ms | N/A | **5.70x** / **5.77x** wall e2e (**7.66x** / **6.41x** exec) vs. DuckDB |

Note on `libwarpcc` in-process JIT: WarpDB loads `libwarpcc.{dylib,so}` optionally at runtime via `dlopen` (searching `WARPDB_WARPCC_JIT_LIB`, `~/.ftlc/lib/`, binary-relative `lib/`, and system library paths) with zero link-time dependency. When `libwarpcc` is present, cold queries bypass Mach-O `amfid` subprocess validation (`7.24x` to `9.91x` faster cold on macOS, `0` `.cpp` files written) and reuse mapped column pages across queries via the session `MmapCache`. When `libwarpcc` is absent, WarpDB falls back automatically to `ftlc`, `warpcc`, `clang++`, or `g++` subprocess workers.

---

## Four Capabilities of an In-Process Compiled C++23 Engine

### 1. Zero-Disk In-Process C++23 JIT (`warpcc-jit`) With Cold Speed Faster Than Warm Interpreters
When `libwarpcc` (`warpcc v0.2.0`) is installed, queries compile in memory through a pre-warmed compiler zygote into `WJIT0001` blobs, load directly into sanctioned `MAP_JIT` / W^X pages, cache in L1 RAM and L2 disk, and execute against `MmapCache` column pointers without spawning a process or writing `.cpp` files. Across all 22 TPC-H SF10 queries from an empty cache, cold execution takes `747.8 ms` on Apple Silicon macOS and `983.6 ms` on ARM64 Linux, beating warm in-memory DuckDB (`875.6 ms` / `1,325.3 ms`) and Polars (`1,146.4 ms` / `2,038.3 ms`).

### 2. Fused Filtered SIMD Vector Top-K (`vec_cosine`, `vec_l2`, `vec_dot`)
Filtered vector search (`WHERE cat = 1 ORDER BY vec_cosine(emb, [...]) DESC LIMIT 10`) fuses relational filtering, NEON/AVX2 vector distance, and a per-thread K-element heap inside one scan loop, skipping non-matching rows before any floating-point multiply-add runs (`0.56 ms` cosine / `0.51 ms` L2 on `100K x 128d` float32 = `7.45x` / `6.89x` DuckDB `FLOAT[128]` and `3.04x` / `2.84x` NumPy).

### 3. Inline C++23 UDFs and UDAFs With Compile-Time Sandboxing
Custom scalar and aggregate functions compile directly into the multi-threaded scan loop in CPU registers with no FFI boundary. Under `udf_policy="checked"` (combining [warpcc](https://github.com/CharlesScottBradley/warpcc)'s `[[warpdb::udf]]` AST gate and WarpDB's lexer-aware pre-check), `system()`, file/socket I/O, raw pointer casts, preprocessor directives, digraph breakouts, `[[warpdb::arena]]` spoofing, brace/paren-init globals, inline `asm`, and custom `State` constructors/destructors are rejected before code generation (`45/45` adversarial vectors blocked).

```python
import warpdb

with warpdb.connect(udf_policy="checked") as con:
    con.sql("""
        CREATE AGGREGATE risk_wavg(price DOUBLE, decay DOUBLE)
        RETURNS DOUBLE LANGUAGE CPP AS $$
          struct State { double num = 0.0, den = 0.0; };
          static inline void update(State& s, double price, double decay) {
              double w = std::exp(-2.0 * decay);
              s.num += price * w; s.den += w;
          }
          static inline void merge(State& a, const State& b) { a.num += b.num; a.den += b.den; }
          static inline double finalize(const State& s) { return s.num / s.den; }
        $$;
    """)
    print(con.sql("SELECT grp, risk_wavg(price, decay) FROM 'ticks.parquet' GROUP BY grp").arrow())
```

Reproduce the 20M-row symmetric UDAF shootout locally:

```bash
python bench/demo_udaf.py
```

### 4. Standalone Native Query Binaries (`warpdb compile`) and Readable C++23 (`--emit-cpp`)
`warpdb compile` turns any SQL query (including inline C++23 UDFs/UDAFs and multi-stage CTEs) into a self-contained ~100 KB native executable with zero Python or database runtime dependencies, and `--emit-cpp` prints the generated C++23 source directly:

```bash
./build/warpdb import sales.parquet --as sales --db warehouse.db
./build/warpdb compile --db warehouse.db -o report_etl \
  "SELECT region, SUM(revenue) AS rev FROM sales GROUP BY region ORDER BY rev DESC"

cat incoming.csv | ./report_etl --stdin --format ndjson

./build/warpdb query --db warehouse.db --emit-cpp \
  -c "SELECT region, SUM(revenue) FROM sales WHERE qty < 24 GROUP BY region"
```

---

## Quick Start

### Build From Source (`warpcc` / `ftlc` or Automatic `clang++`/`g++` Fallback)

```bash
make all
# Builds with zero external link dependencies beyond libc/pthread/dl:
#   build/warpdb                    standalone CLI, REPL, ETL compiler, and pgwire v3 server
#   build/libwarpdb.{dylib,so}      C ABI shared library with Arrow C Data Interface
#   build/libwarpdb_adbc.{dylib,so} standard C Arrow ADBC 1.1.0 driver (links libwarpdb)
```

If `warpcc` or `ftlc` is absent, `make all` and the query runtime fall back automatically to system `clang++` or `g++` (`-std=c++23 -O3`). Installing [warpcc](https://github.com/CharlesScottBradley/warpcc) (`v0.2.0`, including `libwarpcc`) enables zero-disk in-process `warpcc-jit` compilation (`43x` to `55x` faster compile than Clang/GCC).

### Self-Contained Platform Python Wheel

```bash
python scripts/build_wheel.py --verify --out-dir dist --keep
```

### Python, CLI, PostgreSQL Wire (`pgwire` v3), ADBC, Rust, and Node.js

```bash
# Direct SQL over Parquet, CSV, JSON/NDJSON, Delta Lake, Iceberg, or remote s3:// / https://
./build/warpdb query "SELECT region, SUM(revenue) FROM 'sales.parquet' GROUP BY region ORDER BY 2 DESC"

# Interactive REPL over a persistent catalog
./build/warpdb warehouse.db

# Serve over PostgreSQL wire protocol (pgwire v3) for psql / psycopg / BI clients
# Network C++ UDF compilation is off by default; non-loopback binds disable local file I/O by default
./build/warpdb serve warehouse.db --host 127.0.0.1 --port 5432 --password "$WARPDB_PASSWORD"
```

```python
import warpdb

with warpdb.connect() as con:
    # Composable lazy WarpRelation over Parquet or Lakehouse tables
    top = (
        con.from_parquet("sales.parquet")
        .filter("qty < 24")
        .aggregate("region, COUNT(*) AS n, SUM(price) AS rev", "region")
        .order("rev DESC")
        .limit(10)
    )
    print(top.arrow())

    # PEP 249 DB-API 2.0 with multi-table BEGIN / COMMIT / ROLLBACK transactions
    cur = con.cursor()
    cur.execute("CREATE TABLE accounts (id INT NOT NULL, bal BIGINT)")
    con.begin()
    cur.execute("INSERT INTO accounts VALUES (1, 100), (2, 200)")
    con.commit()
    cur.execute("SELECT id, bal FROM accounts WHERE bal >= ? ORDER BY id", [150])
    print(cur.fetchall())
```

---

## Feature Summary

- **Execution & JIT (`cpp/include/warpdb/{host_ctx,exec_backend,mmap_cache,warpcc_jit}.h*`, `cpp/src/{jit_backend,mmap_cache,codegen_*,runtime_eval}.cpp`):** Unified `WarpHostCtx` kernel ABI, 3-tier execution (`eval` below `8,192` rows, in-process `warpcc-jit` via optional `dlopen` of `libwarpcc`, persistent `--serve` subprocess fallback), L1 RAM + L2 disk `WJIT0001` caching, session-owned `MmapCache`, content-hashed `.rodata` tiny-dimension baking, zero-null row-group stats propagation, and fused SIMD `VEC_TOPK` (`vec_dot`, `vec_l2`, `vec_cosine`).
- **Storage & Formats (`cpp/src/{storage,v4_storage,parquet_io,json_io,csv_io,http_io,lakehouse_io}.cpp`):** Crash-safe `.warpdb` v4/v5 tables (CRC32 WAL with torn-tail recovery, deletion tombstones, per-table MVCC `flock` snapshots preventing dirty reads, multi-table transactions, `CHECKPOINT`, `VACUUM`), direct-on-compressed `.warpdb` v3 codecs (`CONSTANT`, `DICT`, `FOR`, `SCALED`, parallel `STR_LZ4`), Umbra 16-byte German strings, nested columnar `LIST`/`STRUCT`/`MAP` (Dremel rep/def Parquet + Arrow round-trip + compressed leaf decoding + struct leaf pushdown), native Parquet v1/v2 (`UNCOMPRESSED`/`SNAPPY`/`GZIP`/`ZSTD`), parallel CSV/JSON/NDJSON, remote `httpfs`/S3 SigV4 Range-request Parquet with `CREATE SECRET` and 64 MB LRU block cache, and native `delta_scan()` (strict allowlisted `readerFeatures`) / `iceberg_scan()` time-travel readers.
- **SQL & Optimizer (`cpp/src/{parser,planner,codegen_*,runtime_*}.cpp`):** Full 22-query TPC-H coverage, single-binary multi-stage CTE/subquery fusion, automatic subquery decorrelation, Yannakakis semi-join reduction, `ASOF JOIN`, window functions, `QUALIFY`, `FILTER`, `ROLLUP`/`CUBE`/`GROUPING SETS`, `PIVOT`/`UNPIVOT`, `SUMMARIZE`, `VALUES`, `GENERATE_SERIES`, `LIST_TRANSFORM`/`LIST_FILTER` lambdas, compile-time DFA regex via `warpcc` `re` plugin, 64-partition out-of-core spilling under `SET memory_limit`, `< 3 ms` cooperative cancellation, and unified planner-backed in-process `eval`.
- **Ecosystem & Bindings (`cpp/src/{capi,adbc_driver,pgwire}.cpp`, `src/warpdb/`, `bindings/{rust,node}`):** Stable C ABI with zero-copy Apache Arrow C Data Interface, standard C Arrow ADBC 1.1.0 driver (`cpp/include/warpdb/adbc.h`, Apache-2.0, dynamically linked against `libwarpdb`), Arrow Flight RPC server (`warpdb flight`), hardened `pgwire` v3 server with `psql` meta-command catalog introspection, zero-dependency Rust crate (`bindings/rust`, `warpdb-rs`), and zero-`node-gyp` C++23 Node.js N-API addon (`bindings/node`, `@warpdb/node`).

---

## Honest Trade-Offs (When to Use DuckDB, Polars, or NumPy Instead)

WarpDB is engineered for analytical SQL, filtered vector top-K, inline native C++23 UDFs/UDAFs, and standalone compiled query pipelines. Other engines remain better choices when you need:

- **Windows support:** WarpDB targets POSIX platforms (Apple Silicon macOS, ARM64 Linux, x86_64 Linux) and relies on `mmap`, `posix_spawn`, `pthread`, and POSIX shared memory.
- **Broad third-party extensions:** DuckDB has a mature extension ecosystem (spatial/PostGIS, Excel, MySQL/Postgres/SQLite scanners, full Iceberg delete-file merge-on-read). WarpDB rejects Delta `deletionVectors` / unsupported `readerFeatures` and Iceberg position/equality delete files explicitly rather than returning wrong rows.
- **Dense unfiltered matrix/vector BLAS workloads:** On 100% unfiltered dot products with no predicate selectivity, NumPy BLAS GEMV (`0.69 ms` on `100K x 128d`) beats WarpDB's per-row scan (`0.80 ms` Mac / `1.00 ms` Linux). WarpDB wins on filtered vector queries (`2.45x` to `3.04x` faster than NumPy) where SQL predicates skip non-matching rows before scoring.
- **One-shot ad-hoc scans over cold raw Parquet without `libwarpcc`:** Without `libwarpcc` installed, single-query exploratory runs over multi-GB raw Parquet pay the subprocess compile (and macOS `amfid`) cost on first run; installing `warpcc v0.2.0` (`libwarpcc`) eliminates the subprocess/Mach-O cold tax (`14` to `20 ms` median compile).
- **High-concurrency OLTP writes:** `.warpdb` v4 supports crash-safe multi-table DML and transactions with per-table MVCC file locking, not high-QPS row-level OLTP locking.
- **OSI-approved licensing requirement:** WarpDB is licensed under `MITNC-1.0` (`LICENSE`), which is source-available rather than OSI-approved. Its companion compiler fork [warpcc](https://github.com/CharlesScottBradley/warpcc) and `cpp/include/warpdb/adbc.h` remain MIT and Apache-2.0 respectively.

---

## Verification & Audit History

- **`755` macOS / `754` ARM64 Linux automated tests passing** (`753` macOS / `752` applicable Linux pytest across all `29` test modules + Rust `cargo test` + Node.js `node --test`) with `0` warnings under `-Wall -Wextra -Werror` across `ftlc 0.5.0`, `warpcc v0.2.0`, `clang++`, and `g++`.
- **`2,100 / 2,100`** differential SQL fuzzer queries vs. DuckDB, **`260 / 260`** 3-way `eval == compiled == DuckDB` parity queries, **`200 / 200`** `sqllogictest` cases, **`44 / 44`** TPC-H `--diff-opt` O0-vs-O3 checks, and **`45 / 45`** `[[warpdb::udf]]` compile-time security vectors blocked.
- **`0` sanitizer findings** across `11/11` `run_sanitizer_audit.py` checks, `0` bytes leaked under standalone `LSan` (`detect_leaks=1`), and `124/124` targeted v2.0/Waves 2-4/nested/TPC-H pytest cases under ARM64 Linux `ASan + UBSan` and macOS `UBSan`, with all 29 test modules enabled in 6-job cross-architecture CI (`ubuntu-latest`, `ubuntu-24.04-arm`, `macos-15`).
- Full milestone and audit verdicts are archived in [docs/milestones/](docs/milestones/) (latest: [docs/milestones/V2_0_VERDICT.md](docs/milestones/V2_0_VERDICT.md)), and all reproducible benchmark scripts live in [bench/](bench/).

---

## Repository Layout

- `cpp/include/warpdb/` & `cpp/src/`: Zero-dependency C++23 storage, `MmapCache`, `InProcJitBackend`, Parquet/JSON/CSV/HTTP/S3/Delta/Iceberg I/O, SQL parser, optimizer, Neumann C++23 codegen, `pgwire` v3 server, C ABI, ADBC 1.1.0 driver, and CLI/REPL.
- `src/warpdb/`: Python client (`native.py`, `runtime.py`, `compiler.py`, `dbapi.py`, `relation.py`, `flight.py`, `cli.py`).
- `bindings/rust/` & `bindings/node/`: Native Rust (`warpdb-rs`) and Node.js N-API (`@warpdb/node`) bindings.
- `bench/` & `results/`: Reproducible symmetric benchmark suites (`run_v2_0_tpch_bench.py`, `run_v2_0_vec_topk_bench.py`, `demo_udaf.py`, `reproduce_all.sh`, `run_tpch_shootout.py`) and locked 3-architecture JSON artifacts.
- `docs/`: Interactive 100% JSON-driven benchmark dashboard ([benchmarks.html](docs/benchmarks.html)), benchmark summary cards, and archived milestone verdicts ([milestones/](docs/milestones/)).
- `tests/`, `scripts/`, `Formula/warpdb.rb`, `.github/workflows/`.
