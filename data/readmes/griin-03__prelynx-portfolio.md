# Prelynx — Full-Stack English Learning Platform (Portfolio Showcase)

> **Live Production:** [https://pre.sunstudy.app](https://pre.sunstudy.app)  
> **Author & Owner:** **Lê Thanh Tùng**  
> **License:** All Rights Reserved — see [LICENSE](./LICENSE).

> [!NOTE]
> **Portfolio Scope:** This public repository is a curated engineering showcase of **Prelynx** (architecture, database schema, state/scheduling engines, Web Audio synthesis, anti-abuse ranking model, security middleware, and UI previews). Proprietary lesson datasets, admin/internal APIs, and production credentials remain in the private production repository.

---

## Overview

**Prelynx** is a full-stack English learning web application built for Vietnamese learners (A1–B2 foundation plus dedicated IELTS/SAT practice). It combines guided courses, a ~2,870-item searchable library, spaced-repetition review, diagnostic placement, a targeted **Bridge** remediation hub, an opt-in privacy-first **Community Leaderboard**, a **Rewards & Premium Packs** economy, and synthesized **Web Audio** interaction feedback.

---

## Visual Previews

| Desktop Home | Bridge Hub |
| :---: | :---: |
| ![Desktop Home](./docs/previews/home-desktop.png) | ![Bridge Hub](./docs/previews/bridge-hub-desktop.png) |

| Community Leaderboard | Rewards Hub |
| :---: | :---: |
| ![Community Leaderboard](./docs/previews/community-desktop.png) | ![Rewards Hub](./docs/previews/rewards-desktop.png) |

---

## System Architecture

```mermaid
flowchart LR
  Client["Next.js 16 App Router (React 19 + Web Audio)"] --> Proxy["src/proxy.ts (Anti-scrape, Rate Limit, Auth Guard)"]
  Proxy --> Pages["Server Components & API Routes (Vercel sin1)"]
  Pages --> Cache["Public Library Cache (unstable_cache)"]
  Pages --> Auth["Auth.js v5 (Google OAuth + JWT)"]
  Pages --> Drizzle["Drizzle ORM + @tidbcloud/serverless"]
  Drizzle --> TiDB[("TiDB Cloud Serverless (ap-southeast-1)")]
```

---

## Tech Stack

- **Framework:** Next.js `16.3` (App Router, Turbopack), React `19`, TypeScript `5`
- **Styling:** Tailwind CSS `4`, custom editorial design system (responsive desktop + mobile navigation)
- **Database & ORM:** TiDB Cloud Serverless (`@tidbcloud/serverless`) + Drizzle ORM (`drizzle-orm`)
- **Authentication:** NextAuth / Auth.js v5 (`@auth/drizzle-adapter`, Google & Discord OAuth, JWT sessions)
- **Audio & UX:** Zero-asset Web Audio API synthesizer (`src/lib/audio/presets.ts`), `nextjs-toploader`
- **Deployment & Performance:** Vercel (`sin1` Singapore region co-located with `ap-southeast-1` TiDB), `unstable_cache` for public library queries

---

## Engineering Highlights (Included in This Showcase)

| Module | Path | What It Demonstrates |
| :--- | :--- | :--- |
| **Database Schema** | [`src/lib/db/schema.ts`](./src/lib/db/schema.ts) | Multi-domain relational schema (users, Auth.js tables, learning profiles, lesson attempts, flashcards, community leaderboard, rewards ledger, Bridge progress, feedback & admin controls). |
| **Learning State & Spaced Repetition** | [`src/lib/learning/state.ts`](./src/lib/learning/state.ts) | Pure TypeScript domain engine for first-attempt accuracy tracking, due-date scheduling, conflict-safe state merging across devices, and guest-to-account migration. |
| **Placement Guidance** | [`src/lib/learning/placement.ts`](./src/lib/learning/placement.ts) | Deterministic course-placement scoring and level recommendation logic. |
| **Anti-Abuse Community Model** | [`src/lib/community/model.ts`](./src/lib/community/model.ts) | Privacy-preserving opt-in leaderboard with generated public IDs, daily activity caps, and Vietnam-timezone weekly/monthly windows. |
| **Web Audio Synthesis** | [`src/lib/audio/presets.ts`](./src/lib/audio/presets.ts) | Synthesized interaction cues (sine fundamentals + overtones + gain envelopes) with zero external audio asset overhead. |
| **Security & Anti-Scrape Middleware** | [`src/proxy.ts`](./src/proxy.ts) | Edge/server request guard blocking known scrapers/exploit probes, per-IP sliding-window rate limiting, and session-protected route enforcement. |
| **Client Protection & Headers** | [`src/components/ContentProtection.tsx`](./src/components/ContentProtection.tsx), [`next.config.ts`](./next.config.ts) | Non-intrusive copy/print protection (preserving editable inputs), disabled production source maps, and strict security headers. |
| **Regional Deployment Config** | [`vercel.json`](./vercel.json) | Singapore (`sin1`) function pinning to minimize round-trip latency to `ap-southeast-1` TiDB Serverless. |

---

## Copyright & Notice

**© 2026 Lê Thanh Tùng. All Rights Reserved.**  
Toàn bộ bản quyền mã nguồn, thiết kế và nội dung thuộc về **Lê Thanh Tùng**. Nghiêm cấm sao chép, cào dữ liệu hoặc tái sử dụng dưới mọi hình thức khi chưa có sự cho phép bằng văn bản.
