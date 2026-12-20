# Ludo King Clone

A full-featured, original implementation of the classic **Ludo** board game for the web - inspired by the gameplay of popular Ludo apps. Built with Next.js, React, Tailwind CSS, Prisma and TiDB (MySQL-compatible).

> This project contains only original code and artwork. It implements the rules of the traditional public-domain board game Ludo. It is **not affiliated with or endorsed by Gametion Technologies** (makers of the "Ludo King" app).

## Features

- **Classic Ludo rules, faithfully implemented**
  - 2, 3 or 4 players (Red / Green / Yellow / Blue seats)
  - Roll a 6 to bring a token out of the base
  - Captures send opponent tokens back to base (extra turn)
  - 8 safe cells (4 colored start cells + 4 star cells)
  - Extra turn on rolling a 6, on capturing, and on sending a token home
  - Three consecutive sixes forfeit the turn
  - Exact roll required to reach the center home
  - Game continues until all but one player finish; full ranking at the end
- **Game modes**
  - *vs Computer* - smart heuristic bots
  - *Pass & Play* - everyone on one device
  - *Online Multiplayer* - create a room, share the 5-character code, play across devices
- **Online room system** (TiDB backed)
  - Lobby with live player list, host controls
  - Server-authoritative game state with turn validation
  - Reconnection support and automatic bot takeover if a player disconnects
  - Rematch
- **Polish**
  - Animated token movement, dice roll animation and WebAudio sound effects
  - Floating emoji reactions
  - Global leaderboard (most wins)
  - Mobile-friendly responsive layout

## Tech stack

| Layer | Tech |
| --- | --- |
| Framework | Next.js 15 (App Router, TypeScript) |
| UI | React 19, Tailwind CSS 4, original SVG board art |
| Game engine | Pure TypeScript module (`src/lib/ludo/engine.ts`) |
| Database | TiDB Serverless (MySQL compatible) via Prisma |
| Sound | WebAudio synth (no audio assets) |

## Project structure

```
src/
  lib/ludo/engine.ts     # pure game engine (rules, moves, events)
  lib/ludo/bot.ts        # heuristic computer player
  lib/ludo/coords.ts     # 15x15 board geometry
  components/ludo/       # Board, Dice, GameShell, animation replay hook
  hooks/                 # local & online game controllers
  app/api/rooms/         # room create / join / poll / action endpoints
  app/api/leaderboard/   # wins leaderboard
  app/api/results/       # local match result recording
prisma/schema.prisma     # GameRoom (JSON state) + MatchResult tables
```

## Getting started

```bash
npm install
npx prisma db push   # creates tables in your database
npm run dev          # http://localhost:3000
```

### Environment

Create a `.env` file in the project root:

```bash
# MySQL / TiDB connection string
TIDB_DATABASE_URL=mysql://USER:PASSWORD@HOST:PORT/DBNAME?sslaccept=accept_invalid_certs&connection_limit=10&pool_timeout=20
```

The variable is intentionally named `TIDB_DATABASE_URL` (not `DATABASE_URL`) to avoid clashing with hosts that preset `DATABASE_URL`.

## How to play online

1. Open the app, enter your name, tap **Create Room**.
2. Share the 5-character room code with friends.
3. Friends tap **Go** after entering the code (same or different device).
4. The host taps **Start Game**. Turns are validated on the server; everyone's board syncs automatically.

## Development scripts

```bash
npx tsx scripts/test-engine.ts   # runs 1000+ simulated games against the engine
node scripts/smoke-test.mjs      # end-to-end API test against a running dev server
```

## License

MIT - see [LICENSE](LICENSE).
