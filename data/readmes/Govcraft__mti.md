# TypeID for Rust

[![Crates.io](https://img.shields.io/crates/v/mti.svg)](https://crates.io/crates/mti)
[![Documentation](https://docs.rs/mti/badge.svg)](https://docs.rs/mti)
[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](https://github.com/Govcraft/mti#license)

A TypeID such as `user_01h455vb4pex5vsknk084sn02q` combines an optional
prefix with a UUID encoded in 26 lowercase base32 characters. The prefix
tells you what the ID refers to. You can recover all 128 UUID bits from the
suffix.

**Version 2.0.0** brings `no_std` support to all three crates. The default
build still uses `std`. The [migration guide](docs/v2/README.md) covers
feature selection, changes from 1.x and generating IDs on bare metal.

| Crate | Use it to | API |
| --- | --- | --- |
| [`mti`](crates/mti) | Create, parse and compare complete TypeIDs | [docs.rs](https://docs.rs/mti) |
| [`typeid_prefix`](crates/typeid-prefix) | Validate or sanitize entity names | [docs.rs](https://docs.rs/typeid_prefix) |
| [`typeid_suffix`](crates/typeid-suffix) | Generate UUIDs and convert them to and from TypeID suffixes | [docs.rs](https://docs.rs/typeid_suffix) |

## Quick start

Most applications need only `mti`. Its prelude re-exports both component APIs.

```toml
[dependencies]
mti = "2"
```

```rust
use mti::prelude::*;

let id = "user".create_type_id::<V7>();
let parsed: MagicTypeId = id.as_str().parse().unwrap();

assert_eq!(parsed, id);
assert_eq!(parsed.prefix().as_str(), "user");
let uuid = parsed.suffix().to_uuid();
assert_eq!(parsed.suffix(), &TypeIdSuffix::from(uuid));
```

Use `try_create_type_id` to reject an invalid prefix. The infallible
`create_type_id` sanitizes the input and can produce a prefixless ID.
Parse a complete ID as `MagicTypeId` to validate both parts together.

```rust
use mti::prelude::*;

assert!("User Name".try_create_type_id::<V7>().is_err());
let id = "User Name".create_type_id::<V7>();
assert_eq!(id.prefix().as_str(), "username");
assert!("user_invalid".parse::<MagicTypeId>().is_err());
```

## Using `no_std`

All three crates enable `std` by default. To run without a heap, clock or
operating system, disable default features on every direct dependency.

```toml
[dependencies]
mti = { version = "2", default-features = false }
```

```rust
use mti::prelude::*;

// Fixed inputs keep the example reproducible. Supply fresh values in production.
let suffix = TypeIdSuffix::try_new_v7(1_645_557_742_000, &[0x42; 10]).unwrap();
let id = "device".try_create_type_id_with_suffix::<V7>(suffix).unwrap();
let parsed: MagicTypeId = id.as_str().parse().unwrap();
assert_eq!(parsed, id);
assert_eq!(parsed.prefix().as_str(), "device");
```

| Configuration | Available APIs |
| --- | --- |
| No default features | Parsing, validation, sanitization, borrowed text, formatting, UUID conversion, Nil, V3, V5 and caller-supplied V1, V4, V6 and V7 |
| `alloc` | Adds owned strings, including `prefix_str()`, `suffix_str()` and `uuid_str()` |
| `std` (default) | Includes `alloc` and automatic V1, V4, V6 and V7 generation, including V7 defaults |
| `serde` | Adds validated string serialization and deserialization in any configuration |
| `instrument` | Enables `alloc` and tracing on targets with pointer-width atomics |

Without `alloc`, each ID stores its prefix, suffix and up to 90 bytes of
encoded text inline. Use `id.as_str()`, `id.prefix().as_str()` and
`id.suffix().as_str()` for borrowed access. A Serde format can have its own
allocator requirements. Cargo combines features across dependencies, so
check your target with `cargo tree -e features` if another crate enables `std`.

For V4, supply 16 fresh random bytes. For V7, supply a 48-bit Unix timestamp
in milliseconds and ten bytes of entropy or managed sequence data. The caller
controls uniqueness and ordering within each millisecond. For V1 and V6, supply
60-bit Gregorian ticks, a 14-bit clock sequence and a six-byte node ID.
Out-of-range fields return `GenerationError`.

## Migrating from 1.x

Update direct dependencies on `mti`, `typeid_prefix` and `typeid_suffix` together
to version 2 so they share the same types. The TypeID text and Serde string
formats are unchanged. Applications that previously disabled default features
can enable `std` to retain the full API. The `typeid_prefix` fuzzing feature
`arbitrary` also enables `std`.

- `MagicTypeId::default()` now exposes the generated V7 suffix as its text.
- `TypeIdSuffix` hashes like its borrowed `str` for consistent map lookups.
- Implementors of `MagicTypeIdExt` should drop the `Default` bound on the two
  methods that take an existing suffix. Calls with a supplied suffix are unchanged.
- Match `DecodeError::InvalidNamespace(_)` across configurations. Its payload is
  the original input with `alloc` and the UUID parser error without it.

See the [v2.0.0 release and migration guide](docs/v2/README.md) for feature
combinations, input limits and a checklist for upgrading downstream crates.

## Converting an existing UUID

If your database stores UUIDs, you can expose prefixed TypeIDs in a public
API and recover the original keys when handling requests.

```rust
use mti::prelude::*;

let key: Uuid = "01890a5d-ac96-774b-bcce-b302099a8057".parse().unwrap();
let id = MagicTypeId::new("user".try_create_prefix().unwrap(), TypeIdSuffix::from(key));

assert_eq!(id.as_str(), "user_01h455vb4pex5vsknk084sn02q");
assert_eq!(id.suffix().to_uuid(), key);
```

## Choosing a UUID

V7 sorts by Unix millisecond. Use V4 for a random UUID or V3 and V5 for a
repeatable ID based on a namespace and a name. Choose your own namespace by
parsing a UUID as `NamespaceId`.

```rust
use mti::prelude::*;

let event = "event".create_type_id::<V7>();
let session = "session".create_type_id::<V4>();
let domain = "domain".create_type_id_v5(NamespaceId::DNS, b"example.org");
let namespace: NamespaceId = "47c1fd74-0693-4f03-8d63-18bdb055efaf".parse().unwrap();
let customer = "customer".create_type_id_v5(namespace, b"1234");

assert_eq!(event.suffix().to_uuid().get_version(), Some(Version::SortRand));
assert_eq!(session.suffix().to_uuid().get_version(), Some(Version::Random));
assert_eq!(domain, "domain".create_type_id_v5(NamespaceId::DNS, b"example.org"));
assert_ne!(domain.suffix(), customer.suffix());
```

`MagicTypeId` sorts by the full suffix, then by prefix on a tie. Sorting
the text of prefixed IDs compares prefixes first. Within one millisecond,
the remaining V7 bits determine the suffix order.

## Keeping IDs distinct

Wrap `MagicTypeId` in a separate Rust type per entity
to let the compiler catch a mix-up. Check the expected prefix when parsing
an external ID. The [`mti` README](crates/mti/README.md#keeping-ids-distinct)
shows how to distinguish malformed IDs from valid IDs for another entity.

```compile_fail,E0308
use mti::prelude::*;

struct UserId(MagicTypeId);
struct OrderId(MagicTypeId);

fn process_user(id: UserId) {}

let order = OrderId("order".create_type_id::<Nil>());
process_user(order); // Expected UserId, found OrderId.
```

## Development

Use stable Rust and [cargo-nextest](https://nexte.st/). Check formatting,
lint all targets and run the unit, integration, property and documentation
tests. The workspace README has its own test runner.

```bash
cargo fmt --all -- --check
cargo clippy --workspace --all-targets --all-features -- -D warnings
cargo nextest run --workspace --all-features
cargo test --workspace --doc --all-features
python3 scripts/check-workspace-readme.py
```

Verify the heap-free configuration on the host, then link the standalone
[downstream binary](tests/no-std) for a bare-metal target. The explicit entry
point lets the linker check the binary without board-specific startup code.

```bash
cargo nextest run --workspace --no-default-features --features serde
cargo test --workspace --doc --no-default-features --features serde
rustup target add thumbv6m-none-eabi
cargo rustc --manifest-path tests/no-std/Cargo.toml --target thumbv6m-none-eabi --features serde -- -C link-arg=--entry=0 -C link-arg=--fatal-warnings
```

### Mutation and fuzz testing

Run each mutation configuration on the same source revision. Cargo Mutants
also edits code that a particular feature set disables. Review each surviving
change in a build that enables the affected code. The standard build exercises
the default string methods, tracing adds overrides, and the heap-free build
uses inline storage.

```bash
cargo mutants --workspace --test-tool nextest --output target/mutants-default
cargo mutants --workspace --test-tool nextest --all-features --output target/mutants-all
cargo mutants --workspace --test-tool nextest --no-default-features --features serde --output target/mutants-core
```

Run the parser fuzz targets on nightly with `cargo-fuzz`. Drop
`--no-default-features` to exercise the standard library implementations.

```bash
cargo +nightly fuzz run --fuzz-dir crates/typeid-prefix/fuzz --no-default-features fuzz_typeid_prefix -- -runs=100000
cargo +nightly fuzz run --fuzz-dir crates/typeid-suffix/fuzz --no-default-features fuzz_target_1 -- -runs=100000
```

## Publishing

[The publishing workflow](.github/workflows/publish.yml) publishes one crate
per tag. Each tag must match the version in that crate's manifest. For version 2.0.0,
use `typeid_prefix-v2.0.0`, `typeid_suffix-v2.0.0` and
`mti-v2.0.0`. The component tags can run in parallel.
The `mti` workflow waits up to 20 minutes for both component versions on
crates.io. If that times out, finish the component releases and rerun the
`mti` workflow.

CI and a package dry run must pass before the publish job requests a
short-lived token through [crates.io Trusted Publishing](https://crates.io/docs/trusted-publishing).
The three trusted publisher entries use this repository and the file name
`publish.yml`, with the environment left blank. To verify all packages
together before tagging, run `cargo publish --workspace --dry-run` from
a clean checkout.

## Contributing

Send pull requests to `main`. Sign commits and use
[Conventional Commits](https://www.conventionalcommits.org/). Keep the code safe, fix
warnings, test new behavior and document public APIs.

## License

Choose either [Apache-2.0](LICENSE-APACHE) or [MIT](LICENSE-MIT).

These crates implement the [TypeID specification](https://github.com/jetify-com/typeid)
from [Jetify](https://www.jetify.com/).
