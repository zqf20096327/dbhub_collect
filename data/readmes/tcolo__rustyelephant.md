# rustyelephant

A port of PostgreSQL to Rust. It began as a reimplementation that followed
PostgreSQL's architecture and documented behavior; it is now being ported
module by module from the **PostgreSQL 19.0 source code** (see
[PORTING.md](PORTING.md) for the method and status). The built-in catalogs
(pg_type, pg_proc, pg_operator, pg_cast, pg_aggregate) are generated from
PostgreSQL 19.0's catalog data; type coercion, operator and function
resolution are ported from `parse_coerce.c`, `parse_oper.c`, `parse_func.c`
and `namespace.c`, and numeric `^` from `numeric.c`. The storage engine follows OrioleDB's design rather than
porting the heap, and no OrioleDB code is copied. Nothing comes from pgrust.

**Compatibility target: PostgreSQL 19.0.** The server reports version 19.0,
and every compatibility test diffs its output against a real PostgreSQL 19.0
server (catalog layouts, psql's `\d` output, error messages and driver
behavior).

- **Milestone 1:** a server that `psql` and ordinary drivers connect to over the
  PostgreSQL v3 wire protocol. It has PostgreSQL's SQL grammar, type rules, error
  codes and output formatting.
- **Milestone 2:** persistent, transactional storage modeled on
  [OrioleDB](https://github.com/orioledb/orioledb), PostgreSQL's alternative
  storage engine, in place of the heap.
- **Since then:** index-aware planning, secondary indexes, date/time types,
  system catalogs (psql's `\d`, drivers, ORMs), ALTER TABLE and savepoints.

```
cargo run --release -p rustyelephant-server -- -p 5432 -D ./data
psql -h 127.0.0.1 -p 5432 -U postgres
```

Options: `-D DATADIR` (default `./data`), `--in-memory`, `--checkpoint-timeout SECS`
(default 60), `--max-pages N` (the in-memory page budget), `-U NAME` (the name of
the first superuser, `postgres` unless given) and `-d NAME` (the name of the
database). Until there is a `pg_hba.conf` in the data directory, clients are
trusted to be the role they say they are (see [Logging in](#logging-in)).
Ctrl-C writes a checkpoint before exiting. A `kill -9` is safe too: the
WAL is replayed on startup.

## Storage engine (OrioleDB design)

| OrioleDB concept | rustyelephant (`rustyelephant-core::storage`) |
|---|---|
| Index-organized tables | Each table is a B+-tree keyed by its primary key, or by a hidden ctid when it has none. Leaf tuples are the rows (`btree.rs`). |
| Dual pointers | A downlink points to an in-memory page or to a storage block. Pages load on demand, and clean, fully frozen pages are evicted back to storage pointers. There is no buffer mapping table. |
| Undo-log MVCC | The newest version stays in the page. Older versions form a chain of undo records that readers follow to the version their snapshot sees. Transaction ids (oxid) are 64-bit, and snapshots use commit sequence numbers (CSN). Undo is trimmed once no snapshot needs it, and page compaction removes dead rows, so there is no VACUUM. |
| Row locks | The writer of the newest version holds the row. A conflicting writer rolls its statement back, waits for that transaction, then runs it again with a new snapshot (read committed) or fails with 40001 (repeatable read). `SELECT ... FOR UPDATE` and its relatives are kept in memory, by row, until the transaction ends. A waits-for graph detects deadlocks (40P01). |
| Row-level WAL | Each commit writes its row changes as one group with a checksum and syncs before acknowledging. A torn tail is detected and ignored (`wal.rs`). |
| Copy-on-write checkpoints | Changed pages, and the parents that point to them, go to blocks that the current image doesn't use. Per-tree map files hold the root and used blocks, and an atomically replaced `control` file makes the new image current. A crash at any point leaves a consistent image plus WAL. Files of tables whose drop recovery redoes stay until the next checkpoint, since the current image still names them, so a second crash during recovery's aftermath loads the same image again. |
| Secondary indexes | Each index is its own tree. 

[...截断...]

An entry is the indexed values followed by the primary key, with no payload, and entries are versioned like rows. A lookup finds entries, then fetches rows by primary key. Every UNIQUE constraint gets an index, and uniqueness is checked against the newest entries: a live one is a violation, and one written by a running transaction means waiting for it. |
| System trees | Table and index definitions live in a catalog tree, so CREATE, DROP and TRUNCATE TABLE and CREATE and DROP INDEX are transactional. |

Data directory layout: `control`, `trees/<oid>.data` (8 KB blocks with CRC-32C),
`trees/<oid>.<checkpoint>.map` and `wal/<checkpoint>.wal`.

**Not ported from OrioleDB yet:**
- lock-free page reads (one engine-wide lock for now)
- page chunks and high keys
- persisting the undo log (checkpoint images hold committed versions only, so recovery is plain redo)
- compression
- TOAST (rows must fit in half a page)
- parallel WAL apply

## Layout

| Crate / module | PostgreSQL counterpart |
|---|---|
| `rustyelephant-core::scan` | `src/backend/parser/scan.l` and the UESCAPE part of `parser.c` |
| `rustyelephant-core::parser`, `ast` | `gram.y`, `nodes/parsenodes.h` |
| `rustyelephant-core::analyze` | `parser/analyze.c`, `parse_expr.c`, `parse_coerce.c`, `parse_agg.c`, `parse_target.c` (plus a minimal planner) |
| `rustyelephant-core::optimizer` | moving conditions down, pulling subqueries up, matching conditions with indexes (`prepjointree.c`, `clauses.c`, `indxpath.c`) |
| `rustyelephant-core::planner` | the choice of scans, join order and join methods by cost: `initsplan.c`, `equivclass.c`, `joinrels.c`, `joinpath.c`, `pathkeys.c`, `pathnode.c` |
| `rustyelephant-core::costsize`, `selfuncs`, `explain_cost` | `optimizer/path/costsize.c`, `clausesel.c`, `utils/adt/selfuncs.c`, `like_support.c` (row estimates and costs) |
| `rustyelephant-core::explain` | `commands/explain.c`, `explain_state.c`, `explain_format.c` |
| `rustyelephant-core::plan` | `nodes/primnodes.h`, `nodes/plannodes.h` |
| `rustyelephant-core::exec` | `executor/nodeAgg.c`, `nodeNestloop.c`, `nodeSort.c`, `execExprInterp.c` … |
| `rustyelephant-core::types`, `numeric`, `funcs` | `utils/adt/*` (int, float, varlena, bool, numeric.c) |
| `rustyelephant-core::pgtype`, `typecmds`, `domains`, `adt::rowtypes` | `utils/cache/typcache.c`, `commands/typecmds.c`, `catalog/pg_enum.c`, `utils/adt/enum.c`, `domains.c`, `rowtypes.c` |
| `rustyelephant-core::acl`, `roles`, `aclcat`, `scram` | `catalog/aclchk.c`, `utils/adt/acl.c`, `commands/user.c`, `catalog/pg_shdepend.c`, `common/scram-common.c`, `libpq/auth-scram.c`, `libpq/crypt.c` |
| `rustyelephant-core::inherit`, `partition`, `partprune`, `family`, `like` | the inheritance and partition parts of `commands/tablecmds.c` and `indexcmds.c`, `partitioning/partbounds.c`, `utils/cache/partcache.c`, `partitioning/partprune.c`, `executor/execPartition.c`, LIKE in `parser/parse_utilcmd.c` |
| `rustyelephant-core::generated` | generated columns: `catalog/heap.c` cookDefault, `nodeModifyTable.c` ExecComputeStoredGenerated, `prepjointree.c` expand_virtual_generated_columns |
| `rustyelephant-core::indexing`, `predtest` | expression and partial indexes: `commands/indexcmds.c` ComputeIndexAttrs and CheckPredicate, `catalog/index.c` FormIndexDatum; `optimizer/util/predtest.c` |
| `rustyelephant-core::pgcat` | built-in catalog contents generated from PostgreSQL 19.0's `src/include/catalog/*.dat` (`tools/gen_catalog.py`), and ports of the code that consults them: `pgcat::parse_coerce` ← `parser/parse_coerce.c`, `pgcat::parse_oper` ← `parser/parse_oper.c`, `pgcat::parse_func` ← `parser/parse_func.c`, `pgcat::namespace` ← `catalog/namespace.c` |
| `rustyelephant-core::catalog` | system catalog metadata (stored in the catalog tree) |
| `rustyelephant-core::syscat` | `pg_catalog` / `information_schema` relations, `utils/adt/regproc.c`, `format_type.c`, `arrayfuncs.c` |
| `rustyelephant-core::nodes`, `parse_expr`, `ruleutils` | `nodes/primnodes.h`, `p