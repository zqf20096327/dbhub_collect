<p align="center">
  <img src="https://raw.githubusercontent.com/kingroryg/turbokv/main/docs/logo.png" alt="TurboKV" width="420">
</p>

[![Crates.io](https://img.shields.io/crates/v/turbokv.svg)](https://crates.io/crates/turbokv)
[![API docs](https://docs.rs/turbokv/badge.svg)](https://docs.rs/turbokv)
[![CI](https://github.com/kingroryg/turbokv/actions/workflows/ci.yml/badge.svg)](https://github.com/kingroryg/turbokv/actions/workflows/ci.yml)
[![Rust 1.85+](https://img.shields.io/badge/Rust-1.85%2B-93450a)](https://www.rust-lang.org/)
[![Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](https://github.com/kingroryg/turbokv/blob/main/LICENSE.md)

**TurboKV is an embedded key-value store for Rust and Tokio.** Open a local directory, share one handle across tasks and read or write ordered byte keys. No server is required.

Use an **atomic batch** to update related keys together, **`take`** to read and remove a value in one operation, or a **streaming scan** to read a page of results without collecting the entire range.

[API reference](https://docs.rs/turbokv) · [Storage guide](https://github.com/kingroryg/turbokv/blob/main/docs/guide.md) · [Examples](https://github.com/kingroryg/turbokv/tree/main/examples) · [Benchmarks](https://github.com/kingroryg/turbokv/tree/main/benchmarks/surrealkv) · [Changelog](https://github.com/kingroryg/turbokv/blob/main/CHANGELOG.md)

## Installation

TurboKV requires **Rust 1.85+** and **hardware AES** for its on-disk Bloom filters. Choose the flags for the CPU that will run the program. Preserve any existing build flags.

```sh
# x86 or x86-64 with AES and SSE2
export RUSTFLAGS="-C target-feature=+aes,+sse2"
```

```sh
# ARM or AArch64 with AES and NEON
export RUSTFLAGS="-C target-feature=+aes,+neon"
```

```sh
cargo add turbokv@0.7
cargo add tokio@1 --features macros,rt-multi-thread
```

## Quick start

Save two jobs together, claim one and stream the remaining jobs in byte order.

```rust
use turbokv::{Db, WriteBatch};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let db = Db::open("./jobs-db").await?;

    let mut jobs = WriteBatch::new();
    jobs.put(b"job:001", b"resize");
    jobs.put(b"job:002", b"index");
    db.write_batch(&jobs).await?;

    let claimed = db.take(b"job:001").await?;
    assert_eq!(claimed, Some(b"resize".to_vec()));

    for row in db.scan_prefix_iter(b"job:").await? {
        let row = row?;
        println!("{}", String::from_utf8_lossy(row.value()));
    }

    db.close().await?;
    Ok(())
}
```

Concurrent calls to `take` cannot claim the same stored value twice. A worker crash after removal can still lose work. For jobs that need retries, record a durable claim before processing.

Each open database owns its directory exclusively. Share the handle with `Arc<Db>` and drop live iterators before reopening. Opening and advancing a scan can both fail. Some disk reads, decompression and maintenance run synchronously on the calling thread.

## Choose your durability

| Open with | When a write returns successfully | Good for |
|---|---|---|
| `Db::open(path)` or `DbOptions::durable()` | Appended to the write-ahead log (WAL). A power loss can discard recent writes. | Process-crash recovery with high write throughput |
| `DbOptions::paranoid()` | The WAL group finished `sync_all`. Concurrent batches can share a sync. | Writes that must wait for a storage barrier |
| `DbOptions::fast()` | Visible in memory with no WAL | Caches and regenerable data |

Pass a preset to `Db::open_with_options(path, preset)`. Sync guarantees depend on the filesystem and device. Cancellation after a WAL append can leave a recoverable write. See the [recovery and backup guide](https://github.com/kingroryg/turbokv/blob/main/docs/guide.md#durability-presets) before changing modes or moving a database.

## Performance

On an Apple M4, TurboKV led on individual writes without a sync wait. SurrealKV led on reads, scans and batches. These are medians from four paired runs with both WALs enabled. Each rate counts whole operations per second.

| Operation | Clients | TurboKV | SurrealKV 1.4.0 |
|---|---:|---:|---:|
| Create one key | 32 | **1,135,524** | 521,189 |
| Update one key | 32 | **1,194,283** | 489,348 |
| Delete one key | 32 | **1,163,842** | 538,692 |
| Warm point read | 32 | 1,926,160 | **3,558,015** |
| Scan 100 rows at varying starts | 32 | 44,304 | **312,334** |
| Scan 100 rows after flush and reopen | 32 | 104,689 | **420,724** |
| Atomic batch of 64 puts | 32 | 39,339 | **82,973** |
| Create one key, wait for sync | 32 | 4,020 | **4,236** |
| Atomic batch of 64 puts, wait for sync | 32 | 3,996 | **4,255** |
| Atomic batch of 64 puts, wait for sync | 128 | 14,432 | **16,349** |

The first seven rows pair TurboKV **Durable** with SurrealKV **Eventual**. The last three pair **Paranoid** with **Immediate**. Fast mode was excluded. The test used 16-byte keys, compressible 128-byte values and eight Tokio workers. The data fit in memory. These results describe warm, short workloads. They do not predict cold reads, sustained compaction or tail latency.

[Full comparison, raw data and runner](https://github.com/kingroryg/turbokv/tree/main/benchmarks/surrealkv) · [Historical fjall and redb results](https://github.com/kingroryg/turbokv/blob/main/benchmarks/v0.6.0.md)

## Reliability

TurboKV uses Verus to check production Rust code for WAL recovery, SSTable encoding and decoding, snapshot selection, compaction and range iteration. The proofs depend on contracts for native synchronization, file I/O and storage behavior. Crash tests also exercise the engine against torn writes, reordered pages and interrupted recovery. Building TurboKV requires no verifier.

- [Proof scope and trusted components](https://github.com/kingroryg/turbokv/blob/main/verification/README.md)
- [API, configuration and operational limits](https://github.com/kingroryg/turbokv/blob/main/docs/guide.md)
- [Rust integration skill for coding assistants](https://github.com/kingroryg/turbokv/blob/main/skills/turbokv-rust/SKILL.md)
- [Apache 2.0 license](https://github.com/kingroryg/turbokv/blob/main/LICENSE.md)
