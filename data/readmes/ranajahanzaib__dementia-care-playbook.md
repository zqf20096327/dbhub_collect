# CareCircle Playbook

CareCircle Playbook is a web application for families coordinating dementia care. It brings guided educational support, a shared playbook, episode journals and care schedules into one workspace.

![CareCircle fictional care overview showing guided support and today’s care](docs/screenshots/overview.png)

## Features

- A safety-first, four-question support workflow with deterministic strategy matching.
- A shared playbook, episode journal and descriptive insights.
- Care circles with role-based access, invitations, scheduling and handovers.
- Printable care summaries and time-limited sharing.

The screenshots use the fictional demo, which stores changes in the browser. Private circles use PostgreSQL and authenticated, membership-scoped APIs.

## Screenshots

| Care coordination                                   | Guided support                                        |
| --------------------------------------------------- | ----------------------------------------------------- |
| [Dashboard](docs/screenshots/dashboard.png)         | [Guided support](docs/screenshots/guided-support.png) |
| [Care playbook](docs/screenshots/care-playbook.png) | [Recorded insights](docs/screenshots/insights.png)    |

## Local setup

Install the Node version in .nvmrc and the pnpm version declared in package.json.

```sh
pnpm install --frozen-lockfile
cp .env.example .env.local
openssl rand -hex 32
```

Set BETTER_AUTH_SECRET in .env.local to the generated value before continuing.

```sh
docker compose up -d --wait
pnpm db:migrate
pnpm db:seed
pnpm dev
```

Open http://localhost:3000. Compose starts PostgreSQL and Mailpit. Open http://localhost:8025 to read local verification messages. Database commands read .env.local. An exported DATABASE_URL takes precedence.

SMTP_URL and EMAIL_FROM enable verification and account recovery. Without SMTP, local accounts can sign in without verification, but invitation acceptance requires a verified email. Configure SMTP for production. Never use the example credentials or secret in a deployed environment.

## Workspaces

Create an account from Settings. The setup flow covers the care profile, invitations, scheduling and playbook. Circle owners can manage membership and sharing. Coordinators can manage schedules and playbook revisions. Viewers have read access. Invitation tokens expire after seven days and are bound to the verified email address.

The demo contains fictional observations. Seeded strategies remain drafts until a qualified reviewer approves a version. Real workspaces receive an uncertainty message if no eligible published strategy exists.

## Technical overview

Next.js and React serve the interface and API routes. Drizzle and PostgreSQL store private records, Better Auth manages sessions, and TanStack Query handles client requests. Recharts renders descriptive charts. See [architecture](ARCHITECTURE.md) and the [data model](docs/data-model.md).

CareCircle provides educational support and has no established clinical validation. Qualified professional review is required before publishing guidance.

## Checks

```sh
python3 scripts/check-secrets.py --working-tree
pnpm audit
pnpm lint
pnpm typecheck
pnpm test
pnpm build
pnpm exec playwright install
pnpm e2e
```

For database integration tests, use a disposable migrated and seeded database. Start the production server with BETTER_AUTH_URL matching TEST_ORIGIN, then run `pnpm test:integration` with DATABASE_URL and TEST_ORIGIN set. These tests create test accounts and circles.

## Reproduce screenshots

With the application running locally and Playwright Chromium installed, run `node scripts/capture-showcase.mjs`. Set `SHOWCASE_URL` to use a different local port. The script opens a fresh browser context and captures only the fictional demo.

## Deployment

See [deployment](docs/deployment.md), [content governance](docs/content-governance.md) and [security](SECURITY.md). Professional review and deployment security review remain necessary before using real care records.

## Contributing

See [contributing](CONTRIBUTING.md), the [Code of Conduct](CODE_OF_CONDUCT.md).

## License & Custom Work

[![Hire me](https://img.shields.io/badge/Open%20to%20work-work%40withrana.com-brightgreen)](mailto:work@withrana.com) [![LinkedIn](https://img.shields.io/badge/LinkedIn-workwithrana-0A66C2?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/workwithrana)
[![Upwork](https://img.shields.io/badge/Upwork-Hire%20Me-14A800?style=flat&logo=upwork&logoColor=white)](https://www.upwork.com/freelancers/~01bbcf6edb91a8df5f)
[![Contra](https://img.shields.io/badge/Contra-Hire%20Me-000000?style=flat)](https://contra.com/ranajahanzaib/)

**License:** MIT, see [LICENSE](LICENSE). Free for personal, academic, and commercial use.

**Author:** Rana Jahanzaib

**Need this built for your stack?** Email me what you’re working on: work@withrana.com
