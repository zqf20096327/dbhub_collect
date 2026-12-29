# LedgerSheet — Retail Shop Excel ERP

An Excel-style ERP for retail shops: live editable inventory, sales invoices, purchase orders, expenses, customer/supplier ledgers, a formula bar, and real `.xlsx` import/export.

Data is stored locally in **SQLite** — no cloud account or Firebase project required. Phase 1 Nepal compliance (BS dates, PAN/VAT settings, fiscal-year numbering, Tax Invoice v2), Phase 2 double-entry accounting (journal, ledgers, trial balance, P&L, balance sheet, aging, stock valuation), Phase 3 VAT/TDS (inclusive/exclusive tax math, registers, VAT worksheet, credit/debit notes, TDS withholding/config and tax deposits), Phase 4 online storefront + orders (public `/shop?shop=<slug>` catalog and COD checkout; confirming an order creates the sale, deducts stock and posts accounting), Phase 5 POS + barcode/camera scan, staff roles (Owner/Manager/Cashier + manager PIN), SaaS trial/subscription locking, inventory batches & alerts, daily automatic DB backups, product photos (auto-resized thumbnails) + printable QR labels, estimates, party payments & named money accounts (Cash/Bank/eSewa/Khalti/Fonepay), price tiers (Retail/Wholesale/MRP), sales returns, party ledger with WhatsApp reminders, a Reports section (P&L, Udhaaro aging, item-wise profit, low-stock reorder, VAT/TDS), and a visual storefront builder (blocks, themes, draft → publish) are built in; see [docs/nepal-compliance-plan.md](docs/nepal-compliance-plan.md) for the roadmap and [docs/saas-deployment.md](docs/saas-deployment.md) for hosting.

## Screenshots

| Login | Dashboard |
| --- | --- |
| ![Login](docs/screenshots/login.png) | ![Dashboard](docs/screenshots/dashboard.png) |

| Quick POS | Inventory (photos, QR labels, batches) |
| --- | --- |
| ![POS](docs/screenshots/pos.png) | ![Inventory](docs/screenshots/inventory.png) |

| Reports | Accounting (double-entry) |
| --- | --- |
| ![Reports](docs/screenshots/reports.png) | ![Accounting](docs/screenshots/accounting.png) |

| Public web shop |
| --- |
| ![Web shop](docs/screenshots/storefront.png) |

## Tech stack

| Layer | Tech |
| --- | --- |
| Frontend | React 19, TypeScript, Vite 8, Tailwind CSS v4, lucide-react, recharts, SheetJS (`xlsx`) |
| Backend | Express 4 + Node's built-in `node:sqlite` (`server/`) |
| Auth | Local username + password accounts; scrypt password hashes, SQLite-backed sessions in an `httpOnly` cookie |
| Database | SQLite file at `data/ledgersheet.db` (WAL mode) |

## Requirements

- **Node.js 22.5 or newer** (uses the built-in `node:sqlite` module; developed on Node 26)
- Bun is optional but recommended for installing dependencies (`bun.lock` is the source of truth)

## Run locally

```bash
bun install          # or: npm install --legacy-peer-deps
bun run dev          # starts API server (port 8787) + Vite dev server (port 3003)
```

Open <http://localhost:3003/>. On first visit, click **Create shop account** to register a local username and password.

`bun run dev` runs two processes:
- **API** — `node --watch server/index.ts` on <http://127.0.0.1:8787>
- **Web** — Vite on port 3003; `/api/*` requests are proxied to the API server

## Scripts

| Script | What it does |
| --- | --- |
| `bun run dev` | Start API + Vite dev server together |
| `bun run dev:server` | Start only the API server (auto-restarts on changes) |
| `bun run dev:web` | Start only the Vite dev server |
| `bun run start` | Production mode: Express serves `dist/` and the API on port 8787 |
| `bun run build` | Build the frontend into `dist/` |
| `bun run test:api` | End-to-end API smoke test (temp DB, 1002 assertions incl. accounting, VAT/TDS, storefront, staff-role, POS, SaaS-subscription, inventory-batch, daily-backup, product-photo, coupon/tracking/frontpage, estimate/money-account/price-tier, reports, web-shop Phase A and builder draft/publish acceptance invariants) |
| `bun run test:dates` | AD↔BS conversion, fiscal-year and amount-in-words checks (5156 assertions) |
| `bun run lint` | TypeScript typecheck (`tsc --noEmit`) |

## Configuration

Copy `.env.example` to `.env` if you want to override defaults:

| Variable | Default | Purpose |
| --- | --- | --- |
| `API_PORT` | `8787` | Port for the Express API (Vite's `/api` proxy reads the same variable) |
| `HOST` | `127.0.0.1` | Interface the API binds to |
| `LEDGERSHEET_DB` | `data/ledgersheet.db` | SQLite database file path (`:memory:` supported for tests) |

## Production

```bash
bun run build
bun run start        # http://localhost:8787 serves the app + API
```

## Data & backup

- Everything lives in **`data/ledgersheet.db`** (plus `-wal`/`-shm` files while running). Copy that file to back up; delete it to reset.
- Each account is isolated: every row carries `owner_id` and all queries are scoped to the signed-in user.
- Stock movements are transactional: recording a sale deducts stock, voiding a sale restocks it, receiving a purchase order adds stock and updates cost price. Voided sales and cancelled purchase orders are locked from further status changes.
- Accounting entries post in the same DB transaction as the document that triggers them, so the ledgers can never drift from the workbook sheets.

## Nepal compliance (Phase 1)

- **Dates** — AD dates (`YYYY-MM-DD`) are stored canonically; the BS date (`YYYY-MM-DD` in Bikram Sambat) is derived on every sale, purchase and expense and shown on bills. The fiscal year runs from Shrawan 1 to the end of Asar.
- **Numbering** — invoices and purchase orders left blank are auto-numbered `<prefix>-<FY start BS>-0001` (e.g. `INV-2083-0001`, `PO-2083-0001`) from a gap-free per-shop, per-fiscal-year sequence. Manually typed numbers are preserved and do not consume the sequence; deleting a document never reuses a number.
- **Shop settings** — PAN (optional, 9 digits), VAT-registered toggle, shop address, default VAT rate (13%), VAT return frequency (monthly/quarterly), MRP VAT-inclusive pricing toggle and invoice prefix.
- **Products** — tax treatment (`taxable`, `zero_rated`, `exempt`) and an optional per-product VAT rate override.
- **Parties** — customers and suppliers carry PAN, address and VAT-registration status.
- **Sales** — buyer PAN/address are captured per invoice (prefilled from the selected customer); VAT is computed from the product's treatment and rate, with inclusive-pricing extraction when MRP-inclusive mode is on.
- **Tax Invoice v2** — A4 and 58/80 mm thermal layouts show the shop PAN/VAT, AD + BS dates, buyer PAN/address, taxable value, VAT, amount in words and the "Original for Buyer" copy mark. Bill Designer adds toggles for BS date, buyer PAN and amount in words.

## Double-entry accounting (Phase 2)

Open the **Accounting** sheet in the workbook; it includes financial statements and the core books plus Phase 3 tax views: Sales Register, Purchase Register, VAT Return, Credit/Debit Notes, TDS Register and Tax Config. Period/as-of filters, CSV/Excel export and print headers remain available across the accounting workspace.

- **Chart of accounts** — 34 system accounts are seeded per shop (`1000` Cash, `1100` AR, `1200` Inventory, `1300` Input VAT, `2000` AP, `2100` Output VAT, `3000` Capital, `4000` Sales, `5000` COGS, expense accounts `6000–6080`, etc.).
- **Automatic posting** — sales, received purchase orders, expenses, opening stock and stock adjustments post balanced journal vouchers inside the same transaction as the document. Sales split output VAT (`2100`), route by product tax treatment (`4000` taxable / `4010` zero-rated / `4020` exempt), and post COGS from the weighted-average stock ledger. Only `Received` purchases affect inventory and AP.
- **Manual journals** — Journal → **New Journal Entry** posts a manual voucher (must balance, ≥2 lines); vouchers are numbered `JV-<FY>-0001`.
- **Receipts & supplier payments** — in AR / AP Aging, click **Receive** on a customer invoice or **Pay** on a received supplier bill to record a full or partial settlement (Cash / Card / Bank Transfer / Digital Wallet). This updates the invoice `paidAmount` / `dueAmount` and status, and posts the matching journal entry. Overpayments and settlements on voided/unpaid-document states are rejected.
- **Voids, reclassifications & deletes** — voiding a sale or cancelling/reverting a received purchase posts a reversal voucher at the original document date (and returns stock via the stock ledger); voiding a sale returns the trial balance and P&L to their prior state. Non-void status changes reverse and repost the document’s entries. Deleting a document purges its journal, stock moves and receipts.
- **Stock valuation** — weighted-average cost maintained in `stock_moves` (the schema keeps FIFO layers feasible later). The Inventory GL balance always equals the stock ledger value; product master quantity can differ after legacy deletes (deleting a sale/purchase keeps product stock unchanged), and Stock Valuation highlights those rows.
- **Existing data** — the first time a pre-Phase-2 shop signs in, LedgerSheet lazily seeds its COA and reconstructs opening stock plus entries for its existing sales, received purchases and expenses (once per shop, tracked in `ledger_state`).
- **Invariants checked by the API tests** — trial balance debits = credits after every operation; Inventory GL = Σ `stock_moves`; AR = unpaid sales; AP = unpaid received purchases; balance sheet balances; a void restores the prior trial balance/P&L; shops stay isolated per user.

VAT return worksheets, TDS, period close/reminders and CBMS/e-billing belong to Phases 3–5 (see the plan).

## Project structure

```text
server/
  index.ts       API entry point (listen, graceful shutdown)
  app.ts         Express app: auth + REST routes + static hosting
  auth.ts        scrypt hashing, sessions, cookie + requireAuth middleware
  erpRepo.ts     SQLite queries, validation/sanitization, stock transactions, imports, seed
  accountingRepo.ts    double-entry engine: COA seed, posting hooks, stock moves, receipts, journal, backfill
  accountingReports.ts trial balance, P&L, balance sheet, ledger, cash book, aging, stock valuation, summary
  db.ts          SQLite connection + schema + migrations
  errors.ts      HttpError
src/
  lib/api.ts     fetch helper + auth client
  lib/erpService.ts  typed client for the REST API (incl. accounting reports & settlements)
  lib/accountingExport.ts sheet export builder for accounting reports
  types/accounting.ts shared accounting/report types
  components/AuthGate.tsx  sign-in / create-account screen
  components/AccountingSheet.tsx + components/accounting/  Accounting sheet tabs, modals, loaders
  ...            workbook sheets, formulas, .xlsx import/export
scripts/
  dev.mjs        runs API + Vite together
  smoke-api.ts   end-to-end API test
  test-dates.ts  AD↔BS, fiscal-year and amount-in-words checks
legacy-firebase/  archived original Firebase Auth/Firestore files (unused, excluded from build/typecheck)
```

## API overview

All `/api/*` routes except `/api/health` and `/api/auth/*` require a signed-in session.

| Method | Route | Purpose |
| --- | --- | --- |
| `POST` | `/api/auth/register` | `{ username, password, shopName? }` → creates account + shop, sets session cookie |
| `POST` | `/api/auth/login` | `{ username, password }` |
| `POST` | `/api/auth/logout` | Destroys session |
| `GET` | `/api/auth/me` | Current user |
| `GET` / `PUT` | `/api/profile` | Shop profile & compliance settings (`shopName`, `pan`, `vatRegistered`, `address`, `taxRate`, `vatReturnFrequency`, `priceIncludesVat`, `invoicePrefix`); `PUT` accepts partial updates |
| `GET` | `/api/workbook` | Products, sales, purchases, expenses, customers, suppliers, scratch cells |
| `GET` / `PUT` | `/api/bill-template` | Bill designer template |
| `POST` / `PATCH` / `DELETE` | `/api/products[/:id]`, `/api/expenses[/:id]`, `/api/customers[/:id]`, `/api/suppliers[/:id]` | CRUD |
| `POST` / `DELETE` | `/api/sales`, `/api/sales/:id` | Create / delete sale (create deducts stock atomically) |
| `PATCH` | `/api/sales/:id/status` | `{ status, paymentMethod }` (voiding restocks) |
| `POST` / `DELETE` | `/api/purchases`, `/api/purchases/:id` | Create / delete purchase order |
| `PATCH` | `/api/purchases/:id/status` | `{ status, paymentStatus }` (Received adds stock) |
| `PUT` | `/api/scratch-cells/:cellKey` | Save/clear a formula cell |
| `POST` | `/api/import/products`, `/api/import/sales`, `/api/import/expenses` | Batch import `{ rows: [...] }` |
| `POST` | `/api/seed-sample` | Load the 10-record demo dataset (also (re)builds its accounting entries) |
| `GET` | `/api/accounting/summary` | Overview: accounts, TB, P&L, BS, inventory/AR/AP GL-vs-document checks (`from`, `to`, `asOf`) |
| `GET` | `/api/accounting/accounts` | Chart of accounts with debit/credit totals and balances (`asOf`) |
| `GET` | `/api/accounting/trial-balance` | Trial balance rows + balanced flag (`asOf`) |
| `GET` | `/api/accounting/profit-loss` | Income, COGS, gross profit, operating expenses, net profit (`from`, `to`) |
| `GET` | `/api/accounting/balance-sheet` | Assets / liabilities / equity incl. unclosed current earnings (`asOf`) |
| `GET` | `/api/accounting/journal`, `/api/accounting/journal/:id` | Journal vouchers with lines (`from`, `to`, `accountId`, `sourceType`, `limit`) |
| `POST` | `/api/accounting/journal` | Manual journal voucher `{ date, narration?, lines: [{ accountId, debit?, credit?, narration? }] }` |
| `GET` | `/api/accounting/ledger/:accountId` | Account ledger with opening/closing balance (`from`, `to`) |
| `GET` | `/api/accounting/cash-book` | Cash/bank book (`accountId` optional, defaults to Cash; `from`, `to`) |
| `GET` | `/api/accounting/aging` | AR/AP aging buckets (`partyType=customer\|supplier`, `asOf`) |
| `GET` | `/api/accounting/stock-valuation` | Weighted-average stock valuation and GL-vs-stock-ledger check (`asOf`) |
| `POST` | `/api/accounting/receipts` | Customer receipt `{ saleId, amount, mode, date, reference? }` |
| `POST` | `/api/accounting/supplier-payments` | Supplier payment `{ purchaseId, amount, mode, date, reference? }` |

Invalid `from`, `to` or `asOf` dates on accounting report endpoints return `400`.
