# Simplave

[![License: AGPL v3](https://img.shields.io/badge/license-AGPL--3.0-blue.svg)](LICENSE)
![Status: beta](https://img.shields.io/badge/status-beta-orange.svg)
![Next.js 16](https://img.shields.io/badge/Next.js-16-black.svg)
![Self-hosted](https://img.shields.io/badge/self--hosted-yes-green.svg)

**English** · [Deutsch](README.de.md)

**Open-source business software for small companies. Projects, time tracking, finance, HR, mail
and files in one web app that runs on your own server.**

![Simplave: a project with its work positions](docs/screenshots/project.png)

Simplave started as the office software of a small engineering company. It handles our work every
day, from the first offer to the timesheet signed on the construction site. We are now publishing it
so other companies can use it, run it themselves and help improve it.

> **We are looking for collaborators.** Developers, accountants, translators and designers are all
> welcome. See [Get involved](#get-involved).

## Try it

With Docker installed, two commands start Simplave with its database on your own computer:

```bash
git clone https://github.com/TOO-Steyer-Engineering/Simplave.git && cd Simplave
docker compose up --build
```

Then open <http://localhost:3000>, create your company and admin account, and look around. The
first build takes 10 to 20 minutes; later starts take under a minute. Details, settings and limits
are in [docs/quickstart.md](docs/quickstart.md).

## Who it is for

Simplave is meant for **small companies with roughly 3 to 50 people** that work in projects and
have staff on the road. Examples are engineering offices, installers, trades and service companies.
It suits you if:

- you want one tool for offers, projects, hours, invoices and staff instead of five separate ones;
- your people book hours on their phones, at a customer's site;
- you prefer to keep your data on your own server rather than in someone else's cloud;
- you, or someone you work with, can run a Linux server.

It is **not** a fit for large companies that need full manufacturing planning (MRP), warehouses
across many sites, or a certified payroll system in every country.

## Screenshots

| | |
|---|---|
| ![Planning](docs/screenshots/planning.png) **Planning** of people and sites by week | ![Milestones](docs/screenshots/milestones.png) **Milestones** across all projects, overdue ones flagged |
| ![Invoices](docs/screenshots/invoices.png) **Invoices** with status and due dates | ![Pipeline](docs/screenshots/pipeline.png) **Sales pipeline** from lead to offer |
| ![Sales dashboard](docs/screenshots/sales-dashboard.png) **Sales dashboard** with win rate and forecast | ![Employees](docs/screenshots/employees.png) **Employees** with master data, contracts and documents |

On the phone: the day with clock-in and appointments, what needs your attention, and hours by calendar week.

<p>
<img src="docs/screenshots/mobile-clock.png" width="30%" alt="Clock in on the phone">
<img src="docs/screenshots/mobile-today.png" width="30%" alt="Today on the phone">
<img src="docs/screenshots/mobile-timesheet.png" width="30%" alt="Hours on the phone">
</p>

The screenshots show demo data.

## What it does

- **Projects:** customers, projects, members, milestones, budget, files with internal and shared
  areas, and a site mode for people working on the road
- **Time tracking:** punch clock, manual entries with breaks, a week view by calendar week, and
  monthly timesheets as PDF with customer and employee signatures (drawn with a finger or stored
  once). Timesheets can be sent by email or through the phone's share menu
- **Sales and finance:** offers, order confirmations, delivery notes, invoices and credit notes
  with gapless numbering, dunning, receipt scanning, EU e-invoices (XRechnung / ZUGFeRD) and DATEV
  export
- **Partners:** customers and suppliers with several addresses, bank accounts and contacts;
  purchase orders and incoming invoices
- **HR:** employees, accounts and roles, absences, payroll allowances and employee self-service
- **Mail and calendar:** IMAP/SMTP and Microsoft 365 mailboxes, drafts, and attachments straight
  from the app
- **Communication:** internal chat and audio calls (calls are optional and use LiveKit)
- **Dashboards and automations:** configurable dashboards and simple workflows
- **Security:** multi-tenant, role-based access, passkeys and two-factor login
- **Languages:** German, English, Russian, Spanish, French, Italian, Dutch and Polish

## Status

Simplave is used in production every day by its original company. That means the main flows
work: projects, hours, timesheets, offers, invoices and HR. At the same time it is young as an open
project:

- the interface was built German-first, so some texts in other languages are still rough;
- the one-command Docker setup is new and has mainly been tested on Linux;
- invoices and tax notes follow German and Kazakh practice. Other countries need people who know
  their local rules.

Treat it as **beta**. Test it with your own data before you depend on it.

## Roadmap and wish list

Things that are missing or that we would like to build. Help with any of them is welcome.

**Make it easier to start**
- [x] A Docker Compose setup that starts app and database with one command
- [ ] A smaller app image (currently about 9 GB) and prebuilt images
- [ ] A demo instance and demo data in English
- [ ] English documentation for setup, backup and updates
- [ ] A cleaned-up test suite with green CI on every pull request

**Make it usable in more countries**
- [ ] Tax rules, invoice texts and number formats per country (Austria, Switzerland and others)
- [ ] Better translations and review by native speakers
- [ ] Legal texts (imprint, privacy, terms) written for an open-source project

**Features**
- [ ] Mobile apps (iOS/Android) on top of the existing mobile web view
- [ ] Offline time tracking on the phone
- [ ] Bank import and automatic matching of payments
- [ ] More export formats for accounting software besides DATEV
- [ ] Public API and webhooks for integrations
- [ ] Improved accessibility (keyboard use, screen readers)

Do you have an idea that is not on the list? Open an issue.

## Tech stack

| Area | Technology |
|---|---|
| App | Next.js 16 (App Router, server actions), React 19, TypeScript |
| UI | Tailwind CSS 4, shadcn/ui, Base UI, Lucide icons |
| Data | PostgreSQL with PostgREST, GoTrue (login) and Storage, all running on your own server |
| Documents | pdf-lib, `@e-invoice-eu/core` |
| Tests | Vitest, Testing Library |
| Runtime | Node.js 22 |

## Quick start (development)

You need Node.js 22 and a PostgreSQL database with PostgREST, GoTrue and Storage.

```bash
git clone https://github.com/TOO-Steyer-Engineering/Simplave.git
cd Simplave
npm install
cp .env.example .env.local        # the file explains each value
npm run dev                       # http://localhost:3000
```

On the first start, `/setup` walks you through connecting the database and creating a company
and an admin user. Database migrations are in `database/migrations/` (`npm run db:push`).

Run these checks before you open a pull request:

```bash
npx tsc --noEmit
npm run lint
npm test
```

## Optional services

None of these are required. Each is switched on with environment variables:

| Service | Used for |
|---|---|
| SMTP | outgoing system mail |
| Microsoft OAuth | Microsoft 365 mailboxes |
| LiveKit | audio calls in chat |
| OpenAI-compatible endpoint (`ERP_AI_*`) | AI assistant and receipt recognition, including local models |
| Gotenberg | converting Office files to PDF |
| LibreTranslate | translations |

## Where to run it

Simplave runs on your own hardware or a server you rent. You do not need a cloud account with us or
anyone else.

| Where | Good for | How |
|---|---|---|
| Your own computer (Linux, or Docker Desktop on Mac/Windows) | trying it out | `docker compose up --build`, see [Try it](#try-it) |
| A rented server (VPS) | **recommended for real use**: reachable from the office, the site and the phone, with HTTPS | `scripts/prod/install-prod.sh`, see below |
| A Linux server in your office | companies that want the data physically in-house | same script; for access from outside you need a domain and an open port 443 or a VPN |

What a server needs for one company with a few dozen users:

- Ubuntu 22.04 or 24.04 LTS on x86-64 (ARM, for example a Raspberry Pi, is not tested)
- 4 CPU cores and **at least 8 GB of RAM**, because the app is built on the server; 16 GB is more
  comfortable
- 80 GB of SSD storage or more, depending on how many files you keep
- a domain or subdomain pointing at the server, for example `erp.your-company.com`

Any provider that rents Linux servers works. Small companies in Europe often use providers with
data centres in the EU, such as Hetzner, netcup or IONOS, because of data protection rules. We are
not affiliated with any of them.

What does **not** work: classic web hosting (PHP/FTP packages) and serverless platforms such as
Vercel or Netlify. Simplave needs a long-running Node.js server and its own PostgreSQL stack.

## Self-hosting

`scripts/prod/install-prod.sh` sets up a fresh Ubuntu server. It installs Node.js, Docker, Caddy
with automatic HTTPS, a systemd service, the database stack and, optionally, LiveKit for calls. Run
it as root with your domain:

```bash
DOMAIN=erp.example.com GIT_URL=https://github.com/TOO-Steyer-Engineering/Simplave.git GIT_REPO_SLUG=TOO-Steyer-Engineering/Simplave \
  bash scripts/prod/install-prod.sh
```

Then open `https://<your domain>/configure/database` to set up the database and the first admin.

To update, run `scripts/prod/deploy-prod.sh` on the server, or `scripts/prod/deploy-from-laptop.sh`
from your machine (`DEPLOY_HOST=root@<server>`). Your domain, keys, logo, templates and company data
are stored only in the server's env file and database, never in this repository. Back up the
database and the storage volume regularly, and keep a copy outside the server.

## Get involved

Simplave is maintained by a small team, and we want to build it together with others. The people
who help most are the ones who run it in their own company and tell us what is missing.

We are looking for:

- **Developers** (TypeScript, React, Next.js, PostgreSQL), for features, tests and setup
- **Accountants and tax advisors**, to check invoicing and payroll rules in their country
- **Translators**, for new languages and better wording in existing ones
- **Designers**, for the mobile experience and accessibility
- **Companies that try it out**, and report bugs and gaps

How to start:

1. Look at issues labelled [`good first issue`](../../issues?q=label%3A%22good+first+issue%22) or
   pick something from the wish list.
2. Before a larger change, open an issue so we can agree on the approach first.
3. Fork the repository, create a branch, keep pull requests small and run the checks above.
4. Sign off your commits (`git commit -s`). This confirms that you have the right to contribute the
   code under the project's license ([DCO](https://developercertificate.org)).

For questions and ideas, use [Discussions](../../discussions). The details are in
[CONTRIBUTING.md](CONTRIBUTING.md). For security issues, please do not open a public issue; see
[SECURITY.md](SECURITY.md).

## License

Simplave is licensed under the [GNU Affero General Public License v3.0](LICENSE) (AGPL-3.0).

- You may use, change and run it free of charge, including inside your own company.
- If you give a modified version to others, or offer it to others as a service over the network,
  you must publish your changes under the same license.
- Running it unchanged for your own company requires nothing from you.

The name "Simplave" and its logo belong to TOO Steyer Engineering and are not covered by the
license. You may fork the code, but a public fork needs a different name.

Simplave comes without any warranty. You are responsible for making sure that invoices, payroll and
tax documents meet the rules of your country.
