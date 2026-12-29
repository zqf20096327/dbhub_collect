<h1 align="center">pgrust</h1>

<p align="center">
  <strong>PostgreSQL 18, rewritten in Rust</strong>
</p>

<p align="center">
  <img alt="Postgres 18.7" src="https://img.shields.io/badge/Postgres-18.7-336791">
  <img alt="Version: v0.4-beta-fork.48" src="https://img.shields.io/badge/version-v0.4--beta--fork.48-blue">
  <a href="LICENSE"><img alt="License: AGPL-3.0" src="https://img.shields.io/badge/license-AGPL--3.0-blue"></a>
</p>

**Your PostgreSQL, doing the same work with far fewer instructions.** Same SQL, same wire protocol, same `psql`, same drivers
and ORMs. Underneath, a new engine: queries are compiled to machine code, connections are threads instead of processes, and
one budget rules all memory.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="benchmarks/instructions/summary-dark.svg">
  <img alt="125 queries of every kind: for a query PostgreSQL 18.7 takes 100% of the instructions, upstream's v0.4-beta 55%, this repository 40%, by the geometric mean" src="benchmarks/instructions/summary-light.svg" width="100%">
</picture>

## Switch, and switch back

```diff
 services:
   db:
-    image: postgres:18
+    image: ghcr.io/nitjsefnie/pgrust:latest
     environment:
       POSTGRES_PASSWORD: secret
+      PGDATA: /var/lib/postgresql/18/docker
     volumes:
       - data:/var/lib/postgresql
```

That is the whole change. The server opens the data the official PostgreSQL 18 image wrote, no dump and no conversion, and the
official image can open it again afterwards. Do not leave out `PGDATA`: it is where that image keeps its data, and without it
you get an empty database beside it. Stop one server before you start the other.

Or start from nothing:

```bash
docker run -d --name pgrust -e POSTGRES_PASSWORD=secret -p 5432:5432 ghcr.io/nitjsefnie/pgrust:latest
psql -h localhost -U postgres
```

Environment variables and `/docker-entrypoint-initdb.d` scripts are the official image's; a new database lies in
`/var/lib/postgresql/data`. The image is built from this repository for linux/amd64. `latest` is the newest release, and every release has its own tag,
`v0.4-beta-fork.N`. **It is a beta:** try it on a copy of your data, and keep backups.

## What is in it

- **A compiling query engine.** Gravity turns a plan into machine code and keeps it for the next session that asks.
- **PostgreSQL 18.7, up to date.** Every fix of 18.7 is in, security fixes included, and later ones from PostgreSQL's stable
  branch.
- **A watch on security holes.** Every three hours a [scheduled check](.github/workflows/postgres-cves.yml) reads the published
  holes of PostgreSQL and of the libraries built in here, and files an issue for each one not yet on record.
- **Rows and columns in one database.** Ordinary PostgreSQL tables, and [compressed columnar ones](#columnar-tables) for
  analytics.
- **Extensions built in:** pgvector, pg_cron, pg_stat_statements, pg_trgm, hstore, pgcrypto, postgres_fdw and most of contrib.

## Why trust the answers

Before a release, thousands of statements run here and on real PostgreSQL, and their answers are compared row by row, under
settings that force small memory, spills and unusual plans. The server is killed in the middle of writes and has to come back
with every row right. Replication, promotion and incremental backup run against it. Then come more than 5,600 tests of its own.

## The numbers

Work is counted in **instructions**, not in time: a count hardly changes with the load or the model of the machine, so a
small difference shows. The work is general: 125 queries over 6 million order lines, five for each of 25 kinds of SQL, from
joins and window functions to JSON, triggers and columnar tables, then bulk loading and changing of rows, and short
transactions. A kind of SQL is one row of the charts, and every query that takes more instructions here than on PostgreSQL has
a row of its own.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="benchmarks/instructions/instructions-dark.svg">
  <img alt="How many times fewer instructions than PostgreSQL 18.7 each kind of SQL takes; every figure is in the table below" src="benchmarks/instructions/instructions-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="benchmarks/instructions/memory-dark.svg">
  <img alt="Peak memory of each server for each kind of SQL in MiB; every figure is in the table below" src="benchmarks/instructions/memory-light.svg" width="100%">
</picture>

> [!IMPORTANT]
> **Fewer instructions are not the same factor in time.** How long a query takes also depends on the speed of the memory, on
> the caches, on the disk and on how many cores take part. Work that mostly waits for memory, such as large hash joins, gains
> less time than its instruction count suggests, and different instructions take a different time. Measure your own workload
> before you decide.

<details>
<summary>Every figure</summary>

| | PostgreSQL 18.7, 10⁹ instructions | pgrust v0.4-beta (upstream), 10⁹ instructions | pgrust v0.4-beta-fork.48 (this repository), 10⁹ instructions | PostgreSQL 18.7, peak MiB | pgrust v0.4-beta (upstream), peak MiB | pgrust v0.4-beta-fork.48 (this repository), peak MiB |
|---|---:|---:|---:|---:|---:|---:|
| Idle, freshly started |  |  |  | 20 | 113 | 25 |
| COPY lineitem | 131.97 | 121.30 | 124.66 | 113 | 212 | 130 |
| build 6 indexes | 71.45 | 64.13 | 62.84 | 208 | 309 | 210 |
| VACUUM ANALYZE | 24.66 | 26.31 | 12.05 | 138 | 281 | 160 |
| every query | 2,112.76 | 1,533.87 | 963.82 | 706 | 1,606 | 866 |
| Reports over joins: query 1 | 47.63 | 7.65 | 5.50 | 163 | 261 | 156 |
| Reports over joins: query 9 | 22.83 | 23.94 | 16.01 | 187 | 552 | 189 |
| Reports over joins: query 10 | 9.32 | 4.32 | 2.44 | 250 | 509 | 256 |
| Reports over joins: query 12 | 10.90 | 8.36 | 6.33 | 184 | 517 | 171 |
| Reports over joins: query 13 | 5.93 | 3.55 | 3.14 | 167 | 356 | 216 |
| Reports against a total: query 2 | 1.55 | 1.24 | 1.23 | 185 | 351 | 200 |
| Reports against a total: query 11 | 0.40 | 0.38 | 0.41 | 161 | 336 | 178 |
| Reports against a total: query 15 | 6.37 | 2.46 | 1.52 | 192 | 320 | 183 |
| Reports against a total: query 17 | 6.33 | 3.20 | 1.74 | 177 | 320 | 172 |
| Reports against a total: query 18 | 89.83 | 4.60 | 3.36 | 571 | 510 | 308 |
| Reports with conditions: query 16 | 5.40 | 5.71 | 0.94 | 168 | 419 | 214 |
| Reports with conditions: query 19 | 0.50 | 0.38 | 0.28 | 154 | 416 | 176 |
| Reports with conditions: query 20 | 1.51 | 1.48 | 0.87 | 150 | 408 | 174 |
| Reports with conditions: query 21 | 10.32 | 6.54 | 5.12 | 181 | 397 | 178 |
| Reports with conditions: query 22 | 1.25 | 0.50 | 0.47 | 155 | 368 | 176 |
| Scans: a range and a list | 10.41 | 6.19 | 4.44 | 178 | 275 | 173 |
| Scans: a pattern in the middle | 3.08 | 2.56 | 2.25 | 153 | 274 | 173 |
| Scans: many alternatives | 11.61 | 9.94 | 7.44 | 178 | 275 | 173 |
| Scans: arithmetic on every row | 39.65 | 43.03 | 27.14 | 178 | 274 | 174 |
| Scans: whole rows of a slice | 1.24 | 0.42 | 0.25 | 154 | 273 | 174 |
| Grouping: few groups, many aggregates | 20.21 | 7.13 | 5.17 | 180 | 274 | 174 |
| Grouping: a group for every order | 30.48 | 5.37 | 4.26 | 282 | 503 | 310 |
| Grouping: text keys | 4.45 | 2.26 | 1.91 | 156 | 646 | 294 |
| Grouping: distinct values in each group | 41.83 | 21.82 | 13.35 | 241 | 1,136 | 781 |
| Grouping: a pivot with FILTER | 4.23 | 1.38 | 0.96 | 155 | 743 | 173 |
| Joins: a large table with a large one | 15.03 | 4.08 | 2.97 | 286 | 559 | 330 |
| Joins: LEFT JOIN, unmatched rows kept | 2.60 | 0.96 | 0.66 | 167 | 504 | 189 |
| Joins: FULL JOIN | 3.31 | 1.05 | 0.66 | 166 | 429 | 190 |
| Joins: what exists, less what does not | 2.67 | 1.80 | 1.22 | 157 | 399 | 189 |
| Joins: a range as the condition | 124.19 | 109.11 | 86.30 | 175 | 381 | 177 |
| Sorting: the top of two keys | 2.69 | 0.34 | 0.24 | 154 | 388 | 174 |
| Sorting: every row by a number | 36.37 | 26.15 | 13.23 | 241 | 832 | 716 |
| Sorting: every row by a text | 79.86 | 77.86 | 18.41 | 229 | 825 | 600 |
| Sorting: DISTINCT ON | 17.15 | 17.85 | 10.34 | 159 | 486 | 243 |
| Sorting: three keys in mixed directions | 4.62 | 1.53 | 1.31 | 209 | 708 | 476 |
| Window functions: a rank in each partition | 17.88 | 18.62 | 11.35 | 159 | 556 | 338 |
| Window functions: a running sum | 62.21 | 73.16 | 24.26 | 223 | 811 | 790 |
| Window functions: the row before and after | 21.06 | 18.03 | 11.22 | 159 | 537 | 301 |
| Window functions: a moving average | 23.68 | 25.78 | 18.53 | 159 | 452 | 305 |
| Window functions: a share of the whole | 10.19 | 5.90 | 5.15 | 200 | 517 | 311 |
| Set operations: UNION | 9.65 | 4.85 | 3.59 | 210 | 405 | 221 |
| Set operations: UNION ALL under an aggregate | 14.00 | 4.35 | 2.87 | 180 | 378 | 182 |
| Set operations: INTERSECT | 2.64 | 0.87 | 0.59 | 158 | 308 | 194 |
| Set operations: EXCEPT | 2.41 | 1.05 | 0.77 | 167 | 355 | 224 |
| Set operations: EXCEPT ALL and INTERSECT ALL | 6.00 | 3.78 | 2.41 | 182 | 367 | 251 |
| WITH: read twice | 3.53 | 1.36 | 1.16 | 198 | 395 | 221 |
| WITH: MATERIALIZED, joined with itself | 14.51 | 6.30 | 3.30 | 335 | 726 | 374 |
| WITH: three steps in a row | 51.67 | 10.52 | 6.37 | 407 | 805 | 547 |
| WITH: RECURSIVE, a counter | 2.14 | 3.47 | 3.18 | 164 | 468 | 179 |
| WITH: RECURSIVE, a tree | 1.39 | 1.37 | 1.24 | 173 | 494 | 186 |
| Subqueries: a scalar for each row | 13.70 | 1.19 | 1.05 | 175 | 492 | 228 |
| Subqueries: LATERAL, the last three | 14.10 | 7.57 | 4.41 | 175 | 421 | 179 |
| Subqueries: EXISTS with an inequality | 5.97 | 2.55 | 1.75 | 262 | 464 | 233 |
| Subqueries: NOT IN and ALL | 6.81 | 3.13 | 1.96 | 183 | 468 | 179 |
| Subqueries: ARRAY of a subquery | 17.04 | 11.32 | 7.40 | 175 | 464 | 176 |
| Grouping sets: ROLLUP | 45.34 | 31.52 | 24.48 | 160 | 469 | 189 |
| Grouping sets: CUBE | 20.99 | 12.00 | 9.54 | 162 | 353 | 184 |
| Grouping sets: GROUPING SETS with DISTINCT | 18.81 | 10.73 | 7.98 | 353 | 668 | 355 |
| Grouping sets: a ROLLUP over a join | 10.40 | 3.22 | 2.14 | 161 | 569 | 215 |
| Grouping sets: many groups in two sets | 8.50 | 4.29 | 3.51 | 275 | 479 | 324 |
| Statistics: a median in each group | 9.21 | 9.57 | 1.07 | 223 | 797 | 205 |
| Statistics: medians of many small groups | 14.24 | 16.25 | 9.80 | 159 | 481 | 184 |
| Statistics: several percentiles at once | 13.34 | 13.01 | 10.13 | 223 | 786 | 563 |
| Statistics: the most frequent value | 1.23 | 1.35 | 0.99 | 163 | 649 | 224 |
| Statistics: deviation and correlation | 51.44 | 28.48 | 25.37 | 180 | 476 | 187 |
| JSON: fields of a document | 1.92 | 2.10 | 1.96 | 170 | 334 | 192 |
| JSON: containment by an index | 1.23 | 0.38 | 0.39 | 177 | 349 | 200 |
| JSON: documents built and gathered | 9.23 | 8.39 | 8.22 | 173 | 444 | 272 |
| JSON: elements taken apart | 7.05 | 6.97 | 6.72 | 180 | 454 | 181 |
| JSON: JSON_TABLE | 5.40 | 5.96 | 2.82 | 186 | 436 | 209 |
| Text: a key by a regular expression | 56.59 | 7.56 | 6.39 | 155 | 400 | 191 |
| Text: words split and counted | 8.03 | 5.66 | 5.46 | 226 | 425 | 180 |
| Text: functions of a string | 25.80 | 18.05 | 15.53 | 154 | 424 | 182 |
| Text: full-text search | 0.86 | 0.96 | 0.92 | 153 | 424 | 179 |
| Text: a pattern by trigrams | 0.29 | 0.27 | 0.26 | 153 | 426 | 179 |
| Arrays and series: UNNEST and count | 5.43 | 2.80 | 2.86 | 207 | 477 | 200 |
| Arrays and series: arrays gathered | 14.64 | 6.90 | 57.37 | 242 | 1,129 | 248 |
| Arrays and series: overlap by an index | 0.71 | 0.88 | 0.73 | 154 | 664 | 179 |
| Arrays and series: a member of a long list | 1.80 | 1.60 | 1.22 | 160 | 581 | 183 |
| Arrays and series: a series | 5.31 | 0.38 | 0.29 | 215 | 535 | 177 |
| Dates: by month | 5.18 | 1.76 | 1.28 | 155 | 527 | 178 |
| Dates: a calendar with its gaps | 1.62 | 0.75 | 0.45 | 156 | 514 | 179 |
| Dates: parts of a date | 26.35 | 3.97 | 2.59 | 179 | 514 | 178 |
| Dates: formatted | 7.28 | 7.04 | 6.68 | 155 | 492 | 197 |
| Dates: intervals and ranges | 11.36 | 9.65 | 8.63 | 179 | 321 | 178 |
| Partitioned tables: one partition is enough | 0.32 | 0.07 | 0.06 | 154 | 334 | 179 |
| Partitioned tables: a group over all of them | 5.93 | 2.85 | 2.15 | 156 | 323 | 192 |
| Partitioned tables: in the order of an index | 0.63 | 0.54 | 0.42 | 151 | 320 | 186 |
| Partitioned tables: a join | 8.34 | 3.56 | 2.23 | 193 | 337 | 195 |
| Partitioned tables: a key without the partition's | 2.57 | 0.65 | 0.62 | 248 | 552 | 340 |
| Indexes: the index alone | 0.53 | 0.41 | 0.38 | 154 | 287 | 180 |
| Indexes: many single rows | 2.65 | 0.67 | 0.61 | 251 | 495 | 344 |
| Indexes: two bitmaps | 2.01 | 1.72 | 1.01 | 160 | 497 | 181 |
| Indexes: BRIN | 2.12 | 1.72 | 1.57 | 176 | 494 | 179 |
| Indexes: GiST, in a box and nearest | 0.79 | 1.09 | 1.00 | 152 | 495 | 180 |
| Writing: INSERT .. SELECT with two indexes | 7.05 | 7.11 | 2.78 | 151 | 495 | 190 |
| Writing: UPDATE from a join | 4.46 | 3.85 | 3.31 | 162 | 630 | 201 |
| Writing: DELETE with USING | 1.01 | 0.79 | 0.66 | 154 | 763 | 188 |
| Writing: ON CONFLICT DO UPDATE | 6.97 | 5.20 | 4.61 | 193 | 463 | 194 |
| Writing: MERGE | 10.07 | 7.92 | 7.20 | 174 | 459 | 222 |
| Constraints and triggers: a foreign key checked | 9.25 | 10.04 | 8.13 | 154 | 425 | 187 |
| Constraints and triggers: a cascade | 0.92 | 1.10 | 0.98 | 151 | 442 | 184 |
| Constraints and triggers: a trigger for each row | 2.66 | 6.43 | 6.13 | 152 | 428 | 184 |
| Constraints and triggers: checks and a generated column | 12.74 | 13.76 | 12.38 | 161 | 427 | 190 |
| Constraints and triggers: rows moved by a WITH query | 2.35 | 2.88 | 2.64 | 178 | 628 | 189 |
| Functions: SQL, for each row | 15.66 | 3.91 | 2.74 | 159 | 542 | 184 |
| Functions: PL/pgSQL, for each row | 12.67 | 16.10 | 14.95 | 178 | 451 | 192 |
| Functions: loops | 4.75 | 11.76 | 11.50 | 151 | 394 | 184 |
| Functions: a query in a loop | 14.66 | 11.08 | 7.35 | 151 | 395 | 185 |
| Functions: a cursor and caught errors | 4.28 | 10.50 | 9.94 | 151 | 426 | 205 |
| Column store: two columns of sixteen | 9.44 | 0.29 | 0.26 | 179 | 1,202 | 224 |
| Column store: a slice by date | 5.64 | 0.02 | 0.02 | 180 | 504 | 226 |
| Column store: text and distinct values | 153.07 | 3.31 | 3.47 | 241 | 914 | 433 |
| Column store: a join with a row table | 10.56 | 1.48 | 1.07 | 287 | 949 | 412 |
| Column store: the top rows | 8.52 | 0.89 | 0.88 | 176 | 1,129 | 753 |
| Little memory: a join that spills | 22.23 | 10.97 | 8.69 | 163 | 1,341 | 844 |
| Little memory: a sort that spills | 57.24 | 78.36 | 17.97 | 161 | 979 | 768 |
| Little memory: groups that spill | 8.36 | 6.68 | 5.47 | 159 | 855 | 759 |
| Little memory: distinct values that spill | 91.30 | 93.84 | 36.03 | 164 | 872 | 773 |
| Little memory: a window that spills | 9.00 | 10.22 | 7.70 | 164 | 924 | 789 |
| Definitions: an index on text | 74.20 | 92.27 | 37.24 | 230 | 917 | 826 |
| Definitions: a partial index on an expression | 81.06 | 82.61 | 78.44 | 217 | 942 | 821 |
| Definitions: a table from a query | 48.91 | 110.15 | 7.36 | 712 | 1,051 | 850 |
| Definitions: a column of another type | 12.73 | 12.67 | 11.95 | 215 | 1,007 | 819 |
| Definitions: a materialized view refreshed | 13.85 | 15.91 | 15.83 | 206 | 920 | 792 |
| INSERT .. SELECT all orders | 128.49 | 135.13 | 58.87 | 152 | 919 | 756 |
| UPDATE all orders | 229.73 | 228.17 | 139.22 | 151 | 814 | 752 |
| DELETE half the orders | 5.80 | 5.29 | 4.50 | 151 | 813 | 745 |
| point reads | 2.87 | 2.17 | 1.88 | 152 | 830 | 751 |
| read-write | 4.73 | 5.76 | 4.72 | 151 | 830 | 755 |
| point reads, 50 connections | 8.60 | 5.42 | 4.96 | 223 | 922 | 804 |

</details>

<details>
<summary>How it was measured, and how to repeat it</summary>

One container a server, one after the other, with 4 CPUs, 6 GiB, `work_mem = 64MB`, autovacuum off and everything else as
each image sets it. This repository's image sets three things differently from PostgreSQL's: `random_page_cost = 1.1` (4),
`cpu_index_tuple_cost = 0.03` (0.005) and `hash_mem_multiplier = 5` (2). The last lets a hash table grow to 320 MiB here and to
128 MiB there before it goes to disk, which costs memory and saves instructions, most of all in TPC-H's query 18. Instructions are those of all the server's processes and threads, user and kernel, without the client. Memory
is anonymous and shared memory, without the page cache, at its highest while the item ran; a server that keeps memory from one
item to the next shows it in the next one. Each query ran three times: the first runs, in which this server compiles its
queries, are an item of their own, and the better of the other two counts. Upstream's binaries and this repository's are both
trained on a sample workload before their last build; [the rules of that training](benchmarks/pgo/README.md) keep benchmark queries out of it. All three servers gave the same answers to
the queries.

The data come from DuckDB's TPC-H generator at scale factor 1, with indexes on the keys. So do 15 of the queries; the seven
others of TPC-H repeat a shape. The rest are in [shapes.sql](benchmarks/instructions/shapes.sql). The results are not audited
TPC-H results and cannot be compared with published ones.

```bash
pip install duckdb
cd benchmarks/instructions
python3 data.py /tmp/bench-data
sudo python3 run.py /tmp/bench-data result.json "PostgreSQL 18.7=postgres:18" \
  "upstream=malisper/pgrust:v0.4-beta" "this repository=ghcr.io/nitjsefnie/pgrust:latest"
python3 charts.py result.json
```

</details>

## Columnar tables

Besides PostgreSQL's row tables there is a compressed columnar format for analytics, `pgrcolumnar`. Register it once in each
database, then create tables with it:

```sql
CREATE ACCESS METHOD pgrcolumnar TYPE TABLE HANDLER heap_tableam_handler;

CREATE TABLE events (id bigint, kind text, val double precision, at timestamp)
  USING pgrcolumnar;
```

Columnar tables follow transactions, are written to the WAL and replicate. They do not support `ON CONFLICT` and `MERGE`.
Upstream reports ClickBench's queries on them up to 1,600 times faster than on PostgreSQL; that figure is upstream's and was not
measured again here.

## Limits

- Extension binaries compiled for PostgreSQL cannot be loaded, and PL/Python, PL/Perl and PL/Tcl do not exist.
- UTF8 is the only server encoding.
- Data of a PostgreSQL older than 18 has to be dumped and restored. Columnar tables written by upstream's v0.3 have to be dumped with v0.3.

## Building from source

You need the Rust toolchain (any [rustup](https://rustup.rs) install works;
`rust-toolchain.toml` pins the build to Rust 1.96.0 and rustup fetches it
automatically) and the RE2 regex library:

- Debian/Ubuntu: `sudo apt-get install -y build-essential pkg-config libre2-dev`
- macOS: `brew install re2 pkg-config`

```bash
cargo build --release --locked -p main_main -p initdb
```

`select version()` names the build: a build in a git checkout prints its short
commit (`PostgreSQL 18.7 (pgrust 0.4-beta, build 1a2b3c4) on ...`); set
`PGRUST_BUILD_ID` at build time to choose the id, or build outside git for none.
`postgres --version` prints `pgrust 0.4-beta (PostgreSQL 18.7 compatible)`;
`postgres -V` prints `postgres (PostgreSQL) 18.7`, the line PostgreSQL's own
`pg_ctl`, `initdb` and `pg_upgrade` check.

The server binary lands at `target/release/postgres`, pgrust's `initdb` beside
it, and the share tree it needs (`postgres.bki`, the setup SQL, `timezone`,
`timezonesets`, tsearch data, extension files) is staged at `target/release/share/`. No C
PostgreSQL is involved in creating or running a cluster:

```bash
target/release/initdb -D /tmp/pgrust-data --no-locale --encoding UTF8 -U postgres
ulimit -s 65520
RUST_MIN_STACK=33554432 target/release/postgres -D /tmp/pgrust-data \
  -k /tmp -p 5432 -c listen_addresses= -c io_method=sync -c max_stack_depth=60000
```

The time zone database is PostgreSQL 18.7's own compiled tzdata, read from
`share/timezone` beside the binary (never the host `zoneinfo`, like C built
without `--with-system-tzdata`). To use the system zoneinfo instead, build with
`PGRUST_SYSTEM_TZDATA=/usr/share/zoneinfo` (C's `--with-system-tzdata`);
`PGRUST_TZDIR` and `PGRUST_PGSHAREDIR` remain runtime overrides, not
requirements. A data directory made
by stock PostgreSQL 18 `initdb` still works too (same on-disk format).
Release builds refuse to compile without RE2 on purpose: a
build with only the fallback regex engine is drastically slower on regex
heavy workloads. Upstream's tarballs use `--profile dist`,
which turns on fat LTO; it produces a faster binary but takes much longer to
compile.

## Contributing

[Open an issue](https://github.com/Nitjsefnie/pgrust/issues) if something breaks, if PostgreSQL answers differently, or if a query
takes more than it does on PostgreSQL.

## Where it comes from

This repository continues [malisper/pgrust](https://github.com/malisper/pgrust) from its v0.4-beta (commit `df8a9bb44e`) and is
maintained separately. The design is upstream's, and it is a remarkable one. The work here goes into matching PostgreSQL more
closely, following its fixes, and taking less CPU and memory for the same query.

[Upstream's README](https://github.com/malisper/pgrust#readme) describes the design, the verification work and the plans.
[pgrust.com](https://pgrust.com) runs a full server in the browser and has tarballs of upstream's v0.4-beta for Linux and macOS.

## License

pgrust is licensed under [AGPL-3.0](LICENSE). Portions derived from
PostgreSQL remain under the PostgreSQL License. The JIT's code generator
(`crates/tpde/`) is ported from TPDE (Apache-2.0 WITH LLVM-exception) and
Fadec and Disarm (BSD-3-Clause). See [`NOTICE`](NOTICE).

Acknowledgements: the research and other systems whose ideas pgrust uses are
credited in [`ACKNOWLEDGEMENTS.md`](ACKNOWLEDGEMENTS.md).
