<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="logo/logo-reversed.svg">
    <img src="logo/logo.svg" alt="Helpkey" height="64">
  </picture>
</p>

<p align="center">
  <strong>Open source live chat and ticketing with an AI agent. An Intercom alternative you host yourself.</strong>
</p>

<p align="center">
  <a href="https://github.com/crawlbase/helpkey/stargazers"><img src="https://img.shields.io/github/stars/crawlbase/helpkey?style=flat&color=15868B" alt="GitHub stars"></a>
  <a href="https://github.com/crawlbase/helpkey/actions/workflows/ci.yml"><img src="https://github.com/crawlbase/helpkey/actions/workflows/ci.yml/badge.svg?branch=main" alt="CI status"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-15868B" alt="License: MIT"></a>
  <a href="https://bun.sh"><img src="https://img.shields.io/badge/Bun-black?logo=bun&logoColor=white" alt="Built with Bun"></a>
  <a href="https://vuejs.org"><img src="https://img.shields.io/badge/Vue%203-42b883?logo=vuedotjs&logoColor=white" alt="Built with Vue 3"></a>
  <a href="https://sqlite.org"><img src="https://img.shields.io/badge/SQLite-003b57?logo=sqlite&logoColor=white" alt="Stores data in SQLite"></a>
</p>

<p align="center">
  An AI agent answers your customers from your own docs. When it can't help, it hands the chat to your team.<br>
  If nobody is online, the visitor leaves a ticket and the conversation continues by email.
</p>

<p align="center">
  <a href="#quickstart"><strong>Quickstart</strong></a> &nbsp;·&nbsp;
  <a href="docs/self-hosting.md"><strong>Self-hosting</strong></a> &nbsp;·&nbsp;
  <a href="docs/api.md"><strong>API</strong></a> &nbsp;·&nbsp;
  <a href="CONTRIBUTING.md"><strong>Contributing</strong></a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/inbox-dark.webp">
    <img src="docs/assets/inbox-light.webp" alt="The Helpkey inbox: chats and tickets on the left, a conversation handed from the AI to an agent, and customer details on the right" width="100%">
  </picture>
</p>

## Features

<table>
<tr>
<td width="56%" valign="middle">

### AI chat on your site

One script tag adds the chat. The agent answers from articles you write and your crawled docs, and hands over to a person when it can't help.

Setup instructions are in the app, under **Settings > Widget > Install**.

</td>
<td width="44%">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/widget-dark.webp">
    <img src="docs/assets/widget-light.webp" alt="The Helpkey widget on a coffee shop site, answering a question about cold brew" width="100%">
  </picture>
</td>
</tr>
<tr>
<td width="56%" valign="middle">

### AI replies to tickets

The ticket agent reads the conversation and drafts a reply for you to approve. Let it send on its own once you trust it. Anything it is unsure about goes to a person.

</td>
<td width="44%">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/ticket-ai-dark.webp">
    <img src="docs/assets/ticket-ai-light.webp" alt="A customer email with an AI draft reply waiting for approval" width="100%">
  </picture>
</td>
</tr>
<tr>
<td width="56%" valign="middle">

### Chat in any language

Customers write in their language and agents read and reply in their own. The original text is always one click away.

</td>
<td width="44%">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/translation-dark.webp">
    <img src="docs/assets/translation-light.webp" alt="A French customer's chat shown to the agent in English" width="100%">
  </picture>
</td>
</tr>
<tr>
<td width="56%" valign="middle">

### Automation

Rules tag, assign, close or answer new tickets. Known issues get a prepared reply, and an optional AI classifier sorts the rest.

</td>
<td width="44%">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/automation-dark.webp">
    <img src="docs/assets/automation-light.webp" alt="A list of automation rules, each with a switch" width="100%">
  </picture>
</td>
</tr>
</table>

**Also included:**

- **Widget styling** to match your site: colors for light and dark mode, font, corner style, logo and texts, with a live preview. You can also remove the "Powered by Helpkey" line.
- **Two-way email** over your own SMTP and IMAP. Customer replies land on the right ticket, and new emails open one.
- **Offline follow-up:** a chat reply is emailed to a visitor who has left the page, if you have their address.
- **Multiple workspaces** in one install, each with its own data and settings, and one inbox across all of them.
- **Custom fields** that show customer data from your app, or links to your admin tools, beside every conversation.
- **Image understanding**, so the agents can use the screenshots people send.
- **File attachments** in chat and email, with optional malware scanning.
- **Tag reports** that show what people write in about, with CSV export.
- **REST API** to create and answer tickets, read chats, and sync customer data.

## Supported AI providers

Bring your own API key. Each AI feature has its own settings, and sees your conversations only if you set it up.

| Feature                     | OpenAI | DeepSeek | Gemini |
| --------------------------- | :----: | :------: | :----: |
| Chat agent                  |  Yes   |   Yes    |   No   |
| Ticket agent                |  Yes   |   Yes    |  Yes   |
| Translation                 |  Yes   |   Yes    |  Yes   |
| Ticket classifier           |  Yes   |   Yes    |  Yes   |
| Image understanding         |  Yes   |    No    |  Yes   |
| Search in articles and docs |  Yes   |    No    |   No   |

## Quickstart

You need Docker with Compose.

```bash
git clone https://github.com/crawlbase/helpkey.git
cd helpkey
echo "APP_ENCRYPTION_KEY=$(openssl rand -base64 32)" > .env
docker compose up -d --build
docker compose run --rm app bun run cli seed   # creates your admin login and first workspace
```

Open `http://localhost:3000` and sign in. Add a provider key under **Settings > Chat AI**, and tell it about your product under **Settings > Knowledge**, which needs an OpenAI key for search.

To put the chat on your site, allow the site's address under **Settings > Widget** and paste the snippet you find there:

```html
<script src="https://help.example.com/widget.js" data-helpkey-key="YOUR_WIDGET_KEY" async></script>
```

Helpkey runs as one Bun process with a SQLite file, plus a bundled Qdrant for searching your docs. Before you put it on the internet, read the [self-hosting guide](docs/self-hosting.md). It covers HTTPS, backups, upgrades and malware scanning.

## Documentation

- [Self-hosting](docs/self-hosting.md): run Helpkey in production
- Widget: in the app, under **Settings > Widget > Install**. Identify visitors, set custom fields, open the chat from your own buttons
- [API](docs/api.md): create and answer tickets, read chats and sync customer data from your own server

## Contributing

Issues and pull requests are welcome. Helpkey is plain JavaScript (Hono on the server, Vue 3 and Tailwind in the browser) and runs natively on Bun in development, without Docker. [CONTRIBUTING.md](CONTRIBUTING.md) has the setup steps and conventions.

Please report vulnerabilities privately, as described in [SECURITY.md](SECURITY.md).
