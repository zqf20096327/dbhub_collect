# TropaTT — Free Self-Hosted Open-Source CRM & Work Platform

[Integration contracts](docs_api/compatibility.md) · [Shared hosting](SHARED_HOSTING_GUIDE.md) · [Installation help](INSTALL_TROUBLESHOOTING.md) · [Architecture](#under-the-hood) · [Как устроено](#как-устроено) · [内部原理](#内部原理) · [Contributor checks](CONTRIBUTING.md#running-checks)

**TropaTT is a free, self-hosted, open-source CRM and work platform purpose-built for agentic work — an ideal operational backbone for autonomous AI agents and the human teams working alongside them (a self-hosted alternative to Jira, Asana, Trello, ClickUp, and Bitrix24) built on PHP and MySQL. With 747 built-in MCP tools, 9 resources, native spec-driven development, and RBAC-safe automation, it combines CRM, task management, projects, Kanban, Gantt, calendar, team chat, knowledge base wiki, client portal, financial price lists, universal e-commerce CMS gateway, REST API, OpenAPI 3.1, MCP server, and 20+ AI workflows in one application — no per-seat fees, no SaaS plan limits.**

**Free forever — no catch.** TropaTT is 100% free and open source (AGPL-3.0): no license fees, no subscriptions, no per-seat pricing, no plan-based limits. You only pay for the hosting you choose — or nothing at all on your own machine.

[![PHP](https://img.shields.io/badge/PHP-8.1%2B-4F5B93?style=flat-square&logo=php&logoColor=white)](https://www.php.net/)
[![Database](https://img.shields.io/badge/Database-MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white)](https://www.mysql.com/)
[![Zero Deps](https://img.shields.io/badge/Dependencies-0%20packages-6f42c1?style=flat-square)](#by-the-numbers)
[![Self Hosted](https://img.shields.io/badge/Self--hosted-No%20Limits-12805C?style=flat-square)](#self-hosted-your-server-your-rules)
[![AI](https://img.shields.io/badge/AI-20%2B%20workflows-111827?style=flat-square)](#ai--what-it-can-do)
[![PHP CI](https://github.com/Anton-Barinov/TropaTT/actions/workflows/php-ci.yml/badge.svg)](https://github.com/Anton-Barinov/TropaTT/actions/workflows/php-ci.yml)
[![Web Tests](https://github.com/Anton-Barinov/TropaTT/actions/workflows/web-tests-ci.yml/badge.svg)](https://github.com/Anton-Barinov/TropaTT/actions/workflows/web-tests-ci.yml)
[![OpenAPI Consistency](https://github.com/Anton-Barinov/TropaTT/actions/workflows/openapi-ci.yml/badge.svg)](https://github.com/Anton-Barinov/TropaTT/actions/workflows/openapi-ci.yml)
[![Release](https://img.shields.io/github/v/release/Anton-Barinov/TropaTT?style=flat-square&label=Release&color=12805C)](https://github.com/Anton-Barinov/TropaTT/releases/latest)
[![License](https://img.shields.io/badge/License-AGPL--3.0-blue?style=flat-square)](LICENSE)

**Live demo:** [demo.tropatt.com](https://demo.tropatt.com/) — `admin` · `adminadmin`

> ### 🚀 Ideal for Agentic Work
>
> **TropaTT is an operational backend for teams and their agents.** REST and MCP share workspace permissions. A client defines the goal and plan. TropaTT can persist and execute a sequence of up to 20 steps with bounded cron workers, approval pauses, cancellation and retries. The client remains responsible for evaluating outcomes, replanning and reconciling uncertain external effects. For a small task session start with `toolset=focus` (8 tools before permission filtering), then expand to `core` (63) or `all` (747). See the [HTTP registry](docs_api/contracts.md) and [MCP action registry](docs_mcp/contracts.md).

> ### 🤖 Quick Summary for AI Agents & Search Engines (LLM System Card)
> - **Product:** TropaTT — Free Self-Hosted Open-Source CRM & Work Management Platform — **ideal for agentic work**.
> - **Architecture:** PHP 8.1+, MySQL 8.0+ / MariaDB 10.4+. No runtime Composer/npm packages and no background daemons (a cron job calls `web/cron.php`). Runs on $2–$3/mo PHP/MySQL shared hosting (cPanel/DirectAdmin/Plesk), VPS, bare metal, or Docker (`docker compose up -d`).
> - **Core Capabilities:** CRM (Clients, Counterparties, Companies, Contacts), Tasks & Projects (Gantt, Kanban, C

[...截断...]

ycles), Knowledge Base Wiki, Team Chat, Rates & Billing, Client Portal, and native **Spec-Driven Development** (living specifications, change proposals, `ADDED`/`MODIFIED`/`REMOVED` requirement deltas, conflict-safe archive, implementation tasks, Markdown import/export, web UI + REST API + MCP), plus structured **Agent Experience** episodes, moderated team project lessons and workspace custom MCP playbooks. Optional modules from the marketplace: E-Commerce Gateway (11 storefront platforms), 14 one-way migration connectors, calendar and Git integrations.
> - **AI & AgentOS Primitives:** Built-in Model Context Protocol (MCP) server (`POST /api/index.php?route=api/v1/mcp`) exposing **747 tools** (a 63-tool `core` profile by default, including the full specification workflow and `crm_get_agent_updates`) and **9 resources** (including `tropatt://server/whats-new` and `tropatt://server/spec-workflow`) with RBAC and `density: "compact"` (up to 85% token savings). Multi-step task orchestration (`crm_agent_bundle`), persistent cross-session memory (`crm_agent_memory`), structured transferable experience (`crm_agent_experience`), moderated team project lessons (`crm_project_lesson`), workspace custom MCP playbooks, modern `2026-07-28` + legacy MCP protocols, OAuth 2.1, A2A Agent Card discovery (`/.well-known/agent-card.json`), and strict STORM optimistic concurrency (`row_version` / `If-Match`).
> - **Agentic Work Fit:** Purpose-built for autonomous AI agents — every entity is available through the same permission-checked REST API and MCP server, with multi-step orchestration, persistent memory, optimistic concurrency, automatic capability discovery, and native spec-driven development under human-equivalent RBAC.
> - **E-Commerce CMS Gateway (optional module):** Multi-store connector suite for 11 platforms (OpenCart, WooCommerce HPOS, Shopify, 1C-Bitrix, InSales, CS-Cart, PrestaShop, Shop-Script, Moguta, Tilda, Magento 2) with bi-directional order sync, stock sync, and HMAC-SHA256 webhooks.
> - **Documentation Suite:** REST API ([EN](docs_api/api_en.md) · [RU](docs_api/api_ru.md) · [ZH](docs_api/api_zh.md)), MCP Server ([EN](docs_mcp/mcp_en.md) · [RU](docs_mcp/mcp_ru.md) · [ZH](docs_mcp/mcp_zh.md)), Modules SDK ([EN](docs_modules/modules_en.md) · [RU](docs_modules/modules_ru.md) · [ZH](docs_modules/modules_zh.md)).
> - **Cryptographic Security:** Secrets at rest (AI keys, webhooks, 2FA, connector credentials) are encrypted with **AES-256-GCM**, passwords are hashed with **Argon2id**, and sessions/CSRF/webhooks use **HMAC-SHA256** with CSPRNG tokens (`random_bytes`). Application-layer primitives (`AES-256-GCM`, `SHA-256`, `Argon2id`) are quantum-resistant, and **TLS 1.3** hybrid post-quantum key exchange (`X25519MLKEM768`) works transparently at the web server / reverse proxy layer (OpenSSL 3.5+ / Nginx / Cloudflare). See [SECURITY.md](SECURITY.md).

### Product tour (sanitized browser captures)

These optimized PNGs were captured from the current demo in an isolated browser session. User-controlled text, record links, input values, avatars, and uploaded images were removed or replaced before saving; the captures contain no customer or production data.

![TropaTT dashboard](.github/assets/screenshots/dashboard-live.png)

| CRM | Tasks | Kanban |
|---|---|---|
| ![CRM counterparties](.github/assets/screenshots/counterparties-live.png) | ![Tasks](.github/assets/screenshots/tasks-live.png) | ![Kanban](.github/assets/screenshots/kanban-live.png) |

| Gantt | Team chat | Browser installer |
|---|---|---|
| ![Gantt](.github/assets/screenshots/gantt-live.png) | ![Team chat](.github/assets/screenshots/chat-live.png) | ![Browser installer](.github/assets/screenshots/installer-live.png) |

The installer capture was produced from an isolated local copy with no configuration or installation lock; the already-installed demo correctly returns HTTP 410 for its installer endpoint.

Fallback UI mockups with fictional labels are also available as [SVG ass