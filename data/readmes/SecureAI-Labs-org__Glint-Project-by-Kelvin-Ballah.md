# Glint

An Instagram-inspired social media platform with photo and video sharing, stories, reels, real-time messaging and live notifications.

![React](https://img.shields.io/badge/React-18-61DAFB?logo=react&logoColor=black)
![Vite](https://img.shields.io/badge/Vite-5-646CFF?logo=vite&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-3-06B6D4?logo=tailwindcss&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?logo=flask&logoColor=white)
![Socket.IO](https://img.shields.io/badge/Socket.IO-Real--time-010101?logo=socketdotio&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8-4479A1?logo=mysql&logoColor=white)

**[View the Live Demo](https://YOUR-LIVE-LINK.vercel.app)**

![Glint home feed](docs/screenshots/home.png)

## Table of Contents

- [Live Demo](#live-demo)
- [Screenshots](#screenshots)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Configuration](#configuration)
- [API Overview](#api-overview)
- [Security](#security)
- [Testing](#testing)
- [Deployment](#deployment)
- [Troubleshooting](#troubleshooting)
- [Roadmap](#roadmap)

## Live Demo

**Link:** [https://YOUR-LIVE-LINK.vercel.app](https://YOUR-LIVE-LINK.vercel.app)

Create a free account to explore the app.

## Screenshots

| Home Feed | Profile |
|---|---|
| ![Home feed](docs/screenshots/home.png) | ![User profile](docs/screenshots/profile.png) |

| Messages | Explore |
|---|---|
| ![Real-time messaging](docs/screenshots/messages.png) | ![Explore page](docs/screenshots/explore.png) |

<p align="center">
  <img src="docs/screenshots/mobile.png" alt="Glint mobile view" width="280">
</p>

## Features

**Accounts and profiles**
- Registration, login with email or username, "remember me" and password reset
- Editable profiles with avatar, bio, website and location
- Public and private accounts, follow requests and user blocking
- Account deactivation and deletion

**Content**
- Image and MP4 video posts with crop and adjust tools
- Public, followers-only and draft visibility
- Likes, comments, replies, saved posts and post reporting
- Expiring stories with viewer lists and the option to hide them from specific users
- Explore, Reels, search with history, user suggestions and trending hashtags

**Real time**
- Direct messaging with photos and shared posts
- Typing indicators, online status and sent/delivered/seen receipts
- Live notifications and unread badges

**Interface**
- Responsive layout with desktop sidebar and mobile navigation
- Selectable themes

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React 18, Vite, Tailwind CSS, React Router, Axios, Socket.IO Client |
| Backend | Python, Flask, Flask-SocketIO, Flask-Limiter, Flask-CORS |
| Authentication | JWT, bcrypt |
| Database | MySQL 8 / MariaDB 10.4+ (TiDB Cloud compatible) |
| Media | Pillow; local disk or Supabase Storage |

## Architecture

```mermaid
flowchart LR
    A[React SPA] -- REST /api --> B[Flask API]
    A <-- Socket.IO --> B
    B --> C[(MySQL / TiDB)]
    B --> D[Local uploads or Supabase Storage]
```

## Project Structure

```text
.
├── backend/
│   ├── config/          # Settings and database connection
│   ├── controllers/     # Request handling and business logic
│   ├── middleware/      # JWT authentication
│   ├── routes/          # API route definitions
│   ├── services/        # Uploads, storage, mail and helpers
│   ├── sockets/         # Real-time events and presence
│   ├── tests/           # API, storage, real-time and browser tests
│   └── server.py        # Application entry point
├── database/
│   ├── migrations/      # Upgrades for existing databases
│   └── schema.sql       # Full schema for new installs
├── docs/
│   └── screenshots/     # README images
└── frontend/
    └── src/             # Components, pages, layouts, context, hooks, services
```

## Getting Started

### Prerequisites

- Python 3.8+
- Node.js 18+
- MySQL 8 or MariaDB 10.4+ (XAMPP works)

### 1. Clone the repository

```bash
git clone https://github.com/SecureAI-Labs-org/Glint-Project-by-Kelvin-Ballah.git
cd Glint-Project-by-Kelvin-Ballah
```

### 2. Create the database

Import `database/schema.sql` through phpMyAdmin, or run:

```bash
mysql -u root -p < database/schema.sql
```

### 3. Start the backend

```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # Windows: copy .env.example .env
python server.py
```

Set a strong `SECRET_KEY` in `.env` before starting. The API runs at `http://localhost:5000`.

### 4. Start the frontend

In a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`.

### Upgrading an existing database

New installs can skip this. For an older database, run these once, in order:

1. `database/migrations/002_search_history.sql`
2. `database/migrations/003_messaging_settings.sql`

## Configuration

### Backend (`backend/.env`)

| Variable | Description | Default |
|---|---|---|
| `SECRET_KEY` | Signing key for JWTs. Must be changed. | Development placeholder |
| `FLASK_DEBUG` | Set to `1` for local development only | Off |
| `DB_HOST`, `DB_PORT` | Database address | `127.0.0.1`, `3306` |
| `DB_USER`, `DB_PASSWORD`, `DB_NAME` | Database credentials | `root`, empty, `glint` |
| `DB_SSL`, `DB_SSL_CA` | TLS for hosted databases | Off, system certificates |
| `FRONTEND_URL` | Base URL used in password reset links | `http://localhost:5173` |
| `CORS_ORIGINS` | Comma-separated allowed origins (`*` wildcards supported) | `http://localhost:5173` |
| `MAIL_HOST`, `MAIL_PORT`, `MAIL_USER`, `MAIL_PASSWORD`, `MAIL_FROM` | SMTP for reset emails. Without a host, the link prints in the terminal. | Unset |
| `UPLOAD_DIR` | Local media folder | `backend/uploads` |
| `SUPABASE_URL`, `SUPABASE_SERVICE_KEY`, `SUPABASE_BUCKET` | Production media storage | Unset, unset, `glint-media` |

### Frontend (`frontend/.env`)

| Variable | Description |
|---|---|
| `VITE_API_URL` | Backend URL, without a trailing slash. Leave empty in development. |

## API Overview

All endpoints are under `/api`. Apart from registration, login, password reset and the health check, they require `Authorization: Bearer <token>`.

| Area | Base paths |
|---|---|
| Authentication | `/auth/*` |
| Users and follows | `/users`, `/follow-requests`, `/blocks` |
| Posts and comments | `/posts`, `/comments` |
| Stories | `/stories` |
| Discovery | `/search`, `/explore`, `/reels`, `/hashtags/trending` |
| Messaging | `/conversations`, `/messages` |
| Notifications | `/notifications`, `/counts` |
| Account and settings | `/account/*`, `/settings/*` |
| Health check | `/health` |

## Security

- Passwords are hashed with bcrypt
- JWTs expire after 1 day (30 days with "remember me") and are revoked on logout
- Password reset tokens are hashed, single-use and valid for 1 hour
- Rate limiting on login, registration, password reset and content creation
- Images are decoded and re-encoded on upload; videos are checked by file signature and size
- Size limits: 5 MB avatars, 10 MB images, 50 MB videos
- Access control is enforced in the API

## Testing

> **Warning:** tests write to the configured database. Use a local, disposable one, and re-import `schema.sql` before each database test run.

```bash
cd backend
python tests/test_storage.py     # Storage, using a fake Supabase server
python tests/test_api.py         # REST API
python tests/test_realtime.py    # Socket.IO
```

Browser tests (`tests/e2e_browser.py`, `tests/e2e_realtime.py`) also require Playwright, the backend on port 5000, and a frontend preview:

```bash
cd frontend
npm run build
npx vite preview --port 4173
```

Add `http://localhost:4173` to `CORS_ORIGINS` first.

## Deployment

Suggested setup: Vercel (frontend), Render (backend), TiDB Cloud (database) and Supabase Storage (media).

**Database (TiDB Cloud)**
- Use version 8.5+ with foreign keys enabled, since Glint relies on cascading deletes
- Import `database/schema.sql`
- Set `DB_PORT=4000` and `DB_SSL=true`, plus your host and credentials

**Media (Supabase Storage)**
- Create a public bucket named `glint-media`
- Set the three `SUPABASE_*` variables on the backend
- Never expose the service role key in the frontend or commit it

**Backend (Render)**
- Set `SECRET_KEY`, the database variables, `FRONTEND_URL` and `CORS_ORIGINS`
- Leave `FLASK_DEBUG` unset
- Run a **single process**, because online presence is stored in memory

**Frontend (Vercel)**
- Set the root directory to `frontend`
- Set `VITE_API_URL` to the backend's HTTPS URL

## Troubleshooting

| Problem | Fix |
|---|---|
| "Cannot reach the server" or CORS error | Add the exact frontend address to `CORS_ORIGINS` |
| Media missing after a redeploy | Use Supabase Storage; host disks may be wiped |
| Media missing locally after moving the project | Copy `backend/uploads/` or set a fixed `UPLOAD_DIR` |
| `ModuleNotFoundError` after an update | Deploy the whole updated project, not individual files |

## Roadmap

- [x] Authentication, app shell and themes
- [x] Profiles, follows, privacy and blocking
- [x] Posts, stories, search, explore and reels
- [x] Real-time messaging and notifications
- [x] Settings
- [ ] Production deployment

## Author

Built by **Kelvin Ballah**, hosted under [SecureAI Labs](https://github.com/SecureAI-Labs-org).
