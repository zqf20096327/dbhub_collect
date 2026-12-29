# Campus Connect

**One Campus. One Community.**

Campus Connect is a student-focused campus community platform that brings college events, official notices, lost-and-found reports, student skills, and project collaboration into one place.

> **Current Status:** All 6 phases implemented and production-built (`trunk build --release`). Ready for Supabase SQL setup, live testing, and Cloudflare Pages deployment.

## Technology Stack

| Technology | Purpose |
|---|---|
| Rust | Primary application language |
| Leptos 0.8 (CSR) | Frontend web framework |
| WebAssembly | Browser execution target |
| Trunk | WASM bundler & dev server |
| Tailwind CSS v4 | UI styling |
| Supabase (PostgreSQL + Auth + Storage) | Single backend project |
| Cloudflare Pages | Static frontend hosting |

## Database Architecture

All data lives in **one Supabase PostgreSQL database**. Tables created by `supabase/schema.sql` (with Row Level Security in `supabase/rls.sql`):

1. `profiles`
2. `skills`
3. `events`
4. `event_registrations`
5. `notices`
6. `lost_found`
7. `projects`
8. `project_applications`
9. `notifications`
10. `connection_requests`
11. `conversations`
12. `conversation_members`
13. `messages`
14. `reports`

Storage buckets (created with size and MIME limits in `supabase/schema.sql`):
- `avatars` (JPEG/PNG/WebP, 2 MB)
- `event-banners` (JPEG/PNG/WebP, 5 MB)
- `lost-found-images` (JPEG/PNG/WebP, 4 MB)
- `notice-attachments` (PDF, 10 MB)

## Setup & Local Development

### 1. Prerequisites

- Rust & Cargo (`https://rustup.rs/`)
- WebAssembly target: `rustup target add wasm32-unknown-unknown`
- Trunk: `cargo install --locked trunk`
- Node.js (for Tailwind CSS v4 CLI and asset preparation)

### 2. Install Frontend Assets

```bash
npm install
```

### 3. Configure Environment Variables

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Set your public browser-safe Supabase values:

```env
SUPABASE_URL=https://<your-project-ref>.supabase.co
SUPABASE_PUBLISHABLE_KEY=<your-publishable-or-anon-key>
```

> **Important:** Use the **API URL** (`https://<project-ref>.supabase.co`), **not** the Supabase dashboard URL. Never put a `service_role` or secret key in `.env` or frontend code.

`scripts/prepare-assets.mjs` runs automatically as a Trunk `pre_build` hook and generates `public/env.js` (gitignored) and copies the pinned `@supabase/supabase-js` UMD bundle into `public/vendor/supabase.js`.

### 4. Configure Supabase Database

1. Open your Supabase project's **SQL Editor**.
2. Run [`supabase/schema.sql`](supabase/schema.sql).
3. Run [`supabase/rls.sql`](supabase/rls.sql).
4. Under **Authentication → URL Configuration**, add your local dev URL (`http://127.0.0.1:8080` or `8081`) and production Cloudflare Pages URL to **Redirect URLs**.
5. *(Optional — bootstrap your first Admin account):* Register normally, then run this trusted command in the Supabase SQL Editor:

```sql
update public.profiles
set role = 'admin', account_status = 'active', is_verified = true
where email = 'YOUR_ADMIN_EMAIL@college.edu';
```

### Role-Based Interfaces (One Supabase Project & Database)

- **`student_client`** (`/` · `/student/submit-notice`): Instant student access, profile & skills, event proposals, custom notice submissions (`Pending Approval` until admin approval), community, messaging.
- **`teacher_client_side`** (`/teacher`): Starts unverified (`Pending Verification`), submits private institutional ID documents (`teacher-verification-docs`), unlocks **Verified Teacher** badge and direct publishing of official notices & events after admin approval.
- **`admin_side`** (`/admin`): Highest moderation authority — user management (suspend/block/terminate/reactivate/mute chat), teacher verification queue with 120s signed private doc URLs, notice approval queue, event suspend/cancel/restore controls (auto-notifies registrants), audited single-message moderation review, platform-wide switches, and immutable `admin_audit_logs`.

### 5. Run Locally

```bash
trunk serve
```

Open `http://127.0.0.1:8080`.

### 6. Production Build & Hosting

#### Option A: GitHub Pages (Automatic via GitHub Actions)

This repository includes [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml), which builds and deploys on every push to `main`:

1. Open your GitHub repository → **Settings → Pages** → set **Source** to **GitHub Actions**.
2. Open **Settings → Secrets and variables → Actions → Variables** (or **Secrets**) and add:
   - `SUPABASE_URL` = `https://<your-project-ref>.supabase.co`
   - `SUPABASE_PUBLISHABLE_KEY` = your public publishable/anon key (never a `service_role` key)
3. Open **Actions** and run (or wait for) **Deploy Campus Connect to GitHub Pages**.
4. Add `https://about-mayukh.github.io/campus-connect/auth/login` and `https://about-mayukh.github.io/campus-connect/auth/reset-password` to **Supabase → Authentication → URL Configuration → Redirect URLs**.

#### Option B: Cloudflare Pages

```bash
trunk build --release
```

Deploy the generated `dist/` folder to Cloudflare Pages. Configure `SUPABASE_URL` and `SUPABASE_PUBLISHABLE_KEY` in Cloudflare Pages environment variables. `public/_redirects` handles SPA client-side routing.

## Development Phases

- [x] **Phase 1 — Foundation:** Leptos + Trunk + Tailwind v4 setup, full 14-table schema & RLS, storage buckets, reusable design system, responsive sidebar/bottom nav, Supabase JS interop, real Authentication (register, login, logout, password reset, email verification resend, protected routes).
- [x] **Phase 2 — Core Features:** Student profiles (edit, avatar upload, bio, interests, availability, skills, public profile view `/profiles/:id`), live Home dashboard (upcoming events, pinned notices, search), Event Hub (browse, search, category filter, details, register/cancel, saved, organizer create/manage), Official Notice Board (search, filter, pin, PDF attachment upload/download, role-gated publishing).
- [x] **Phase 3 — Community:** Lost & Found (report lost/found, photo upload, safe contact notes, resolve/claim, flag listings), Skill Finder (popular skill tags, search, department & year filters), Project & Team Finder (create/close/delete, required skills & roles, apply/withdraw, accept/reject applications).
- [x] **Phase 4 — Communication:** Connection requests (send, accept, reject, cancel), 1-to-1 private conversations (RLS-enforced via `get_or_create_conversation`), in-app notifications with unread badge & mark-read actions.
- [x] **Phase 5 — Administration:** Role-gated Admin Dashboard (live overview counts, user verification/suspension/role updates, event approval/rejection/delete, notice pinning/deletion, moderation queue).
- [x] **Phase 6 — Finalization:** Zero-warning compile cleanup, release WASM optimization (`trunk build --release`), Cloudflare Pages `_redirects` config, full README testing checklist, and GitHub push.

## Testing Checklist (After Applying Supabase SQL)

- **Authentication:** Register a student account, verify email (if enabled), log in, refresh page (session persists), log out, test invalid password, test forgot/reset password.
- **Profiles & Storage:** Edit bio/interests/year/availability, upload an avatar (≤ 2 MB JPEG/PNG/WebP), add/remove skills, inspect `/profiles/:id` (email stays private).
- **Events:** Submit an event as `club_admin` (lands in `pending`), approve as `college_admin`, register/cancel/save as `student`, verify duplicate registration and capacity limit errors work.
- **Notices:** Confirm students cannot publish official notices (blocked by RLS); promote a `faculty`/`college_admin` account via SQL Editor and publish a pinned notice with a PDF attachment.
- **Lost & Found:** Create lost/found report with optional photo, mark claimed/resolved, flag an inappropriate report into `reports`.
- **Skill Finder:** Search by skill tag, department, and academic year; open a student's public profile.
- **Projects:** Create a project, apply from a second student account, confirm duplicate apply fails, accept/reject from owner account, verify applicant notification appears.
- **Messaging & Notifications:** Send a connection request, accept it, start a 1-to-1 chat, confirm messages persist and a third account cannot read them (RLS), mark notifications read.
- **Admin Dashboard:** Verify non-admin users see access denied; verify admins see live counts, can update roles/verify/suspend users, approve events, pin/delete notices, and resolve moderation reports.
- **Security:** Confirm a student cannot change their own `role`, `is_verified`, or `is_suspended` columns (blocked by `trg_profiles_guard` and RLS).

## Security Rules

- Row Level Security (RLS) is enabled on all 14 tables.
- Users cannot escalate their own `role`, `is_verified`, or `is_suspended` columns (enforced by database trigger `trg_profiles_guard` and RLS).
- Never commit `.env` or expose `service_role` keys.
- All file uploads are scoped to `<auth.uid()>/...` folders with size and MIME restrictions.

## Free-Tier Policy

Uses only free/open-source technologies: Rust, Leptos, Tailwind CSS, Supabase Free, Cloudflare Pages Free, and GitHub Free. No paid APIs or external services are required.

---

**Discover. Connect. Collaborate. Grow.**
