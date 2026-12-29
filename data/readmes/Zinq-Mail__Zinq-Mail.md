<p align="center">
  <a href="https://zinqmail.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./public/zinq-logo-dark.svg">
      <img src="./public/zinq-logo.svg" alt="Zinq Mail" height="48">
    </picture>
  </a>
</p>

<p align="center">
  Business email on your own domain, for the whole team at one flat price instead of per user.
</p>

<p align="center">
  <a href="https://zinqmail.com">Website</a> ·
  <a href="https://zinqmail.com/docs">Docs</a> ·
  <a href="https://zinqmail.com/pricing">Pricing</a> ·
  <a href="./ROADMAP.md">Roadmap</a> ·
  <a href="./SECURITY.md">Security</a>
</p>

<p align="center">
  <a href="https://github.com/Zinq-Mail/Zinq-Mail/actions/workflows/ci.yml"><img src="https://github.com/Zinq-Mail/Zinq-Mail/actions/workflows/ci.yml/badge.svg?branch=main" alt="CI"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-AGPL--3.0-blue" alt="License: AGPL-3.0"></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./public/screens/webmail-dark-3.webp">
  <img src="./public/screens/webmail-inbox-2.webp" alt="The Zinq Mail inbox">
</picture>

Zinq Mail is the open-source code behind [zinqmail.com](https://zinqmail.com): webmail, calendar, contacts, an admin console and a built-in mail server (SMTP, IMAP, CalDAV and CardDAV), written in Next.js and TypeScript.

## Ways to use it

| | What you get | Price |
| --- | --- | --- |
| **Self-hosted** | This repository on your own server, with as many mailboxes and domains as you like | Free, AGPL-3.0 |
| **[Zinq Cloud](https://zinqmail.com/pricing)** | We run it for you, on your own domain. 14-day free trial, no card needed | From $4/mo for 3 mailboxes or $19/mo for 15, billed yearly |
| **[Zinq Free](https://zinqmail.com/free)** | One personal address on `@zinqmail.app` or `@zinq.im` | Free, or $2/mo, billed yearly, for more storage and extra addresses |

## Features

**Mail**

- Conversations, search, labels, pins, mute, snooze, reminders, scheduled send, undo send, templates, filters and rules.
- Rich-text writing with inline pictures and designed signatures, plus password-protected emails.
- Screener for first-time senders, blocked and safe senders, one-click unsubscribe, and remote images and trackers blocked until you allow them.
- Shared inboxes, aliases, groups, throwaway addresses, forwarding and automatic replies.
- Email translation on your own server, and optional AI help that each person switches on and that works with the AI provider you choose.
- The app itself comes in 17 languages, with light and dark mode in nine colours.

**Calendar, contacts and tasks**

- Repeating events, guests, reminders and calendar invites you can answer from the inbox.
- Booking pages where people pick a free time, with a Google Meet or Zoom link made for each booking.
- Contacts and contact groups. Calendar and contacts sync to phones and desktop apps over CalDAV and CardDAV.

**Works with other apps**

- Any mail app over IMAP (with push) and SMTP, with app passwords and automatic setup for Apple Mail, Outlook and Thunderbird.
- An [MCP](https://modelcontextprotocol.io) server at `/api/mcp`, so an AI assistant you choose can read, search and send mail with the access you give it.

**For admins**

- Owner, admin and member roles (see [ROLES.md](./ROLES.md)), CSV import, pooled storage, company logo and colour.
- Step-by-step DNS setup (MX, SPF, DKIM, DMARC) with live checks, and one-click setup through Domain Connect or Cloudflare.
- Moving from Google Workspace, Microsoft 365, Zoho or any IMAP server, plus `.mbox` and `.eml` files. An interrupted import picks up where it stopped.

**Security**

- Two-step sign-in, passkeys, sign-in alerts, session list, IP allowlists and organisation password rules.
- SPF, DKIM and DMARC checks on incoming mail, spam scoring (built in, or with rspamd), phishing warnings and ClamAV virus scanning.
- OpenPGP, S/MIME signature checks, and an optional zero-knowledge mode where stored message text and attachments open only in your browser. Sender, recipients, subject and dates stay readable in that mode.
- Nightly backups checked with SHA-256, on local disk or S3-compatible storage.

**Needs a commercial license when self-hosted** (included in some Zinq Cloud plans): single sign-on (SAML and OIDC), audit logs, retention and legal hold, follow-up nudges, shared team calendars and JMAP sync. The deliverability dashboard is on Zinq Cloud only.

## Quick Start (Docker)

```bash
git clone https://github.com/Zinq-Mail/Zinq-Mail.git
cd Zinq-Mail
cp .env.example .env
```

In `.env`, set at least `ZINQ_DEFAULT_DOMAIN=yourdomain.com`, `ZINQ_MAIL_HOST=mail.yourdomain.com` and `NEXT_PUBLIC_APP_URL=https://mail.yourdomain.com`.

Start everything. To use the bundled PostgreSQL, set `DATABASE_URL` and add `--profile postgres`:

```bash
docker compose up -d --build
# or with PostgreSQL:
docker compose --profile postgres up -d --build
```

Open the web app, create the first mailbox (it becomes the owner), and open **Domains & DNS** to add your DNS records. Put Caddy or Nginx in front of port 3000 for HTTPS; see the [production guide](https://zinqmail.com/docs/docker-production).

The default setup also starts ClamAV, rspamd and email translation, which need several GB of memory. On a small server, start only what you need:

```bash
docker compose up -d --build web mail worker backup
```

### Backups

The `backup` container saves a full backup every night. To make one yourself, or restore one:

```bash
docker compose exec backup npm run backup
docker compose exec backup npm run restore -- <archive.tar.gz or s3://bucket/key.tar.gz>
```

## Local Development

Requires **Node.js 22.5+** (for the built-in `node:sqlite` used when `DATABASE_URL` is not set).

```bash
npm install
npm run dev      # web app on http://localhost:3000
npm run smtp     # mail server: SMTP on 2525, submission 2587/2465, IMAP 2143/2993
npm run worker   # optional background maintenance worker
```

Set `ZINQ_DEMO_MODE=true` to get a 1-click demo inbox on a local community test install.

## Environment Variables

The full list, with comments, is in [.env.example](./.env.example). The most important ones:

| Variable | Default | Description |
| --- | --- | --- |
| `ZINQ_EDITION` | `community` | `community` (self-hosted), `cloud` (zinqmail.com) or `free` |
| `ZINQ_DEFAULT_DOMAIN` | `zinq.local` | Primary domain seeded on first boot |
| `ZINQ_MAIL_HOST` | `mail.<domain>` | Mail server hostname used in DNS records and mail-app setup |
| `DATABASE_URL` | - | `postgresql://...`. When set, PostgreSQL is used instead of SQLite. Required for `cloud` |
| `ZINQ_DB_PATH` | `./data/zinq.db` | SQLite file (only without `DATABASE_URL`) |
| `ZINQ_STORAGE_DIR` | `./data/storage` | Local directory for raw `.eml` files and attachments |
| `ZINQ_S3_BUCKET` | - | Optional S3-compatible object storage bucket |
| `ZINQ_JWT_SECRET` | auto-generated | Signing secret for session cookies |
| `ZINQ_DEFAULT_QUOTA_MB` | `5120` | Default mailbox quota (5 GB) |
| `SMTP_PORT` | `2525` | Inbound SMTP port (`25` in production) |
| `SMTP_TLS_CERT` / `SMTP_TLS_KEY` | - | TLS certificate for STARTTLS, SMTPS and IMAPS |
| `MAILGUN_API_KEY` / `MAILGUN_DOMAIN` | - | Send through the Mailgun HTTP API (`MAILGUN_API_BASE=https://api.eu.mailgun.net` for EU) |
| `SMTP_RELAY_HOST` (+ `_PORT`, `_USER`, `_PASS`) | - | Or send through any SMTP relay |
| `ZINQ_RSPAMD_URL` | - | Optional rspamd endpoint for spam checks |
| `TRUSTED_PROXY_COUNT` | `1` | Reverse-proxy hops in front of the app |
| `ZINQ_ALLOW_SIGNUP` | `false` | Allow public signup on verified domains |
| `ZINQ_DEMO_MODE` | `false` | Show the 1-click demo inbox (community test installs only) |
| `NEXT_PUBLIC_APP_URL` | `http://localhost:3000` | Public webmail URL. |

When you add a new variable, also add it to `x-zinq-env` in `docker-compose.yml`, or it never reaches the containers.

## Tests

```bash
npm test                 # unit tests (SQLite, in memory)
npx tsc --noEmit -p .
npm run lint
```

Production runs on PostgreSQL, so changes to SQL, sending, billing, auth or storage should also pass the Postgres smoke suites in [scripts/smoke/README.md](./scripts/smoke/README.md) (`smoke`, `mail-apps`, `leak`, `features`, `billing`, `unclaimed`, `onetime`, `eu`, `free`, `personal`, `security`, `roles`).

## Outbound Port 25

Many cloud providers block outbound port 25 by default. Mail between domains hosted on the same Zinq Mail instance delivers locally without port 25. For external delivery, either request port 25 unblocking from your host or configure an upstream SMTP relay (`SMTP_RELAY_HOST`) such as Mailgun, Postmark, Resend or Amazon SES, or set `MAILGUN_API_KEY` to send over Mailgun's HTTP API (no port 25 needed).

## More

- [ROADMAP.md](./ROADMAP.md): what is done and what is next
- [ROLES.md](./ROLES.md): who can do what
- [SECURITY.md](./SECURITY.md): how to report a security problem
- [CONTRIBUTING.md](./CONTRIBUTING.md): how to set up and contribute

## Licensing & Trademarks

- **Core (Open Source):** Licensed under the [GNU Affero General Public License v3.0 (AGPL-3.0)](./LICENSE). If you modify and host this software as a service over a network, you must make the modified source code available under AGPL-3.0.
- **Enterprise Edition (`/ee`):** Files inside `/ee` are governed by a separate [commercial license](./ee/LICENSE).
- **Trademarks:** **"Zinq"** and **"Zinq Mail"** are trademarks of **Md Rokonuzzaman Rifat**. See [TRADEMARK.md](./TRADEMARK.md) for usage rules.
