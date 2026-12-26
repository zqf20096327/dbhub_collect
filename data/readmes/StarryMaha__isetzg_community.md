# ISET Community

> **ISET Zaghouan student community app — Flutter + Node.js/SQLite, chat, groups & offline P2P sharing.**

ISET Community is a student platform built for **ISET Zaghouan** (Institut Supérieur des Études Technologiques de Zaghouan, Tunisia). It brings together the student directory, direct and group messaging, notifications, study groups, a campus Wi-Fi diagnostic dashboard, an offline institute guide, and device-to-device offline chat and file sharing for Android.

The repository is a monorepo with two applications:

- **`iset_backend/`** — a Node.js/Express REST API and Socket.IO real-time server backed by SQLite.
- **`iset_frontend/`** — a Flutter application targeting Android (primary platform), Windows, and Web, with an Android-only offline peer-to-peer mode built on Google Nearby Connections.

The app works in three modes: **signed-in online** (full functionality through the backend), **guest / public mode** (Home tab and the offline ISET guide without an account), and **offline / peer-to-peer** (cached data plus direct Nearby Connections messaging and file transfer between nearby students when the campus server is unreachable).

## Table of contents

- [Features](#features)
- [Architecture & tech stack](#architecture--tech-stack)
- [Quick start](#quick-start)
- [Configuration](#configuration)
- [API reference](#api-reference)
- [Socket.IO real-time protocol](#socketio-real-time-protocol)
- [Offline & QR pairing details](#offline--qr-pairing-details)
- [Project layout](#project-layout)
- [Tests & analysis](#tests--analysis)
- [Security & deployment notes](#security--deployment-notes)
- [Contributing](#contributing)

## Features

### Accounts, profiles & student directory
- Register and sign in with a student ID and password. Passwords are hashed with `bcryptjs`, and sessions are JWTs valid for 7 days.
- Profile management: update display name, change password after confirming the current one, upload a profile photo, and remove it.
- Avatars are uploaded as raw `image/jpeg`, `image/png`, or `image/webp` request bodies (up to 5 MiB, magic-byte validated) and served from `/uploads/avatars/`.
- Searchable student directory: `GET /api/auth/users?q=...` filters by name or student ID, excluding the signed-in user.
- Guest mode ("Continue without an account"): guests can browse Home, search the offline campus guide, and check device Wi-Fi status; chats, groups, files, and profile show a sign-in prompt.

### Direct messaging & presence
- Persisted 1:1 conversations in SQLite (`messages` table), available via `GET /api/messages/:userId` and delivered live over Socket.IO.
- Two equivalent send paths: REST `POST /api/messages/send` and Socket.IO `message:send` (with acknowledgement); both save to the database, emit `message:new` only to the recipient's `user:<id>` room, and create a notification for the recipient.
- Online presence broadcast as `users:online`, so the UI can indicate which classmates are connected.
- Automatic deduplication in the Flutter client when merging server history with messages already received live, keeping threads chronological.
- Offline fallback: when the server path fails, "Auto Nearby" can route the message directly over Android Nearby Connections to a paired peer.

### Study groups
- Public and private groups with categories (`study`, `club`, `department`, `project`) and icons (`groups`, `code`, `router`, `storage`, `translate`, `school`, `science`).
- Invite codes: every group gets a unique code; private groups are only visible/joinable via code (`POST /api/groups/join-by-code`). Admins can regenerate a group's code.
- Membership management: join, leave, add classmates, admin-only group deletion, and automatic admin handover to the earliest member when an admin leaves.
- Group chat with member-only history (last 200 messages) and live `group:message:new` broadcasts to the `group:<id>` Socket.IO room, plus `group:deleted` events when an admin deletes a group.
- On an empty database, four starter groups are seeded: **Algorithms**, **Networks**, **Databases**, and **English club**. Group lists, details, and messages are cached locally in the app so they remain browsable offline.

### Notifications
- Per-user notification inbox with type (`system`, `announcement`, `message`, `group`), title, body, optional JSON payload (e.g. deep-link target screen), read flag, and timestamp.
- Unread count, mark one as read, mark all as read, and dismiss. Live `notification:new` events arrive over Socket.IO without waiting for the periodic refresh.
- New accounts receive starter notifications welcoming them and pointing to the offline ISET Zaghouan guide.

### Campus Wi-Fi dashboard
- Live connection information read through platform channels: SSID, BSSID, IP address, gateway, link speed, signal strength, and connection state.
- Real download/upload throughput and ping measured against the backend's `/api/network/ping` and `/api/network/speedtest` endpoints (64 KiB–20 MiB download payload, up to 10 MiB upload sink).
- Live tracking can be paused/resumed and refreshed manually.

### Offline & peer-to-peer (Android)
- QR pairing: each device displays a QR code containing `ISET1|<6-hex code>|<name>|<student id>|<user id>`; scanning it starts Nearby Connections and verifies the connection request against the scanned code.
- Proximity discovery with a short `ISET-<CODE>` advertised name, plus manual accept/reject of incoming connection requests. QR-initiated requests tied to the currently displayed or scanned code can be auto-accepted.
- The bundled local `nearby_connections` plugin (a patched copy of 4.3.0) uses `NON_DISRUPTIVE` advertising so Google Play Services does not switch Wi-Fi on during pairing.
- Direct 1:1 text chat and direct file transfer with connected peers, including an "Auto Nearby" toggle for automatic server -> Nearby fallback.
- Cached session, contact list, and groups preserve the signed-in experience when the device loses connectivity.
- Nearby P2P, QR scanning, and Wi-Fi info are Android-specific; other platforms use the centralized backend only.

### Offline ISET Zaghouan guide
- Built-in offline content covering: About ISET Zaghouan (history and quick facts), Departments & streams (TI, SEG, GPR), Campus & student life (library, clubs, housing, transport), Contact details (address, phone, email, official site), and Student guides & links (registration, housing, scholarships, transport, internships, FAQ).
- Home also provides a local campus events list, shortcuts, and a combined search over guide topics and server-side student directory hits.

## Architecture & tech stack

| Part | Technology | Location |
|---|---|---|
| API server | Node.js >= 22, Express 5, `cors`, `dotenv`, `express.json()` | `iset_backend/server.js` |
| Database | SQLite via `better-sqlite3` 13 (`iset.db`), auto-created schema with idempotent migrations and starter data | `iset_backend/db.js` |
| Auth & security | `bcryptjs`, `jsonwebtoken`, custom `authRequired` middleware | `iset_backend/middleware/auth.js`, `routes/auth.js` |
| Real-time | Socket.IO 4 (`setupRealtime`), JWT handshake auth, `user:<id>` and `group:<id>` rooms | `iset_backend/realtime.js` |
| Notifications | Shared creation/emission helper used by auth, messages, groups, and notification routes | `iset_backend/notifications.js` |
| API docs | Postman collection and local environment | `iset_backend/postman/` |
| Mobile/desktop/web UI | Flutter, Dart >= 3.3, Material 3, `provider` state management | `iset_frontend/` |
| Networking in app | `http`, `socket_io_client`, `shared_preferences` | `iset_frontend/lib/services/`, `lib/state/` |
| Device features | `permission_handler`, `mobile_scanner`, `qr_flutter`, `network_info_plus`, `file_picker`, `path_provider`, `url_launcher`, `web` | `iset_frontend/pubspec.yaml` |
| P2P plugin | Bundled patched `nearby_connections` 4.3.0 (Android) | `iset_frontend/plugins/nearby_connections/` |

Database tables: `users`, `messages`, `notifications`, `groups`, `group_members`, `group_messages`. The startup code adds missing columns (`avatar_url`, `invite_code`, `is_private`), backfills invite codes, hashes any legacy plaintext passwords, and seeds starter notifications and groups.

## Quick start

### Prerequisites

- **Node.js >= 22** and npm (required by `better-sqlite3` 13.2.0; native build tooling for `node-gyp` if no prebuilt binary is available).
- **Flutter SDK** with Dart >= 3.3 (the project is analyzed with Flutter 3.50) and an Android SDK/emulator or a physical Android device for P2P features. Windows desktop and Chrome/web targets are also present in the repository.

### 1. Run the backend

```bash
cd iset_backend
copy .env.example .env.local     # macOS/Linux: cp .env.example .env.local
```

Edit `iset_backend/.env.local` and replace `JWT_SECRET` with a long random string, for example via `node -e "console.log(require('crypto').randomBytes(48).toString('hex'))"`. Optionally set `PORT` (defaults to `3000`).

```bash
npm install
npm start                        # equivalent to: node server.js
```

You should see `Server running on http://localhost:3000`, and `GET /` will return `{"status":"ISET Backend is running","timestamp":"..."}`. The SQLite file `iset.db` and `uploads/avatars/` are created automatically on first run. If `JWT_SECRET` is missing, the server prints an error and exits.

To test the API interactively, import `iset_backend/postman/collections/ISET Phase 1 - Auth and User Directory.postman_collection.json` together with `iset_backend/postman/environments/ISET Backend - Local.postman_environment.json` into Postman.

### 2. Run the Flutter app

```bash
cd iset_frontend
flutter pub get
flutter run --dart-define=ISET_API_BASE_URL=http://<YOUR_LAN_IP>:3000
```

- `ISET_API_BASE_URL` defaults to `http://localhost:3000`, which works for desktop, web, and the Android emulator. On a physical phone, use the LAN IP of the machine running the backend (the manifest sets `android:usesCleartextTraffic="true"` for HTTP LAN traffic).
- The same `--dart-define` flag applies to `flutter build apk` / `flutter build web` / `flutter build windows`.
- Android and Windows platform folders are already checked in; you do not need to run `flutter create .` unless you want to regenerate platform scaffolding. For web, run `flutter run -d chrome`.
- Create an account with a student ID, name, and a password of at least 6 characters, then log in — or choose **Continue without an account** to explore guest mode.

### 3. Try offline P2P (two Android devices)

1. Sign in on both devices with accounts from the same backend (or restore a cached session).
2. Open the **Files** tab and tap **My device QR** on one device; scan it with the QR scanner on the other.
3. Once paired, send a file from the Files tab or a direct chat message with "Auto Nearby" enabled while the backend is unreachable.

## Configuration

| Setting | Where | Default | Notes |
|---|---|---|---|
| `JWT_SECRET` | `iset_backend/.env.local` (or `.env`) | **required** | Server exits if unset. `.env.local` is loaded first and wins over `.env` because dotenv does not override existing values. |
| `PORT` | `iset_backend/.env.local` or `.env` | `3000` | Backend HTTP + Socket.IO port. |
| `ISET_API_BASE_URL` | `--dart-define` in `iset_frontend/lib/config.dart` | `http://localhost:3000` | Base URL used by `ApiClient`; no LAN addresses are committed. |

The app's bottom navigation has five tabs: **Home**, **Chats**, **Groups**, **Files**, **Profile**. `AuthProvider` restores the persisted session at startup (or keeps a cached session for Nearby-only chat if restoration fails); `SessionGate` chooses between login, guest shell, and authenticated shell. `ChatProvider`, `GroupsProvider`, `NotificationsProvider`, and `P2PProvider` are wired together in `lib/main.dart` so live Socket.IO and Nearby events update the UI immediately.

## API reference

All endpoints except `GET /`, `/api/network/*`, and `/uploads/avatars/*` require `Authorization: Bearer <token>`. Errors are returned as `{"error": "..."}` with an appropriate 4xx/5xx status.

### Auth — `/api/auth`

| Method | Path | Request / Response |
|---|---|---|
| `POST` | `/register` | Body `{ "student_id", "name", "password" }` (password >= 6 chars). Returns `201 { "message": "User registered", "user_id" }` and seeds welcome notifications. Duplicate student ID -> `409`. |
| `POST` | `/login` | Body `{ "student_id", "password" }`. Returns `{ "token", "user": { id, student_id, name, avatar_url } }`. |
| `GET` | `/me` | Returns `{ "user": { id, student_id, name, avatar_url } }`. |
| `GET` | `/users?q=` | Returns `{ "users": [...] }` (excluding self); optional `q` matches name or student ID (case-insensitive, limit 50). |
| `PATCH` | `/profile` | Body `{ "name": "New Name" }` (<= 60 chars). Returns `{ "user" }`. |
| `PATCH` | `/password` | Body `{ "current_password", "new_password" }` (new >= 6 chars). Returns `{ "message": "Password updated" }`. |
| `PUT` | `/profile/photo` | Raw JPEG/PNG/WebP body with matching `Content-Type`, <= 5 MiB. Returns `{ "user" }` including `avatar_url`; replaces and deletes the previous avatar file. |
| `DELETE` | `/profile/photo` | Clears `avatar_url` and deletes the stored file. Returns `{ "user" }`. |

### Messages — `/api/messages`

| Method | Path | Request / Response |
|---|---|---|
| `GET` | `/:userId` | Returns the full conversation with that user as an array of `{ id, sender_id, receiver_id, content, timestamp }` in chronological order. |
| `POST` | `/send` | Body `{ "receiver_id", "content" }` (<= 4000 chars). Returns `201` with the saved message; emits `message:new` and `notification:new` to the recipient. |

### Groups — `/api/groups`

| Method | Path | Request / Response |
|---|---|---|
| `GET` | `/?q=` | Returns `{ "groups": [...] }` with `member_count`, `is_member`, `role`, `last_message`, `last_message_at`; private groups appear only to members; `invite_code` is exposed to members only. |
| `POST` | `/` | Body `{ name, description?, category?, icon?, is_private?, member_ids? }`. Creates the group, adds creator as `admin` plus optional members, generates an invite code, and notifies added members. Returns `201 { "group" }`. |
| `POST` | `/join-by-code` | Body `{ "code" }`. Normalizes codes (uppercase, alphanumeric) and joins the matching group. Returns `{ "group" }`. |
| `GET` | `/:id` | Returns `{ "group", "members" }`; private groups require membership. |
| `POST` | `/:id/join` | Joins a public group (or a private group the user already belongs to); first member becomes `admin`. |
| `POST` | `/:id/leave` | Leaves the group, hands off admin role if no admins remain, and removes the user's sockets from the group room. |
| `POST` | `/:id/members` | Body `{ "user_id" }`. Adds a classmate (members only) and sends them a notification. Returns `201 { "group", "members" }`. |
| `POST` | `/:id/invite-code` | Admin-only: generates a new invite code. Returns `{ "invite_code", "group" }`. |
| `DELETE` | `/:id` | Admin-only: deletes group, memberships, and messages; emits `group:deleted`. |
| `GET` | `/:id/messages` | Member-only: last 200 messages with sender name and student ID. |
| `POST` | `/:id/messages` | Member-only: body `{ "content" }` (<= 4000 chars). Returns `201 { "message" }` and emits `group:message:new`. |

### Notifications — `/api/notifications`

| Method | Path | Description |
|---|---|---|
| `GET` | `/` | Returns `{ "notifications": [...], "unread": <count> }` (last 100, newest first). |
| `POST` | `/` | Body `{ "title", "body", "type"?, "data"? }`; creates and emits a notification for the current user (for testing without an admin panel). |
| `POST` | `/:id/read` | Marks one notification read. |
| `POST` | `/read-all` | Marks the entire inbox read; returns `{ "updated": <count> }`. |
| `DELETE` | `/:id` | Dismisses a notification. |

### Network — `/api/network` (public)

| Method | Path | Description |
|---|---|---|
| `GET` | `/ping` | `{ "ok": true, "server_time": <ms> }` with `Cache-Control: no-store` for latency measurement. |
| `GET` | `/speedtest?bytes=` | Returns a `Buffer.alloc` payload of 64 KiB–20 MiB (default 5 MiB) as `application/octet-stream`. |
| `POST` | `/speedtest` | Accepts any raw body up to 10 MiB and returns `{ "ok": true, "received_bytes" }`. |

## Socket.IO real-time protocol

Connect to the same HTTP server and authenticate during the handshake with `auth: { token }` or `Authorization: Bearer <token>`. On connection, the server joins the socket to `user:<id>` and to `group:<id>` for every group membership, then broadcasts `users:online`.

| Direction | Event | Payload / purpose |
|---|---|---|
| Client -> server | `message:send` | `{ receiver_id, content }`; optional ack `(result) => { ok, message? }` or `{ ok: false, error }`. |
| Server -> client | `message:new` | Direct message saved by either the REST or socket path; sent only to `user:<receiver_id>`. |
| Server -> client | `notification:new` | Public notification shape (`id`, `type`, `title`, `body`, `data`, `read`, `created_at`) sent to `user:<user_id>`. |
| Server -> client | `users:online` | Array of currently online user IDs, broadcast on connect/disconnect. |
| Server -> client | `group:message:new` | New group message emitted to `group:<group_id>` by the REST send route. |
| Server -> client | `group:deleted` | `{ group_id }` emitted to `group:<group_id>` when an admin deletes a group. |

## Offline & QR pairing details

- **Device code:** a stable 6-character uppercase hex code (e.g. `AB12CD`) is advertised as `ISET-AB12CD` over Nearby Connections and included in the QR payload.
- **QR payload:** `ISET1|<code>|<friendly name>|<student id>|<user id>`. Older `ISET1|CODE|name` payloads are still parsed.
- **Handshake:** connection requests use `ISET-CODE|name|targetCode|studentId|userId`, letting the scanned device verify that the request came from its QR code and attach a stable identity (user ID rather than display name) to Nearby chat. Older `name|ISET-CODE` requests are also supported.
- **Radio behaviour:** discovery stops after a Nearby connection is established to keep the link stable, and restarts when another QR scan is needed. Advertising uses `NON_DISRUPTIVE` mode to avoid Google Play Services toggling Wi-Fi.
- **Local caching:** `shared_preferences` stores the session, contacts, and groups; incoming Nearby text is merged into the corresponding chat thread via `ChatProvider`.

Required Android permissions are declared in `iset_frontend/android/app/src/main/AndroidManifest.xml`: `INTERNET`, `CAMERA`, network/Wi-Fi state, Bluetooth / BLE (depending on Android version), `NEARBY_WIFI_DEVICES`, location (for SSID/BSSID and older BLE), and storage permissions for file payloads.

## Project layout

```text
.
├── .gitignore
├── iset_backend/
│   ├── .env                     # tracked dev default: PORT=3000 only
│   ├── .env.example             # PORT + JWT_SECRET template
│   ├── .gitignore               # node_modules/, .env, iset.db, uploads/avatars/
│   ├── package.json             # npm start -> node server.js
│   ├── package-lock.json
│   ├── server.js                # Express app, CORS, static avatars, route mounting
│   ├── db.js                    # SQLite schema, migrations, starter seeds
│   ├── realtime.js              # Socket.IO auth, rooms, message:send, presence
│   ├── notifications.js         # createNotification / emitNotification / toPublic
│   ├── groupCode.js             # unique invite-code generator
│   ├── middleware/auth.js       # JWT authRequired + JWT_SECRET
│   ├── routes/
│   │   ├── auth.js              # register, login, me, users, profile, password, photo
│   │   ├── messages.js          # 1:1 history + REST send
│   │   ├── groups.js            # groups, members, invite codes, group chat
│   │   ├── notifications.js     # inbox, read, read-all, dismiss
│   │   └── network.js           # ping + download/upload speedtest
│   └── postman/                 # collection, environment, globals
└── iset_frontend/
    ├── pubspec.yaml             # Flutter dependencies, assets/iset/
    ├── analysis_options.yaml
    ├── lib/
    │   ├── main.dart            # MultiProvider + SessionGate
    │   ├── config.dart          # ISET_API_BASE_URL (--dart-define)
    │   ├── theme.dart           # colors + branding
    │   ├── models/              # user.dart, chat_message.dart, study_group.dart,
    │   │                        # app_notification.dart
    │   ├── services/
    │   │   ├── api_client.dart  # all REST calls + ApiException
    │   │   ├── p2p/android_nearby.dart
    │   │   └── wifi/            # wifi_info, speed_test, wifi_native, wifi_web (+ stubs)
    │   ├── state/               # auth_provider, chat_provider, groups_provider,
    │   │                        # notifications_provider, p2p_provider
    │   └── screens/             # login, shell, home, chat, groups, group_detail,
    │                            # community_screens (chats/files/profile/locked),
    │                            # notifications, qr_scan, wifi_dashboard, iset_info
    ├── plugins/nearby_connections/  # bundled patched Android plugin
    ├── android/  windows/  web/  assets/iset/
    └── test/                    # widget & provider tests
```

## Tests & analysis

```bash
cd iset_frontend
flutter analyze
flutter test
```

The Flutter test suite (`test/`) covers home search and shortcuts, group filtering and creation, chat history merging, QR payload/handshake parsing and pairing, offline session restoration, and automatic offline -> Nearby switching. The backend does not currently have an automated test suite (`npm test` is a placeholder); use the Postman collection in `iset_backend/postman/` to exercise the endpoints.

## Security & deployment notes

- **Always set a strong `JWT_SECRET`** in `iset_backend/.env.local` before exposing the server beyond localhost. `.env.local` is gitignored; `.env` is loaded as a fallback.
- `iset_backend/iset.db` and `iset_backend/.env` are currently tracked in git as development defaults (`.env` contains only `PORT=3000`, but `iset.db` may contain dev accounts). Before a public or production deployment, untrack them with `git rm --cached iset_backend/iset.db iset_backend/.env`, rotate any real secret, and ensure your deployment uses fresh credentials.
- Authentication uses stateless JWTs with no server-side revocation; treat token leakage as account compromise and use HTTPS in production (reverse proxy or TLS termination).
- CORS is currently open (`origin: '*'`) and Socket.IO allows all origins, intended for a campus LAN prototype; restrict origins for production.
- SQLite and local avatar files suit a single-instance campus/LAN deployment. For multi-instance or internet-scale use, move to a managed database and object storage.
- `iset_backend/README.md` and `iset_frontend/README.md` document earlier project phases only; this root README describes the full current feature set.

## Contributing

Issues and pull requests are welcome. Keep backend changes consistent with the Express/Socket.IO + SQLite structure, add or update Flutter widget/provider tests when changing UI or offline behaviour, and never commit `.env.local`, real secrets, or a populated `iset.db`.

