# Capture Manager for OpenWrt

[简体中文](README.zh-CN.md) · [Changelog](CHANGELOG.md) · [Acceptance report](REPORT.md)

Capture Manager is an OpenWrt package that provides selective LAN HTTP/HTTPS
capture for devices and domains you explicitly configure. It combines an
OpenWrt package (`capture-manager`), a LuCI application
(`luci-app-capture-manager`), per-MAC nftables DNAT, a Go transparent
proxy/MITM engine, SQLite or PostgreSQL storage, a Shadowrocket-style
JavaScript flow engine, a native LuCI management UI and a 14-tool MCP endpoint.

The service is **disabled by default**, starts with **no devices**, and only
intercepts the MAC addresses and domains configured by the administrator.
Non-selected TLS connections are forwarded byte-for-byte without
re-termination, so certificate-pinned applications are not broken by a
non-selected SNI.

## Features

- Per-device MAC filtering and per-device exact or `*.example.com` domain policy.
- nftables DNAT for IPv4 TCP 80/443, with incremental atomic rule updates.
- Pure-Go transparent proxy and TLS MITM; no Python or mitmproxy runtime is
  required on the router.
- Local CA generation and download; CA private key is mode `0600`.
- SQLite embedded by default (pure-Go `modernc.org/sqlite`) and optional
  external PostgreSQL (`lib/pq`) through the same data-access layer.
- Shadowrocket-style JavaScript flow scripts:
  `$httpClient`, `$persistentStore`, `$notification`, `log`, `$done`, `flow`.
- Native LuCI JS UI protected by LuCI login and ACLs, plus loopback Bearer-token
  MCP (MCP authentication is enabled by default; explicit opt-out only for
  isolated tests), with complete Simplified Chinese translations.
- LuCI device and domain pickers: add devices from merged DHCP leases and
  neighbor entries (or type a MAC manually), and pick domains from existing
  policy, editable public presets or recent flow hosts while still allowing
  free-form input. The page uses LuCI form classes and theme CSS variables for
  light/dark themes and narrow screens.
- Configurable retention (default 100 days) for `flows` and `script_runs`;
  query views are capped at the latest 500 records.
- Fail-open watchdog: the plugin-owned nft table is removed if capture
  management dies or stops refreshing its heartbeat.
- Hot policy and script updates without restarting the proxy or Go service.

## Architecture and data flow

```text
  LAN client (selected MAC)
        │  TCP 80/443
        ▼
  nft table inet capture_manager (prerouting, per-MAC DNAT)
        │  DNAT to a per-device 127.0.0.1:<proxy_port+slot>
        ▼
  Go transparent proxy (capture-manager serve)
        ├─ parse TLS ClientHello SNI / HTTP Host
        ├─ selected domain → generate leaf cert from local CA → TLS terminate
        │                     → HTTP flow store → JS flow scripts
        └─ other SNI/Host   → raw byte-for-byte passthrough to SO_ORIGINAL_DST
        ▼
  Original upstream destination
```

Management plane:

```text
  LuCI JS view
        │ LuCI session + ACL
        ▼
  rpcd -> /usr/libexec/rpcd/capture-manager
        │ request over the loopback control socket
        ▼
  capture-manager -> UCI (/etc/config/capture-manager)
                 -> SQLite or PostgreSQL (devices, scripts, flows,
                    script_runs, script_store)

  MCP client -> http://127.0.0.1:18090/mcp
                 -> UCI Bearer token -> capture-manager
```

The LuCI view is the only management UI. `capture-manager serve` binds only
loopback (`127.0.0.1:<port>`) and serves only `/mcp`; every other HTTP path
returns 404. LuCI uses rpcd/ubus and the ACL file. The `capture-manager`
binary and the procd init script own only `inet capture_manager`; no other
nftables table is flushed or modified.

### Selective decryption and certificate pinning

1. DNAT selects traffic by source MAC, so all TCP 80/443 from a configured
   device reaches that device's proxy listener.
2. For TLS, the proxy reads the ClientHello without terminating it and extracts
   SNI.
3. If SNI matches the device's domain list, the proxy generates a short-lived
   leaf certificate signed by the local capture CA, terminates TLS, records the
   flow, and runs matching JS scripts.
4. Otherwise, the original ClientHello bytes and all subsequent bytes are
   relayed unchanged to the original destination. The upstream certificate is
   not replaced, so pinning remains intact.

For plain HTTP, the Host header makes the same decision.

## Package layout

```text
capture-manager/
  Makefile                    # OpenWrt package Makefile (apk/ipk via SDK)
  files/                      # UCI defaults, procd init, rpcd script
  src/                        # Go 1.23 backend, proxy, nft, store, MCP, scripts
luci-app-capture-manager/
  Makefile                    # LuCI package Makefile
  htdocs/luci-static/resources/view/capture-manager.js
  root/usr/share/luci/menu.d/luci-app-capture-manager.json
  root/usr/share/rpcd/acl.d/luci-app-capture-manager.json
  po/zh_Hans/capture-manager.po
tools/
  build-apk.sh, pack.sh       # reproducible local APK packaging
  smoke.mjs, luci-smoke.mjs   # isolated OpenWrt rootfs lifecycle/LuCI checks
  chain-e2e.sh                # isolated real DNAT/MITM/DB end-to-end check
  verify.sh, lint-js.mjs      # native Go/JS checks
  migrate/                    # policy/history migration importer and steps
  po2lmo/                     # vendored LuCI build tool (Apache-2.0)
dist/current/                 # built 0.2.21-r1 packages and SHA256SUMS
evidence/                     # local acceptance logs/screenshots (not package data)
```

The two package directories can be copied directly into an OpenWrt buildroot
`package/` tree. The root project license is MIT; `tools/po2lmo/` is a
build-time tool under Apache-2.0 (see `tools/po2lmo/LICENSE`).

## Installation

### Prebuilt APK

Verify the package hashes before installing. The APKs are locally built and
unsigned; use your own package signing for an untrusted distribution channel.

```sh
cd dist/current/aarch64_generic   # or x86_64
sha256sum -c SHA256SUMS
apk add --allow-untrusted \
  ./capture-manager-0.2.21-r1.apk \
  ./luci-app-capture-manager-0.2.21-r1.apk \
  ./luci-i18n-capture-manager-zh-cn-0.2.21-r1.apk
```

The offline equivalent uses `--no-network --repositories-file /dev/null` and
requires the usual OpenWrt runtime dependencies (`procd`, `rpcd`, `uci`, `ubus`,
`ca-bundle`, `firewall4`, `nftables-json`) plus LuCI for the LuCI page.

### IPK / OpenWrt SDK build

The package Makefiles follow OpenWrt feed conventions. OpenWrt 23.05/24.10
normally provide `golang/host`; OpenWrt 25.12 provides `golang1.27/host`, which
the Makefile detects when `CM_PREBUILT_DIR` is unset. Example:

```sh
# From an OpenWrt 23.05/24.10 or 25.12 buildroot/SDK checkout:
cp -r capture-manager luci-app-capture-manager package/
make defconfig
make package/capture-manager/compile V=s
make package/luci-app-capture-manager/compile V=s
# Package outputs are under bin/packages/<arch>/{base,luci}/ as ipk or apk
# according to the target release.
```

`PKG_LICENSE`, `PKG_LICENSE_FILES`, `conffiles`, `postinst`, `postrm`,
`DEPENDS` and `luci.mk` metadata are included. A full SDK/ipk build was not
available in the isolated workspace used for this delivery; see
[REPORT.md](REPORT.md) for exactly what was verified and what remains to check.

### Reproducible local APK build

The repository includes a deterministic cross-compilation/packaging helper for
`aarch64_generic` and `x86_64`:

```sh
# Build Go binaries, compile the vendored po2lmo, and assemble APKv3 packages.
sh tools/build-apk.sh arm64
sh tools/build-apk.sh amd64
# Outputs: dist/current/{aarch64_generic,x86_64}/ and SHA256SUMS
```

Requirements: Go 1.23+, a C compiler (for `tools/po2lmo` if `PO2LMO` is not set),
Docker with the cached `alpine:3.23` image, and network access only when the
base image is not already present. `SOURCE_DATE_EPOCH` is fixed by default.

## Configuration

UCI configuration lives in `/etc/config/capture-manager`, installed mode
`0600`. Safe defaults are disabled with no devices and authentication enabled.

| UCI option | Default | Meaning |
| --- | --- | --- |
| `capture-manager.main.enabled` | `0` | Start the management/capture service. |
| `capture-manager.main.capture_enabled` | `0` | Enable actual DNAT and TLS interception. Requires `enabled=1`. |
| `capture-manager.main.port` | `18090` | Loopback MCP port. |
| `capture-manager.main.proxy_port` | `28180` | Base loopback port for per-device proxy listeners (`+0..255`). |
| `capture-manager.main.lan_interface` | `br-lan` | Ingress interface matched by per-MAC DNAT. |
| `capture-manager.main.domain_presets` | `jd.com,3.cn,xijiu.com` | Comma-separated public example domains offered as suggestions in the LuCI device/script editors. Edit or clear the list freely; presets never capture anything unless added to a device or script. Invalid entries are ignored and duplicates collapse. |
| `capture-manager.main.retention_days` | `100` | Retention for `flows` and `script_runs` (`1..3650`). |
| `capture-manager.main.db_type` | `sqlite` | `sqlite` (embedded) or `postgres`. |
| `capture-manager.main.db_path` | `/var/lib/capture-manager/capture.sqlite` | Absolute SQLite file path. |
| `capture-manager.main.pg_host` | *(empty)* | PostgreSQL host when `db_type=postgres`. |
| `capture-manager.main.pg_port` | `5432` | PostgreSQL port. |
| `capture-manager.main.pg_dbname` | *(empty)* | Dedicated PostgreSQL database. |
| `capture-manager.main.pg_user` | *(empty)* | PostgreSQL user. |
| `capture-manager.main.pg_secret` | *(empty)* | Optional PostgreSQL password; never returned by RPC or logged. Use a file secret/`pgpass` where possible. |
| `capture-manager.main.pg_sslmode` | `verify-full` | `verify-full` (recommended) or `disable` for isolated tests only. |
| `capture-manager.main.auth_enabled` | `1` | `1` (default, also when absent): MCP requires a Bearer token and denies requests with 401 if no valid token is configured. The LuCI view always requires LuCI login and its ACL. `0` explicitly disables only MCP authentication; unsafe outside isolated test networks (LuCI shows a warning). |
| `capture-manager.main.panel_key` | *(empty)* | MCP Bearer token (at least 12 bytes; 32 random bytes / 64 hex chars recommended). Empty or short tokens deny `/mcp` with 401 rather than opening it; the LuCI UI remains login/ACL-protected. Generate/rotate with the LuCI button or `openssl rand -hex 32`; stored in mode `0600` UCI, never returned by RPC or logged. |
| `capture-manager.main.mcp_token` | *(empty)* | Optional alias for `panel_key`; `panel_key` takes precedence when both are set. |
| `capture-manager.main.save_id` | *(empty)* | UI save/revision confirmation token. |

Example:

```sh
uci set capture-manager.main.enabled='1'
uci set capture-manager.main.capture_enabled='0'
uci set capture-manager.main.lan_interface='br-lan'
uci set capture-manager.main.retention_days='100'
uci set capture-manager.main.db_type='sqlite'
uci set capture-manager.main.auth_enabled='1'
# Generate a strong MCP token; do not paste real tokens into issues, logs or scripts.
TOKEN="$(openssl rand -hex 32)"
uci set capture-manager.main.panel_key="$TOKEN"
unset TOKEN
uci commit capture-manager
ubus call capture-manager apply
```

MCP authentication is on by default. `auth_enabled=0` must be set explicitly to
turn it off; that exposes loopback MCP access, including flows (with cookies)
and script editing, to local processes that can reach the port. The LuCI UI
remains protected by LuCI login and ACLs. LuCI displays a warning when MCP
authentication is disabled, and it should only be used on isolated test
networks. An MCP token can be
generated from LuCI (**Settings → Generate MCP token**) or with
`openssl rand -hex 32`. Rotate by saving/committing a new token and running
`ubus call capture-manager apply`; the old token stops working immediately and
MCP clients must be updated. Tokens shorter than 12 bytes are treated as
unconfigured and rejected with 401.

Enable `capture_enabled=1` only after you have downloaded and installed the CA
on the intended clients and configured devices/domains. `/var` may be volatile
on some OpenWrt images; choose a mounted persistent path or PostgreSQL for
long-term history. Database, port and interface changes require a restart;
device/domain/script changes apply to new connections within the live process.

### Devices, domains and scripts

Devices and per-device domain lists are stored in the selected database, not
in UCI. This keeps policy atomic with flows/script metadata, supports both
SQLite and PostgreSQL, and avoids duplicating editable device lists in LuCI and
MCP. Use LuCI (`Services → Capture Manager`) or MCP:

- MACs: 1–8 unique unicast MAC addresses per device.
- Domains: up to 64 exact names or `*.example.com` patterns. Empty domains
  means the device is never sent through the proxy.
- Scripts: 1–32768 bytes, optional device/domain filters; scripts are compiled
  and hot-swapped without restarting the proxy.

In LuCI, **Add device** offers a **LAN device** dropdown built from
`/tmp/dhcp.leases`, the kernel neighbor table and `ip neigh show` (merged by
MAC, named DHCP entries preferred, IPv4 preferred). Selecting an entry fills the
name and MAC fields, which remain editable for manual entry. Domain fields
offer a suggestion dropdown grouped into existing policy domains, editable
`domain_presets`, and recently observed flow hosts from the last 100 stored
flows; choosing an entry appends it to the comma-separated input and users can
always type a different value. The helper RPC is `ubus call capture-manager
lan_devices` (read-only).
The LuCI page uses LuCI native form classes (`cbi-value`, `cbi-input-*`,
`cbi-button`) and theme variables only, so it follows the active LuCI theme,
dark mode and mobile layout without a separate colour palette.

## CA certificate

On first service start, the backend creates `/etc/capture-manager/ca.pem` and
`ca.key` (directory `0700`, key `0600`, certificate `0644`). Download the
**public** CA from:

- LuCI: **Services → Capture Manager → Settings → Download capture CA certificate**
- RPC: `ubus call capture-manager certificate`

Install and fully trust the CA only on clients you intend to capture. The
private key never leaves the router and is never served by MCP or
LuCI. To rotate the CA: stop the service, back up/remove both CA files, start
the service to generate a new pair, then reinstall the new public CA on
clients. Never copy the key or client trust stores into the repository.

A selected domain is decrypted only after the client trusts this CA. An
unlisted SNI remains raw passthrough and is never re-signed.

## Management UI and MCP

The native UI is **Services → Capture Manager** in LuCI. It is not an iframe or
a separate web port: LuCI login and the `luci-app-capture-manager` ACL protect
the menu and rpcd methods. The `read` ACL exposes status, settings without
secrets, certificates, LAN-device suggestions and list summaries. The `write`
ACL is required to modify policy/scripts and to load complete flow details,
script source, and script-run result/error content.

The MCP listener binds `127.0.0.1:18090` by default and serves only `POST
/mcp`; every other path returns 404. It uses streamable HTTP and accepts
`Accept: application/json, text/event-stream`.

MCP authentication is enabled by default (`auth_enabled=1`) and requires
`Authorization: Bearer <token>`, where `<token>` is the UCI `panel_key` (or
`mcp_token` alias) and is at least 12 bytes. Missing or wrong tokens, as well
as any request while no valid token is configured, receive the same generic
`401` with `WWW-Authenticate: Bearer`. Token comparison uses
`subtle.ConstantTimeCompare`. A LuCI session does not authorize MCP, and the
Bearer token does not authorize the LuCI UI.

`auth_enabled=0` is an explicit opt-out that disables only MCP authentication.
The LuCI UI remains protected by LuCI login and ACLs. LuCI warns when MCP
authentication is unchecked; use the opt-out only on an isolated test network.
Missing `auth_enabled` in UCI defaults to `1`.

The 14 MCP tools are:

`list_devices`, `get_device`, `create_device`, `update_device`,
`delete_device`, `search_flows`, `get_flow`, `get_policy`, `get_status`,
`list_scripts`, `create_script`, `update_script`, `delete_script`,
`list_script_runs`.

The LuCI page under **Services → Capture Manager** uses the same management
backend through rpcd/ubus (no credentials are embedded in the page). It shows
service/capture/storage status cards, service settings (including DB backend
and connection fields with masked secret inputs, MCP authentication controls,
retention/ports and domain presets), device/domain/script editing, capture CA
and database CA downloads, recent flow records with write-only full details,
and script runs with write-only result/error content.

Example MCP `tools/list`:

```sh
curl -sS http://127.0.0.1:18090/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  --data '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}'
```

Authentication is enabled by default; add `-H 'Authorization: Bearer <token>'`
using the token stored in UCI `panel_key` (or `mcp_token`). Generate or rotate
the token with the LuCI button or `openssl rand -hex 32`; missing or short
tokens return `401`.

## JavaScript flow API

Scripts run in an embedded `goja` JavaScript VM for each recorded flow. The
VM exposes `flow` plus Shadowrocket-style host functions. There is no
`report()` host dispatch; reporting is ordinary `$httpClient` code.

| API | Contract |
| --- | --- |
| `flow` | `id`, `device_id`, `host`, `sni`, `method`, `path`, `status`/`status_code`, `url`, `req_headers`, `resp_headers`, `req_body`, `resp_body` (also `request_*`/`response_*` aliases), `fixture`, `decrypted`. Headers and bodies are stored as received; decompressed response bodies are passed to scripts. |
| `$httpClient.get/post/put/patch/delete/head(urlOrOptions, callback)` | `options` accepts `url`, `headers`, `body`, `timeout` (seconds) and `timeout_ms` (milliseconds; default 5 s, maximum 10 s). Object/array bodies are marshalled as JSON with `Content-Type: application/json` unless a header overrides it. Callback is synchronous `(err, response, data)`, where `response` has `status`, `headers`, `truncated`; without a callback the return value is `{status, headers, data, truncated, error}`. Default `User-Agent` is `capture-manager-script/1.0`. Responses over 1 MiB are truncated with `truncated: true`. Scripts are trusted administrator code, so http/https targets may include loopback, private LAN and link-local collectors. |
| `$persistentStore.read(key)` / `.write(value, key)` | Private per-script key/value store persisted in the selected database. Max 64 keys, 4 KiB value, committed only when the run succeeds. |
| `$notification.post(title, subtitle, body)` / `.notify(...)` | Appends to the script run result (bounded) without network side effects. |
| `log(...)`, `console.log/warn/error(...)` | Appends bounded text to the run result. |
| `$done(value)` | Returns its first argument, or `undefined` with no arguments. It does not stop execution. |

Since 0.2.2, `script_runs.result` contains log output followed by the script's
final value (including an IIFE `return` string), unless that value is `null`
or `undefined`. A run can succeed without output. An uncaught exception,
callback throw, timeout or cancellation goes in `error`, not `result`; a failed
run does not commit `$persistentStore` writes. `ok` describes script execution,
not the outcome of any external operation.

Local example (result: `skip: no change`):

```javascript
(function () {
  return "skip: no change";
})();
```

Scripts are trusted administrator code: `$httpClient` intentionally allows
loopback, private LAN, link-local and Internet HTTP/HTTPS destinations so
existing local/LAN reporting scripts keep working. They can read/write their
private persistent store and inspect real flow headers/body. Only install
scripts you have reviewed, and do not put credentials in script source or
examples.

## Retention and memory guardrails

- Default retention is 100 days (configurable `1..3650`). Cleanup runs on
  startup and hourly for `flows` and `script_runs`; `script_store` is removed
  when its script is deleted.
- Query APIs cap results at the latest 500 records.
- Response bodies above 1 MiB are streamed to the client without being cached
  in memory or stored; stored body samples are capped at 8 KiB.
- The proxy does not run `mitmweb`; there is no browser-based proxy UI.
- `procd` sets `GOMEMLIMIT` (`96MiB` manager, `32MiB` watchdog) and
  `GOMAXPROCS=2`. These are Go runtime guidance, not a hard total memory cap.

## Storage choice

SQLite is the default because it is embedded, zero-daemon, pure Go and fits
typical home-router deployments without running PostgreSQL on the router.
PostgreSQL is retained as an optional backend for existing deployments and
larger histories. Both use the same tables and query layer (`devices`,
`scripts`, `script_store`, `flows`, `script_runs`) and support creation,
flow/script persistence, LuCI/MCP queries and retention cleanup. This is a
clean break from the old schema: there is no implicit compatibility layer. See
[`tools/migrate/migrate.md`](tools/migrate/migrate.md) for an explicit migration
and rollback procedure.

## mitmproxy dependency decision

OpenWrt 25.12 `aarch64_generic` official base/packages index snapshots checked
for this work did not contain a `mitmproxy` package (`evidence/platform.log`).
Rather than adding Python runtime weight on the router, this package implements
the transparent proxy, selective TLS termination and raw passthrough in Go.
The package depends only on normal OpenWrt runtime libraries and `nftables-json`;
there is no mitmproxy/Python runtime dependency.

## Security notes

- Default: service disabled, capture disabled, authentication enabled, no
  configured devices.
- Only explicitly configured MACs/domains are selected; other traffic is not
  re-signed. IPv4 TCP 80/443 is DNATed; IPv6/UDP/QUIC bypass the capture path
  directly and are not broken.
- CA private key mode `0600`; directory `0700`; public CA is downloadable,
  private key is not.
- The LuCI UI is protected by LuCI login and its `read`/`write` ACLs. Complete
  flow details, script source, and script-run result/error content require the
  `write` ACL; list summaries do not include sensitive fields.
- MCP is loopback-only with local Host/Origin checks. MCP authentication is
  enabled by default and requires a separate Bearer token. A LuCI session and
  an MCP token cannot substitute for each other. MCP token comparison uses
  `subtle.ConstantTimeCompare`; missing/short tokens are denied with 401,
  never treated as open access. `401` responses are generic and do not reveal
  whether a token or configuration is missing or invalid.
- Disabling MCP authentication requires an explicit `auth_enabled=0`; LuCI
  shows a warning and README documents the risk. Never disable it outside an
  isolated test network. In normal operation keep `auth_enabled=1`.
- Credentials in `pg_secret`/`panel_key`/`mcp_token` stay in mode-`0600` UCI and
  are omitted from status/settings RPC responses and logs. Prefer a dedicated
  empty database and `pg_sslmode=verify-full`; do not commit credentials to
  scripts or JSON.
- Flows include real request/response headers, including `Cookie` and
  `Set-Cookie`. LuCI `read` users see only non-sensitive list summaries;
  LuCI `write` users and authorized MCP callers can read complete flows. If
  `auth_enabled=0` is explicitly set, local processes that can reach the
  loopback MCP port can read cookies and edit scripts. Use only on a trusted
  LAN and never expose MCP through a public reverse proxy or untrusted network.
- Scripts execute with router network permissions and `$httpClient` is allowed
  to reach loopback, private LAN, link-local and Internet destinations; only
  install scripts you have reviewed. Do not expose the MCP port through a
  public reverse proxy.
- No home LAN IP/MAC/domain or token is embedded; examples use placeholders and
  test-only `.test` names.

## Testing and reproducible acceptance

Native checks:

```sh
sh tools/verify.sh                         # gofmt check, go vet, go test, go mod verify
node tools/lint-js.mjs                     # requires local eslint + @eslint/js
sh tools/audit-sensitive.sh                # forbidden production values/keys scan
```

PostgreSQL tests use a disposable server:

```sh
CM_TEST_PG_PORT=55432 sh tools/verify.sh   # exercises SQLite and PostgreSQL
```

Isolated OpenWrt rootfs checks (import OpenWrt 25.12.7 rootfs images first;
see REPORT.md):

```sh
QEMU_RESERVED_VA=64G node tools/smoke.mjs arm64
node tools/smoke.mjs amd64
CM_EVIDENCE_DIR="$PWD/evidence/luci-0.2.21" NODE_PATH=/path/to/playwright-core/node_modules \
  node tools/luci-smoke.mjs
```

The LuCI Chrome smoke installs the final APK into an isolated OpenWrt rootfs,
creates a test DHCP lease, opens the Simplified Chinese page, and checks
LAN-device auto-fill, domain suggestion groups (existing, presets, recent flow
hosts), editable presets persistence, light/dark theme switching, mobile
overflow, auth controls and settings confirmation. Screenshots are written to
`evidence/luci-0.2.21/`.

Real chain check (privileged Docker, two isolated bridge networks, real APK
installed in OpenWrt x86_64 rootfs, client MAC DNAT to installed proxy,
upstream TLS/report server):

```sh
DB=sqlite   sh tools/chain-e2e.sh
DB=postgres sh tools/chain-e2e.sh
```

The chain test validates selected SNI decryption and flow storage, non-selected
raw passthrough with no stored flow, CA download/perms, `$httpClient` reports to
both a LAN receiver and a router-loopback receiver, IIFE return strings in
`script_runs.result`, callback errors in `script_runs.error`, `$persistentStore`,
MCP queries, port 80 DNAT, hot domain/device/capture changes, graceful
stop/start continuity, policy-effect latency, SIGKILL fail-open, and the 0.2.21
authentication matrix: shipped default `auth_enabled=1`, MCP deny without a
token, LuCI session vs. Bearer token separation, uniform 401 bodies and hot
token rotation. Recorded
evidence is under `evidence/`; exact measurements and remaining verification
gaps are in [REPORT.md](REPORT.md).

## License

MIT. See [LICENSE](LICENSE). `tools/po2lmo/` is Apache-2.0; see its LICENSE.
