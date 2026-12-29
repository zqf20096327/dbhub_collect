# Reservyn

> **Where valuable things find their next owner.**

[![License: AGPL v3](https://img.shields.io/badge/License-AGPLv3-blue.svg)](./LICENSE)
[![Winter of Code](https://img.shields.io/badge/Winter%20of%20Code-Contributor%20Friendly-emerald.svg)](#winter-of-code-contributor-note)
[![CI](https://github.com/yashmehla/reservyn/actions/workflows/ci.yml/badge.svg)](https://github.com/yashmehla/reservyn/actions/workflows/ci.yml)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-brightgreen.svg)](./CONTRIBUTING.md)

## What is Reservyn

Reservyn is an open source consumer auction portal built for India. Sellers can list pre-owned, collectible, surplus, and high-value items for timed or live auctions. Buyers discover real market prices through transparent bidding backed by proxy bidding, anti-sniping protection, watchlists, outbid alerts, escrow-style payment holding (integration-ready), shipping tracking, ratings, disputes, and sold-price history.

## Why India Needs Consumer Auctions

India's secondary and collectible goods market is largely fragmented across classifieds, chat groups, and unverified social listings. Buyers struggle to know what a fair market price is, and sellers often underprice rare items or deal with endless lowball messages.

A structured, transparent auction platform solves both problems:

- **Fair price discovery**: Open bidding reveals true market demand in INR without awkward back-and-forth negotiation.
- **Serious buyers**: Proxy bidding and structured increments filter out casual time-wasters.
- **Trust and accountability**: Reserve status transparency, seller ratings, audit logs, and dispute workflows protect both sides.
- **Circular economy**: High-value electronics, surplus inventory, ethnic wear, watches, and collectibles stay in use longer.

## Core Features

- **Timed and live-ready auctions**: Standard timed lots with clear countdowns, plus architecture prepared for live auction rooms.
- **Proxy bidding**: Set your maximum bid and let the engine bid incrementally on your behalf up to your ceiling.
- **Anti-sniping protection**: Late bids in the final window automatically extend the closing time so everyone gets a fair chance.
- **Reserve price transparency**: Clear indication of whether a lot has no reserve, reserve not met, or reserve met.
- **Watchlists and alerts**: Track upcoming and ending-soon lots, with notification hooks for outbid and closing alerts.
- **Escrow-style payment holding (integration-ready)**: Modular payment service interfaces ready for Indian payment gateways.
- **Shipping tracking (integration-ready)**: Modular shipping service interfaces for courier tracking and delivery confirmation.
- **Ratings, disputes, and moderation**: Post-order feedback, dispute resolution records, and admin moderation queues.
- **Sold-price history**: Historical closing prices to help buyers and sellers benchmark value.

## Categories

- Sneakers and Streetwear
- Watches and Horology
- Cameras and Optics
- Gaming Consoles and Retro Tech
- Ethnic and Designer Wear
- Furniture and Home Decor
- Collectible Cards and Memorabilia
- Surplus and Open-Box Inventory

## Screenshots

> Screenshots will be added as the UI vertical slice and contributor PRs land.

- `[Placeholder: Home page - Hero, Ending Soon, Categories]`
- `[Placeholder: Auction listing & filters]`
- `[Placeholder: Auction detail - Bid history & proxy bid panel]`

## Tech Stack

- **Framework**: Next.js (App Router), React, TypeScript (strict mode)
- **Styling**: Tailwind CSS
- **Database**: PostgreSQL with Prisma ORM
- **Realtime (architecture-ready)**: Redis pub/sub and WebSocket module structure (Redis is optional and not required for the initial local demo)
- **Testing & Quality**: Vitest, ESLint, Prettier
- **Local Infrastructure**: Docker Compose

## Local Setup Steps

### Prerequisites

- Node.js 20+ (tested on Node 24)
- npm 10+
- Docker Desktop (for local PostgreSQL)

### 1. Clone and install dependencies

```bash
git clone https://github.com/yashmehla/reservyn.git
cd reservyn
npm install
```

### 2. Configure environment variables

```bash
cp .env.example .env
```

The default `DATABASE_URL` in `.env.example` matches `docker-compose.yml`. Redis is optional and can remain empty for local development.

### 3. Start PostgreSQL with Docker Compose

```bash
docker compose up -d
```

### 4. Push the Prisma schema and generate the client

```bash
npm run db:generate
npm run db:push
```

### 5. Seed demo data

```bash
npm run db:seed
```

### 6. Start the development server

```bash
npm run dev
```

Open `http://localhost:3000` in your browser.

> **Note**: The initial vertical slice includes built-in demo fallback data so the UI and Vitest suite work even before you connect a live PostgreSQL instance.

## Demo Seed Data

Running `npm run db:seed` populates:

- Demo buyer, seller, and admin accounts
- 8 categories (Sneakers, Watches, Cameras, Gaming, Ethnic Wear, Furniture, Collectible Cards, Surplus Inventory)
- 8 realistic Indian auction lots in INR with sample bids, watchlist entries, ratings, and audit logs

## Auction Rules Summary

Full details are documented in [docs/auction-rules.md](./docs/auction-rules.md).

- **Dynamic bid increments**: Increment steps scale with current bid price in INR (from Rs. 100 on lower-priced items up to Rs. 5,000 on high-value lots).
- **Proxy bidding**: When two buyers submit maximum bids, the higher maximum wins at one increment above the second-highest maximum (capped at the winner's maximum).
- **Anti-sniping**: Any valid bid placed within the final 2 minutes extends the auction end time by 2 minutes.
- **Reserve price**: If an auction ends below its reserve price, it closes as `UNSOLD_RESERVE_NOT_MET`. Otherwise the highest bidder wins (`SOLD`).

## Contributor Tracks (100+ Contributors)

Reservyn is structured so large cohorts of contributors can work in parallel without stepping on each other. See [docs/contributor-tracks.md](./docs/contributor-tracks.md) for the full breakdown:

1. **Auction Engine & Rules** (`src/lib/auction`, `tests/`)
2. **Database, Seeding & Analytics** (`prisma/`, `src/lib/db`)
3. **Frontend Marketplace UI & Accessibility** (`src/app`, `src/components`)
4. **Realtime & Live Rooms** (`src/lib/auction/realtime.ts`)
5. **Payments & Escrow Integrations** (`src/lib/payments`)
6. **Shipping & Logistics** (`src/lib/shipping`)
7. **Trust, Safety & Moderation** (`src/app/admin`, disputes, reports)
8. **Documentation, i18n & Design** (`docs/`, translations, UI polish)

## Roadmap

- **Phase 1 - Timed Auctions (Current Foundation)**: Core auction engine, Prisma schema, seed data, listing/detail/sell/watchlist/admin vertical slice, unit tests.
- **Phase 2 - Live Rooms, Payments & Shipping**: WebSocket/Redis realtime bidding, Razorpay/UPI escrow-style holding, courier tracking webhooks, automated outbid notifications.
- **Phase 3 - Authentication & Private Sales**: KYC/seller verification, Aadhaar/PAN-safe onboarding flows, private invite-only auctions, sold-price analytics.

## Winter of Code Contributor Note

Welcome Winter of Code contributors! If you are interested in building with us, please **star the repository** to follow updates and help others discover Reservyn. Look for issues labeled `good first issue` and `help wanted`. Before claiming an issue, read [CONTRIBUTING.md](./CONTRIBUTING.md) and [docs/architecture.md](./docs/architecture.md). Changes to bidding math, money handling, auction closing, or disputes require unit tests and maintainer review.

## License

Reservyn is open source under the **GNU Affero General Public License v3.0 (AGPL-3.0)**. See [LICENSE](./LICENSE) for the full text.

Why AGPL-3.0? Reservyn is built to stay open and fair. Under AGPL-3.0, anyone who runs a modified version of Reservyn as a hosted service or commercial fork must also share their improvements with the community.

## Project Admin

- **Project Admin**: Yash Mehla (`@yashmehla`) - reach out via GitHub Issues or Discussions
