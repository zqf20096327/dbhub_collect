# SONIA SPECIALIST — Living Strategy Tree & Strategy Intelligence

An interactive, full-stack botanical strategy experience built for the **i-SmokeStack Developer Challenge**, pairing an uncluttered dark-evergreen **Living Strategy Tree** (`/`) with a private **Strategy Intelligence Dashboard** (`/admin`), real-time engagement telemetry, **Groq AI** strategy guidance, and **TiDB Cloud MySQL** persistence.

> *"See the unseen. Connect the dots. Make things simpler."*

---

## Core Architecture

```
Public Experience (/)                  API Layer (Next.js App Router)             Data & AI
──────────────────────                 ──────────────────────────────             ─────────
LivingStrategyHome                     GET  /api/portfolio                 ──▶    TiDB Cloud MySQL
  ├─ Sculpted Tree & Sap-Pulse         POST /api/track                     ──▶    (10 relational tables)
  ├─ Leaf Workspaces (White UI)        POST /api/diagnostics               ──▶    + Local dev fallback
  ├─ Ask Sonia's Strategy Tree         POST /api/ai/ask                    ──▶    Groq API (JSON mode)
  └─ Connect & Lead Qualification      POST /api/contact                   ──▶    Rate Limit + Honeypot
                                                                                  
Private Intelligence (/admin)          GET  /api/analytics                 ──▶    HMAC Cookie Auth
  └─ 11 Executive & CMS Modules        POST /api/analytics/auth            ──▶    ADMIN_ANALYTICS_SECRET
                                       PATCH /api/admin/enquiries/[id]
                                       POST/DELETE /api/admin/cms
                                       POST /api/admin/insights            ──▶    Non-PII AI Synthesis
```

---

## Key Features

### 1. Public Experience (`/`) — Living Strategy Tree
- **Intentional Botanical Canvas**: Deep evergreen `#081510` home canvas featuring sculpted leaf blades, interconnected canopy threads, a breathing seed core, and animated sap-flow pulses toward the active or AI-recommended branch.
- **Leaf-Opened Clean White Workspaces**: Clicking any leaf opens a high-contrast white workspace (`#FFFFFF`) with a sleek evergreen sidebar:
  - **About & Roots**: Interactive single-root selector (`Observe`, `Understand`, `Simplify`, `Connect`, `Align`, `Purpose`) + Trunk Core (`Leadership`, `Clarity`, `Structure`, `Alignment`).
  - **Career Journey**: Chronological growth path (2006–Present) and concurrent parallel advisory engagements filterable by all 6 strategy branches (`Brand`, `Revenue`, `Marketing`, `Operations`, `Product`, `People`).
  - **Impact Fruits**: Documented outcomes (`ShowMeLeads`, `Appirio`, `Lasersec Technologies`, `AYU Lifescience`, `Bosch`).
  - **Ask AI Tree ("Ask Sonia's Strategy Tree")**: Grounded Groq AI advisor that retrieves relevant context from the live CMS knowledge base + career milestones, recommends a branch on the tree, and links directly to supporting milestones.
  - **Business Diagnostic**: Maps visitor bottlenecks to actionable steps and recommended branches.
  - **Advisory & Seeds**: Highlights ongoing startup guidance (`Sonia Specialist`, `i-SmokeStack`, `AYU`, `Celestial AI`, `Datt Mediproducts`).
  - **Connect**: Direct verified LinkedIn (`https://www.linkedin.com/in/soniaspecialist/`) + validated contact & lead qualification form.

### 2. Live Engagement Tracking & Privacy
- Generates an anonymous per-session identifier in `sessionStorage` (no tracking cookies or unnecessary PII).
- Records `page_view`, `root_selected`, `branch_selected`, `milestone_opened`, `case_study_opened`, `seed_opened`, `ai_opened`, `ai_question_submitted`, `ai_recommended_branch`, `diagnostic_started`, `diagnostic_completed`, `linkedin_clicked`, `contact_clicked`, and `contact_submitted` via non-blocking `fetch(..., { keepalive: true })`.
- Client IPs are HMAC-SHA256 hashed solely in memory for sliding-window rate limiting ([`src/lib/rateLimit.ts`](src/lib/rateLimit.ts)).

### 3. Protected Strategy Intelligence Dashboard (`/admin`)
Protected by `ADMIN_ANALYTICS_SECRET` using timing-safe comparison and an `HttpOnly`, `SameSite=Lax` HMAC-signed cookie ([`src/lib/analyticsAuth.ts`](src/lib/analyticsAuth.ts)):
1. **Overview**: Real visitor/session totals, exploration rate, conversion rate, date filters (`Today`, `Last 7d`, `Last 30d`, `All time`), daily activity bars, and challenge distribution.
2. **Visitors**: Anonymous session inspection (first/last activity, branches, milestones, AI count, diagnostic & contact flags).
3. **Live Activity**: Auto-polling (10s) real-time event stream.
4. **AI Strategy Assistant**: Question metrics, unanswered flags, error logs, and anonymized transcripts.
5. **Business Diagnostics**: Filterable diagnostic records.
6. **Leads & Enquiries**: CRM pipeline (`New`, `Contacted`, `Qualified`, `In Progress`, `Closed`) with search, status filtering, and internal notes.
7. **Tree Analytics**: Interactive heatmap across Roots, Branches, Leaves, Fruits, and Seeds with branch conversion metrics.
8. **Career Management**: Full CMS to create, publish/unpublish, and delete milestones synced live to `/` via `/api/portfolio`.
9. **Content Management**: Manage the live AI Knowledge Base and review content revision history.
10. **AI Insights**: Generates executive commentary strictly from aggregated non-PII telemetry.
11. **Settings**: Toggle AI Assistant availability and update the public telemetry privacy notice.

---

## Tech Stack

- **Framework**: Next.js 16 (App Router, Turbopack) + React 19 + TypeScript
- **Styling & Motion**: Tailwind CSS v4 + Framer Motion + `Plus Jakarta Sans`
- **Database**: TiDB Cloud MySQL (`mysql2/promise` with TLS 1.2 & serverless keep-alive pooling) — schema in [`db/schema.sql`](db/schema.sql)
- **AI**: Groq Chat Completions API (JSON mode, grounded retrieval + deterministic fallback)

---

## Environment Variables

Copy `.env.example` to `.env.local` (never commit `.env.local`):

```env
DATABASE_URL=mysql://user:password@gateway01.region.prod.aws.tidbcloud.com:4000/sonia_portfolio
ADMIN_ANALYTICS_SECRET=replace-with-strong-random-secret
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

- **Local Development**: If `DATABASE_URL` is omitted locally, data automatically persists to `.data/portfolio-store.json`.
- **Production (Vercel)**: `DATABASE_URL` (e.g., TiDB Cloud Serverless) and `ADMIN_ANALYTICS_SECRET` are required. Tables auto-create and seed CMS data on the first request.

---

## Running Locally

```bash
npm install
npm run dev
```

- Public Living Strategy Tree: [http://localhost:3000](http://localhost:3000)
- Protected Admin Dashboard: [http://localhost:3000/admin](http://localhost:3000/admin)

### Verification Commands

```bash
npx tsc --noEmit
npm run lint
npm run build
```
