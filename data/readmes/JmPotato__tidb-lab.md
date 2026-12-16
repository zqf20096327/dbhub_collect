# tidb-lab

`tidb-lab` is a standalone, deterministic Docker orchestrator for local TiDB verification clusters (PD + TiKV + TiDB), built for both human engineers and AI agents.

## Features

- **Single static Go binary** (`CGO_ENABLED=0`), talking directly to a local Linux cgroup v2 Docker daemon via the `docker` CLI (no Compose, no background daemon, no external database).
- **Multi-source components**: official `pingcap/*` container images (`--source image`, default), cached local TiUP binaries (`--source tiup`), or locally compiled binaries (`--pd-bin`, `--tikv-bin`, `--tidb-bin`) executed inside a lazily built host-aligned Ubuntu/Debian runtime image.
- **Hard resource & network boundaries**:
  - Loopback-only fixed port blocks within `127.0.0.1:24000–25023` (16-port blocks for Classic, 32-port contiguous blocks for NextGen/MCS) that stay stable across stop/kill/start, disconnect/reconnect, and rolling reload.
  - Per-cluster bridge network (`tidblab-<cluster_id>`) with stable internal aliases (`pd-0`, `tso-0`, `scheduling-0`, `router-0`, `tikv-0`, `tidb-0`).
  - Per-Unix-user cross-home admission budget (`45%` of host `MemTotal`, max `8` clusters, `>= 20 GiB` Docker disk free), `--memory-swap == --memory`, optional per-role `--<role>-memory` overrides, `--ulimit nofile=1000000:1000000`, `--cap-drop ALL`.
  - Optional top-level `tidblab.slice` and user-level systemd GC timer (`tidb-lab host install`). When running external load-generator containers (e.g. `sysbench`), attach `--cgroup-parent tidblab.slice` with explicit `--memory`/`--memory-swap` limits.
- **NextGen / TiDB X architecture support**:
  - Built-in presets `nextgen-minimal` (`1/1/1/1/1/2`), `nextgen-mcs` (`3 pd-api + 2 tso + 2 scheduling + 2 router + 3 tikv + 4 tidb`), and `nextgen-mono` (NextGen monolithic PD `3/3/3`), plus composable `--nextgen`, `--pd-mode pd|mcs`, `--tso`/`--scheduling`/`--router`, `--keyspaces`, and `--tidb-keyspaces`.
  - Automatic API V2 TiKV baseline (`storage.api-version = 2`, `storage.enable-ttl = true`), NextGen `Kernel Type: Next Generation` preflight guard, idempotent PD API v2 user keyspace provisioning, `SYSTEM`-first TiDB bootstrap ordering on both `up` and `reload`, dedicated `router-data` plane network (`--scope data`), and independent MCS service `reload` / `fault` / Prometheus scraping.
- **Crash-recoverable lifecycle & strict readiness**:
  - Atomic `cluster.json` state machine (`creating`, `ready`, `reloading`, `deleting`) with monotonic `reload_roles`, pre-removal container log/exit-state archiving (`archived_logs`), and safe post-commit artifact cleanup.
  - Layered readiness verification (Docker, PD members/leader/health, PD microservices `/pd/api/v2/ms/*`, TiKV store Up + fresh heartbeat + `/status`, TiDB `/status` + MySQL `SELECT 1`, strict HA region Voter check, and optional monitoring endpoints).
  - Fault injection (`stop`, `kill`, `start`, `disconnect [--scope all|control|data]`, `reconnect [--scope all|control|data]`) and rolling `reload` with PD gate, primary-last ordering, `SYSTEM`-first TiDB ordering, and per-role stability gates.
- **Observability stack (TiDB Dashboard + optional Prometheus & Grafana)**:
  - Embedded TiDB Dashboard is always available on PD (`/dashboard/`, with `dashboard.internal-proxy = true`).
  - Pass `--monitoring` on `up` to start Prometheus (`+14`) and Grafana (`+15`) in the same port block, wire PD's `metric-storage`, and provision Grafana with a built-in TiDB Lab overview plus official TiDB/PD/TiKV/Performance dashboards extracted read-only at runtime from `pingcap/tidb-monitor-initializer:<version>` (or exact-version local TiUP grafana bundles when using `--source tiup`; exact dashboard set follows the upstream bundle), automatically upgraded for Grafana 13+ compatibility.
  - Optional external access via explicit non-wildcard `--expose-bind <HOST_IP>` (wildcards `0.0.0.0`/`::` are rejected) and/or unified reverse proxy in `tidb-lab ui` (`/proxy/<cluster_id>/{dashboard,prometheus,grafana}/`).
- **Machine-first CLI**: `--json` emits a single valid JSON envelope (`schema_version: 1`) on stdout for all non-interactive commands — including on flag errors, timeouts, and signals.

## Prerequisites & Supported Platforms

- **OS**: Linux (`x86_64`; `arm64` untested) with **cgroup v2**. macOS and Windows are not currently supported (runtime inspects `/proc/meminfo`, local `unix://` Docker socket, and Linux cgroup v2).
- **Docker**: Local rootful Docker Engine reachable via a `unix://` socket (`docker` CLI on `PATH`) supporting `--ulimit nofile=1000000:1000000` and `--memory-swap`.
  - Rootless Docker and SELinux-enforcing bind mounts are not verified/supported out of the box.
- **Host resources**:
  - At least **20 GiB** free disk space on Docker's `DockerRootDir`.
  - Admission memory budget is `45%` of host `MemTotal` (`/proc/meminfo`):
    - `minimal` (`7 GiB`): requires `MemTotal >= 15.56 GiB` (on nominal 16 GiB hosts with lower usable `MemTotal`, pass e.g. `--tikv-memory 2GiB --tidb-memory 2GiB`).
    - `minimal --monitoring` (`9 GiB`): requires `MemTotal >= 20 GiB`.
    - `ha` / `nextgen-mono` (`18 GiB`): requires `MemTotal >= 40 GiB` (48 GiB+ host recommended).
    - `nextgen-mcs` (`23 GiB`): requires `MemTotal >= 51.1 GiB` (64 GiB+ host recommended).
- **Build from source**: Go **1.25.0+**.
- **Optional**:
  - `systemd` + `sudo` only for optional `tidb-lab host install` (`tidblab.slice` + user GC timer).
  - `tiup` only if opting into `--source tiup` with pre-installed local binaries.
  - Ubuntu or Debian host for `--source tiup` / `--*-bin` auto-detection; on other Linux distributions, either use `--source image` or set `TIDB_LAB_RUNTIME_BASE` to a Debian/Ubuntu base image (e.g. `ubuntu:24.04`) with compatible glibc.

## Install

```bash
# Option 1: Install via Go (Go 1.25.0+)
go install github.com/JmPotato/tidb-lab/cmd/tidb-lab@latest

# Option 2: Build and install from a local clone into ~/.local/bin
make install
# Ensure ~/.local/bin is in your PATH
export PATH="$HOME/.local/bin:$PATH"

# Verify host prerequisites
tidb-lab doctor --json

# Optional (Linux with systemd): install tidblab.slice (requires sudo) + user GC timer
tidb-lab host install --json
```

## Quick Start

Default `--source image` requires only Docker:

```bash
# 1. Start a minimal 1/1/1 TiDB cluster using official pingcap/* images
tidb-lab up demo --preset minimal --version v8.5.8 --json

# 2. Run SQL against the cluster
tidb-lab sql demo -e "SELECT tidb_version()" --json

# 3. Tear down the cluster and all its Docker containers, volumes, networks, and state
tidb-lab down demo --json
```

### More Workflows

**Fast local binary hot-reload (custom `tidb-server` / `pd-server` / `tikv-server`):**

```bash
# Mix a locally compiled binary with official images (or cached TiUP binaries via --source tiup)
tidb-lab up dev --preset minimal --version v8.5.8 --tidb-bin /path/to/tidb-server --json

# Rebuild /path/to/tidb-server, then hot-swap while preserving data and DSN
tidb-lab reload dev --json
tidb-lab down dev --json
```

**Optional `--source tiup` acceleration (requires `tiup install pd:v8.5.8 tikv:v8.5.8 tidb:v8.5.8`):**

```bash
tidb-lab up fast --preset minimal --source tiup --version v8.5.8 --json
tidb-lab down fast --json
```

**HA 3/3/2 cluster + fault injection:**

```bash
tidb-lab up ha-test --preset ha --version v8.5.8 --json
tidb-lab fault stop ha-test tikv-1 --json
tidb-lab fault start ha-test tikv-1 --json
tidb-lab down ha-test --json
```

**Observability (`--monitoring` + `tidb-lab ui`):**

```bash
# Loopback-only monitoring (TiDB Dashboard + Prometheus + Grafana)
tidb-lab up mon-demo --preset minimal --version v8.5.8 --monitoring --json

# Serve the read-only web observatory + reverse proxy on loopback (default 127.0.0.1:43137)
tidb-lab ui

# Or expose monitoring / UI on an explicit non-wildcard host IP (trusted networks only; see Security)
tidb-lab up mon-net --preset minimal --version v8.5.8 --monitoring --expose-bind <HOST_IP> --json
tidb-lab ui --listen <HOST_IP>:43137
```

**NextGen / TiDB X (PD microservices + API V2 + multi-keyspace):**

```bash
tidb-lab up ng-demo --preset nextgen-mcs --version v8.5.8 \
  --pd-bin /path/to/nextgen-pd-server \
  --tidb-bin /path/to/nextgen-tidb-server --json
tidb-lab sql ng-demo --keyspace ks1 -e "SELECT tidb_version()" --json
tidb-lab fault disconnect ng-demo router-0 --scope data --json
tidb-lab fault reconnect ng-demo router-0 --scope data --json
tidb-lab down ng-demo --json
```

## Presets & Resource Defaults

| Preset | Topology | Mode / Arch | Default Memory |
|---|---|---|---|
| `minimal` (default) | `1 PD, 1 TiKV, 1 TiDB` | Classic / Monolithic PD | `7 GiB` (`+2 GiB` with `--monitoring`) |
| `ha` | `3 PD, 3 TiKV, 2 TiDB` | Classic / Monolithic PD | `18 GiB` |
| `nextgen-minimal` | `1 PD, 1 TSO, 1 Scheduling, 1 Router, 1 TiKV, 2 TiDB` | NextGen / MCS (`SYSTEM`, `ks1`) | `11.5 GiB` |
| `nextgen-mono` | `3 PD, 3 TiKV, 3 TiDB` | NextGen / Monolithic PD (`SYSTEM`, `ks1`) | `18 GiB` |
| `nextgen-mcs` | `3 PD, 2 TSO, 2 Scheduling, 2 Router, 3 TiKV, 4 TiDB` | NextGen / MCS (`SYSTEM`, `ks1`, `ks2`) | `23 GiB` |

Per-role defaults: PD `1C / 1 GiB`, TSO/Scheduling/Router `1C / 512 MiB`, TiKV `2C / 3 GiB`, TiDB `2C / 3 GiB` (`2 GiB` in `nextgen-mcs` and `nextgen-mono`), Prometheus `1C / 1 GiB`, Grafana `1C / 1 GiB`. Override core roles via `--<role>-memory` (`256MiB`–`16GiB`).

## Commands

| Command | Purpose |
|---|---|
| `up NAME` | Create or verify a cluster (`--preset`, `--nextgen`, `--pd-mode`, `--pd/--tso/--scheduling/--router/--tikv/--tidb`, `--keyspaces`, `--tidb-keyspaces`, `--source`, `--version`, `--pull`, `--<role>-{bin,image,config,memory}`, `--monitoring`, `--{prometheus,grafana}-image`, `--expose-bind`, `--ttl`, `--wait-timeout`, `--keep-failed`) |
| `down NAME \| --all [--dry-run]` | Destroy cluster(s) and all owned Docker containers, volumes, networks, and state |
| `list` | List clusters in current home and cross-home budget usage |
| `info NAME` | Show endpoints, DSN, instances (including keyspace & MCS endpoints), and one-shot health status |
| `wait NAME [--timeout]` | Block until all readiness layers pass |
| `reload NAME [...] [--force]` | Rolling-replace changed components (`--source`, `--version`, `--pull`, `--{pd,tso,scheduling,router,tikv,tidb}-{bin,image,config}`, `--{prometheus,grafana}-image`, `--expose-bind`, `--wait-timeout`) preserving data and DSN |
| `fault stop\|kill\|start\|disconnect\|reconnect NAME (INSTANCE... \| --all) [--scope all\|control\|data] [--wait-timeout]` | Inject or recover container (`stop`/`SIGKILL`) and network faults (`--scope data` severs only `TiDB ↔ router` while preserving `router ↔ PD/etcd` lease) |
| `renew NAME [--ttl 4h]` | Reset cluster TTL from now (max 72h) |
| `gc [--orphans] [--dry-run]` | Reap expired/deleting clusters in current home |
| `logs NAME INSTANCE [--tail 200] [--since D]` | Bounded container logs (max 5000 lines / 512 KiB) |
| `sql NAME -e STMT [--tidb I \| --keyspace KS] [--timeout 30s]` | Execute single SQL statement (max 1000 rows, shared cluster lock) |
| `doctor` | Verify Docker daemon, slice, timer, budget, port range, disk, orphans, and state |
| `host install \| uninstall` | Manage optional `/etc/systemd/system/tidblab.slice` and user GC timer |
| `ui [--listen 127.0.0.1:43137] [--interval 2s]` | Read-only live cluster observatory with built-in reverse proxy to TiDB Dashboard, Grafana, and Prometheus |
| `version` | Show version and JSON schema version |

## Environment Variables

| Variable | Default | Purpose |
|---|---|---|
| `TIDB_LAB_HOME` | `$XDG_STATE_HOME/tidb-lab` or `~/.local/state/tidb-lab` | State, locks, and staged artifacts directory |
| `XDG_STATE_HOME` | `~/.local/state` | Fallback parent when `TIDB_LAB_HOME` is unset |
| `DOCKER_HOST` | Active local `docker context` | Must resolve to a local `unix://` Docker daemon |
| `TIUP_HOME` | `~/.tiup` | Local TiUP store read by `--source tiup` |
| `TIDB_LAB_RUNTIME_BASE` | Auto-detected from `/etc/os-release` | Override Debian/Ubuntu base image (e.g. `ubuntu:24.04`) for `--source tiup` / `--*-bin` on non-Debian/Ubuntu Linux hosts (host binaries must remain glibc-compatible) |
| `TIDB_LAB_DASHBOARDS_IMAGE` | `pingcap/tidb-monitor-initializer:<ver>` (fallback `:latest`) | Override official dashboard initializer image (e.g. private registry mirror) when `--monitoring` is enabled |

## Security & Trust Boundaries

- **Loopback by default**: All cluster ports bind strictly to `127.0.0.1`, and `tidb-lab ui` defaults to `127.0.0.1:43137`. Wildcard addresses (`:PORT`, `0.0.0.0`, `::`) are rejected on both `--expose-bind` and `ui --listen`.
- **Default credentials on exposed networks**: Local verification clusters use **passwordless TiDB `root`**, **passwordless `root` login on TiDB Dashboard**, and **Grafana `admin`/`admin`** (plus anonymous Viewer). Binding `--expose-bind` or `tidb-lab ui --listen` to a non-loopback/public IP exposes these services — including full reverse-proxied Dashboard and Grafana access — to anyone who can reach that IP. Only expose on trusted networks or behind your own access control.
- **Admission lock scope**: Cross-home admission locking (`~/.local/state/tidb-lab/admission.lock`) serializes `tidb-lab` invocations for a **single Unix user** across multiple `TIDB_LAB_HOME` directories; it does not coordinate across separate Unix user accounts sharing one Docker daemon.

## JSON Contract & Exit Codes

Every non-interactive command with `--json` prints a single JSON object to stdout (`tidb-lab ui` is a long-running HTTP server and exits cleanly on `SIGINT`/`SIGTERM` without emitting a JSON envelope; `tidb-lab doctor` exits `0` with top-level `"ok": true` while reporting health findings in `data.ok` and `data.issues`):

```json
{"schema_version":1,"ok":true,"command":"info","changed":false,"warnings":[],"data":{}}
{"schema_version":1,"ok":false,"command":"up","changed":false,"warnings":[],"error":{"code":"ADMISSION_DENIED","message":"...","retryable":false,"hint":"...","details":{}}}
```

| Exit Code | Meaning | Typical `error.code` |
|---|---|---|
| 0 | Success | — |
| 1 | Internal / interrupted | `INTERNAL`, `INTERRUPTED` |
| 2 | Invalid input / config / preflight | `INVALID_ARGUMENT`, `CONFIG_INVALID`, `CONFIG_RESERVED_KEY`, `CONFIG_NOT_RELOADABLE`, `PREFLIGHT_FAILED`, `UNSUPPORTED_HOST` |
| 3 | Not found | `NOT_FOUND` |
| 4 | Conflict / busy / expired / state | `SPEC_CONFLICT`, `CLUSTER_BUSY`, `ADMISSION_BUSY`, `CLUSTER_EXPIRED`, `INVALID_STATE`, `RELOAD_INCOMPLETE`, `NAME_COLLISION` |
| 5 | Resource / capacity | `ADMISSION_DENIED`, `PORT_IN_USE`, `NETWORK_POOL_EXHAUSTED` |
| 6 | Not ready / reload failed | `READY_TIMEOUT`, `CLUSTER_DEGRADED`, `RELOAD_FAILED` |
| 7 | Environment | `DOCKER_UNAVAILABLE`, `DAEMON_UNSUPPORTED`, `DAEMON_MISMATCH`, `IMAGE_PULL_FAILED`, `SUDO_REQUIRED` |
| 8 | Integrity | `STATE_CORRUPT`, `DATA_VOLUME_MISSING`, `SOURCE_MISSING`, `SOURCE_CHANGED` |

## Testing

```bash
make vet
make test-race
make build

# Real Docker E2E suite (runs in isolated temp TIDB_LAB_HOME using --source image by default)
make e2e

# Optional: include external --expose-bind verification on a local host IP
TIDB_LAB_E2E_EXPOSE_IP=<HOST_IP> make e2e
```

## License

Licensed under the [Apache License 2.0](LICENSE).
