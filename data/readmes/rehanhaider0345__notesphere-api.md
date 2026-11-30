# NoteSphere API

PHP REST API behind [NoteSphere](https://notesphere-plum.vercel.app), a Markdown note-taking app.
The React frontend lives in [notesphere-frontend](https://github.com/rehanhaider0345/notesphere-frontend).

![PHP](https://img.shields.io/badge/PHP_8.1-777BB4?logo=php&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL_(TiDB_Cloud)-4479A1?logo=mysql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Render](https://img.shields.io/badge/Render-46E3B7?logo=render&logoColor=black)

<a href="https://notesphere-plum.vercel.app"><img src="https://raw.githubusercontent.com/rehanhaider0345/notesphere-frontend/main/docs/tour.gif" alt="The NoteSphere app that this API powers" width="100%" /></a>

<sub>The [NoteSphere app](https://notesphere-plum.vercel.app) that this API powers.</sub>

**Base URL:** `https://notesphere-api.onrender.com`

## Stack

- **PHP 8.1 + Apache** in a Docker image (`php:8.1-apache` with `mysqli`)
- **TiDB Cloud** (serverless, MySQL-compatible), connected over TLS
- **Render** web service, deployed from `main`
- Configuration through environment variables only: no credentials in the repo

## Endpoints

All requests and responses are JSON. `POST` bodies are sent with `Content-Type: application/json`.

### Auth and sessions

| Method | Endpoint | Body / query | Returns |
|---|---|---|---|
| POST | `/signup.php` | `{ username, email, password }` | `{ status }` |
| POST | `/login.php` | `{ username, password }` | `{ status, user, session_id }` |
| POST | `/logout.php` | `{ session_id }` | `{ status }` and records the logout time |
| GET | `/get_sessions.php?user_id=` | | list of sign-ins with device info |
| POST | `/clear_sessions.php` | `{ user_id }` | `{ status }` |

### Notes

| Method | Endpoint | Body / query | Returns |
|---|---|---|---|
| GET | `/get_notes.php?user_id=` | | active notes with `tags[]` and `is_pinned` |
| POST | `/add_note.php` | `{ user_id, title, content, color, tags[] }` | `{ status, note_id }` |
| POST | `/update_note.php` | `{ note_id, title, content, color, tags[]? }` | `{ status }` (tags are replaced when sent) |
| POST | `/toggle_pin.php` | `{ note_id, pinned }` | `{ status, pinned }` |
| POST | `/delete_note.php` | `{ note_id }` | moves the note to the recycle bin |
| GET | `/get_bin_notes.php?user_id=` | | notes in the bin, newest first |
| POST | `/restore_note.php` | `{ note_id }` | `{ status: "restored" }` |
| POST | `/permanent_delete.php` | `{ note_id }` | `{ status: "deleted_permanently" }` |

### Settings

| Method | Endpoint | Body / query | Returns |
|---|---|---|---|
| GET | `/get_theme.php?user_id=` | | `{ theme }`: `light`, `dark` or `system` |
| POST | `/update_theme.php` | `{ user_id, theme }` | `{ status }` |
| GET | `/` | | health check |

## Database

[`schema.sql`](schema.sql) creates six tables:

| Table | Purpose |
|---|---|
| `User` | accounts |
| `Note` | notes; `deleted_at` marks the bin, `is_pinned` marks important notes |
| `Tag`, `Note_Tag` | tags and the many-to-many link to notes |
| `Login_Session` | sign-in and sign-out times with device info |
| `User_Settings` | theme preference |

## Configuration

| Variable | Example | Notes |
|---|---|---|
| `DB_HOST` | `gateway01.us-west-2.prod.aws.tidbcloud.com` | |
| `DB_PORT` | `4000` | defaults to `3306` |
| `DB_USER` | `xxxx.root` | |
| `DB_PASS` | | |
| `DB_NAME` | `notesphere` | |
| `DB_SSL` | `true` | required by TiDB Cloud and most hosted MySQL |

See [`.env.example`](.env.example).

## Run locally

```bash
git clone https://github.com/rehanhaider0345/notesphere-api.git
cd notesphere-api
cp .env.example .env              # fill in your database details
mysql ... < schema.sql            # or paste schema.sql into your provider's SQL console

docker build -t notesphere-api .
docker run --rm -p 8080:80 --env-file .env notesphere-api
curl http://localhost:8080/       # {"status":"ok","message":"NoteSphere API running"}
```

## Deploy to Render

1. Create a **Web Service** from this repo (Render detects the `Dockerfile`), or use [`render.yaml`](render.yaml) as a Blueprint.
2. Add the environment variables above in the service's **Environment** tab.
3. Every push to `main` redeploys.

The free plan sleeps when idle, so the first request after a break can take up to a minute.

## Known limitations

This started as a university project and still has gaps that are being worked on:

- Passwords are stored in plain text
- Several older endpoints build SQL from request values instead of prepared statements
- Requests are trusted by `user_id` / `note_id`; there is no token-based auth yet
- CORS allows any origin
