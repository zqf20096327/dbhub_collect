# onyxdb

A SQL database built from scratch in Rust, with the standard library only, to
understand how databases work inside.

**Early work in progress.** The storage foundation is done. The first version
you can run, a crash-safe key-value store (M1), is next.

## The goal

onyxdb v1.0 does what a real database must do. It stores data in its own
format, survives crashes, caches pages, keeps indexes, runs SQL, isolates
transactions and serves many clients over its own protocol. It has two storage
engines, a B-tree and an LSM tree, behind one interface. Where there is a
choice, it takes the simplest design that is still correct, and speed comes
second. Replication and sharding are not part of it.

## What works today

- **Pages on disk,** fixed-size and checksummed, with a freelist and overflow
  chains, cached in a buffer pool.
- **A write-ahead log** that keeps every synced record after a crash, and stops
  after a failed `fsync` instead of trusting it.
- **One key-value interface** for every storage engine, and a model engine that
  survives crashes.
- **Every layer tested against a simple model,** and crashed after every write
  it makes, on a file system in memory.

This runs today: write two keys, change one without a sync, crash, and open
again.

```rust
use filesystem::{FilePath, FileSystem};
use kv::{Batch, Kv, Model};

let mut file_system = FileSystem::memory();
let directory = FilePath::new("kv").expect("a valid path");
let mut db = Model::create(&mut file_system, &directory).expect("a new store");

// Applied with sync: on disk when apply returns.
let mut batch = Batch::new();
batch.put(b"apple", b"red").expect("small");
batch.put(b"pear", b"green").expect("small");
db.apply(&mut file_system, &batch, true).expect("synced");

// Not synced, so a crash may lose it.
batch.clear();
batch.delete(b"pear").expect("small");
db.apply(&mut file_system, &batch, false).expect("applied");

// Cut the power. The seed picks which unsynced writes survive.
file_system.memory_mut().crash(1);

let mut db = Model::open(&mut file_system, &directory).expect("it recovers");
assert_eq!(db.get(&mut file_system, b"apple").expect("readable"), Some(&b"red"[..]));
// "green" after crash(1), where the delete was lost; None after crash(2).
println!("{:?}", db.get(&mut file_system, b"pear").expect("readable"));
```

## The layers

The whole design, and how much of it exists. The decisions are in
[docs/adr](docs/adr), and the terms in [CONTEXT.md](CONTEXT.md).

```text
     client               library + REPL                      planned
        │  wire           messages both sides share           planned
     server               sessions, login, limits             planned
        │
       sql                parse → plan → execute              planned
        │
      mvcc                transactions, locks, versions       planned
        │
       kv                 one ordered key-value interface     done
   ┌────┼─────────────┐
 model btree         lsm  engines: model done, btree next, lsm planned
        │             │
     bufpool          │                                       done
        │             │
     pagefile        wal  pages; the log                      done; wal part 1 done
        └ filesystem ┘   every file operation                done
```

## Crates

| Crate | What it is | State |
|---|---|---|
| [`filesystem`](crates/filesystem) | every file operation, on disk or in memory | done |
| [`pagefile`](crates/pagefile) | a file of fixed-size, checksummed pages | done |
| [`bufpool`](crates/bufpool) | a buffer pool that caches pages | done |
| [`wal`](crates/wal) | a write-ahead log | part 1 done |
| [`kv`](crates/kv) | the key-value interface, a model engine, and a test suite | done |
| `btree` | a B+tree engine | planned |
| `lsm` | a log-structured merge tree engine | planned |
| `mvcc` | transactions: snapshots, locks, isolation levels | planned |
| `sql` | parser, catalog, planner and executor | planned |
| `wire` | the messages between client and server | planned |
| `server` | sessions over TCP, many clients at the same time | planned |
| `client` | a client library and a shell | planned |
| `onyxdb` | the binary: owns the data directory, recovers, and serves clients | planned |

```mermaid
flowchart LR
  filesystem --> pagefile --> bufpool
  filesystem --> wal
  filesystem --> kv
  kv --> mvcc --> sql --> server
  wire --> server
  wire --> client
  bufpool --> btree
  wal --> btree
  kv --> btree
  wal --> kv
  wal --> lsm
  kv --> lsm
  server --> onyxdb
  client --> onyxdb
  btree --> onyxdb
  lsm --> onyxdb
```

## Milestones

Each milestone is a version that runs. When one is done, it gets a short demo
here.

| Milestone | What it adds | State |
|---|---|---|
| M0 | pages on disk, cached and checksummed | done |
| M1 `v0.1` | a key-value store on a B-tree that survives `kill -9`, with a shell | in progress |
| M2 `v0.2` | SQL in a shell, one table per query, transactions taking turns | planned |
| M3 `v0.3` | the shell and other programs over the network | planned |
| M4 `v0.4` | many clients at the same time, every isolation level correct | planned |
| M5 `v0.5` | indexes, joins, queries bigger than memory, an optimizer | planned |
| M6 `v1.0` | a second engine, and the whole design proven | planned |

| Milestone | Parts built |
|---|---|
| M0 | `filesystem`, `pagefile`, `bufpool` |
| M1 | `wal` (records, sync, replay), `kv`, `btree`, `onyxdb` (data directory, recovery) |
| M2 | `mvcc` (versions, snapshots), `sql`, `client` (the shell) |
| M3 | `wire`, `server`, `client` (the library) |
| M4 | `wal` (group commit, checkpoints), `mvcc` (locks, isolation levels), `server` (queue) |
| M5 | `sql` (indexes, joins, spilling, statistics), `wire` and `client` (prepared statements) |
| M6 | `lsm`, `onyxdb` (engine choice, integrity check, backup) |

## Build and test

```text
cargo xtask check                      std only, fmt, clippy, docs, tests
git config core.hooksPath .githooks    run the fast checks before each commit
cargo doc --open
```

`rust-toolchain.toml` pins the compiler version. CI runs `cargo xtask check` on
every push. The rules for all code are in
[docs/design-standards.md](docs/design-standards.md).

## License

[MIT](LICENSE).
