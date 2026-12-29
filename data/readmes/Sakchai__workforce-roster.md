<div align="center">

# Workforce Roster — Nurse Scheduling Problem (NSP) Platform

**Automated Hospital Ward Shift Scheduling powered by Google OR-Tools CP-SAT, .NET 10, PostgreSQL 17 & Next.js 16**

[![.NET 10](https://img.shields.io/badge/.NET-10.0-512BD4?style=for-the-badge&logo=dotnet&logoColor=white)](https://dotnet.microsoft.com/)
[![Next.js 16](https://img.shields.io/badge/Next.js-16.5-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)](https://nextjs.org/)
[![React 19](https://img.shields.io/badge/React-19-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://react.dev/)
[![PostgreSQL 17](https://img.shields.io/badge/PostgreSQL-17-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Google OR-Tools](https://img.shields.io/badge/OR--Tools-CP--SAT-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://developers.google.com/optimization)
[![Docker Compose](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://docs.docker.com/compose/)

[Screenshots](#screenshots--ui-tour) • [Key Features](#key-features) • [Architecture](#architecture) • [Scheduling Rules](#scheduling-model--domain-rules) • [Quick Start](#quick-start-docker-desktop) • [API Reference](#api-overview-apiv1) • [Support](#support-the-project)

<br />

<img src="docs/assets/social-preview.jpg" alt="Workforce Roster — Automated Nurse Scheduling Platform" width="100%" />

</div>

---

## Overview

**Workforce Roster** is a full-stack hospital nurse scheduling and workforce management platform designed to solve the **Nurse Scheduling Problem (NSP)** in real-world ward operations.

It combines an asynchronous **Google OR-Tools CP-SAT** constraint optimization engine with a modern **Next.js 16** App Router UI, enforcing exact shift staffing (**8 RN + 2 NA per shift**), 4-tier RN experience skill-mix (**10+y Shift Lead** coverage), **cross-month turnaround continuity** (e.g., `31 Jan → 1 Feb`), leave & same-role swap workflows, audited Admin overrules, staff CRUD management, and formatted Excel (`.xlsx`) exports.

---

## Screenshots & UI Tour

### 1. Ward Scheduling Dashboard
Monitor ward staffing targets, active monthly roster periods, and pending leave requests at a glance.

<img src="docs/screenshots/01-dashboard.png" alt="Ward Scheduling Dashboard" width="100%" />

### 2. Interactive Roster Matrix & CP-SAT Coverage Footer
Color-coded `DAY` / `EVE` / `NGT` shifts, `★` Shift Lead indicators, `🔒` Admin-locked cells, `LV` approved leaves, Year/Month combo boxes, **Clear & Auto-Schedule** confirmation dialog, Excel (`.xlsx`) export, and live `Lead / RN / NA` coverage counters.

<img src="docs/screenshots/02-roster-matrix.png" alt="Interactive Roster Matrix" width="100%" />

### 3. Manage Nurses & Capacity Planning

<table>
  <tr>
    <td width="50%" valign="top">
      <strong>Manage Nurses (Search, Filter, Sort, Paging &amp; HireDate Experience)</strong><br /><br />
      <img src="docs/screenshots/04-manage-nurses.png" alt="Manage Nurses" width="100%" />
      <br /><sub>Auto-calculates Years of Experience and Experience Tier directly from each nurse's Hire Date, with safe soft-delete protection.</sub>
    </td>
    <td width="50%" valign="top">
      <strong>Ward Headcount Capacity Calculator</strong><br /><br />
      <img src="docs/screenshots/03-capacity-calculator.png" alt="Ward Headcount Capacity Calculator" width="100%" />
      <br /><sub>Pre-scheduling capacity check comparing active staff against minimum and leave-buffered headcount targets.</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong>Leave Management</strong><br /><br />
      <img src="docs/screenshots/05-leave-management.png" alt="Leave Management" width="100%" />
      <br /><sub>Supports Sick, Personal, Vacation, Maternity &amp; Emergency leaves. Approved leaves are hard constraints (<code>assigned == 0</code>) in CP-SAT.</sub>
    </td>
    <td width="50%" valign="top">
      <strong>Same-Role Shift Swaps &amp; Admin Force Overrule</strong><br /><br />
      <img src="docs/screenshots/06-shift-swaps.png" alt="Same-Role Shift Swaps" width="100%" />
      <br /><sub>Strict same-role filtering, turnaround &amp; Shift Lead validation warnings, and audited Admin Force Overrule with Yes/No confirmation.</sub>
    </td>
  </tr>
</table>

---

## Key Features

| Module | Capabilities |
| :--- | :--- |
| **CP-SAT Auto-Scheduler** | Async `Channel<Guid>` + `BackgroundService` (`IServiceScopeFactory`); exact **8 RN + 2 NA** per shift; RN 4-tier skill-mix (**≥1 `10+y` Shift Lead `★`**); cross-month boundary turnaround rules (`31 Jan → 1 Feb`); balanced per-nurse `DAY`/`EVE`/`NGT`; structured `INFEASIBLE` deficit reports. |
| **Roster Matrix** | Year & Month combo boxes (`✓` indicator only when `assignmentCount > 0`), view saved plans or create new periods, Yes/No confirmation before **Clear & Auto-Schedule**, optimistic concurrency (`xmin` → HTTP `409`), and 2-sheet `.xlsx` export via `ClosedXML`. |
| **Manage Nurses** | Debounced search, Department / Role / Experience Tier filters, sortable columns, server-side pagination, Add/Edit modal with live `HireDate` experience preview, and Yes/No Delete confirmation (soft-delete when history exists). |
| **Capacity Calculator** | Admin-only 3-shift / 2-shift headcount calculator with interactive leave buffer `%` slider and deficit alerts. |
| **Leaves & Shift Swaps** | 5 leave types with Admin Approve/Reject Yes/No dialogs; same-role swap selector (`RN ↔ RN`, `NA ↔ NA`), `SHIFT_LEAD_MISSING` & cross-month `TURNAROUND_VIOLATION` checks, and audited Admin `ForceOverrule`. |
| **Enterprise Security** | Dual-layer `[ApiVersion("1.0")]` + `[ApiKey]` (`x-functions-key` constant-time validation + 14-day expiry warnings) + HS256 JWT (`HttpOnly` cookie), server-only Next.js Server Actions, and OSV.dev CVE scanner (`0` CVEs). |

---

## Architecture

```mermaid
flowchart LR
    Browser["Browser (Next.js 16 Client UI)"] -->|"Server Actions"| Actions["Next.js Server Actions\nsrc/actions/*.actions.ts"]
    Browser -->|"GET /api/rosters/:id/export"| ExportRoute["Next.js Route Handler\n(Streams .xlsx)"]
    Actions -->|"HTTP /api/v1/*\nx-functions-key + Bearer JWT"| API[".NET 10 Web API\nApiVersion + ApiKeyFilter + JWT"]
    ExportRoute -->|"HTTP /api/v1/rosters/:id/export"| API
    API -->|"EF Core Npgsql\n(snake_case, xmin, jsonb)"| PG[("PostgreSQL 17")]
    API -->|"Channel<Guid>"| Worker["RosterSolverBackgroundService\n(IServiceScopeFactory)"]
    Worker -->|"CP-SAT Model"| Solver["Google OR-Tools\nConstraint Solver"]
    Worker -->|"Transactional Save"| PG
```

---

## Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Backend API** | C# `.NET 10.0`, ASP.NET Core Controllers, `Asp.Versioning.Mvc`, `Microsoft.AspNetCore.Authentication.JwtBearer`, `ClosedXML` |
| **Optimization** | `Google.OrTools` (CP-SAT `9.15+`) running asynchronously via `BackgroundService` |
| **Database** | PostgreSQL `17`, EF Core Code-First (`Npgsql.EntityFrameworkCore.PostgreSQL`, `EFCore.NamingConventions`), `xmin` optimistic concurrency, `jsonb` rule sets |
| **Frontend** | Next.js `16.5` (App Router, `output: "standalone"`), React `19`, TypeScript `5`, Tailwind CSS `4` |
| **Security** | `x-functions-key` API Key filter (`FixedTimeEquals`) + HS256 JWT (`HttpOnly` cookie) + OSV.dev CVE scanner (`scripts/scan-cve.mjs`) |
| **Containerization** | Multi-stage Dockerfiles (`.NET 10` Debian glibc for OR-Tools + `Node 22` slim) orchestrated via `docker-compose.yml` |

---

## Scheduling Model & Domain Rules

| Role / Group | Shift Hours / Eligibility | Requirement per Shift |
| :--- | :--- | :--- |
| **Head Nurse (`HN01`)** | Management & Roster Admin only (**Mon–Fri**, Sat–Sun off; `IsShiftEligible = false`) | `0` shift slots (`1` Admin) |
| **Registered Nurse (`RN`)** | `DAY` (`07:00–15:00`), `EVE` (`15:00–23:00`), `NGT` (`23:00–07:00`) | **Exact `8` per shift** (`≥1` `10+y` Shift Lead `★`, `≥1` `5–10y`, `≤3` `0–2y`) |
| **Nursing Assistant (`NA`)** | `DAY` (`07:00–15:00`), `EVE` (`15:00–23:00`), `NGT` (`23:00–07:00`) | **Exact `2` per shift** |

- **Allowed Consecutive-Day Transitions**: `DAY → NGT`, `DAY → DAY`, `EVE → DAY`, `NGT → EVE`.
- **Forbidden Transitions** *(overridable by `HeadNurseAdmin` with an audited `OverruleReason`)*: `NGT → DAY`, `DAY → EVE`, `EVE → EVE`, `EVE → NGT`, `NGT → NGT`.
- **Cross-Month Continuity**: Boundary shifts from `StartDate - 1` and `EndDate + 1` are loaded across periods so month transitions (`31 Jan → 1 Feb`) strictly obey turnaround rules.

---

## Quick Start (Docker Desktop)

### Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (with Docker Compose v2)

### 1. Configure Environment Variables
```bash
cp .env.example .env
```
Update `WORKFORCE_API_KEY` and `JWT_SECRET_KEY` (minimum 32 characters) in `.env` with strong random values.

### 2. Build & Launch All Services
```bash
docker compose up --build -d
```

Services available once healthy:
- **Frontend (Next.js 16)**: `http://localhost:3000`
- **Backend API (.NET 10)**: `http://localhost:5175` (Healthcheck: `http://localhost:5175/healthz`)
- **PostgreSQL 17**: `localhost:5432`

### 3. Sign In with Seeded Demo Accounts
On first boot, `DbSeeder` seeds 35 staff (`1 HeadNurse`, `27 RN` across 4 experience tiers, `7 NA`), shift types, and an upcoming monthly roster period. Default password for all seeded accounts is **`Password123!`**:

| Role | Email | Access Level |
| :--- | :--- | :--- |
| **Head Nurse (Admin)** | `hn01@hospital.local` | Full access (Capacity, Manage Nurses, Auto-Schedule, Leave Approval, Force Overrule) |
| **Registered Nurse (10+y Lead)** | `rn01@hospital.local` | Roster view, Excel export, Leave submission, Same-role swaps |
| **Nursing Assistant** | `na01@hospital.local` | Roster view, Excel export, Leave submission, Same-role swaps |

---

## Local Development (Without Docker)

### Prerequisites
- [.NET 10 SDK](https://dotnet.microsoft.com/download)
- [Node.js 20+](https://nodejs.org/)
- PostgreSQL 17 running locally (`workforce_roster` database)

```bash
# 1. Start Backend (http://localhost:5175)
cd backend/WorkforceRoster.Api
dotnet restore && dotnet run

# 2. Start Frontend (http://localhost:3000)
# Create frontend/workforce-roster-web/.env.local with API_BASE_URL and WORKFORCE_API_KEY
cd frontend/workforce-roster-web
npm install && npm run dev
```

---

## API Overview (`/api/v1`)

All endpoints require the `x-functions-key` header (except `/healthz`), and all endpoints except `/auth/login` require `Authorization: Bearer <jwt>`.

| Method | Endpoint | Access | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/healthz` | Public | Container liveness/readiness healthcheck |
| `POST` | `/api/v1/auth/login` | API Key | Authenticate and issue HS256 JWT |
| `GET` | `/api/v1/auth/me` | Authenticated | Get current signed-in nurse profile |
| `GET` | `/api/v1/capacity` | Admin | Calculate ward headcount capacity with leave buffer % |
| `GET` | `/api/v1/nurses/search` | Authenticated | Search, filter, sort, and paginate nurses |
| `POST` / `PUT` / `DELETE` | `/api/v1/nurses` | Admin | Create, update, or soft/hard delete nurses |
| `GET` / `POST` | `/api/v1/rosters` | Auth / Admin | List or create monthly roster periods |
| `POST` | `/api/v1/rosters/ensure` | Admin | Get existing period or create a new `(year, month)` period |
| `GET` | `/api/v1/rosters/{periodId}` | Authenticated | Fetch full roster matrix, leaves, and coverage |
| `PUT` / `DELETE` | `/api/v1/rosters/{periodId}/assignments` | Admin | Edit/lock/overrule a cell (`xmin` concurrency) or clear period |
| `GET` | `/api/v1/rosters/{periodId}/export` | Authenticated | Download formatted 2-sheet `.xlsx` roster workbook |
| `POST` | `/api/v1/solver/periods/{periodId}/run` | Admin | Enqueue async OR-Tools CP-SAT scheduling job |
| `GET` | `/api/v1/solver/jobs/{jobId}` | Authenticated | Poll solver job status & infeasibility deficit report |
| `GET` / `POST` / `PATCH` | `/api/v1/leaves` | Auth / Admin | List, submit, and approve/reject leave requests |
| `GET` / `POST` | `/api/v1/swaps` | Authenticated | List and execute same-role swaps (with optional Admin overrule) |

---

## Repository Structure

```text
workforce-roster/
├── docs/screenshots/                # UI screenshots embedded in README.md
├── docker-compose.yml               # Full Docker Desktop stack (postgres + backend + frontend)
├── .env.example                     # Environment variable template
├── AGENT.md                         # Project domain & engineering guidelines
├── .agent/skills/                   # Domain skills (nsp-backend, nsp-solver, nsp-frontend)
├── backend/WorkforceRoster.Api/
│   ├── Authorization/               # ApiKeyFilter, ApiKeySettings, JwtTokenService
│   ├── Controllers/                 # Versioned REST controllers (/api/v1/*)
│   ├── Data/                        # NspDbContext (snake_case, xmin, jsonb) & DbSeeder
│   ├── Domain/                      # Entities, Enums, SchedulingRuleSet, ExperienceCalculator
│   ├── DTOs/                        # Request/response records
│   ├── Services/                    # Nurse, Capacity, Roster, ExcelExport, Leave, Swap services
│   ├── Solver/                      # OR-Tools CP-SAT engine, Channel queue & BackgroundService
│   └── Dockerfile                   # Multi-stage .NET 10 Debian glibc image
└── frontend/workforce-roster-web/
    ├── scripts/scan-cve.mjs         # OSV.dev dependency vulnerability scanner
    ├── src/actions/                 # 'use server' Server Actions (auth, nurse, roster, leave, swap, solver)
    ├── src/app/                     # Next.js 16 App Router pages & /api/rosters/[periodId]/export
    ├── src/components/              # Interactive UI (RosterMatrix, ManageNurses, ConfirmDialog, etc.)
    ├── src/lib/api.ts               # Server-only API fetch helper
    ├── src/types/roster.ts          # Shared TypeScript DTOs
    └── Dockerfile                   # Multi-stage Node 22 standalone Next.js image
```

---

## Verification & Security Checks

```bash
# Backend build
dotnet build backend/WorkforceRoster.Api/WorkforceRoster.Api.csproj

# Frontend lint, production build, and OSV.dev CVE scan
npm --prefix frontend/workforce-roster-web run lint
npm --prefix frontend/workforce-roster-web run build
npm --prefix frontend/workforce-roster-web run scan:cve
```

---

## Support the Project

If **Workforce Roster** helps your team or saves you scheduling time, consider supporting ongoing development — or simply give this repository a ⭐!

<table>
  <tr>
    <td width="50%" align="center" valign="top">
      <strong>Global — GitHub Sponsors</strong><br /><br />
      <a href="https://github.com/sponsors/sakchai">
        <img src="https://img.shields.io/badge/Sponsor%20on%20GitHub-EA4AAA?style=for-the-badge&logo=github-sponsors&logoColor=white" alt="Sponsor on GitHub" />
      </a>
      <br /><br />
      <sub>Support monthly or one-time directly through GitHub Sponsors.</sub>
    </td>
    <td width="50%" align="center" valign="top">
      <strong>Thailand — PromptPay QR</strong><br /><br />
      <img src="docs/assets/promptpay-qr.jpg" alt="PromptPay QR Code" width="220" />
      <br />
      <sub>Scan with any Thai banking app (Accepts all banks).</sub>
    </td>
  </tr>
</table>

---

## License

This project is available under the [MIT License](https://opensource.org/licenses/MIT).
