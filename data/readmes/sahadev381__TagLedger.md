<div align="center">

# TagLedger

**Mobile-first QR IT asset tracking for ISPs — from the receiving bench to the subscriber premises.**

Assets • QR labels • Movements • FTTH GIS • CPE & RMA • Counter & finance • Admin controls

[![React](https://img.shields.io/badge/React-19-61DAFB?style=flat-square&logo=react&logoColor=black)](https://react.dev)
[![TypeScript](https://img.shields.io/badge/TypeScript-7.1-3178C6?style=flat-square&logo=typescript&logoColor=white)](https://www.typescriptlang.org)
[![Vite](https://img.shields.io/badge/Vite-8-646CFF?style=flat-square&logo=vite&logoColor=white)](https://vite.dev)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-4-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white)](https://tailwindcss.com)
[![SQLite](https://img.shields.io/badge/SQLite-node%3Asqlite-003B57?style=flat-square&logo=sqlite&logoColor=white)](https://nodejs.org/api/sqlite.html)
[![PWA](https://img.shields.io/badge/PWA-installable-5A0FC8?style=flat-square&logo=pwa&logoColor=white)](https://web.dev/progressive-web-apps/)

<img src="docs/screenshots/scan-result-desktop.png" alt="TagLedger QR scanner with a scanned MacBook Pro asset result and movement actions" width="880" />

</div>

---

## What is TagLedger?

TagLedger is a self-hosted IT asset tracking system built for internet service providers (ISPs) and small hardware teams. It replaces spreadsheets and paper registers with a single source of truth:

- **Tag it** — generate scannable QR labels (`TLG:<ASSET_TAG>`) for laptops, routers, ONTs, switches, tools and bulk accessories.
- **Scan it** — use a phone camera, USB barcode wedge / laser scanner, or the built-in quick-tap simulator.
- **Move it** — every receipt (GRN), issue, return, transfer, repair and audit is written to an append-only movement ledger with printable handover slips.
- **Operate it** — manage CPE deployments, FTTH fiber GIS, NOC checks, RMA tickets, install kits and vendor quotes in one ISP Ops workspace.
- **Account for it** — run the shop counter POS, warranty checks in AD/BS dates, Udharo/EMI credit, cashbook, landed costs and VAT-ready valuation reports behind admin-only controls.

The whole stack runs locally: a **React 19 + Vite PWA** frontend talks to an **Express + SQLite (`node:sqlite`) API** with email/password auth and live updates over Server-Sent Events. No cloud account is required.

---

## Screenshots

### QR Scanner & single lookup

Scan a tag or tap a simulator preset to see the full asset card — serial, location, warranty, quantity — and log Receive / Issue / Return / Transfer / Repair / Audit movements.

<img src="docs/screenshots/scan-result-desktop.png" alt="QR scanner with scanned asset result" width="820" />

### Asset Ledger

Search, filter and manage every SKU with status, custodian, location, unit cost, low-stock alerts, warranty alerts and in-transit receipts.

<img src="docs/screenshots/assets-desktop.png" alt="Asset ledger table with filters and alerts" width="820" />

### Moves & audit trail

An append-only ledger of every logged event, with reference numbers, route, quantity, actor and printable slips.

<img src="docs/screenshots/movements-desktop.png" alt="Movements audit trail" width="820" />

### Thermal Label Studio

Print 50 × 30 mm thermal roll labels, 4 × 2 in shipping labels or A4 batch sheets in English or नेपाली, with scannable QR codes and configurable fields.

<img src="docs/screenshots/labels-studio.png" alt="Thermal label studio with scannable QR asset labels" width="820" />

### ISP Ops — FTTH GIS Map

Draw and inspect fiber plants on a Leaflet satellite/hybrid map: POPs, OLTs, FDC/FAT nodes, fiber cables, splice studio, layer toggles and KML/GeoJSON import & export.

<img src="docs/screenshots/isp-ftth-gis-map.png" alt="FTTH GIS map with fiber nodes and cables" width="820" />

### ISP Ops — NOC Tools

Optical power budget & attenuation calculator, ODF patch map, ONT signal, cut sheets, sub-contractors, SLA outages and IP/VLAN maps.

<img src="docs/screenshots/isp-noc-power-budget.png" alt="NOC tools optical power budget calculator" width="820" />

### Counter & finance

Split-payment POS (cash, eSewa/Khalti, bank transfer, Udharo/credit), warranties, AMC, trade-ins, cashbook, supplier prices and landed import costs.

<p align="center">
  <img src="docs/screenshots/counter-pos.png" alt="Counter POS with split payment" width="49%" />
  <img src="docs/screenshots/counter-warranty.png" alt="Warranty checker with AD/BS dates" width="49%" />
</p>

### Admin Portal

Admin-only valuation dashboard in NPR, category valuation, audit sweeps, shrinkage, dead stock, location thresholds, approvals, roles and enterprise tools.

<img src="docs/screenshots/admin-overview.png" alt="Admin portal overview with fleet valuation" width="820" />

### Mobile (PWA)

Installable on Android and iOS, with camera QR scanning and a thumb-zone bottom tab bar.

<p align="center">
  <img src="docs/screenshots/login-mobile.png" alt="TagLedger sign-in on mobile" width="24%" />
  <img src="docs/screenshots/scan-mobile.png" alt="QR scanner on mobile" width="24%" />
  <img src="docs/screenshots/assets-mobile.png" alt="Asset ledger on mobile" width="24%" />
  <img src="docs/screenshots/login-desktop.png" alt="TagLedger sign-in on desktop" width="24%" />
</p>

---

## Feature tour

### Scan & receive

- Camera QR scanning (jsQR) plus USB barcode wedge / laser input and a quick-tap simulator pad.
- **Single Lookup**, **Batch GRN** (bulk receiving) and **Batch Audit** (stock count sessions with expected vs. scanned discrepancies).
- Unknown QR codes open an onboarding form to register a new asset on the spot.
- Quick actions on a scanned asset: Receive, Issue, Return, Transfer, Repair, Audit OK.
- Staff can report discrepancies / request adjustments for admin approval.
- Printable handover / GRN slips.

### Assets & stock

- Asset ledger with search, status/category/location/stock filters, sorting and dense view.
- Alerts: **In Transit Receipts**, **Low Stock Alerts**, **Overdue Loaners**, **Warranty Alerts**.
- Bulk accessories with per-SKU quantity tracking and min/max thresholds.
- Tabs for **Ledger**, **Bins, FIFO & RFQ**, and **Control & Audits**.
- Custodians register, CSV import/export, and QR label shortcuts per row.
- Immutable movements: every stock change is logged with actor, reference number and timestamp.

### Thermal labels

- Label formats: **50 × 30 mm thermal roll**, **4 × 2 in shipping / asset**, **A4 / Letter sheet grid**.
- 1× / 2× / 4× copies, selectable fields (Manufacturer / Model, Serial / Lot, Assigned Location).
- **Asset Tags** and **Shelf / Site Signs**, bilingual **EN / नेपाली**.
- Live QR preview before printing. QR payload is `TLG:<ASSET_TAG>`.

### ISP Ops

| Module | Highlights |
|---|---|
| **Subscribers & CPE** | Deployed customer CPE & routers, recovered/refurbished queue, CPE lifecycle stages, device swaps, RMA ticket creation |
| **FTTH GIS Map** | Leaflet satellite/hybrid map, POP/OLT/FDC/FAT/JC nodes, backbone/feeder/distribution/drop cables, Splice Studio, KML & GeoJSON import/export, layer controls |
| **Network & Map** | OLT / PON port capacity map, GPS map, splice logs, outage impact, maintenance, technician settlements, loaners |
| **NOC Tools** | Optical power budget & attenuation calculator, ODF patch map, ONT signal, cut sheets, sub-contractors, SLA outages, IP / VLAN map |
| **Infra & Audit** | Pole leases, towers, UPS runtime, generator fuel checks, battery load tests, tower tightening, AC filter cleaning |
| **Fiber Drums** | Drum / cable roll tracking |
| **Install Kits** | One-tap bundles (FTTH kit, PC build, CCTV package) that deduct multiple SKUs atomically |
| **RMA** | Receive → Distributor → Repaired/Replaced → Returned workflow for faulty laptops, ONTs and routers |
| **Quotes & POs** | VAT-ready customer quotations and supplier purchase orders that convert into GRN stock-in |

### Counter & finance

- **POS & Tools** — split-payment counter POS (Cash, eSewa/Khalti, Bank QR/Transfer, Udharo/Credit), warranty QR, promo coupons, PC compatibility, layaway/hold, reprint copy.
- **Care & Queue** — customer claim queue, bulk warranty, 3-tier quotes, spec vault, loyalty and shifts.
- **Warranty Checker** — look up by serial, IMEI, MAC, GPON SN, tag or PPPoE ID, with AD/BS warranty dates and warranty card / SMS actions.
- **AMC, Trade-In, Udharo / EMI, Cashbook, Supplier Prices, Customs / Freight** — contracts, trade-in valuations, credit ledger, daily cashbook, supplier price lists and landed import costs.

### Admin Portal

- **Overview** — active landed value (NPR), tracked SKUs, pending approvals, attention-needed counters, valuation by category, recent audit sweeps, gross profit, cashbook & tech collections, shrinkage & scrap loss, dead stock (90+ days), per-location min/max thresholds, restock CSV and VAT report export.
- **Approvals** — review staff adjustment / discrepancy requests.
- **Locations** — warehouses, labs, closets, remote kits and field stock counts.
- **Roles** — owner / admin and staff presets: Storekeeper, Field Tech, Counter Sales, Accountant.
- **Enterprise** — owner digest, renewals, commissions, tax entities, backup & change diffs.
- **Finance & Gov** — petty cash, bandwidth costs, staff attendance, fiscal freeze, and staff/category limits.

### Platform

- **Live sync** over SSE — changes broadcast to every open session.
- **Offline queue** — movements queued in the field and replayed when back online.
- **PWA** — installable app with service worker, standalone display and app icons.
- **Command palette** (`⌘K` / `Ctrl+K`) and keyboard shortcuts.
- **Bilingual UI bits** — English / नेपाली in label studio and date handling (AD + BS).
- **Automatic HTTPS** for LAN/phone access once certificates exist.

---

## Tech stack

| Layer | Technology |
|---|---|
| Frontend | React 19, TypeScript, Vite 8, Tailwind CSS 4, lucide-react |
| Maps | Leaflet + Esri/OSM tiles; optional Google Maps (`@vis.gl/react-google-maps`) |
| QR | `qrcode` (generate), `jsqr` (camera scan) |
| Backend | Node.js 22.5+, Express 4 |
| Database | Built-in `node:sqlite` (`DatabaseSync`), WAL mode, file at `data/tagledger.db` |
| Realtime | Server-Sent Events (`/api/events`) |
| PWA | `vite-plugin-pwa` / Workbox |
| Auth | Email + password (scrypt hashes), bearer session tokens (30 days) |

---

## Getting started

### Prerequisites

- **Node.js 22.5+** (the server uses the built-in `node:sqlite` module).

### Run locally

```bash
npm install          # or: bun install
npm run dev:all      # SQLite API + Vite dev server together
```

- API: `http://localhost:4000` (HTTPS automatically when `data/certs/` exists)
- App: `http://localhost:3000` — or the next free port if 3000 is busy (Vite prints the URL)

Open the Vite URL and **create the first account** — the first registered user becomes the workspace admin.

The SQLite database is created automatically at `data/tagledger.db` (gitignored). To explore the app with demo content, open **Admin → Overview** on an empty database and click **Load Sample Inventory** (10 sample assets, 4 locations and initial movements). To back up your data, copy `data/tagledger.db`.

### Scripts

| Command | What it does |
|---|---|
| `npm run dev:all` | SQLite API + Vite dev server together (also refreshes the LAN HTTPS cert when IPs change) |
| `npm run server` | SQLite API only (port 4000) |
| `npm run dev` | Frontend only (expects the API on port 4000) |
| `npm run build && npm start` | Production build served by the API server |
| `npm run preview` | Preview the production build with Vite |
| `npm run cert` | Create HTTPS certificates in `data/certs/` for localhost + LAN IPs |
| `npm run lint` | TypeScript check (`tsc --noEmit`) |
| `npm run clean` | Remove `dist/` and `server.js` |

### Environment variables

No `.env` is required. Optional:

| Variable | Purpose |
|---|---|
| `PORT` | API server port (default `4000`) |
| `TAGLEDGER_DATA_DIR` | Directory for `tagledger.db` (default `./data`) |
| `TAGLEDGER_ERP_KEY` | API key required for ERP export / financial lookups (`X-Api-Key`) |
| `TAGLEDGER_ERP_WEBHOOK` | Webhook URL — POSTs asset create/update/delete events (3 retries) |
| `VITE_GOOGLE_MAPS_API_KEY` | Enables the Google map in Network Ops (optional) |
| `DISABLE_HMR` | Set to `true` to disable Vite HMR file watching |

---

## Mobile / PWA & HTTPS

Phones only allow **PWA install and camera access on HTTPS**. TagLedger serves HTTPS automatically once a certificate exists:

1. `npm run cert` — creates `data/certs/` covering `localhost`, your machine name and LAN IPs.
2. Restart with `npm run dev:all`.
3. On the phone open `https://<LAN-IP>:<vite-port>` (addresses are printed on startup).
4. Trust the certificate once:
   - **Android**: copy `data/certs/cert.crt` to the phone → Settings → Security → Encryption & credentials → Install a certificate → **CA certificate**.
   - **iPhone**: open the `.crt` profile → Settings → General → VPN & Device Management → install it → Settings → General → About → **Certificate Trust Settings** → enable full trust.
5. Install: Android Chrome ⋮ → **Install app**; iPhone Safari Share → **Add to Home Screen**.

Without HTTPS the app still opens on the phone, but camera scanning and the install button stay disabled (desktop `localhost` is exempt).

---

## Receiving workflow

1. **Entry** — In the **Scan** tab, scan a QR/tag (or type the tag). An unknown code opens the registration form (name, serial, MAC, GPON, cost, etc.).
2. **QR generate** — The tag payload is derived automatically as `TLG:<ASSET_TAG>` (assets can also be registered from **Assets**).
3. **Print & stick** — After saving, the GRN slip opens; click **Print QR Label** and the asset opens in **Labels** to print from a thermal printer.
4. **Track** — Later scans by camera, USB wedge or laser resolve to the same identity (asset tag, serial, MAC or GPON SN) and write to the same ledger.

### Stock audit from QR

**Scan → Batch Audit** → pick a location → scan each item → **Commit**. Every scan is written as an audit movement, and the session (expected / scanned / discrepancy) appears in the Admin Portal.

---

## ERP integration

Set `TAGLEDGER_ERP_KEY` in the server environment. The code can be a QR payload, asset tag, serial, MAC or GPON SN.

```http
GET /api/erp/lookup/TLG:IT-LPT-0041
X-Api-Key: <TAGLEDGER_ERP_KEY>
```

Response:

```json
{ "asset": {}, "financial": {}, "recentMovements": [], "fetchedAt": "..." }
```

- `financial` is returned only to requests with the ERP key (staff sessions receive `null`).
- A staff bearer token also works when no key is configured.
- CORS is open so browser-based ERP tools can call it directly.

### Full export

```http
GET /api/erp/export
X-Api-Key: <TAGLEDGER_ERP_KEY>
```

Returns all `assets`, `locations`, and (with the key) `financials` in one shot for initial import / reconciliation.

### Automatic webhook push

Set `TAGLEDGER_ERP_WEBHOOK=https://erp.example/api/tagledger` to receive a JSON POST whenever an asset is created, updated or deleted:

```json
{ "source": "tagledger", "type": "asset.created", "assetId": "...", "asset": {}, "sentAt": "..." }
```

`type` is one of `asset.created`, `asset.updated`, `asset.deleted`. Failed deliveries are retried 3 times.

---

## API overview

| Method | Endpoint | Notes |
|---|---|---|
| `GET` | `/api/health` | Server + database health |
| `POST` | `/api/auth/register` | `{email, password, displayName}` → creates account & session |
| `POST` | `/api/auth/login` | `{email, password}` → session token |
| `POST` | `/api/auth/logout` | Revokes bearer token |
| `GET` | `/api/auth/me` | Current user + role |
| `POST` | `/api/counters/:name` | Gapless document numbers (`RMA-2026-0001`, `INV-2026-0007`, …) |
| `GET` | `/api/events?token=…` | Server-Sent Events stream for live updates |
| `GET` | `/api/data/:collection` | List documents |
| `GET` | `/api/data/:collection/:id` | Read one document |
| `POST` | `/api/data/:collection` | Create document |
| `PATCH` | `/api/data/:collection/:id` | Merge patch |
| `DELETE` | `/api/data/:collection/:id` | Delete document |
| `POST` | `/api/batch` | Atomic batch of document operations |
| `GET` | `/api/erp/lookup/:code` | ERP asset lookup with optional financials |
| `GET` | `/api/erp/export` | Full asset / location / financial export |

---

## Architecture

```text
┌────────────────────────────────────────────────────────────┐
│  Browser / installed PWA (React 19 + Vite + Tailwind 4)    │
│                                                            │
│  Scan · Assets · Moves · Labels · ISP Ops · Counter · Admin│
│  Offline queue · Command palette · SSE client              │
└───────────────┬───────────────────────────────┬────────────┘
                │  HTTP  /api/*  (JSON)         │  SSE  /api/events
                ▼                               ▼
┌────────────────────────────────────────────────────────────┐
│  Express API server  (server/index.mjs)                    │
│  Session auth · role checks · doc store · batch · ERP API  │
└───────────────────────────────┬────────────────────────────┘
                                ▼
┌────────────────────────────────────────────────────────────┐
│  SQLite  data/tagledger.db  (node:sqlite, WAL)             │
│  documents(collection, id, data, updated_at)               │
│  auth_users · sessions · counters                          │
└────────────────────────────────────────────────────────────┘
```

### Data model notes

- All domain records live in a document-style `documents` table keyed by `(collection, id)` with JSON payloads and `updated_at`. Collections include `assets`, `asset_financials`, `movements`, `locations`, `users`, `admins`, `gis_nodes`, `gis_cables`, `gis_splices`, `adjustment_requests`, `audit_sessions`, `quotes`, `credit_ledger`, `cashbook_entries`, `tax_entities`, etc.
- `movements` are append-only — updates and deletes are rejected by the server.
- Live updates are broadcast to connected clients after writes and consumed by `onSnapshot`-style listeners on the frontend.

### Security model

- Every data request needs a valid session except public warranty reads.
- Roles come from the `admins` collection plus the bootstrapped owner email; passwords are stored as salted `scrypt` hashes.
- Admin-only collections (financials, quotes, credit ledger, cashbook entries, fiscal snapshots, petty cash, bandwidth costs, distributor credits, cashier shifts, vendor RFQs) are blocked for staff **on the server**, not just hidden in the UI.
- Staff can only edit their own profile, cannot change their email/uid, and cannot escalate their own role.
- Movement history is immutable; change diffs are admin-readable.
- See [`security_spec.md`](security_spec.md) for the full security specification inherited from the original Firebase rules design.

---

## Project structure

```text
├─ index.html
├─ package.json
├─ vite.config.ts              # Vite + React + Tailwind + PWA + HTTPS + /api proxy
├─ server/
│  └─ index.mjs                # Express + node:sqlite API, auth, SSE, ERP endpoints
├─ scripts/
│  ├─ dev.mjs                  # runs API + Vite together, refreshes LAN cert if needed
│  └─ make-cert.mjs            # self-signed HTTPS cert with localhost + LAN IPs
├─ src/
│  ├─ App.tsx                  # shell, tabs, command palette, modals, toasts
│  ├─ types.ts                 # domain models, labels, role presets
│  ├─ components/
│  │  ├─ AuthGate.tsx          # login / register screen
│  │  ├─ ScannerView.tsx       # camera/wedge/simulator scan, batch GRN & audit
│  │  ├─ AssetsView.tsx        # asset ledger, bins/FIFO, alerts, CSV
│  │  ├─ MovementsView.tsx     # append-only movement ledger
│  │  ├─ LabelsView.tsx        # thermal label studio
│  │  ├─ IspOpsView.tsx        # ISP operations workspace
│  │  ├─ FtthGisView.tsx       # Leaflet FTTH GIS & splice studio
│  │  ├─ NetworkOpsPanel.tsx   # OLT/PON, outages, settlements, loaners
│  │  ├─ NocToolsPanel.tsx     # power budget, ODF, ONT, cut sheets…
│  │  ├─ InfraFieldPanel.tsx   # poles, towers, UPS, maintenance
│  │  ├─ CounterFinanceView.tsx# POS, warranty, AMC, Udharo, cashbook…
│  │  ├─ AdminPortalView.tsx   # valuation, approvals, locations, roles
│  │  ├─ EnterpriseAdminPanel.tsx / FinanceGovPanel.tsx
│  │  ├─ SlipModal.tsx         # printable GRN / handover slips
│  │  ├─ OfflineQueueDrawer.tsx
│  │  └─ …                     # Warehouse, ShopPos, Care, CommandPalette, UI
│  ├─ contexts/AuthContext.tsx
│  ├─ hooks/                   # useOfflineQueue, useBarcodeWedge, usePWAInstall…
│  └─ lib/                     # localdb, localAuth, inventoryService, gisService,
│                              # batch4Service, bsDate, format, seedData, comms
├─ public/                     # PWA icons
├─ docs/screenshots/           # README screenshots
├─ data/                       # SQLite DB + HTTPS certs (gitignored)
└─ dist/                       # production build (gitignored)
```

---

## नेपालीमा छिटो जानकारी

- **सुरु गर्न**: `npm install` → `npm run dev:all` → Vite ले देखाएको URL खोल्नुहोस् → पहिलो account बनाउनुहोस् (त्यही admin बन्छ)।
- **सामान आएपछि**: Scan ट्याबमा QR/tag scan गर्नुहोस् → नचिनेको code भए registration form खुल्छ → Save गरेपछि GRN slip → **Print QR Label** → Labels बाट thermal printer मा छाप्नुहोस्।
- **पछि track गर्न**: त्यही QR camera / USB wedge / laser बाट scan गर्दा asset tag, serial, MAC वा GPON SN कुनैले पनि चिन्छ र issue, return, transfer, audit सबै त्यही identity मा लेखिन्छ।
- **Batch Audit**: Scan → Batch Audit → location छान्नुहोस् → QR scan गर्दै जानुहोस् → Commit। Audit session Admin Portal मा expected / scanned / discrepancy सहित देखिन्छ।
- **ERP**: `TAGLEDGER_ERP_KEY` सेट गरेपछि `GET /api/erp/lookup/TLG:<TAG>` र `GET /api/erp/export` चल्छ; `TAGLEDGER_ERP_WEBHOOK` सेट गरेपछि asset परिवर्तन हुँदा webhook push हुन्छ।
- **Backup**: `data/tagledger.db` फाइल कपी गर्नुहोस्।

---

<div align="center">
<sub>Built for ISPs and hardware teams in Nepal — self-hosted, offline-friendly, QR-first.</sub>
</div>
