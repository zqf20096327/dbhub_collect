# Fire Guard Platform

**The backend for an IoT-enabled fire monitoring and alert support system.**

![Node.js](https://img.shields.io/badge/Node.js-18%2B-339933?logo=nodedotjs&logoColor=white) ![Express](https://img.shields.io/badge/Express-4-000000?logo=express&logoColor=white) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql&logoColor=white) ![Firebase](https://img.shields.io/badge/Firebase-Cloud%20Messaging-FFCA28?logo=firebase&logoColor=black) ![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Fire Guard Platform connects sensor-equipped IoT devices with the Fire Guard mobile application. It receives monitoring data, processes potential fire and gas-related events, manages alert recipients, and provides the APIs that support device monitoring, incident history, and fire safety information.

The project brings hardware, backend services, and mobile software together to help people stay informed about potential hazards and notify their trusted contacts.

[Mobile application](https://github.com/NguyenMinhDuc163/Fire-guard-mobile) · [API reference](API-document.pdf) · [Getting started](#getting-started) · [Report an issue](https://github.com/NguyenMinhDuc163/fireguard-platform/issues)

> **Safety notice:** Fire Guard is a monitoring and alert support tool, not a certified fire alarm system or a replacement for emergency services. Alert delivery depends on connected devices, network availability, configuration, and external providers. In a real emergency, contact local emergency services directly.

## Key features

| Area | Capabilities |
| --- | --- |
| IoT monitoring | Receive and store flame, gas, and air-quality sensor readings; retrieve and update sensor and buzzer status. |
| Event processing | Evaluate sensor readings using application rules and consecutive-reading checks, with notification cooldowns. |
| Fire detection images | Accept camera images and externally supplied detection metadata, including confidence and severity; store and retrieve recent images. |
| Alert delivery | Send push notifications through Firebase Cloud Messaging (FCM), resolve registered recipients, record delivery outcomes, and clear invalid FCM tokens. |
| Trusted contacts | Manage family member relationships and send support alerts to registered recipients. |
| Location and history | Save monitoring coordinates and fire-status information; retrieve locations and filter notification history by date. |
| Account management | Registration, JWT-based login, profile updates, password recovery, avatar uploads, and soft account deletion. |
| Fire safety content | Retrieve and manage fire-related news, safety guides, and escape-skill content. |
| Voice alerts | Optional ClickSend integration for sending voice alerts to a configured phone number. |

## System architecture

```mermaid
flowchart LR
    IoT[IoT sensors and camera devices] --> API[Fire Guard Platform]
    Mobile[Fire Guard mobile app] <--> API
    API <--> DB[(PostgreSQL)]
    API --> Files[Local image storage]
    API --> FCM[Firebase Cloud Messaging]
    FCM --> Mobile
    API --> Voice[ClickSend voice alerts]
    API --> Mail[SMTP email service]
```

The server is a modular Node.js/Express application. API requests are routed to controllers, which validate input and coordinate service logic. Services and models handle persistence and external integrations. The server receives detection results from external devices; it does not itself run a fire-detection computer vision model.

## Technology stack

| Component | Technology |
| --- | --- |
| Runtime and API | Node.js, Express, CommonJS |
| Database | PostgreSQL (`pg`); MySQL connection adapter (`mysql2`) |
| Authentication | JWT, bcrypt |
| Validation | Joi |
| Push notifications | Firebase Cloud Messaging HTTP v1, Google Auth Library |
| Integrations | Axios, ClickSend, Nodemailer |
| File uploads | Multer, local filesystem |
| Logging | Winston, Morgan |
| Deployment | Docker, Docker Compose |

PostgreSQL is the recommended database. Although a MySQL connection adapter exists, several services use PostgreSQL-specific queries and result formats. Full MySQL compatibility is not established.

## Getting started

### Prerequisites

- Node.js 18+ and npm (use a maintained Node.js release for new deployments where compatible).
- A running PostgreSQL database.
- A Firebase project and service account for push notifications.
- Docker and Docker Compose if running the containerized service.

### 1. Clone and install

```bash
git clone https://github.com/NguyenMinhDuc163/fireguard-platform.git
cd fireguard-platform
npm install
cp .env.example .env
```

### 2. Configure the environment

Edit `.env` with your own environment-specific values. Never commit real credentials.

| Variable | Description |
| --- | --- |
| `DB_TYPE` | Set to `postgres` for the recommended database. |
| `DB_HOST`, `DB_PORT` | Database host and port. |
| `DB_USER`, `DB_PASSWORD`, `DB_NAME` | Database credentials and database name. |
| `PORT` | HTTP server port; defaults to `3000`. |
| `NODE_ENV` | Application environment, e.g. `development` or `production`. |
| `JWT_SECRET` | Private signing secret for authentication tokens. |
| `BASE_URL` | Base API URL used by server-to-server alert requests, including `/api/v1` (e.g. `http://localhost:3000/api/v1` for local development). |
| `ESP8266_IP` | ESP8266 address, where required by your integration. |
| `FIREBASE_SERVICE_ACCOUNT_FILE` | Path to a private Google service-account JSON file. `GOOGLE_APPLICATION_CREDENTIALS` is also supported as a fallback. |
| `API_USERNAME`, `API_KEY`, `PHONE_NUMBER` | ClickSend credentials and configured voice-alert recipient, if enabled. |
| `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_USER`, `EMAIL_PASS` | SMTP settings for password recovery. |
| `FRONTEND_URL` | Frontend URL used when generating password-reset links. |

Some integration-specific variables are read by the code but are not yet listed in `.env.example`; add them when configuring those features.

### 3. Prepare the database

Use [ddl.sql](ddl.sql) as the starting point for the PostgreSQL schema. Review it before applying it to an empty development database.

The SQL snapshot is not a complete migration system. In particular, current image-detection and history services expect a `fire_detections` table that is not defined in the snapshot. Ensure your database schema matches the current models and services before enabling those features.

### 4. Configure Firebase

Create a service account for your own Firebase project and store its credential file outside the repository. Set `FIREBASE_SERVICE_ACCOUNT_FILE` to its absolute path, or use `GOOGLE_APPLICATION_CREDENTIALS`.

The current token service also supports the legacy default path `src/configs/firebase-admin-api.json`. Prefer an externally managed credential file. The FCM message endpoint in `src/services/notifications.service.js` currently references the original Firebase project; review the project ID when connecting your own Firebase project.

### 5. Run locally

```bash
npm run dev
```

Or run without auto-reload:

```bash
npm start
```

The server listens on `0.0.0.0` using the configured `PORT` (default `3000`). The API is primarily available under `/api/v1`.

Use an isolated development database and test recipients. Do not connect live emergency recipients or trigger real alerts while validating a development setup.

## API overview

Selected routes implemented in the current server:

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `POST` | `/api/v1/auth/register` | Create an account. |
| `POST` | `/api/v1/auth/login` | Authenticate and obtain an access token. |
| `POST` | `/api/v1/sensors/data` | Submit IoT sensor readings. |
| `POST` | `/api/v1/data/save` | Save sensor data. |
| `GET` | `/api/v1/iot/status` | Retrieve device status. |
| `POST` | `/api/v1/iot/status/save` | Update device status. |
| `POST` | `/api/v1/fire/detection` | Upload a detection image and metadata (multipart). |
| `GET` | `/api/v1/fire/images` | Retrieve recent detection images. |
| `POST` | `/api/v1/notifications/send` | Request alert delivery. |
| `POST` | `/api/v1/notifications/family` | Send a family notification. |
| `GET` | `/api/v1/family/list` | List registered family members. |
| `POST` | `/api/v1/family/add` | Register a family member. |
| `POST` | `/api/v1/family/delete` | Remove a family member. |
| `POST` | `/api/v1/user_location` | Query or save location information. |
| `GET` | `/api/v1/history` | Retrieve notification history. |
| `GET` | `/api/v1/guides_and_news` | Retrieve safety content. |

Protected routes expect an `Authorization: Bearer <JWT>` header. Some device and integration routes are currently exempt from the global JWT middleware; review route-level authorization before exposing the server publicly.

### Response format

Most endpoints use a shared JSON response envelope:

```json
{
  "code": 200,
  "data": [],
  "status": "success",
  "message": "",
  "error": ""
}
```

Clients should inspect `code` and `status` in the response body as well as the HTTP status. The current API may return HTTP 200 for application-level errors.

For additional API documentation, see [API-document.pdf](API-document.pdf) or the [editable document](API-document.docx). The route definitions in `src/routes/` are the authoritative reference if the documents differ from the current implementation.

## Docker deployment

The supplied `docker-compose.yml` runs the application container only. The database must be provisioned separately and be reachable from inside the container.

| Setting | Default |
| --- | --- |
| Image | `nguyenduc1603/fire_guard_service:latest` |
| Host port | `3333` |
| Container port | `3000` |
| Runtime configuration | `.env` |
| Persistent uploads | `./public/uploads` |

After configuring `.env`, the database, and private Firebase credentials, use a trusted, audited image:

```bash
docker compose pull
docker compose up -d
docker compose logs -f app
```

Stop the service:

```bash
docker compose down
```

Use a local Compose override to mount private credentials read-only at runtime and set `FIREBASE_SERVICE_ACCOUNT_FILE` to the mounted path. Do not bake service-account files into an image.

### Building your own image

The current Dockerfile copies `.env` and the build context into the image. Before building or publishing an image, review the Dockerfile and `.dockerignore`, exclude secrets and private uploads, and move sensitive configuration to runtime environment variables and mounts. Do not build or push the current setup with real credentials present in the build context.

Once those safeguards are in place, the existing Compose image can be built locally with the configured tag:

```bash
docker build -t nguyenduc1603/fire_guard_service:latest .
docker compose up -d --pull never
```

For shared deployments, use a registry and image tag you control, preferably an immutable version tag rather than `latest`.

## Project structure

```text
fireguard-platform/
├── server.js                 # HTTP server entry point
├── src/
│   ├── app.js                # Express application and route registration
│   ├── configs/              # Database and Firebase token configuration
│   ├── controllers/          # Request handling and validation
│   ├── middleware/           # Authentication, logging and file uploads
│   ├── models/               # Database access
│   ├── routes/               # REST API endpoints
│   ├── services/             # Business logic and external integrations
│   └── utils/                # Shared helpers and validation
├── public/uploads/           # Uploaded avatars and fire detection images
├── test/                     # Existing test files and manual test page
├── ddl.sql                   # Database schema snapshot
├── Dockerfile
├── docker-compose.yml
└── .env.example
```

## Operational notes

- **Firebase credentials:** If credential loading fails, verify the configured file path and its permissions inside the running process or container.
- **Database connectivity:** In Docker, `localhost` refers to the container itself, not the host database. Configure a reachable database host.
- **Docker image not found:** Verify that the image and tag exist in the intended registry and that the account has permission to pull them.
- **Browser integrations:** The current CORS configuration allows a specific frontend origin. Review it when configuring a different frontend.
- **Testing:** The existing `npm test` script is a placeholder; an automated test runner and complete test setup are not configured yet.

## Security and deployment considerations

Before using the platform outside an isolated development environment, review authentication on device and alert routes, per-user authorization, rate limiting, file upload access, secret management, and log redaction. Avoid logging tokens and personal information. Keep dependencies updated and place public traffic behind HTTPS.

Alert delivery is best effort. The current sensor thresholds, in-memory cooldowns, recipient routing, and sample incident details require validation with your hardware and deployment configuration. Test all alert integrations with controlled recipients before enabling them in a live environment.

## Contributing

Issues and pull requests are welcome. When proposing a change, describe the problem, keep the scope focused, and document any changes to API contracts, database schemas, or configuration. Never include credentials, real user information, or private device data in an issue or pull request.

## License

This repository is licensed under the [MIT License](LICENSE).

---

**Fire Guard** — connecting IoT monitoring and mobile alert support for fire safety.
