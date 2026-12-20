# NetScope

Lightweight, local-first **network intelligence & website analysis dashboard**.
FastAPI + SQLite + vanilla JavaScript + Chart.js (bundled, works fully offline).
Passive and read-only: it never scans private networks and never captures packet payloads.

> **Privacy note:** by default (`geo_provider = auto`) NetScope looks up owner/country for remote IPs using Team Cymru DNS and the third-party services ipwho.is / ip-api.com, so those IP addresses leave your machine. To stay fully offline, set **Settings → geo provider** to `none`.

| Module | What it does |
|---|---|
| Overview | Live CPU, RAM, up/down throughput, connections, interfaces, recent scans |
| Web Analyzer | One safe GET request: status, redirects, headers, security-header observations, DNS, TLS certificate |
| IP Intelligence | Validation, public/private class, reverse DNS, ASN (Team Cymru DNS, with public-resolver and ipwho.is / ip-api.com fallbacks), geolocation |
| DNS Explorer | A, AAAA, MX, NS, TXT, CNAME with TTL, duration and clear errors |
| Live Connections | `psutil` socket table with PID/process name, filter and auto-refresh; optional (off by default) owner company + country per remote IP |
| System Monitor | Per-core CPU, memory/swap, counters, interfaces, live charts |
| History / Reports | SQLite history, detail view, delete, JSON export (also saved in `reports/`) |
| Settings | Theme (persisted), refresh interval, HTTP timeout, max response size, retention, geo/owner provider (Auto, ip-api, or None for offline) |

## Install (Kali Linux / Debian / Ubuntu)

```bash
sudo apt update && sudo apt install -y python3 python3-venv python3-pip
unzip netscope.zip && cd netscope
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

Open **http://127.0.0.1:8000** (API docs: http://127.0.0.1:8000/docs - the docs page loads its
assets from a CDN, so it needs internet; the dashboard itself does not).

Arch Linux: `sudo pacman -S python python-virtualenv` then the same venv steps.
No root is needed. Run as your normal user.

## Run the tests

```bash
source .venv/bin/activate
pip install -r requirements-dev.txt   # adds pytest
pytest -q
```

Tests need **no internet**: they use a local HTTP/TLS server. The TLS tests use the `openssl`
command and are skipped if it is missing.

## Configuration (optional)

Copy `.env.example` to `.env`. Variables: `NETSCOPE_HOST`, `NETSCOPE_PORT`, `NETSCOPE_DB`,
`NETSCOPE_REPORTS_DIR`, `NETSCOPE_ALLOWED_HOSTS`. The server binds to `127.0.0.1` by default and has no
login, so do not expose it to untrusted networks.

## Security design (Web Analyzer / SSRF)

* Only `http`/`https`; ports 80, 443, 8080, 8443; no URL credentials; no `localhost`.
* The hostname is resolved first; **every** returned address must be globally routable
  (loopback, private, link-local incl. `169.254.169.254`, CGNAT, multicast, reserved, IPv4-mapped /
  NAT64 / 6to4 wrappers are all rejected).
* **DNS-rebinding protection is real:** the TCP connection goes to the validated IP, while the
  `Host` header and TLS SNI + certificate verification use the real hostname.
* Redirects are followed manually (max 5) and every hop is re-validated *before* connecting.
* Time limits per operation, a hard byte limit while reading, and at most 3 concurrent scans.
* `trust_env=False`: proxy environment variables are ignored. No shell, no subprocess.
* Local UI hardening: Host-header allow-list, WebSocket Origin check, CSP, no inline scripts/styles.

Findings are **observations, not verdicts**: a missing header is shown as a hardening opportunity,
never as a confirmed vulnerability, and a present header never means "secure".

## Project layout

```
requirements.txt       runtime dependencies (requirements-dev.txt adds pytest)
LICENSE                MIT
app/main.py            FastAPI app, middleware, error handlers
app/config.py          central configuration (+ tiny .env loader)
app/core/              security.py (SSRF), validators.py, exceptions.py
app/services/          web_analyzer, dns_analyzer, ip_intelligence, system_monitor,
                       connection_monitor, history_service, report_service, settings_service
app/api/routes/        thin route handlers; app/api/websocket.py (/ws/live)
app/static, templates  vanilla JS/CSS UI, bundled Chart.js (static/vendor)
tests/                 pytest suite
```

## Known limitations

* Live Connections owner/country: "Owner" is the ASN operator and "Country" is where that network block is registered, not the server's physical location. When enabled, remote public IPs are sent to your DNS resolver and Team Cymru. It cannot show website names or request contents (HTTPS is encrypted and NetScope never sniffs packets).
* Process names for sockets owned by other users need elevated privileges (the UI says so).
* ASN data depends on Team Cymru DNS being reachable from your resolver; otherwise it shows "unavailable".
* Geolocation is off by default. The optional `ip-api.com` provider is IPv4-only, HTTP-only and sends the IP to a third party.
* HTTP/1.1 only (no HTTP/2) so connection pinning stays simple and verifiable.
* TLS details are shown only for certificates that verify. Python 3.13+ uses stricter X.509 checks by default,
  so a few misconfigured sites may report a verification failure.
* The analyzer reads response size/headers; it never renders or executes page content.

## License

Released under the [MIT License](LICENSE). Chart.js (bundled in `app/static/vendor`) is MIT-licensed too; see `CHARTJS-LICENSE.md`.
