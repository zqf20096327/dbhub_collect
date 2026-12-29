# Free Agent FC

A self-hosted platform for organizing seven-a-side football. Players can discover games and join as free agents, while organizers manage teams, pitches, payments and attendance.

![Free Agent FC match centre showing an upcoming game and tactical formation](docs/screenshots/overview.png)

## What it does

- Discover games by date, location, price and availability using list, calendar and map views.
- Register for matches, manage availability and review individual costs.
- Assemble balanced teams with position and group constraints.
- Coordinate pitch reservations, referees, equipment and attendance.
- Schedule league fixtures, record results and view standings.
- Track payments, refunds and participation records.

## Showcase

<details>
<summary>Game discovery</summary>

Upcoming games with venues, prices and available places.

![Game discovery list](docs/screenshots/discovery.png)

</details>

<details>
<summary>Organizer operations</summary>

Registration coverage and readiness for an upcoming match.

![Registration coverage chart](docs/screenshots/operations.png)

![Match readiness panel](docs/screenshots/match-readiness.png)

</details>

<details>
<summary>Mobile match centre</summary>

The responsive player workspace.

<img src="docs/screenshots/mobile.png" alt="Mobile match centre" width="390">

</details>

Screenshots show the running application with fictional development seed data.

## Quick start with Docker

Requirements are Docker Engine and Docker Compose.

```sh
cp .env.example .env
# Enable simulated payments for the local demo.
# Set DEMO_MODE=true in .env before starting.
docker compose up --build -d
docker compose exec -T db psql -U freeagent -d freeagent < db/seed.sql
```

Seed only a fresh development database. Open the [match centre](http://localhost:3000), [public site](http://localhost:3000/welcome) or [API explorer](http://localhost:8081).

The development seed includes `player@demo.local`, `captain@demo.local`, `organizer@demo.local`, `league@demo.local` and `referee@demo.local`. Their public demo password is `DemoPassword123!`. Organizer and league accounts have access to management tools. Never use these accounts or the default credentials in production.

## Local development

Install Go, Node.js, pnpm, PostgreSQL and its command-line tools. The required Go and Node versions are recorded in `go.mod` and `.node-version`. The pnpm version is recorded in `package.json`.

```sh
cp .env.example .env
# Load the local configuration into each terminal.
set -a
. ./.env
set +a
pnpm install --frozen-lockfile
scripts/migrate.sh
# Optional, on a fresh development database
scripts/seed.sh
```

With the same environment, start each service in a separate terminal:

```sh
go run ./apps/api
```

```sh
go run ./apps/worker
```

```sh
pnpm dev
```

The API listens on `:8080` by default. Set `API_LISTEN_ADDR` to use another address and update `API_URL` accordingly. The worker writes private email previews to `EMAIL_PREVIEW_DIR` or `/tmp/freeagent-email` when SMTP is unconfigured.

## Architecture and API

The Next.js and TypeScript workspace calls a Go HTTP API through same-origin routes. PostgreSQL stores application data and background jobs. A Go worker processes email and reminders. The API uses sqlc-generated queries, S3-compatible image storage and Stripe test-mode checkout.

The API explorer is available through Compose at [localhost:8081](http://localhost:8081). A public endpoint can also be queried directly when the API is running locally:

```sh
curl http://localhost:8080/v1/pitches
```

See [architecture and deployment](docs/architecture.md) for configuration, access controls and operational boundaries. Stripe checkout requires a test secret key and webhook signing secret. Stripe Connect payouts are unavailable.

## Verification

```sh
python3 scripts/check-secrets.py
go test ./...
go vet ./...
pnpm lint
pnpm format:check
pnpm check
pnpm build
```

Set `TEST_DATABASE_URL` to a disposable PostgreSQL database for integration tests. Browser testing and screenshot capture instructions are in [architecture and deployment](docs/architecture.md#verification).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development and review guidance and the [security policy](.github/SECURITY.md) for private vulnerability reports.

## Attribution

The football field photograph is by [Will Colavito](https://unsplash.com/photos/a-group-of-people-playing-soccer-on-a-field-bgwEfvJHsxw), distributed under the [Unsplash License](https://unsplash.com/license).

## License & Custom Work

[![Hire me](https://img.shields.io/badge/Open%20to%20work-work%40withrana.com-brightgreen)](mailto:work@withrana.com) [![LinkedIn](https://img.shields.io/badge/LinkedIn-workwithrana-0A66C2?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/workwithrana)
[![Upwork](https://img.shields.io/badge/Upwork-Hire%20Me-14A800?style=flat&logo=upwork&logoColor=white)](https://www.upwork.com/freelancers/~01bbcf6edb91a8df5f)
[![Contra](https://img.shields.io/badge/Contra-Hire%20Me-000000?style=flat)](https://contra.com/ranajahanzaib/)

**License:** MIT, see [LICENSE](LICENSE). Free for personal, academic, and commercial use.

**Author:** Rana Jahanzaib

**Need this built for your stack?** Email me what you’re working on: work@withrana.com
