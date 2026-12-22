# 🎬 BookMyShow: High-Concurrency Ticket Booking Platform

A full-stack movie ticket booking system built to answer one question: **what happens when 50 users try to book the same seat at the same millisecond?**

![Java](https://img.shields.io/badge/Java-21-orange) ![Spring Boot](https://img.shields.io/badge/Spring%20Boot-REST%20API-6DB33F) ![React](https://img.shields.io/badge/React-Vite-61DAFB) ![MySQL](https://img.shields.io/badge/TiDB%20Cloud-MySQL%20compatible-4479A1) ![Docker](https://img.shields.io/badge/Docker-multi--stage-2496ED) ![k6](https://img.shields.io/badge/Load%20tested-k6-7D64FF)

**🚀 [Live Demo](https://spotlight-ayush.vercel.app/)** · **🎥 [Walkthrough Video](https://linkedin.com/your-post)**

> ⚠️ The backend runs on a free-tier cloud host. If the first request is slow, the instance is waking up (see [Cold-start handling](#2-cold-start-mitigation)).

---

## Table of Contents

- [Why this project](#why-this-project)
- [Features](#features)
- [Architecture](#architecture)
- [Key engineering decisions](#key-engineering-decisions)
- [Challenges and how I solved them](#challenges-and-how-i-solved-them)
- [Load testing with k6](#load-testing-with-k6)
- [Project structure](#project-structure)
- [Local setup](#local-setup)
- [Roadmap](#roadmap)

---

## Why this project

Most ticketing clones stop at CRUD: list movies, save a booking row. In a real system the hard problems are elsewhere:

| Problem | Question I wanted to answer |
|---|---|
| **Race conditions** | How do you guarantee a seat is never sold twice under simultaneous requests? |
| **Query performance** | How do you avoid full-table scans when filtering shows by movie, theater, and time? |
| **Production reliability** | How do you keep a cloud-hosted API and database responsive after idle periods? |
| **Verification** | How do you *prove* it works under load instead of assuming it does? |

## Features

**For users**
- Browse movies with live posters, ratings, synopses, and trailers (TMDB)
- View shows by movie, theater, and date
- Real-time seat map with availability
- Book seats and view personal booking history

**For admins**
- Add movies and schedule shows
- Manage theater inventory

**Platform**
- Stateless JWT authentication with role-based access control
- Concurrency-safe booking with automatic conflict responses (`409`)
- Containerized backend, CI-friendly environment configuration

## Architecture

```
┌──────────────┐   HTTPS    ┌─────────────────────┐   JDBC    ┌──────────────────┐
│  React/Vite  │ ─────────▶ │  Spring Boot API    │ ────────▶ │  TiDB Cloud      │
│  (Vercel)    │            │  (Render, Docker)   │           │  (MySQL compat.) │
└──────┬───────┘            └─────────────────────┘           └──────────────────┘
       │                              ▲
       │  poster / trailer fetch      │ scheduled health-check pings
       ▼                              │
┌──────────────┐               ┌──────┴───────┐
│  TMDB API    │               │  Cron job    │
└──────────────┘               └──────────────┘
```

| Layer | Tech | Notes |
|---|---|---|
| Frontend | React + Vite on **Vercel** | SPA on a global CDN; backend URL injected via env vars |
| Backend | Spring Boot on **Render** | Multi-stage Docker build, stateless JWT security |
| Database | **TiDB Cloud** (MySQL-compatible) | ACID transactions, unique constraints, composite indexes |
| Movie metadata | **TMDB API** | Posters and trailers fetched live, so the DB stays small and purely transactional |
| Keep-alive | Scheduled cron pings | Prevents idle sleep of backend and DB connections |

## Key engineering decisions

### 1. Concurrency control: optimistic locking plus a database constraint

Two layers protect against double booking:

1. **`@Version` on the `Show` entity.** Concurrent transactions that read the same version conflict on commit; the losers throw `OptimisticLockingFailureException`.
2. **Unique composite constraint `uk_show_seat (show_id, seat_label)` on `show_seats`.** Even if application logic were bypassed, the database refuses a second row for the same seat.

Everything runs inside a single `@Transactional` boundary. The first transaction to commit wins; the rest roll back and the API returns **HTTP 409 Conflict** instead of overselling.

**Why not pessimistic locking?** `SELECT ... FOR UPDATE` serializes all bookings on a hot show, which risks thread starvation and deadlocks under spikes. Optimistic locking keeps the happy path lock-free and pushes conflict handling to the rare collision.

**Trade-off:** a version on the parent `Show` means two users booking *different* seats on the same show can also collide. Clients should retry on `409` and re-check availability.

### 2. Indexing for read-heavy endpoints

| Index | Columns | Serves |
|---|---|---|
| `idx_shows_movie_starts` | `(movie_id, starts_at, active)` | "Upcoming active shows for this movie" |
| `idx_shows_theater_starts` | `(theater_id, starts_at)` | "Schedule for this theater" |
| `idx_show_seats_show_id` | `(show_id)` | Rendering the seat map without a full scan |

Column order follows the `WHERE` clause: equality filters first, range filter on time after.

### 3. Stateless JWT with RBAC

- Custom `UserDetailsService` and JWT filter chain (`SecurityConfig`, `TokenService`)
- `ROLE_USER`: browse, book seats, view own history
- `ROLE_ADMIN`: add movies, schedule shows, manage theaters
- No server-side sessions, so the API scales horizontally

### 4. External metadata via TMDB

Posters, synopses, ratings, and trailers come from TMDB at runtime, so no binary blobs live in SQL.

## Challenges and how I solved them

### 1. Double seat assignment under load
- **Problem:** In early stress tests, simultaneous requests for the same `show_id` and `seat_label` both read the seat as available before either committed.
- **Fix:** Optimistic locking on `Show`, the `uk_show_seat` unique constraint, and an atomic `@Transactional` boundary (see [above](#1-concurrency-control-optimistic-locking-plus-a-database-constraint)).

### 2. Cold starts on free-tier cloud <a name="2-cold-start-mitigation"></a>
- **Problem:** Idle Render instances and TiDB connections sleep, causing 30-50 second delays for the first visitor.
- **Fix:** A lightweight health-check endpoint plus scheduled cron pings keeps the backend awake and the DB connection pool warm.

### 3. Slow show-listing queries over cloud network hops
- **Problem:** Filtering active shows by movie, theater, and date was slow, and every extra round trip to a remote DB amplified it.
- **Fix:** Composite indexes aligned to query filters, and a normalized `bookings → booking_seats` schema so history loads without redundant joins.

### 4. CORS and secret management across hosts
- **Problem:** A Vercel frontend calling a Render backend triggered CORS preflight failures, and credentials risked leaking between environments.
- **Fix:** Explicit rules in `CorsConfig.java`, all secrets externalized to environment variables, and a Dockerized backend (`Dockerfile`, `docker-compose.yml`).

## Load testing with k6

Scripts live in [`/load-tests`](./load-tests).

| Scenario | What it does | Expected result |
|---|---|---|
| **Flash-sale seat contention** | Many virtual users `POST /bookings` for the *same seat* on the *same show* simultaneously | Exactly **1** `201 Created`; all others `409 Conflict`; `available_seats` drops by exactly 1; **zero double bookings** |
| **Browse + seat-map reads under write load** | Concurrent users query shows and seat availability while bookings happen | Reads stay responsive and consistent |

```bash
k6 run load-tests/booking-load-test.js
```

<!-- Add a screenshot or a small results table here, e.g.:
| Scenario | VUs | Requests | 201 | 409 | p95 latency |
-->

## Project structure

```
SPOTLIGHT/
├── Backend/                 # Spring Boot API
│   └── src/main/
│       ├── java/...         # controllers, services, entities, SecurityConfig, TokenService, CorsConfig
│       └── resources/       # application-example.properties
├── frontend/                # React + Vite SPA
├── sql/
│   ├── schema.sql
│   └── seed.sql
├── load-tests/
│   └── booking-load-test.js
├── Dockerfile
└── docker-compose.yml
```

## Local setup

**Prerequisites:** Java 21+, Maven, Node.js 18+, MySQL 8.0+ (or a TiDB Cloud instance), Docker (optional)

**1. Clone**
```bash
git clone https://github.com/imayushdev/SPOTLIGHT.git
cd SPOTLIGHT
```

**2. Initialize the database**
```bash
mysql -u root -p < sql/schema.sql
mysql -u root -p < sql/seed.sql
```

**3. Configure environment variables**
- **Backend:** in `Backend/src/main/resources/`, copy `application-example.properties` to `application.properties` and set the DB URL, credentials, and JWT secret.
- **Frontend:** in `frontend/`, copy `.env.example` to `.env` and set `VITE_API_BASE_URL` and `VITE_TMDB_API_KEY`.

**4. Run**

*Option A: Maven and Vite*
```bash
# Terminal 1: backend
cd Backend && mvn spring-boot:run

# Terminal 2: frontend
cd frontend && npm install && npm run dev
```

*Option B: Docker Compose*
```bash
docker-compose up --build
```

## Roadmap

- [ ] **Redis seat holds:** 5-minute TTL temporary lock during payment, before final DB persistence
- [ ] Payment gateway integration
- [ ] Booking confirmation emails
- [ ] CI pipeline running k6 smoke tests on every PR

## Author

**Ayush** · [GitHub](https://github.com/imayushdev) · [LinkedIn](https://www.linkedin.com/in/imayushdev/)
