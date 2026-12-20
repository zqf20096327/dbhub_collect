# 🛡️ WebGuard — Website Security Configuration Analyzer

![Python](https://img.shields.io/badge/python-3-blue)
![Flask](https://img.shields.io/badge/flask-web%20app-lightgrey)
![SQLite](https://img.shields.io/badge/storage-SQLite-003B57)
![Scans](https://img.shields.io/badge/scans-passive%20%26%20non--invasive-brightgreen)

WebGuard is a lightweight, **passive** website security analyzer. Enter a URL and get an indicative **0–100 security score** based on TLS, security headers, cookies, redirects, and DNS — with scan history and downloadable reports.

Built with Python 3, Flask, SQLite, `dnspython`, and standard-library `socket`/`ssl`/`http.client`.

> ⚠️ **Disclaimer**
> WebGuard gives an *indicative configuration score*. It is **not** a penetration test and does not guarantee a site is secure.
> **Only scan websites you own or are explicitly authorized to test.** WebGuard enforces this with an ownership check (see [Ownership verification](#-ownership-verification)).

<!--
Add screenshots here once you have them, e.g.:
![Dashboard](static/img/dashboard.png)
-->

---

## 📑 Table of Contents

- [Features](#-features)
- [Quick Start](#-quick-start)
- [Ownership verification](#-ownership-verification)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [API Reference](#-api-reference)
- [Scoring](#-scoring)
- [Security design](#-security-design)
- [Project structure](#-project-structure)
- [Running tests](#-running-tests)
- [Limitations](#-limitations)
- [License](#-license)

---

## ✨ Features

| Area | What WebGuard checks |
|---|---|
| **HTTP** | Status code, response time, connected IP, TLS version, full redirect chain |
| **TLS / SSL** | HTTPS availability, certificate validity, issuer, subject, validity dates, days until expiry |
| **Security headers** | `Strict-Transport-Security`, `Content-Security-Policy`, `X-Frame-Options`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`, `Cross-Origin-Opener-Policy` — with value-quality checks and recommendations |
| **Cookies** | `Secure`, `HttpOnly`, `SameSite` on every `Set-Cookie` |
| **DNS** | `A`, `AAAA`, `MX`, `NS`, `TXT` records |
| **Scoring** | Score 0–100, letter grade (A–F), risk level, passed / warning / failed breakdown |
| **History** | Scans saved to SQLite; search, filter by risk, delete, clear |
| **Reports** | Download any scan as **JSON** or a standalone **HTML** report |
| **UI** | Responsive dashboard with light/dark theme, charts, and scan progress |

---

## 🚀 Quick Start

**Requirements:** Python 3 and `pip`.

```bash
# 1. Clone
git clone https://github.com/SanwalBhatti2904/Webguard.git
cd webguard

# 2. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# 4. Set your ownership token (see below), then start the app
python app.py
```

Open **http://127.0.0.1:5000** in your browser.

> The app binds to `127.0.0.1` only and runs with `debug=False`.

> **Kali / Debian note:** always use the virtual environment above — system-wide `pip install` is blocked on recent Kali releases ("externally managed environment").

**Debian / Ubuntu / Kali** — if Python tooling is missing:

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip
```

---

## 🔐 Ownership verification

Before any scan runs, WebGuard requires **proof that you control the target**. A scan is allowed only if the ownership token is found in **either**:

1. **DNS TXT record** at `_webguard.<host>` **or** `webguard.<host>`, **or**
2. **A file** at `https://<host>/.well-known/webguard.txt` containing the token

### Setup

1. Pick a unique token (12–256 characters) and set it in `config.py`:

   ```python
   OWNERSHIP_TOKEN = "your-unique-random-token-here"
   ```

2. Publish the same token on the site you want to scan:

   ```text
   # DNS (TXT record)
   _webguard.example.com.   TXT   "your-unique-random-token-here"

   # or file served at
   https://example.com/.well-known/webguard.txt
   ```

3. Run the scan from the dashboard.

Notes:

- `<host>` is the exact hostname you scan (`www.example.com` checks `_webguard.www.example.com`, not the apex domain).
- The placeholder token (`CHANGE_ME…`), empty tokens, and tokens outside the length limits are **rejected**.
- DNS is checked first; the file is only fetched if DNS fails.
- ⚠️ Keep your real token out of version control — don't commit it to a public repo.
  Before every `git commit`, check that `config.py` still contains the placeholder `CHANGE_ME…` token (or use `LOCAL_TESTING_OVERRIDE = False` with a token you only keep locally).

### Local development override

For testing only, you can skip the ownership check:

```python
# config.py
LOCAL_TESTING_OVERRIDE = True
```

The SSRF protections still apply, so localhost and private-network targets remain blocked even with the override on. **Keep it `False` for real use.**

---

## ⚙️ Configuration

All settings live in [`config.py`](config.py).

| Setting | Default | Description |
|---|---|---|
| `TIMEOUT_SECONDS` | `6` | Timeout for connections and DNS lookups |
| `MAX_REDIRECTS` | `5` | Maximum redirects followed per scan |
| `MAX_RESPONSE_BYTES` | `512 * 1024` | Response size limit |
| `MAX_SCAN_CONCURRENCY` | `1` | Simultaneous scans allowed (extras get HTTP 429) |
| `USER_AGENT` | `WebGuard/1.0 (...)` | User-Agent sent with requests |
| `LOCAL_TESTING_OVERRIDE` | `False` | Skip ownership verification (dev only) |
| `OWNERSHIP_TOKEN` | placeholder | Token expected in DNS/file — **must be changed** |
| `OWNERSHIP_DNS_PREFIX` | `_webguard` | DNS label prefix for the TXT record |
| `OWNERSHIP_FILE_PATH` | `/.well-known/webguard.txt` | Path of the ownership file |
| `OWNERSHIP_MIN_TOKEN_LENGTH` / `MAX` | `12` / `256` | Token length limits |

Scan data is stored in `instance/webguard.db` (created automatically, git-ignored).

---

## 🖥️ Usage

1. Open the dashboard and enter a URL (the scheme is optional — `example.com` becomes `https://example.com`).
2. Click **Scan Website**.
3. Review the score, grade, risk level, and per-category findings.
4. Open **History** to revisit, filter, delete, or download past scans as JSON/HTML.

---

## 📡 API Reference

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Dashboard |
| `GET` | `/history` | Scan history page |
| `GET` | `/scan/<id>` | Scan details page |
| `POST` | `/api/scan` | Run a scan |
| `GET` | `/api/scans` | List recent scans (latest 100) |
| `GET` | `/api/scans/<id>` | Get full result for one scan |
| `DELETE` | `/api/scans/<id>` | Delete one scan |
| `POST` | `/api/history/clear` | Delete all scans |
| `GET` | `/reports/<id>.json` | Download JSON report |
| `GET` | `/reports/<id>.html` | Download HTML report |

### Run a scan

```bash
curl -X POST http://127.0.0.1:5000/api/scan \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com"}'
```

Optionally pass `"ownership_token"` in the body to override the token in `config.py` for that request.

**Status codes**

| Code | Meaning |
|---|---|
| `200` | Scan completed and saved |
| `400` | Missing/invalid URL, blocked destination, or scan error |
| `403` | Ownership verification failed (response includes verification details) |
| `429` | Another scan is already in progress |

---

## 📊 Scoring

Total = **100 points**.

| Category | Max points |
|---|---:|
| HTTPS availability | 10 |
| Certificate validity | 20 |
| Certificate expiry margin | 5 |
| Security headers | 35 |
| Cookie security attributes | 15 |
| Redirect / transport behavior | 10 |
| DNS resolvability | 5 |

**Header weights:** HSTS `10` · CSP `10` · X-Frame-Options `3` · X-Content-Type-Options `3` · Referrer-Policy `3` · Permissions-Policy `3` · COOP `3`

**Grades and risk levels**

| Score | Grade | Risk |
|---|:---:|---|
| 90–100 | A | Low |
| 80–89 | B | Low |
| 65–79 | C | Medium |
| 50–64 | D | Elevated |
| 0–49 | F | High |

---

## 🧱 Security design

WebGuard fetches URLs supplied by the user, so it is built defensively against SSRF:

- **Scheme allowlist** — only `http` and `https`
- **Blocked hostnames** — `localhost` and `*.local`, `*.localhost`, `*.internal`, `*.home`, `*.lan`
- **Blocked IPs** — loopback, private, link-local, reserved, multicast, unspecified, and non-global addresses (IPv4-mapped and 6to4 IPv6 are unwrapped before checking)
- **Resolved-IP validation** — DNS results are checked *before* connecting, and the connection goes to the validated address
- **Redirect validation** — every redirect destination is re-validated; loops and excess redirects are stopped
- **Resource limits** — request timeout, capped redirects, small body reads, single concurrent scan
- **Safe output** — HTML reports and error pages escape all dynamic content

---

## 📁 Project structure

```text
webguard/
├── LICENSE                 # MIT LICENSE
├── app.py                  # Flask app and routes
├── config.py               # Settings and ownership configuration
├── database.py             # SQLite helpers (scan history)
├── requirements.txt
├── scanner/
│   ├── __init__.py         # run_scan() orchestrator
│   ├── http_scanner.py     # URL validation, SSRF protection, redirects
│   ├── ssl_scanner.py      # TLS / certificate checks
│   ├── headers_scanner.py  # Security header checks
│   ├── cookie_scanner.py   # Cookie attribute checks
│   ├── dns_scanner.py      # DNS record lookup
│   ├── ownership.py        # DNS / file ownership verification
│   └── scoring.py          # Score, grade, risk level
├── reports/
│   └── generator.py        # JSON and HTML report generation
├── templates/              # Jinja2 templates (base, index, history, results)
├── static/
│   ├── css/style.css
│   └── js/app.js
├── tests/                  # Unit tests
└── instance/               # SQLite database (git-ignored)
```

---

## 🧪 Running tests

```bash
python -m unittest discover -s tests -v
```

Tests cover URL validation / SSRF rules, header analysis, scoring, and ownership verification. `pytest` also works if installed.

---

## ⚠️ Limitations

- **Passive checks only** — no exploitation, fuzzing, or vulnerability scanning
- **Indicative score** — a high score doesn't mean a site is secure
- **Domain names only for TLS** — HTTPS/TLS scanning over raw IP addresses is not supported
- **One scan at a time** by default
- **No authentication** — WebGuard is designed as a local tool; don't expose it to the public internet as-is
- The UI loads fonts and animation libraries (Inter, GSAP, Lenis) from public CDNs and degrades gracefully if they're blocked

---

## 🤝 Contributing

Issues and pull requests are welcome. Please run the test suite before submitting changes.


## 📄 License

WebGuard is open-source software licensed under the [MIT License](LICENSE).

Copyright © 2026 Sanwal Bhatti.

You are free to use, modify, distribute, and include WebGuard in personal or commercial projects, subject to the terms of the MIT License.
