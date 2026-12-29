# LotNight

LotNight is a self-hosted estate auction workspace with room-based inventory, timed bidding, a public storefront, invoicing and pickup operations.

![LotNight operator overview](docs/screenshots/overview.png)

## Features

- Organize estate catalogs by room and manage lots in grid or table view.
- Run timed auctions with bidder registration, maximum bids and live updates.
- Publish public catalogs and coordinate invoices, payments and pickups.
- Review settlement reports and record unsold-lot dispositions.

## Screenshots

The following screens use fictional local demo data.

| Operator workflows                                           | Bidder workflows                                       |
| ------------------------------------------------------------ | ------------------------------------------------------ |
| [Inventory explorer](docs/screenshots/inventory.png)         | [Public storefront](docs/screenshots/storefront.png)   |
| [Live auction console](docs/screenshots/auction-console.png) | [Live bidding room](docs/screenshots/live-bidding.png) |
| [Settlement report](docs/screenshots/settlement.png)         | [Sales by room](docs/screenshots/room-sales.png)       |

## Local demo

Requirements include Docker with Compose and OpenSSL.

```sh
sh scripts/init-local.sh --demo
docker compose up -d --build
```

Open [LotNight](http://localhost:3000). The generated `.env` contains the local demo password. Sign in as `operator@lotnight.local` or `bidder@lotnight.local` using that password. Select the Maplewood estate to explore the 100-lot catalog. Auction controls and simulated payments are available in demo mode.

Demo accounts and simulated payments are for local use. Keep the demo instance private. Use a fresh database with demo mode disabled for deployment.

## Architecture

```text
Browser → Next.js → Go API → PostgreSQL
                      ↕          ↑
                  WebSocket   Auction engine
                      ↑          ↓
                    Outbox      Worker → SMTP
                      |
                  Redis pub/sub

Go API → S3-compatible storage
```

PostgreSQL stores authoritative bids, deadlines and events. Redis distributes outbox wakeups, while database polling supports recovery after missed notifications. The worker handles invoices, email and payment reconciliation.

## Stack

The frontend uses Next.js, React, strict TypeScript, Tailwind CSS, customized Radix-based UI primitives, TanStack Query and Table, React Hook Form, Zod, Recharts, Motion and Lucide. Playwright and axe provide browser checks. The backend uses Go, Chi, pgx, PostgreSQL, Redis, WebSockets, OpenAPI and structured logging, with optional OpenTelemetry tracing. Storage, payments and email use S3-compatible, Stripe and SMTP integrations.

## Development

Install the Go version specified in `services/go.mod`, Node.js 22 and pnpm 12.31. Generate local configuration with `sh scripts/init-local.sh --demo` if it does not already exist. Install the JavaScript dependencies from the repository root with `pnpm install --frozen-lockfile`.

Start infrastructure with `docker compose up -d postgres redis storage storage-init`. Set `DATABASE_URL` to the local PostgreSQL connection string using the password in `.env`. Set `WEB_ORIGIN=http://localhost:3000`, `DEMO_MODE=true` and `DEMO_PASSWORD` to the generated demo password. Run each service in a separate terminal from `services`.

```sh
go run ./migrate
go run ./api
go run ./auction-engine
go run ./worker
```

From the repository root, start the frontend.

```sh
pnpm --filter web run dev
```

Without S3 environment variables, uploads use PostgreSQL storage. To use object storage, set `S3_ENDPOINT`, `S3_BUCKET`, `S3_ACCESS_KEY`, `S3_SECRET_KEY` and optionally `S3_TLS=true`. Compose configures [PGSTY Silo](https://github.com/pgsty/silo), an S3-compatible storage server, and creates the local bucket automatically.

## Deployment

Generate configuration with `sh scripts/init-local.sh` for a non-demo installation. Set the public `WEB_ORIGIN`, `COOKIE_SECURE=true`, `LOTNIGHT_HOST` and the required SMTP and Stripe variables in the environment. Enable TLS with `docker compose --profile tls up -d --build`. Restrict direct access to application and database ports. The web and API ports are bound to loopback in the default Compose configuration.

Create an initial administrator using `go run ./bootstrap` from `services` with `DATABASE_URL`, `INITIAL_ADMIN_EMAIL` and `INITIAL_ADMIN_PASSWORD` set in the environment. Use a secure secret management mechanism for production credentials.

## Verification

```sh
cd services
go test ./...
go test -race ./...
cd ..
pnpm install --frozen-lockfile
pnpm --filter web run lint
pnpm --filter web run typecheck
pnpm --filter web run build
pnpm --filter web exec playwright install chromium
pnpm --filter web run test:e2e
```

Set `TEST_DATABASE_URL` to a disposable PostgreSQL database to run integration tests in an isolated schema. Browser tests require a running demo instance and `DEMO_PASSWORD` in the test environment.

## Recovery

Run `sh scripts/backup.sh` for a database dump. Back up the object-storage bucket separately. Run `sh scripts/restore.sh backup.sql new_database_name` to restore into a new database. Verify the restored data before switching the application connection. Store backups securely because they contain sensitive information.

## Operational considerations

Validate payment and email integrations with external test accounts before accepting real transactions. Review security, tax and auction requirements for the deployment jurisdiction. The reference load test has documented limitations in [Load testing](docs/load-testing.md).

See the [operator guide](docs/operator-guide.md), [bidder guide](docs/bidder-guide.md), [security guide](docs/security.md) and [asset credits](docs/asset-credits.md).

## Capture the showcase

Start a fresh, disposable demo instance and install Chromium with `pnpm --filter web exec playwright install chromium` from the repository root. Set `DEMO_PASSWORD` to the local demo password, then run the capture command from the repository root.

```sh
SHOWCASE_ALLOW_MUTATION=1 pnpm --filter web run showcase:capture
```

Set `PLAYWRIGHT_BASE_URL` if the demo uses a different address. The capture opens and ends the Maplewood auction and writes images to `docs/screenshots/`. Use a fresh demo database for another capture.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development and contribution guidance.

## License & Custom Work

[![Hire me](https://img.shields.io/badge/Open%20to%20work-work%40withrana.com-brightgreen)](mailto:work@withrana.com) [![LinkedIn](https://img.shields.io/badge/LinkedIn-workwithrana-0A66C2?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/workwithrana)
[![Upwork](https://img.shields.io/badge/Upwork-Hire%20Me-14A800?style=flat&logo=upwork&logoColor=white)](https://www.upwork.com/freelancers/~01bbcf6edb91a8df5f)
[![Contra](https://img.shields.io/badge/Contra-Hire%20Me-000000?style=flat)](https://contra.com/ranajahanzaib/)

**License:** MIT, see [LICENSE](LICENSE). Free for personal, academic, and commercial use.

**Author:** Rana Jahanzaib

**Need this built for your stack?** Email me what you’re working on: work@withrana.com
