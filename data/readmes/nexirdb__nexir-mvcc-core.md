# nexir-mvcc

A standalone, deterministic Multi-Version Concurrency Control (MVCC) core library used by Nexir.

`nexir-mvcc` provides the versioning, intent, guarded-write, batch mutation, and history-retention primitives required to build a transactional key-value storage layer. It is intentionally limited to the MVCC engine. This repository is not the complete Nexir database and does not include networking, command parsing, consensus, durable storage adapters, idempotency caches, query execution, metrics, or operational services.

## Key Features

- **Storage-Agnostic Core**: The engine is deterministic and owns no storage. All state is read and written through the `Backend` trait, which the consuming application implements over its own storage engine.
- **Timestamp-Based Ordering**: Native support for caller-supplied, opaque `u128` logical timestamps (`start_ts`, `commit_ts`, `read_ts`).
- **Two-Phase Intent Transactions**: First-class support for single-key and multi-key intent transactions via `prewrite`, `commit`, `abort`, `prewrite_batch`, `commit_batch`, and `abort_batch`.
- **Atomic Batches**: Support for multi-key `prewrite_batch`, `commit_batch`, and `abort_batch` ensures all-or-nothing transactional guarantees.
- **Direct & Guarded Fast Paths**: `apply_direct_batch` and `apply_guarded_batch` bypass the intent system for high-performance single-roundtrip writes, complete with Compare-And-Swap (CAS) guard validation.
- **Incremental GC**: Deterministic history retention with `gc_incremental`, cursor resumption, and caller-supplied work budgets.
- **Per-Key GC Planning**: Read-only, bounded plans with explicit obsolete timestamps for adapters that own their own work discovery and atomic persistence.
- **Backend Conformance Suite**: Built-in test macros, available without any Cargo feature, to easily verify that your custom storage layer meets the logical backend contract (note: adapters must still provide their own crash atomicity tests).

## Scope and Integration

`nexir-mvcc` sits between an adapter/runtime layer and a durable backend implementation.

1. Implement the `Backend` trait for your storage engine or replicated state machine.
2. Wrap your `Backend` in the `MvccEngine`.
3. Map external reads, transactions, and conditional writes to the engine methods.

The core intentionally does not own:

- async runtimes or background tasks,
- consensus types,
- durable database bindings,
- command or document parsing,
- idempotency/replay caches,
- production metrics registries.

Adapters own those concerns and must serialize mutation apply for each ordered write domain.

The core treats every `CommittedVersion.value` as opaque bytes. It decides only
generic MVCC visibility, keeper, safe-point, and final-tombstone semantics.
Adapters own payload validation, candidate discovery, durable maintenance
queues, and the atomic storage batch that applies a plan.

## Quick Start

`nexir-mvcc` ships no storage implementation. Your application supplies one by
implementing `Backend` for its storage engine. The trait's API documentation
lists the required methods; the [adapter contract](docs/ADAPTER_CONTRACT.md)
describes the timestamp, ordering and atomicity rules an implementation must
uphold. The intent-transaction methods have
default implementations that reject intents, so an adapter that only stores
committed versions implements just the committed-version methods.

The examples below use `MyBackend` to stand for your implementation.

### Direct Batch (Single Roundtrip)

```rust
use nexir_mvcc::{MvccEngine, PhysicalWrite, Timestamp};

let mut engine = MvccEngine::new(MyBackend::open()?);

let writes = vec![PhysicalWrite {
    key: b"config_version".to_vec(),
    value: Some(b"1.0".to_vec()),
}];

// Apply directly at timestamp 10
engine.apply_direct_batch(Timestamp(10), writes).unwrap();

let value = engine.read(b"config_version", Timestamp(15)).unwrap();
assert_eq!(value.unwrap(), b"1.0");
```

### Multi-Key Intent Transaction

```rust
use nexir_mvcc::{MvccEngine, PhysicalWrite, Timestamp, TxnId};

// Intent transactions need an adapter that implements the intent methods.
let mut engine = MvccEngine::new(MyBackend::open()?);
let txn_id = TxnId(1);
let start_ts = Timestamp(10);

let writes = vec![PhysicalWrite {
    key: b"account_a".to_vec(),
    value: Some(b"900".to_vec()),
}];

// Step 1: prewrite all provisional writes.
engine.prewrite_batch(txn_id, start_ts, writes).unwrap();

// Step 2: commit and make the transaction visible.
engine.commit_batch(txn_id, start_ts, Timestamp(20), vec![b"account_a".to_vec()]).unwrap();
```

Guarded batches (`apply_guarded_batch`) cover read-modify-write without intents; see the
[batch/write-set design](docs/BATCH_WRITE_SET_DESIGN.md).

## Documentation

- [Documentation index](docs/README.md)
- [MVCC design](docs/MVCC_DESIGN.md)
- [Adapter contract](docs/ADAPTER_CONTRACT.md)
- [Batch/write-set design](docs/BATCH_WRITE_SET_DESIGN.md)
- [Conflict semantics](docs/CONFLICT_SEMANTICS.md)
- [History retention and GC](docs/HISTORY_RETENTION_AND_GC.md)
- [Testing strategy](docs/TESTING.md)
- [Contributing](CONTRIBUTING.md)
- [Security policy](SECURITY.md)
- [Changelog](CHANGELOG.md)

## Testing and Conformance

The crate ships no storage implementation. Its own unit, property, model and failure tests run against a test-only fixture under `tests/support/`, which is not part of the library or its API.

To verify your own backend implementation, run a conformance macro in your tests. The
macros are always exported, so no Cargo feature is needed:

```rust
#[cfg(test)]
mod tests {
    use my_crate::MyBackend;

    // Generates a suite of tests that assert atomicity, sorting, and tombstone rules
    nexir_mvcc::test_backend_conformance!(|| MyBackend::new_for_test());
}
```

An adapter that stores only committed versions uses
`test_committed_backend_conformance!` instead, which leaves out the intent checks.

## Release Checks

Before publishing or cutting a release, run:

```bash
cargo fmt --check
cargo clippy --all-targets --all-features -- -D warnings
cargo test --all-features
cargo doc --no-deps --all-features
cargo package
```

## License

Dual-licensed under either of:

- [MIT License](LICENSE-MIT)
- [Apache License, Version 2.0](LICENSE-APACHE)

at your option. See [NOTICE](NOTICE) for Apache-2.0 attribution notice information.
