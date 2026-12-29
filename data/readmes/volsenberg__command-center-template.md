# Command Center Template

A full-stack **3D Globe & Tactical Geospatial Command Center** template built with **React 19, Vite 8, MapLibre GL 6, ECharts 6, Express 5, and portable SQLite** (via Node's built-in `node:sqlite` — zero native compilation or external database server required).

Pre-configured with **Indonesia's 38 provinces and 514 district coordinate lookups** plus a deterministic sample dataset so you can clone, install, and explore immediately.

---

## Features

- **3D Interactive Globe & Tactical Map (`MapLibre GL 6`)**
  - Orbital 3D globe intro animation with smooth camera fly-to presets across Indonesia (*National*, *Sumatra*, *Java*, *Kalimantan*, *Sulawesi*, *Bali & Nusa Tenggara*, *Maluku & Papua*).
  - **Light**, **Tactical Dark** (OpenFreeMap *Liberty* & *Fiord*), and **Satellite Hybrid** (Esri World Imagery) basemaps.
  - Dynamic **provincial GeoJSON choropleth heatmap** (`indonesia-38-provinces.geojson`).
  - **Custom WebGL2 3D Flow Arcs** (`FieldArc3dLayer`) with animated light pulses showing cross-province funding flows in *Field Sites* mode.
  - **3-Tier Drill-Down:** National → Province → District → Geo-referenced Field Site pins with detail tooltips and Google Maps links.
- **Glassmorphic Command HUD**
  - Responsive desktop + mobile layouts with floating glassmorphic panels.
  - Top command bar with fiscal year switcher (`FY 2025` / `FY 2026`), KPI overview strip (Budget, Actual, On Hold), and Office vs. Field Sites mode toggle.
  - Strategic pillar filter rail, searchable Programs & Agencies directory, expandable detail inspector drawer, YoY **ECharts** bar comparison chart, province/district search modal, and interactive glossary.
- **Portable SQLite Backend (`Express 5` + `node:sqlite`)**
  - Auto-initializes and seeds `db/command-center.sqlite` on first startup if missing.
  - Includes rate limiting, strict CORS, security headers, in-memory server caching, input validation, and optional HMAC-SHA256 gateway authentication.

---

## Tech Stack

| Layer | Technology |
| --- | --- |
| Frontend | React 19, TypeScript, Vite 8, Tailwind CSS v4, HeroUI v3, HugeIcons, Zustand 5 |
| Geospatial & Charts | MapLibre GL 6 (Globe + WebGL2 custom layer), OpenFreeMap, ECharts 6 |
| Backend | Express 5, TypeScript, Node built-in `node:sqlite` (`DatabaseSync`) |
| Package Manager | `pnpm` workspace monorepo |

---

## Quick Start

### Prerequisites
- **Node.js `>= 22.5`** (tested on Node 24 LTS, required for built-in `node:sqlite`)
- **pnpm `>= 10`**

### 1. Install Dependencies
```bash
pnpm install
```

### 2. Run in Development Mode
```bash
pnpm dev
```
This starts both:
- **Backend API:** `http://127.0.0.1:3003` (auto-creates and seeds `db/command-center.sqlite` on first boot)
- **Frontend App:** `http://127.0.0.1:5173` (proxies `/api/*` to the backend)

Open [http://127.0.0.1:5173](http://127.0.0.1:5173) in your browser.

---

## Available Scripts

| Command | Description |
| --- | --- |
| `pnpm dev` | Run backend and frontend dev servers in parallel |
| `pnpm dev:backend` | Run only the Express + SQLite backend (`tsx watch`) |
| `pnpm dev:frontend` | Run only the Vite React frontend |
| `pnpm db:seed` | Reset and re-seed `db/command-center.sqlite` with deterministic sample data |
| `pnpm build` | Build both backend (`dist/`) and frontend (`dist/`) for production |
| `pnpm typecheck` | Run TypeScript typechecking across both packages |
| `pnpm lint` | Run ESLint across the monorepo |
| `pnpm test` | Run backend and frontend unit tests |

---

## Project Structure

```text
command-center-template/
├── db/
│   ├── schema.sql                       # Portable SQLite schema (6 tables)
│   └── command-center.sqlite            # Auto-generated portable SQLite DB
├── deploy/
│   └── nginx.conf.example               # Reference hardened Nginx reverse-proxy config
├── backend/
│   ├── scripts/seed-db.ts               # CLI seeder (`pnpm db:seed`)
│   └── src/
│       ├── config/env.ts                # Environment loader & defaults
│       ├── db/sqlite.ts                 # Singleton SQLite manager (auto-seeds if empty)
│       ├── db/seed-data.ts              # Deterministic sample dataset generator
│       ├── lib/                         # Validation, safe URL, in-memory cache
│       ├── middleware/                  # Security headers, CORS, rate limit, HMAC auth
│       ├── modules/programs/            # Types, category metadata, Indonesia geo coords, SQLite repo
│       ├── routes/                      # `/api/dashboard`, `/api/field`, `/api/locations`, `/api/provinces/*`
│       └── server.ts                    # Express 5 entrypoint
└── frontend/
    └── src/
        ├── assets/geo/                  # `indonesia-38-provinces.geojson`
        ├── core/                        # API client, theme context, app config, icon wrapper
        ├── modules/command-center/      # Zustand store, data hook, HUD shells, search & glossary modals
        ├── modules/map/                 # CommandMap, WebGL2 3D arc layer, markers, controls HUD
        ├── modules/programs/            # KPI strip, pillar rail, cards, detail inspector, ECharts chart
        └── styles/command-center.css    # Scoped Tailwind v4 + HeroUI + glassmorphism styles
```

---

## Customizing the Template

1. **Branding & Titles:** Edit `frontend/src/core/config/app.config.ts` and `frontend/index.html`.
2. **Categories, Colors & Currency:** Update `PROGRAM_CATEGORY_META` and `formatCurrencyCompact` in `backend/src/modules/programs/data/category-meta.ts` and `frontend/src/modules/programs/data/category-meta.ts`.
3. **Replace Dummy Data with Your Own:** Modify `backend/src/db/seed-data.ts` (or write an importer into `db/schema.sql`) and run `pnpm db:seed`.
4. **Production Deployment:** Build with `pnpm build`, run `pnpm start:backend`, and serve `frontend/dist` behind Nginx using `deploy/nginx.conf.example`.

---

## License

MIT — see [LICENSE](LICENSE).
