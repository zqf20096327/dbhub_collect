<div align="center">

# ShopCore

**Production-Grade Full-Stack E-Commerce Platform**

[![Live Store](https://img.shields.io/badge/Live_Demo-ShopCore_Storefront-000000?style=for-the-badge&logo=vercel&logoColor=white)](https://eshop-core.vercel.app)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

![Next.js](https://img.shields.io/badge/Next.js_14-000000?style=flat-square&logo=next.js&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL_+_pgvector-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Prisma](https://img.shields.io/badge/Prisma_7-2D3748?style=flat-square&logo=prisma&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white)
![Stripe](https://img.shields.io/badge/Stripe-635BFF?style=flat-square&logo=stripe&logoColor=white)
![Socket.IO](https://img.shields.io/badge/Socket.IO-010101?style=flat-square&logo=socket.io&logoColor=white)

_A full-stack e-commerce engineering capstone demonstrating end-to-end production architecture—featuring atomic checkout transactions, Stripe payments, real-time Socket.IO order updates, `pgvector` semantic search, Redis caching, and idempotent webhook processing._

[Explore Live Store »](https://eshop-core.vercel.app/)
</div>

---

## Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Screenshots](#screenshots)
- [System Architecture](#system-architecture)
- [Tech Stack](#tech-stack)
- [Local Development](#local-development)
- [Environment Variables](#environment-variables)
- [Testing](#testing)
- [Deployment](#deployment)
- [License](#license)

---

## Overview

ShopCore is not a frontend mockup wired to static JSON. Every view and workflow is backed by a live PostgreSQL database, real Stripe Checkout sessions, Redis caching, and a two-service cloud deployment pipeline (**Vercel** + **Railway**).

It is engineered to solve real-world distributed e-commerce challenges: preventing overselling under concurrent checkouts, guaranteeing webhook idempotency, delivering instant payment confirmations without polling, and enabling natural-language product discovery.

---

## Key Features

### 🔍 Catalog & AI Semantic Search

- **Multi-Faceted Filtering:** Filter products by category, dress style, price range, color, and size with dynamic sorting and pagination.
- **Vector Similarity Search:** Powered by local sentence embeddings (`@xenova/transformers`) stored in PostgreSQL via **`pgvector`**. Natural-language queries (e.g., _"warm jacket for hiking"_) match items by semantic intent rather than exact keyword overlap, displaying a **match-percentage badge** on results.

### 🛒 Cart & Atomic Checkout

- **Hydration-Safe Persistent Cart:** Managed via Redux Toolkit and `localStorage` with zero SSR/client mismatch flicker.
- **Line-Item Stripe Checkout:** Generates real Stripe Checkout Sessions passing individual product names, images, quantities, and unit prices rather than a single lump-sum charge.
- **Transactional Integrity:** Checkout executes inside an atomic database transaction—automatically rolling back inventory decrements and order creation if any item falls out of stock mid-flight.

### 📦 Order Lifecycle & Real-Time Updates

- **Instant Payment Confirmation:** Upon receiving a verified Stripe webhook, the backend emits an event to a JWT-authenticated, user-scoped **Socket.IO** room—flipping order status badges from `Pending → Paid` in real time with a toast notification and no page refresh.
- **Self-Service Order Recovery:** Users can cancel pending orders (automatically restocking inventory) or resume payment on pending/cancelled orders via a **Complete Payment** flow without creating duplicate orders or double-decrementing stock.

### 🔐 Authentication, Reviews & Admin Telemetry

- **JWT Auth & RBAC:** Stateless JWT authentication supporting `USER` and `ADMIN` roles, enforced at both the Next.js routing layer and Express middleware (`requireAuth` + `requireRole("ADMIN")`).
- **Verified Product Reviews:** Authenticated users can submit product ratings and reviews, with automatic **Verified Purchase** badging based on order history.
- **Live Admin Health Dashboard:** Polls `/health/deep` every 5 seconds to monitor Node.js heap/RSS memory usage, active PostgreSQL connections, and Redis latency.

### 🛡️ Reliability & Security

- **Idempotent Webhook Engine:** Both Stripe webhooks and a custom HMAC-signed webhook route share a unified `processEvent()` pipeline keyed on event IDs to safely ignore duplicate deliveries.
- **Cache-Aside & Rate Limiting:** Redis caches high-traffic catalog queries with automatic write-invalidation, paired with global rate limiting (**100 requests / 15 min**).

> **Deep Dives:** Read [`apps/api/WEBHOOKS.md`](./apps/api/WEBHOOKS.md) for the webhook idempotency design and [`apps/api/SOCKET.md`](./apps/api/SOCKET.md) for private Socket.IO room authorization.

---

## Screenshots

|                     Storefront Home                      |                 Catalog & Filtering                 |
| :------------------------------------------------------: | :-------------------------------------------------: |
|        ![Home page](./docs/screenshots/home.png)         |    ![Shop/filters](./docs/screenshots/shop.png)     |
|                    **Product Detail**                    |                 **Persistent Cart**                 |
| ![Product detail](./docs/screenshots/product-detail.png) |        ![Cart](./docs/screenshots/cart.png)         |
|                    **Checkout Flow**                     |      **Live Order Status (`Pending → Paid`)**       |
|       ![Checkout](./docs/screenshots/checkout.png)       | ![Payment — Stripe](./docs/screenshots/payment.png) |
|                  **AI Semantic Search**                  |               **Admin System Health**               |
|         ![Search](./docs/screenshots/search.png)         |  ![Admin dashboard](./docs/screenshots/admin.png)   |

---

## System Architecture

![Architecture diagram](./docs/architecture.png)

### Monorepo Structure (`pnpm` Workspaces)

```text
ShopCore/
├── apps/
│   ├── api/            # Express + Prisma 7 REST API, Socket.IO server, Stripe & webhooks
│   └── web/            # Next.js 14 (App Router) storefront & Redux Toolkit state
├── packages/
│   └── shared/         # Shared TypeScript types and validation utilities
└── docs/
    ├── ARCHITECTURE.md # Detailed system design & data flow documentation
    ├── architecture.png
    └── screenshots/

```

---

## Tech Stack

| Layer                      | Technologies                                                                 |
| -------------------------- | ---------------------------------------------------------------------------- |
| **Frontend**               | Next.js 14 (App Router), TypeScript, Tailwind CSS, Redux Toolkit, Axios      |
| **Backend**                | Node.js, Express, TypeScript                                                 |
| **Database & ORM**         | PostgreSQL (Neon), `pgvector` extension, Prisma 7                            |
| **Caching & Security**     | Redis (Upstash) for cache-aside & rate limiting, JWT, HMAC signatures        |
| **Payments**               | Stripe Checkout Sessions & Webhooks                                          |
| **Real-Time**              | Socket.IO (JWT handshake auth, per-user private rooms)                       |
| **AI / Search**            | `@xenova/transformers` sentence embeddings, cosine similarity via `pgvector` |
| **Infrastructure & CI/CD** | Vercel (Frontend), Railway (Backend API), GitHub Actions                     |

---

## Local Development
 
### Prerequisites
- Node.js 20+
- pnpm 9+
- Docker (for local Postgres + Redis)
 
### Setup
 
```bash
git clone https://github.com/AbdelrahmanTaymour/ShopCore.git
cd ShopCore
pnpm install
 
# start local Postgres + Redis
docker compose up -d postgres redis
 
# apps/api/.env — copy and fill in (see Environment Variables below)
cp apps/api/.env.example apps/api/.env
 
# apply migrations + seed
cd apps/api
pnpm exec prisma migrate deploy
pnpm exec prisma db seed
cd ../..
 
# run both apps
pnpm dev
```
 
The API listens on `:4000`, the web app on `:3000`.
 
### Stripe webhooks locally
 
Stripe can't reach `localhost` directly — forward events with the Stripe CLI:
 
```bash
stripe listen --forward-to localhost:4000/api/v1/webhooks/stripe
```
 
Copy the printed signing secret into `apps/api/.env` as `STRIPE_WEBHOOK_SECRET`.
 
## Environment Variables
 
**`apps/api/.env`:**
 
| Variable | Description |
|---|---|
| `DATABASE_URL` | Postgres connection string (must have `pgvector` extension available) |
| `REDIS_URL` | Redis connection string |
| `JWT_SECRET` | Secret for signing auth tokens |
| `STRIPE_SECRET_KEY` | Stripe secret API key |
| `STRIPE_WEBHOOK_SECRET` | Signing secret from your Stripe webhook endpoint |
| `WEBHOOK_SIGNING_SECRET` | Secret for the custom HMAC webhook route |
| `FRONTEND_URL` | Public URL of the web app — used for Stripe `success_url`/`cancel_url` and for building product image URLs sent to Stripe (default: `http://localhost:3000`) |
| `PORT` | API port (default `4000`) |
 
**`apps/web`** (Vercel project settings / `.env.local`):
 
| Variable | Description |
|---|---|
| `NEXT_PUBLIC_API_URL` | Base URL of the API, including `/api/v1` (e.g. `https://api-production-6c5d886d.up.railway.app/api/v1`) |
 
## Testing
 
```bash
pnpm test
```

The suite covers authentication and RBAC guards, atomic checkout rollback on insufficient stock, webhook signature verification, idempotent event replay handling, Redis cache invalidation, and rate limiting.

---

## Deployment

- **Frontend (`apps/web`):** Deployed on **Vercel** with automatic preview deployments on pull requests.
- **Backend (`apps/api`):** Deployed on **Railway**, triggered automatically via **GitHub Actions** once CI tests pass on `main`.

See [`DEPLOYMENT.md`](https://www.google.com/search?q=./DEPLOYMENT.md) for full environment setup, health-check gating details, and rollback procedures.

---

## License

Distributed under the **MIT License**. See `LICENSE` for more information.
