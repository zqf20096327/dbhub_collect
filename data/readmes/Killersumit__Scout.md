<div align="center">
  <img src="web/public/favicon.svg" width="88" alt="Scout Logo" />
  <h1>Scout</h1>
  <p><strong>Ultra-lightweight, cookieless, self-hosted web analytics, Core Web Vitals, and uptime monitoring in a single Go binary.</strong></p>

  <p>
    <img src="https://img.shields.io/badge/RAM-~18.5%20MB-5E9E5A?style=flat-square" alt="RAM Usage" />
    <img src="https://img.shields.io/badge/Binary-15%20MB%20Static-141518?style=flat-square" alt="Binary Size" />
    <img src="https://img.shields.io/badge/Tracker-%3C1%20KB%20Gzipped-5E9E5A?style=flat-square" alt="Tracker Size" />
    <img src="https://img.shields.io/badge/Stack-Go%20%2B%20SQLite%20WAL-00ADD8?style=flat-square" alt="Tech Stack" />
    <img src="https://img.shields.io/badge/License-MIT-F5F3EF?style=flat-square" alt="MIT License" />
  </p>
</div>

---

## Why Scout?

Most self-hosted analytics platforms require heavy container stacks, external SQL/ClickHouse clusters, and hundreds of megabytes of idle RAM. **Scout** compiles the entire Go backend, SQLite WAL engine, `<1 KB` tracker, and React 19 dashboard into **one static executable** that runs in **~18–25 MB of RAM**—small enough to host on a $3 VPS, a Raspberry Pi, or directly on an Android phone via Termux.

| Metric / Capability | **Scout** | Plausible CE | Umami |
| :--- | :--- | :--- | :--- |
| **Idle RAM Footprint** | **~18.5 MB** (Hard `<28 MB` cap) | ~1.5 GB+ | ~250 MB+ |
| **Deployment Unit** | **1 Single Binary** (`go:embed`) | Docker + Postgres + ClickHouse | Node.js + Postgres / MySQL |
| **Tracker Script Size** | **< 1 KB** gzipped | ~1.5 KB | ~2 KB |
| **Cookies / GDPR Banner** | **None** (Rotating HMAC-SHA256) | None | None |
| **Visitor Journey & S-Curve Flow** | **Built-in** | No | Built-in |
| **Cohort Retention Heatmap** | **Built-in** (Cookieless monthly salt) | No | Built-in |
| **Core Web Vitals (`LCP`, `INP`, `CLS`)** | **Built-in** | No | No |
| **Runtime JS Crash Reporting** | **Built-in** | No | No |
| **Uptime & SSL Expiry Monitor** | **Built-in** (SSRF-safe + Webhooks) | No | No |

---

## Core Architecture & Features

- **Cookieless Privacy Engine:** Zero cookies, zero `localStorage`, and zero cross-site fingerprinting. Visitor sessions use daily-rotating HMAC-SHA256 hashes while retention cohorts use monthly-salted hashes—raw IP addresses are never stored on disk.
- **Live Domain Verification & Page Discovery:** Pings new domains to verify reachability, polls the target site automatically until the `<script>` tag is detected, and discovers internal routes automatically.
- **4-in-1 Observability Suite:**
  1. **Traffic & Geography (`/overview`):** Real-time visitors (strictly filtered to the last 30 minutes), period-over-period growth deltas, `Area / Bars` touch-scrubbable charts, `List / Donut` bento breakdowns (`Pages`, `Entries`, `Exits`, `Referrers`, `UTM`, `Countries`, `Browsers`, `OS`, `Device Models`), and a mouse-draggable, cursor-zoomable vector World Map.
  2. **Visitor Sessions (`/sessions`):** Deterministic geometric vector avatars with faces, session duration, bounce tracking, and full chronological visitor timelines.
  3. **Explore Workspace (`/explore`):** Multi-step interactive S-curve **Journey Flow**, multi-metric **Insights** tables, **Day 1–14 Cohort Retention** heatmaps, and tapered wave **Conversion Funnels**.
  4. **Performance & Uptime (`/performance` & `/uptime`):** Real-user Core Web Vitals (`LCP`, `INP`, `CLS`), automatic `window.onerror` / `unhandledrejection` crash capture, a 60-check Uptime heartbeat strip, SSL certificate expiry tracking, and Discord/Slack downtime webhooks.
- **Hardened Security:** Argon2id password hashing, `HttpOnly` sessions, constant-time `X-Scout-CSRF` verification, strict BOLA site-ownership isolation, scoped read-only `sct_live_...` Bearer API keys, and dial-time SSRF protection (`net.Dialer.Control`).

---

## Quickstart

### 1. Build & Run Single Binary (Linux / macOS / Windows)

```bash
# 1. Build the frontend assets
npm --prefix web ci
npm --prefix web run build

# 2. Compile the static single binary (embeds web/dist and tracker/scout.js)
CGO_ENABLED=0 go build -trimpath -ldflags="-s -w" -o bin/scout ./cmd/scout

# 3. Start Scout (defaults to http://localhost:8080)
./bin/scout
```

### 2. Run on Android Phone (Termux — Zero Node.js Server Required at Runtime)

Because Scout embeds the built frontend inside the Go binary, you do **not** need an `npm` server running on your phone.

Cross-compile the ARM64 binary on your laptop:

```bash
npm --prefix web run build
CGO_ENABLED=0 GOOS=linux GOARCH=arm64 go build -trimpath -ldflags="-s -w" -o scout-arm64 ./cmd/scout
```

Copy `scout-arm64` to your phone and run it inside Termux:

```bash
chmod +x scout-arm64
./scout-arm64
```

### 3. Docker Compose

```bash
docker compose up -d --build
```

---

## Tracking Snippet & Custom Events

Add the single `<script>` tag to your website's `<head>`:

```html
<script defer data-domain="your-domain.com" src="https://your-scout-host.com/scout.js"></script>
```

Track custom conversion events anywhere in your app:

```javascript
window.scout?.track("signup_clicked", { plan: "pro" });
```

Embed a live SVG shield badge in any GitHub `README.md` (requires Public Share Link enabled in Settings):

```markdown
![Analytics](https://your-scout-host.com/api/public/YOUR_SHARE_TOKEN/badge.svg?metric=views)
```

---

## CLI Commands & Hot Backups

```bash
# Start the Scout server
./bin/scout serve

# Perform a safe, zero-downtime hot SQLite backup (VACUUM INTO)
./bin/scout backup ./scout-backup.db

# Print version info
./bin/scout version
```

---

## Environment Variables

| Variable | Default | Description |
| --- | --- | --- |
| `SCOUT_PORT` | `8080` | HTTP listen port |
| `SCOUT_DB_PATH` | `./scout_data/scout.db` | Path to SQLite database file |
| `SCOUT_SECRET_KEY` | Auto-generated (`0600`) | 32-byte hex secret for HMAC & sessions |
| `SCOUT_RETENTION_DAYS` | `90` | Days to retain raw events (hourly rollups kept forever) |
| `SCOUT_TRUST_PROXY` | `false` | Set `true` only behind a trusted reverse proxy (Caddy/Nginx/Cloudflare) |

---

## License

MIT License © [Sumit Singh](https://github.com/killersumit)
