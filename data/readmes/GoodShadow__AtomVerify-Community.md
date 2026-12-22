<p align="center"><img src="https://github.com/GoodShadow/GoodShadow/raw/main/atomcore-wordmark.png" alt="AtomCore" width="620"></p>

# AtomVerify Community Edition

[![Offline tests](https://github.com/GoodShadow/AtomVerify-Community/actions/workflows/tests.yml/badge.svg)](https://github.com/GoodShadow/AtomVerify-Community/actions/workflows/tests.yml) [![Alpha release](https://img.shields.io/badge/release-v0.1.0--alpha.1-orange)](https://github.com/GoodShadow/AtomVerify-Community/releases/tag/v0.1.0-alpha.1) [![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

[Release](https://github.com/GoodShadow/AtomVerify-Community/releases/tag/v0.1.0-alpha.1) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [AtomCore](https://atomcore.de)


A small, self-hosted Discord role-verification bot extracted from the AtomVerify project. This is the initial public alpha; it is deliberately separate from AtomCore's private dashboard and service integrations.

## Features
- Configure a verified role and an optional unverified role per server.
- Publish a persistent verification button with slash commands.
- Store configuration locally in SQLite; no external database needed.
- Check bot and configuring moderator roles, reject sensitive permission grants, and return private feedback.
- No message content or privileged member gateway intents required.

The button grants a configured role when clicked. **It is not proof of identity, a CAPTCHA, or an anti-raid system.** The private dashboard, adaptive verification, payments, WireGuard provisioning and streaming integrations are not included.

## Setup

Requirements: Python 3.10+ and a Discord bot application. Create a bot in the Discord Developer Portal, invite it with the bot and applications.commands scopes, and grant Manage Roles, View Channel, Send Messages and Embed Links (do not grant Administrator). Place the bot's role above both configured roles, and use only ordinary member roles for verification.

```bash
git clone https://github.com/GoodShadow/AtomVerify-Community.git
cd AtomVerify-Community
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
read -rsp "Discord bot token: " ATOMVERIFY_TOKEN; echo
export ATOMVERIFY_TOKEN
python bot.py
```

Set `ATOMVERIFY_DEV_GUILD_ID` in your environment to sync slash commands to a single test server instead of globally. Set `ATOMVERIFY_DB_FILE` to change the database location. The included example environment file is documentation, not automatically loaded.

Never commit bot tokens, database files or production configuration.

## Discord commands

| Command | Purpose |
| --- | --- |
| `/verify setup` | Select verified and optional unverified roles. |
| `/verify panel` | Publish the verification button in the current text channel. |
| `/verify status` | Show the current role configuration. |

The commands and bot responses are currently German. Staff commands require Manage Server and Manage Roles. Configure channel permissions separately in Discord; the bot does not edit channel overwrites or automatically assign an unverified role on join.

## Testing

```bash
python -m unittest -v
```

Offline unit tests cover database settings, role validation, command registration, and mocked button interactions. Live Discord API testing is still needed before production use.

## Privacy and security

The local database stores server and configured role IDs, not user records or tokens. The bot communicates with Discord's API to perform its functions. Administrators control the configuration and should review their role hierarchy, permissions and channel access. Store credentials in a service manager or secret store.

## Contributing

Issues and focused pull requests are welcome. Use a test Discord server. Do not include production tokens or user data in reports.

## License

MIT. This public alpha is adapted from AtomVerify's December 8, 2026 development snapshot. The AtomCore name and logo are branding assets, not a grant of rights to use the brand.
