# sentry-tikv-nodestore

Sentry NodeStorage backend persisting nodes in a TiKV cluster via RawKV, with a
native PyO3 client: flat keys, native TTL retention, and zstd payload
compression (see `docs/adr/`).

## Packaging

The deliverable is a single Linux wheel built with maturin:

- `cp312-abi3`: one wheel serves every CPython ≥ 3.12 (Sentry 26 runs 3.13).
- `manylinux` (e.g. `manylinux_2_34_aarch64`): installable on any glibc-new
  enough Linux server; no Rust toolchain is needed at install time.
- **Zero mandatory Python runtime dependencies**: the wheel's metadata
  declares none. `sentry_sdk` and the `sentry.nodestore.base` NodeStorage
  class come from the host application, and OpenTelemetry is an optional
  runtime install (spans are emitted only when `opentelemetry-api` is
  importable).

Build it on the stand:

```sh
mise run stand -- build-wheel   # → target/wheels/sentry_tikv_nodestore-<ver>-cp312-abi3-manylinux_*.whl
```

Install into the Sentry venv exactly as the smoke test does:

```sh
pip install --no-deps sentry_tikv_nodestore-<version>-cp312-abi3-manylinux_*.whl
```

`mise run test-smoke` verifies the whole path end to end: it builds the wheel,
installs it with `pip install --no-deps` into a fresh virtualenv (no Poetry, no
Rust toolchain), asserts the metadata declares zero dependencies, and runs a
full `TiKVNodeStorage` read/write/TTL/delete cycle against the dev TiKV
cluster.

## Configuration

Select the backend in `sentry.conf.py`:

```python
SENTRY_NODESTORE = "sentry_tikv_nodestore.backend.TiKVNodeStorage"
SENTRY_NODESTORE_OPTIONS = {
    "pd_endpoints": ["10.0.0.1:2379", "10.0.0.2:2379"],
    "default_ttl": 60 * 60 * 24,  # 24h retention via native RawKV TTL
}
```

Every option is resolved once, at backend construction: an explicit
`SENTRY_NODESTORE_OPTIONS` entry wins, the matching
`SENTRY_NODESTORE_TIKV_*` environment variable is the fallback, and nothing
re-reads the environment afterwards. Invalid values fail construction with an
actionable error instead of failing at first use.

| Option | Env fallback | Default | Meaning |
| --- | --- | --- | --- |
| `pd_endpoints` | `SENTRY_NODESTORE_TIKV_PD_ENDPOINTS` (comma-separated) | — (required) | PD `host:port` endpoints of the TiKV cluster. |
| `timeout` | `SENTRY_NODESTORE_TIKV_TIMEOUT` | `10` seconds | Request timeout. |
| `grpc_max_decoding_message_size` | `SENTRY_NODESTORE_TIKV_GRPC_MAX_DECODING_MESSAGE_SIZE` | `33554432` (32 MiB) | gRPC decoding limit in bytes. |
| `ca_path` / `cert_path` / `key_path` | `SENTRY_NODESTORE_TIKV_CA_PATH` / … | unset | mTLS to the cluster; all three or none. |
| `keyspace` | `SENTRY_NODESTORE_TIKV_KEYSPACE` | unset | TiKV API v2 keyspace. |
| `key_prefix` | `SENTRY_NODESTORE_TIKV_KEY_PREFIX` | `b"sentry:"` | Byte namespace prepended to every node ID. |
| `default_ttl` | `SENTRY_NODESTORE_TIKV_DEFAULT_TTL` | unset | Retention in whole seconds (or a `timedelta`) applied to every write. |

Notes:

- `default_ttl` requires a TTL-enabled cluster (`storage.enable-ttl = true`
  on API v1, or API v2 TTL); `bootstrap()` probes the TTL write path and
  fails fast otherwise. Retention is enforced by TiKV itself, so
  `NodeStorage.cleanup()` is a no-op.
- Payloads are zstd-compressed before they reach TiKV; writes whose
  compressed size exceeds 6 MiB are rejected before hitting the cluster
  (safe Raft threshold).

## Development

All development and test runs happen on the stand via `colima ssh`; the
`mise run stand -- <task>` wrapper syncs the project and runs the task there.

- `mise run stand -- check` — full offline quality gate (lints, Rust + Python
  tests, wheel build).
- `mise run stand -- audit` — online security and license audit:
  `cargo deny check` (RustSec advisories, licenses, banned/duplicate crates;
  policy in `deny.toml`, advisory DB cached under `$CARGO_HOME/advisory-dbs`)
  plus `uv audit` (PyPI/OSV vulnerabilities for `uv.lock`).
- `mise run stand -- test-integration` — Python + Rust integration tests
  against the single-node dev cluster (`deploy/tikv-dev/`).
- `mise run stand -- test-smoke` — wheel install smoke test described above.

## Releases

Releases are fully automatic: every push to `main` runs the release workflow
(`.github/workflows/release.yml`), which executes the full quality gate
(`mise run check`) and the security audit (`mise run audit`), then — if the
version from `pyproject.toml` `[project].version` has not been released yet —
builds the abi3 wheel with maturin, publishes it to PyPI via trusted
publishing (OIDC, no stored credentials) and creates the GitHub Release
tagged `v<version>` with generated notes.

One-time setup on pypi.org: add the repository as a **trusted publisher** for
the PyPI project (owner/repository, workflow `release.yml`, environment
`pypi`). Without it the OIDC exchange is rejected and the release fails
safely; nothing is overwritten.

CI (`.github/workflows/ci.yml`) runs the full gate on every pull request as
parallel per-stage jobs, so the Actions UI shows exactly which stage
failed: a `deps` job downloads all dependencies once (mise tools, cargo
crates, uv packages) and warms the Actions cache, then `lint` (rust +
python + workflow linting with `actionlint` + `zizmor`), `test-rust`,
`test-python` (offline suite), `wheel` (abi3/maturin packaging) and
`secrets` (a `trufflehog` scan over the full history; only verified-active
secrets fail the build) run with `needs: deps`. There is no aggregate
`check` job — it is exactly the union of the lint/test/wheel jobs, so it
would duplicate them; the release workflow runs the full aggregate gate
before publishing. Integration tests are not run in CI — they need a
real TiKV cluster and run on the stand (`mise run stand -- test-integration`).
