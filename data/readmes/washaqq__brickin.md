**English** | [Türkçe](README.tr.md)

# Brickin

**Brickin** is a brand-neutral, self-hosted brick and building-set inventory management application. Built with a zero-dependency Python backend and a vanilla ES-module web UI, it runs anywhere Python 3.10+ or Docker is available—with no external package managers, bundlers, or database servers required.

> Default UI branding, theme color, footer operator text, and logo can be customized directly from **Settings → Branding & Appearance**.
>
> **Live Demo:** Try the interactive browser demo at **[https://washaqq.github.io/brickin/](https://washaqq.github.io/brickin/)** *(runs entirely in your browser's `localStorage` with sample data; Settings changes, SQLite backups, external APIs, and Multi-User RBAC require [self-hosting locally](#quick-start)).*

---

## Key Highlights

- **Zero Third-Party Runtime Dependencies**: Pure Python 3.10+ standard library backend (`server.py`, `db.py`, `backend/`) and native browser ES modules (`public/js/`, `public/styles/`).
- **SQLite with WAL Mode**: Single-file local persistence (`inventory.db` by default) using SQLite Write-Ahead Logging (`WAL`), online backups, and atomic restore validation.
- **Bilingual UI & Exports (EN / TR)**: Full English and Turkish interface, configurable primary default language, localized CSV exports (formula-safe), and localized Excel (`.xlsx`) templates.
- **Multi-Warehouse & RBAC**: Switch seamlessly between **Single-User** local mode and **Multi-User** mode with warehouse-scoped roles (`owner`, `editor`, `viewer`) and a configurable permission matrix.
- **Progressive Web App (PWA)**: Installable web app with offline read caching via `public/sw.js` (`app-shell-v55`).

---

## Feature Overview

### 7 Main Workspace Tabs + Settings Console

1. **Summary (`#summary`)**: Live KPI cards, portfolio valuation summary, brand breakdown table and bar chart, quick guide, and optional community RSS/Atom news feeds.
2. **Parts (`#parts`)**: Track individual parts across multiple brands, color families and shades, condition, flat storage locations, unit cost/currency, purchase rate, photos, and generated barcodes.
3. **Sets (`#sets`)**: Catalog boxed/loose sets, EOL status (`active`, `retiring_soon`, `retired`, `rumored`, `unknown`), box/manual status, PDF instruction manuals, and BOM/LDraw links.
4. **Missing (`#missing`)**: Track missing or wanted parts (`Missing / Searching`, `Ordered`, and resolved states) with automatic equivalent-part matching from your existing parts inventory.
5. **Tracking (`#tracking`)**: Manage active loans/borrowed items, due dates, built-in calendar view with RFC 5545 `.ics` export, and permanent removals/disposals.
6. **Reports (`#reports`)**: Built-in printable and exportable inventory, valuation, missing-parts, and lifecycle reports.
7. **LDraw / Studio (`#ldraw`)**: Import LDraw (`.ldr`, `.mpd`, `.dat`) and BrickLink Studio (`.io`) files, inspect Bills of Materials (BOM), and preview models in an interactive WebGL 3D viewer (`public/js/ldraw_3d.js`).
8. **Settings Console (`#settings`)**: Configure general preferences (default language, currency, exchange-rate provider), Excel (`.xlsx`) import/export, custom dropdown lists (`#settings/lists`), modular integrations, Barcode/QR label templates, custom branding, warehouses, user management, and SQLite backup/restore.

### Ecosystem & Import Integrations

- **Excel (`.xlsx`) & CSV**: Download localized `.xlsx` templates, bulk import or replace inventory, and export formula-safe semicolon-delimited UTF-8 CSVs.
- **External Catalogs & Tools**: Optional BrickLink XML wanted-list import/export, Rebrickable API v3 sync, Brickset API v3 lookup, Brickognize image-based part recognition, and configurable RSS/Atom feeds.
- **Barcode & QR Label Studio**: Pure-code SVG 1D barcode (EAN-13) and QR code generators with customizable label templates and multi-label print sheets.

---

## Architecture Summary

| Layer | Technology | Details |
|---|---|---|
| **Backend** | Python 3.10+ stdlib | `ThreadingHTTPServer` in `server.py`, SSR HTML hydration (`backend/html_ssr.py`), modular routes (`backend/routes/`) and repositories (`backend/repos/`). |
| **Database** | SQLite (`sqlite3`) | WAL mode, automatic schema initialization & migrations (`backend/db_core.py`), online backup/restore (`scripts/backup_sqlite.py`). |
| **Frontend** | Vanilla JS (ES Modules) & CSS | Zero-build modular JS under `public/js/` and modular CSS under `public/styles/`, bilingual `public/i18n.js` + `public/locales/{en,tr}.json`. |
| **PWA** | Service Worker | `public/sw.js` (`app-shell-v55`) for app-shell precaching and offline read fallback. |
| **Docker** | `python:3.13-slim` | Non-root `appuser`, persistent `/data` volume, built-in `/api/health` healthcheck. |
| **Testing (Optional JS)** | Node.js v18+ | Required only for running `node --check` and `tests/test_i18n_frontend.mjs` via `python scripts/run_tests.py --js`. |

> **No Artificial Limits:** This self-hosted solution imposes **no application-level quotas** on parts, sets, warehouses, or users. Because it runs on single-file SQLite (WAL), the only practical boundaries are your own hardware and SQLite's storage/concurrency limits.

---

## Quick Start

### Option 1: Local Python (3.10+)

```bash
git clone <repository-url>
cd brickin
python server.py
```

By default, the server binds to `0.0.0.0:8080` and stores the SQLite database in the project directory (`inventory.db`, or the name chosen during first-time setup). Open `http://127.0.0.1:8080` in your browser.

To bind to a custom host/port or database path:

```bash
HOST=127.0.0.1 PORT=9000 DB_PATH=/path/to/inventory.db python server.py
```

### Option 2: Docker Compose

```bash
docker compose up -d --build
```

`docker-compose.yml` builds from `Dockerfile` (`python:3.13-slim`), persists data in the `inventory_data` volume mounted at `/data`, and exposes port `8080` (override host port with `PORT`).

See [.env.example](.env.example) for all supported environment variables and TLS configuration.

---

## Documentation Index

| Topic | English | Türkçe |
|---|---|---|
| **Project Overview** | [README.md](README.md) | [README.tr.md](README.tr.md) |
| **Installation & Deployment** | [docs/INSTALLATION.md](docs/INSTALLATION.md) | [docs/tr/KURULUM.md](docs/tr/KURULUM.md) |
| **User Guide** | [docs/USER_GUIDE.md](docs/USER_GUIDE.md) | [docs/tr/KULLANIM_KILAVUZU.md](docs/tr/KULLANIM_KILAVUZU.md) |
| **Admin, RBAC & Backup** | [docs/ADMIN_AND_BACKUP.md](docs/ADMIN_AND_BACKUP.md) | [docs/tr/YONETIM_VE_YEDEKLEME.md](docs/tr/YONETIM_VE_YEDEKLEME.md) |
| **Architecture & API Reference** | [docs/API_AND_ARCHITECTURE.md](docs/API_AND_ARCHITECTURE.md) | [docs/tr/MIMARI_VE_API.md](docs/tr/MIMARI_VE_API.md) |
| **Environment Variables** | [.env.example](.env.example) | [.env.example](.env.example) |
| **Security Policy** | [SECURITY.md](SECURITY.md) | [SECURITY.md](SECURITY.md) |
| **Contributing Guide** | [CONTRIBUTING.md](CONTRIBUTING.md) | [CONTRIBUTING.md](CONTRIBUTING.md) |

---

## Running Tests

All test commands run through the zero-dependency watchdog runner (`scripts/run_tests.py`):

```bash
# Run the full Python unit & integration test suite
python scripts/run_tests.py

# Run frontend JS syntax checks (node --check) and unit tests (requires Node.js v18+)
python scripts/run_tests.py --js

# Run a targeted test module
python scripts/run_tests.py tests.test_i18n
```

---

## License & Trademark Disclaimer

- **License**: Licensed under the **GNU Affero General Public License v3.0 (AGPL-3.0)**. See [LICENSE](LICENSE) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
- **Independent Project**: Brickin is an independent, self-hostable open-source project. It is **not affiliated with, sponsored by, authorized by, or endorsed by** the LEGO Group, BrickLink, Rebrickable, Brickset, Brickognize, or any other trademark owner. All product names and trademarks remain the property of their respective owners.
