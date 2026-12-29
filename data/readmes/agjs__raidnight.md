<p align="center">
  <img src="docs/assets/readme-banner.png" alt="Raid Night: raid planning for WoW: Forever communities" width="100%" />
</p>

<p align="center">
  <a href="https://raidnight.party"><img src="https://img.shields.io/badge/raidnight.party-D4B36B?style=for-the-badge&logo=safari&logoColor=D4B36B&labelColor=090909" alt="raidnight.party"></a>
  <a href="docs/README.md"><img src="https://img.shields.io/badge/Docs-D4B36B?style=for-the-badge&logo=readthedocs&logoColor=D4B36B&labelColor=090909" alt="Docs"></a>
  <a href="docs/addon/README.md"><img src="https://img.shields.io/badge/Addon-D4B36B?style=for-the-badge&logo=lua&logoColor=D4B36B&labelColor=090909" alt="Addon"></a>
  <a href="docs/self-hosting/README.md"><img src="https://img.shields.io/badge/Self--hosting-D4B36B?style=for-the-badge&logo=docker&logoColor=D4B36B&labelColor=090909" alt="Self-hosting"></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/License-MIT-e8e8ed?style=for-the-badge&labelColor=090909" alt="MIT">
  <img src="https://img.shields.io/badge/Bun-000000?style=for-the-badge&logo=bun&logoColor=fbf0df&labelColor=090909" alt="Bun">
  <img src="https://img.shields.io/badge/TypeScript-3178c6?style=for-the-badge&logo=typescript&logoColor=3178c6&labelColor=090909" alt="TypeScript">
  <img src="https://img.shields.io/badge/React-20232a?style=for-the-badge&logo=react&logoColor=61dafb&labelColor=090909" alt="React">
  <img src="https://img.shields.io/badge/PostgreSQL-4169e1?style=for-the-badge&logo=postgresql&logoColor=4169e1&labelColor=090909" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/Docker-2496ed?style=for-the-badge&logo=docker&logoColor=2496ed&labelColor=090909" alt="Docker">
</p>

<p align="center"><sub>Fan-made, not affiliated with Blizzard.</sub></p>

Raid Night is a raid planner for WoW: Forever communities that raid without fixed nights. Players sign in with
Discord and answer the bot's direct messages, the web app shows the detail, and the in-game addon brings the plan
into the game and sends the night's record back.

Live at [raidnight.party](https://raidnight.party).

## What it does

| Area | What you get |
| --- | --- |
| **Sign-in and messages** | Players sign in with Discord. The bot sends each player their raids in direct messages and asks for their availability. |
| **Raid times** | Players set their usual days and hours. The planner ranks the best start times for a raid and a leader confirms one. |
| **Rosters** | A fair line-up for every boss, built from availability and each player's standing. Leaders can swap players and change roles per boss. |
| **Groups** | In-game groups are suggested per boss and take party-wide buffs into account. A leader can move anyone. |
| **Replacements** | When a player drops out, the best-ranked eligible players are offered the spot by direct message. |
| **Loot** | Players reserve items for their raid, and a leader sees who reserved what when loot drops. |
| **Attendance** | Players confirm after the raid, and a leader can mark or correct anyone. |
| **In-game addon** | Shows the plan in game, sorts the groups, runs reserve rolls, and records attendance, boss fights and loot for the site. |

Every automated decision records its reason, so a player can ask why and get a concrete answer. The full design is
in [docs/product/design.md](docs/product/design.md).

## Quick start

### With Docker Compose

Docker is the only requirement. This starts the app and a PostgreSQL 17 database with sample data.

```sh
git clone https://github.com/agjs/raidnight.git
cd raidnight/infra/compose
cp .env.example .env
docker compose up -d
```

The first start builds the image, which takes several minutes. Then open <http://localhost:8080>, choose
**Sign in** and pick a sample player. The full guide is
[docs/self-hosting/docker-compose.md](docs/self-hosting/docker-compose.md).

### For development

Requirements: [Bun](https://bun.sh) 1.4, and PostgreSQL 17 on your `PATH`. Run everything from the repository root.

```sh
bun install
cp .env.example .env
bun run db:init        # a local Postgres cluster on port 54329
bun run db:migrate
bun run db:seed        # raids, bosses, items and drops, from data/
bun run db:dev-seed    # a sample community and upcoming raids (refused in production)
bun run dev            # API on port 3000, API docs at /swagger
bun run dev:web        # in another terminal: web app on port 5173
```

Open <http://localhost:5173> and sign in as one of the sample players. The full steps are in
[docs/development/running-the-app.md](docs/development/running-the-app.md).

## Repository map

| Path | What it holds |
| --- | --- |
| [`apps/api/`](apps/api/README.md) | The server: one Bun service (API, job runner, Discord bot) that also serves the built web app. |
| [`apps/ui/`](apps/ui/README.md) | The web app: Vite, React and Tailwind 4. |
| [`apps/addon/`](apps/addon/README.md) | The in-game addon, in Lua 5.1. |
| [`data/`](data/README.md) | Game data: the hand-kept raid list and the files the database is seeded from. |
| [`docs/`](docs/README.md) | Everything written down: product, development, addon, self-hosting and agent guides. |
| [`infra/`](infra/README.md) | Docker Compose for one machine, and Kubernetes manifests for a cluster. |
| [`tools/`](tools/README.md) | Hand-run tools that refresh `data/` and prepare the painted art. |
| [`scripts/`](scripts/README.md) | The gate that runs every check, the local database script and the git hook scripts. |

The repository root is the Bun workspace: `package.json`, `bun.lock`, `.env.example` and the `Dockerfile` live there.

## Quality gates

Every change passes the gate for the part it touches. The full list is in
[docs/development/quality-gates.md](docs/development/quality-gates.md).

| Part | Command |
| --- | --- |
| Everything | `sh scripts/gate.sh` |
| Server | `bun run --cwd apps/api validate` |
| Web app | `bun run --cwd apps/ui validate` |
| Addon | `cd apps/addon && ./check.sh` |

## Self-hosting

Raid Night is one container image and one PostgreSQL database. Outside services are optional.

| You have | Guide |
| --- | --- |
| One machine | [Docker Compose](docs/self-hosting/docker-compose.md) |
| A Kubernetes cluster | [Kubernetes](docs/self-hosting/deploy.md) |
| Keys for Battle.net, Warcraft Logs or a reading model | [Outside services](docs/self-hosting/integrations.md) |

## Documentation

Start at [docs/README.md](docs/README.md), which lists every guide by task. Agents start at
[AGENTS.md](AGENTS.md).

## Contributing

Contributions are welcome, with or without code: see [CONTRIBUTING.md](CONTRIBUTING.md) and the
[Code of Conduct](CODE_OF_CONDUCT.md). Report security problems privately, as [SECURITY.md](SECURITY.md) describes.

## Licence

[MIT](LICENSE).

---

Raid Night is a fan-made tool. It is not affiliated with, endorsed by, or sponsored by Blizzard Entertainment.
