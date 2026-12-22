<p align="center">
  <img src="docs/banner.png" alt="CronPilot: set it, forget it. Self-hosted cron jobs with a web UI, full run history and push alerts via ntfy." width="100%" />
</p>

<p align="center">
  <a href="https://cronpilot.orange-coding.net/">Website</a>
  &nbsp;·&nbsp;
  <a href="#quick-start-with-docker">Quick start</a>
  &nbsp;·&nbsp;
  <a href="#configuration">Configuration</a>
  &nbsp;·&nbsp;
  <a href="#security">Security</a>
</p>

<p align="center">
  <img src="https://github.com/orangecoding/cronpilot/actions/workflows/test.yml/badge.svg" alt="Tests" />
  <img src="https://github.com/orangecoding/cronpilot/actions/workflows/docker.yml/badge.svg" alt="Docker" />
</p>

# CronPilot

Set it, forget it. Stop fucking around in crontab.

CronPilot is a cron job manager you host yourself. You open a web UI (it works fine on the phone too), add a job, pick a schedule and tell it what to run: a shell script or a few lines of inline commands. Every run is recorded with its output and exit code, and if something fails CronPilot can push a message to your phone via [ntfy](https://ntfy.sh).

All data sits in a single SQLite file, so there's no database server to set up.

## Screenshots

|           Job overview            |           Job editor            |
| :-------------------------------: | :-----------------------------: |
| ![Job overview](docs/screen1.png) | ![Job editor](docs/screen2.png) |

## Features

- Schedule builder with presets, or type the cron expression yourself
- Validation while you type, with a plain description ("At 11:00 PM") and the next run times
- Inline commands (multi-line, run through `/bin/sh -c`) or the path to a shell script
- Turn a job on or off with one toggle, or run it right now by hand
- Run history per job: stdout, stderr, exit code, duration and whether it was scheduled or manual
- Status updates show up live in the UI, no reload needed
- Markdown in job descriptions
- Push notifications via ntfy on failure, on every run, or both
- Optional access token for the UI and the API

## Quick start with Docker

```bash
docker run -d \
  --name cronpilot \
  -p 3001:3001 \
  -v $(pwd)/db:/data \
  ghcr.io/orangecoding/cronpilot:latest
```

Then open [http://localhost:3001](http://localhost:3001). The database lives in `/data` inside the container, which is `./db` on your host.

If you'd rather use Docker Compose, take `docker-compose.yml` and `.env.example` from this repo, copy `.env.example` to `.env` and adjust it, then:

```bash
docker compose up -d
```

Compose picks up the `.env` file by itself. `HOST` and `DB_PATH` are fixed inside the container, so setting them there has no effect.

One thing people trip over: jobs run inside the container, not on your host. A script at `/opt/scripts/backup.sh` on the host has to be mounted in first, for example with `-v /opt/scripts:/opt/scripts:ro`. Same goes for any tool your job calls that the image doesn't have.

## Running without Docker

You need Node.js 22.22.1 or newer and yarn.

```bash
git clone https://github.com/orangecoding/cronpilot
cd cronpilot
yarn install
cp .env.example .env
yarn start
```

`yarn start` builds the frontend and then starts the server on [http://localhost:3001](http://localhost:3001). By default it only listens on `127.0.0.1`. Set `HOST=0.0.0.0` in `.env` if other machines should be able to reach it (and read [Security](#security) before you do).

## Configuration

Settings go into `.env`. `.env.example` is the template.

| Variable               | Default        | What it does                                                                        |
| ---------------------- | -------------- | ----------------------------------------------------------------------------------- |
| `PORT`                 | `3001`         | Port of the HTTP server                                                             |
| `HOST`                 | `127.0.0.1`    | Address the server binds to                                                         |
| `DB_PATH`              | `cronpilot.db` | Path to the SQLite file; relative paths start at the project root                   |
| `EXEC_TIMEOUT_MS`      | `1800000`      | Max runtime per job in milliseconds (30 min). After that the job is stopped         |
| `KEEP_MAX_FOR_HISTORY` | `5`            | How many runs are kept per job; older ones get deleted automatically                |
| `LOG_LEVEL`            | `info`         | Log verbosity: `error`, `warn`, `info` or `debug`                                   |
| `GATEWAY_TOKEN`        | _(unset)_      | Optional shared secret that protects the UI and the API (see [Security](#security)) |

## Security

CronPilot runs shell commands on the machine it's installed on. Anyone who can open the UI can run whatever they like, with the rights of the user CronPilot runs as. Keep that in mind before you expose it anywhere.

Without `GATEWAY_TOKEN` there is no login at all: whoever reaches the port can use it. Requests from other websites that try to change something are blocked either way, but that's no replacement for a token.

### Setting up the token

Generate a random token:

```bash
openssl rand -hex 32
```

or, if you don't have openssl around:

```bash
node -e "console.log(require('crypto').randomBytes(32).toString('hex'))"
```

Put the result into `.env`:

```
GATEWAY_TOKEN=a3f8c2d1e9b4...
```

From then on every API request without the correct token gets a `401 Unauthorized`.

### Opening the UI

Add the token to the URL:

```
http://localhost:3001?token=YOUR_TOKEN
```

With a missing or wrong token you get an access denied page. The token sits in the URL because the live updates use Server-Sent Events, and those can't send custom headers. So treat that link like a password, and put HTTPS in front of CronPilot if it's reachable from outside your network.

### With Docker

Pass the token as an environment variable:

```bash
docker run -d \
  --name cronpilot \
  -p 3001:3001 \
  -v $(pwd)/db:/data \
  -e GATEWAY_TOKEN=your_token_here \
  ghcr.io/orangecoding/cronpilot:latest
```

With Compose, just set `GATEWAY_TOKEN` in your `.env`.

## Notifications with ntfy

CronPilot can send push notifications through [ntfy](https://ntfy.sh), either the public instance or your own server.

In the job editor, open the "Notifications (ntfy)" section and:

1. Switch on "Enable notifications"
2. Set the ntfy server URL (default: `https://ntfy.sh`)
3. Enter a topic
4. Choose when you want to hear about it: when the job fails, on every run (success or failure), or both. Failures are ticked by default.

A failed run arrives with high priority, the exit code and the first 500 characters of stderr. On the public ntfy.sh, anyone who knows a topic name can subscribe to it, so pick one that's hard to guess.

If the ntfy server can't be reached, the error ends up in the log and the job itself isn't affected.

## How jobs run

- Inline commands go through `/bin/sh -c`. A script path is started through the shell as well, so the file has to be executable (`chmod +x`).
- stdout and stderr are stored per run, up to 512 KB each.
- Every job gets its own process group. When it hits the timeout, CronPilot sends `SIGTERM` to the whole group and `SIGKILL` five seconds later, so child processes don't linger around. Shutting down CronPilot stops running jobs the same way.
- Runs that were still marked as running when CronPilot stopped or crashed are marked as failed on the next start.

## Development

Start the server and the Vite dev server together:

```bash
yarn dev
```

Then open [http://localhost:5173](http://localhost:5173). Vite forwards `/api` to the server on port 3001. To run them separately:

```bash
yarn dev:server   # Node.js server on port 3001
yarn dev:client   # Vite dev server
```

Tests:

```bash
yarn test          # server, then client
yarn test:server
yarn test:client
```

Linting and formatting:

```bash
yarn lint        # check for issues
yarn lint:fix    # fix what can be fixed automatically
yarn format      # format everything with Prettier
```

A pre-commit hook (husky + lint-staged) lints and formats staged files before each commit.

For a production build, `yarn build` writes the frontend to `client/dist/`, which the server then serves. `yarn start` does that build for you before it starts the server.

## Other projects of mine

- [fredy](https://github.com/orangecoding/fredy): automated real estate search. It watches listing portals and notifies you when new properties match what you're looking for.
- [pm2-hawkeye](https://github.com/orangecoding/pm2-hawkeye): a web UI for monitoring and managing PM2 processes.

## License

Apache-2.0, see [LICENSE](LICENSE).
