<p align="center">
  <img src="public/icons/icon.svg" alt="" width="112" height="112">
</p>

<h1 align="center">Zarfstack</h1>

<p align="center">
  Private envelope budgeting, on your phone or your own server.<br>
  Works offline without a server or an account. Includes a double-entry ledger, AI capture with your own key, and an encrypted vault for cash and gold.
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: AGPL-3.0" src="https://img.shields.io/badge/license-AGPL--3.0-0f8a6a"></a>
  <a href="https://github.com/microbiorna/zarfstack/releases/tag/v1.0.1"><img alt="Release v1.0.1" src="https://img.shields.io/badge/release-v1.0.1-0f8a6a"></a>
  <a href="https://github.com/microbiorna/zarfstack/pkgs/container/zarfstack"><img alt="Docker image on GHCR" src="https://img.shields.io/badge/docker-ghcr.io-2496ed?logo=docker&logoColor=white"></a>
  <img alt="Server database: PostgreSQL 19" src="https://img.shields.io/badge/server-PostgreSQL%2019-4169e1?logo=postgresql&logoColor=white">
  <a href="https://zarfstack.com"><img alt="Website" src="https://img.shields.io/badge/website-zarfstack.com-f9ab17"></a>
</p>

<p align="center">
  <a href="#install-in-60-seconds">Install</a> &nbsp; <a href="#unraid">Unraid</a> &nbsp; <a href="#phone-apps">Phone apps</a> &nbsp; <a href="https://zarfstack.com/docs/">Documentation</a> &nbsp; <a href="README.tr.md">Türkçe</a>
</p>

![The overview: net worth, monthly cash flow, spending by category and envelopes](docs/images/overview.png)

## Highlights

**Works without a server.** Install the Android or iPhone app and start: no server, no account. Your full budget and the encrypted vault work in airplane mode, and your data stays on your phone. Connect your own server whenever you want, and changes sync in both directions, automatically or with one tap.

**AI capture with your own key.** Type "yesterday groceries 45, coffee 4.50", say it, or photograph the receipt. Your own rules and plain phrases need no AI. For the rest, bring a key for OpenAI, Gemini, Claude, OpenRouter, DeepSeek, Groq or Mistral, or keep it at home with Ollama, LM Studio or LiteLLM. Balances, past entries and the vault are never sent.

**MCP server and REST API.** A built-in MCP server lets Claude Desktop, Cursor or Open WebUI read your month and add to it. The REST API comes with an OpenAPI 3.1 document for Home Assistant, n8n and phone shortcuts. Every token has its own permissions, and none of them opens the vault.

**Encrypted vault for cash, gold and currency.** Cash, gold, silver and foreign currency behind a second lock, encrypted with AES-256-GCM on the server and on the phone. Open it with a PIN, Face ID, Touch ID or Android biometrics, online or offline. Live prices and a coin catalog cover ten regions, from Turkish quarter coins to the American Eagle, Britannia, Krugerrand and Vienna Philharmonic.

**Double-entry ledger.** Every transaction has to balance, so your totals always add up.

<p align="center">
  <img src="docs/images/phone-overview.png" width="24%" alt="Overview on a phone">
  <img src="docs/images/phone-budget.png" width="24%" alt="Envelopes on a phone">
  <img src="docs/images/phone-subscriptions.png" width="24%" alt="Subscriptions on a phone">
  <img src="docs/images/phone-vault.png" width="24%" alt="The secret vault on a phone">
</p>

## More features

| | |
| --- | --- |
| **Envelopes** | Monthly targets with optional rollover, and what is left in each |
| **Credit cards** | Statement and due days, limits, and instalments over 2 to 60 months, exact to the cent |
| **Subscriptions** | Weekly to yearly, on a calendar with your card dates. Enter them with one tap or let them enter themselves, never twice |
| **Shared costs** | Split a dinner, see only your part in reports, and collect the rest in full or in parts |
| **Statement import** | CSV and XLSX with duplicate detection, rules, optional AI sorting and one-tap undo. Unreadable lines are named, not skipped |
| **Several currencies** | Each account keeps its own; totals and envelopes are converted at the latest rates |
| **Households** | A private budget for everyone, plus shared ones for the family |
| **Overdraft guard** | No account slips below zero without a question |
| **Privacy mode** | One tap blurs every amount on the screen |
| **English and Turkish** | Light and dark, on any screen from 360 pixels up |

## Install in 60 seconds

You need Docker with the Compose plugin.

```bash
mkdir zarfstack && cd zarfstack
curl -fsSLO https://raw.githubusercontent.com/microbiorna/zarfstack/v1.0.1/docker-compose.yml
```

```bash
cat > .env <<EOF
ORIGIN=http://localhost:3000
POSTGRES_PASSWORD=$(openssl rand -hex 24)
AUTH_SECRET=$(openssl rand -hex 32)
ENCRYPTION_KEY=$(openssl rand -hex 32)
EOF
```

```bash
docker compose up -d
```

Open <http://localhost:3000> and create your account straight away: **the first account becomes the admin.** After that, others need an invite code from you.

- **Another address?** Set `ORIGIN` to exactly what you type in the browser, such as `https://budget.example.com`. Writes from any other address are refused.
- **Behind a reverse proxy**, pass the visitor's address in `X-Real-IP`. Fingerprint and face unlock in the browser need HTTPS.
- **A local AI server as well?** `docker compose --profile ollama up -d`, with `LOCAL_AI_URLS=http://ollama:11434/v1` in `.env`.
- **All settings** are explained in [`.env.example`](.env.example).

The image `ghcr.io/microbiorna/zarfstack` is built for `linux/amd64` and `linux/arm64`, with the tags `1.0.1`, `1.0` and `latest`.

### Update

Back up first, then raise the version in `docker-compose.yml` and run `docker compose pull && docker compose up -d`. The database is migrated when the app starts.

### Back up

Keep these two apart. You need both to restore.

1. The database: `docker compose exec db pg_dump -U zarfstack zarfstack > zarfstack.sql`
2. `ENCRYPTION_KEY` from `.env`. Without it, vault items and AI keys cannot be read.

## Unraid

The folder [`unraid/`](unraid) holds two templates: the app and a matching PostgreSQL 19. Until they are in Community Applications, add them in the Unraid terminal:

```bash
cd /boot/config/plugins/dockerMan/templates-user
curl -fsSL -o my-zarfstack-postgres.xml https://raw.githubusercontent.com/microbiorna/zarfstack/main/unraid/zarfstack-postgres.xml
curl -fsSL -o my-zarfstack.xml https://raw.githubusercontent.com/microbiorna/zarfstack/main/unraid/zarfstack.xml
docker network create zarfstack
```

1. **Docker, Add Container**, choose the template `zarfstack-postgres`, set the network to `zarfstack` and enter a password of letters and digits.
2. Add `zarfstack` the same way, on the same network. **Database URL** is `postgres://zarfstack:PASSWORD@zarfstack-postgres:5432/zarfstack`, **Public address** is what you will open in the browser, and the two secrets come from `openssl rand -hex 32`.
3. Start it, open the web page and create the first account.

Turn on **Settings, Docker, Preserve user defined networks**, so the network survives a restart of Docker.

## Phone apps

**[Download from the latest release](https://github.com/microbiorna/zarfstack/releases/latest)**

- **Android 8 or later.** Open `zarfstack-v1.0.1-android.apk` on the phone. Later versions install over it and keep your data.
- **iPhone, iOS 16 or later.** `zarfstack-v1.0.1-ios-unsigned.ipa` carries no Apple signature. Sign it with your own Apple ID through AltStore or Sideloadly, or build it in Xcode: [step by step](mobile/README.md#iphone).

`SHA256SUMS.txt` next to them holds their checksums. The first screen lets you start on the device or connect to a server. What you enter offline waits in a queue and arrives once, even over a bad connection. Without a server, make a backup now and then under Settings: deleting the app deletes its data.

## Security

| What | How |
| --- | --- |
| Passwords and PINs | Argon2id; five wrong PINs lock the vault, longer each time |
| Sessions, invites, API tokens | Random; only hashes are stored |
| Vault items | One AES-256-GCM payload each, bound to its vault. Every request needs an unlock no older than five minutes, and locking ends it on the server at once |
| Vault on the phone | Its key is wrapped by your PIN and a secret in the Keychain or Android Keystore, and wiped from memory when it locks |
| API tokens and the vault | Always 403, even next to an open session |
| AI providers | Get your text, receipt or recording, today's date, and the names of categories and accounts. For an import, only the descriptions, with long numbers masked |
| Receipts and recordings | Read in memory, never stored |
| Other people's data | Checked on every request, and again by foreign keys in the ledger |

Whoever runs the server holds `ENCRYPTION_KEY` and could decrypt its vaults; the encryption protects backups and copies of the database. Vault names and the type and currency of items stay readable. Found a hole? Please write to us first: [SECURITY.md](SECURITY.md).

## API and MCP

Create a token under **Settings, API and integrations**. The page fills it into templates for curl, a phone shortcut, Home Assistant, Claude Desktop, Cursor, Open WebUI and n8n.

```bash
curl -X POST "https://budget.example.com/api/v1/quick-add" \
  -H "Authorization: Bearer zs_live_..." \
  -H "Content-Type: application/json" \
  -d '{"text":"coffee 4.50","autoCommit":true}'
```

| Address | What it does |
| --- | --- |
| `POST /api/v1/quick-add` | Reads a sentence or plain fields. With `autoCommit` it saves what is certain and returns the rest for review |
| `GET /api/v1/summary` | Income, spending and categories of a month |
| `GET /api/v1/transactions` | Entries, with filters |
| `GET /api/v1/budgets` | Envelopes and what is left in them |
| `GET /api/v1/openapi.json` | The OpenAPI 3.1 document |
| `/api/v1/mcp` | MCP over Streamable HTTP, with four tools |

## Documentation and help

Guides are at **[zarfstack.com/docs](https://zarfstack.com/docs/)**. For bugs and ideas, [open an issue](https://github.com/microbiorna/zarfstack/issues). To help build it, start with [CONTRIBUTING.md](CONTRIBUTING.md). What changed is in the [changelog](CHANGELOG.md).

Built with Next.js, TypeScript, Tailwind CSS, shadcn/ui, Drizzle ORM, PostgreSQL and Capacitor. How the server and the phone apps fit together: [architecture](https://zarfstack.com/docs/#how-it-is-built).

## License

Copyright (C) 2026 Zarfstack Contributors

[GNU Affero General Public License v3.0](LICENSE). If you run a modified version for others over a network, you must offer them its source code.
