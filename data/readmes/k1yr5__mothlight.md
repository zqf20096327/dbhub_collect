<img src="https://raw.githubusercontent.com/k1yr5/mothlight/main/docs/assets/hero.png" alt="mothlight: a small moth circling a warm lamp above a quiet server rack at night" width="100%">

# mothlight

**Hold a light up to your server.**

mothlight is one file you copy to a machine and run with Node.js. It opens a calm page that shows what the server is doing right now — live logs, listening ports and connections, CPU, memory, disks and network traffic, processes, and SQLite databases — and then says plainly whether anything is wrong and where to look. Nothing to install, nothing to configure, nothing written down.

![License: MIT](https://img.shields.io/badge/license-MIT-84BE8F?style=flat)
![Node.js >= 22.5](https://img.shields.io/badge/node-%3E%3D%2022.5-84BE8F?style=flat)
![Dependencies: 0](https://img.shields.io/badge/dependencies-0-84BE8F?style=flat)
![Single file](https://img.shields.io/badge/single%20file-mothlight.js-F2B13C?style=flat)
![Read-only](https://img.shields.io/badge/read--only-yes-F2B13C?style=flat)
[![Live Demo](https://img.shields.io/badge/live%20demo-try%20in%20browser-F2B13C?style=flat)](https://k1yr5.github.io/mothlight/)
[![Container: ghcr.io](https://img.shields.io/badge/ghcr.io-k1yr5%2Fmothlight-84BE8F?style=flat)](https://github.com/k1yr5/mothlight/pkgs/container/mothlight)

> **Try it right now (no install):** [**Open the live browser demo**](https://k1yr5.github.io/mothlight/) — real ticking Pulse, Logs, Network, Processes and SQLite views running `kestrel-vps` directly in your browser.

## Why mothlight

Watching a server shouldn't need an installed daemon, a metrics database and an account. It should need one file and one page, and give you plain answers.

mothlight is read-only. It listens on `127.0.0.1` by default. It has zero npm dependencies, no telemetry, no sign-up and no cloud. You copy `mothlight.js` to the host, run it, look, and press Ctrl+C. When you no longer want it, delete the file.

## What you see

mothlight opens on **Pulse**, with a short list of observations at the top and the numbers behind them. Everything else is one click away.

- **Pulse** — a one-line headline, a short list of plain-language observations built from fixed thresholds (a disk filling up, a public port you may not have meant to open, errors piling up in one log, a SQLite WAL file that has grown large), and four tiles for CPU, memory, the fullest disk and network traffic, each with a sparkline drawn from the in-memory history. Below them sit the listening ports, the busiest processes and the databases. The snapshot behind the page also carries per-core CPU, swap, load average, uptime, every disk and temperatures; `--json` or `/api/snapshot` gives you all of it.
- **Logs** — follows your log files from the end and keeps going through rotation and truncation. It understands JSON lines, leading `key=value` (logfmt) lines that carry a timestamp, Docker `-json.log` files, nginx error and access lines, syslog priority and plain keyword levels. JSON access logs that carry an HTTP status field (`status`, `status_code`, `statusCode` and similar) are levelled by that status: 5xx as error, 4xx as warning, everything else as info. Filter by level or source, search the text, and read the count pills above the list — Errors, Warns, Info and Total — which count lines across the whole buffer (Total also takes in debug and plain lines). When a filter narrows the list, the line beside the pills says how many buffered lines are showing.
- **Network** — every interface with its addresses and current receive/transmit rates, all listening TCP and UDP sockets with the owning process and PID, whether each is reachable from outside the machine, a summary of TCP connections, and the remote endpoints with the most connections, grouped by address, port and connection state.
- **Processes** — the top 15 processes by CPU: PID, user, CPU and memory percentages, resident memory, elapsed time and full command. On hosts without the full `ps` column set (BusyBox, for instance) or without PowerShell on Windows, mothlight falls back to a simpler listing ordered by memory, with CPU shown as a dash.
- **Databases** — each SQLite file opened read-only: file size, WAL and shared-memory sizes, page size and count, free pages, and up to 60 tables (in name order) with their column and row counts. Row counts are cached: each table is recounted at most every 30 seconds, and expired counts are refreshed a few tables at a time, so a 1.4-million-row table does not stall every sample. A newly seen table is counted at once; a changed count can take half a minute to show up.

## Screenshots

Real captures of `node mothlight.js --demo` against the simulated host `kestrel-vps`.

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/k1yr5/mothlight/main/docs/screenshots/desktop-pulse.png" alt="Pulse view: status tiles, observations and sparklines"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/k1yr5/mothlight/main/docs/screenshots/desktop-logs.png" alt="Logs view: live lines with level and source filters"></td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/k1yr5/mothlight/main/docs/screenshots/desktop-network.png" alt="Network view: interfaces, listening ports and connections"></td>
    <td><img src="https://raw.githubusercontent.com/k1yr5/mothlight/main/docs/screenshots/desktop-processes.png" alt="Processes view: top processes by CPU"></td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/k1yr5/mothlight/main/docs/screenshots/desktop-databases.png" alt="Databases view: SQLite files, sizes and tables"></td>
    <td><img src="https://raw.githubusercontent.com/k1yr5/mothlight/main/docs/screenshots/mobile-pulse.png" alt="Pulse view on a phone-sized screen"></td>
  </tr>
</table>

## Try it

```bash
git clone https://github.com/k1yr5/mothlight.git
cd mothlight
node mothlight.js --demo
```

Then open <http://127.0.0.1:4280>. You need Node.js 22.5 or newer; there is nothing to install. Rather not clone? Download `mothlight.js` from the [latest release](https://github.com/k1yr5/mothlight/releases/latest) and run `node mothlight.js --demo` in the folder where you saved it.

`--demo` runs a simulated server named `kestrel-vps`: three fictional log sources, two SQLite files, a disk that slowly fills, a public database port and occasional 502s. It never touches your real logs, processes, sockets or databases, so you can look around freely. In an interactive terminal the browser opens for you; pass `--no-open` to stop that.

## Use it on a server

Copy the single file — that is the whole install:

```bash
scp mothlight.js you@server:/tmp/mothlight.js
ssh you@server 'node /tmp/mothlight.js \
  --logs /var/log/nginx/error.log,/var/log/nginx/access.log \
  --db /srv/app/data/shop.sqlite \
  --port 4280'
```

Then, from your laptop, open a tunnel and browse <http://127.0.0.1:4280>:

```bash
ssh -L 4280:127.0.0.1:4280 you@server
```

mothlight keeps listening on the server's own loopback address; the tunnel carries it to you. Without `--logs`, mothlight follows the usual log files that exist on the machine (`/var/log/syslog`, `/var/log/messages`, `/var/log/auth.log`, `/var/log/nginx/error.log`, `/var/log/nginx/access.log`). Without `--db`, it reads no databases.

If you would rather reach it directly, bind to a public address with a token:

```bash
TOKEN="$(openssl rand -hex 16)"
node mothlight.js --host 0.0.0.0 --token "$TOKEN"
```

Open `http://<server>:4280/?token=$TOKEN` once; the token is exchanged for a cookie and dropped from the address. Any non-loopback bind requires a token. If you leave `--token` out, mothlight creates one for you and prints the full URL once in its banner. A token you pass yourself is never printed. The page is plain HTTP, so in remote mode put it behind a TLS reverse proxy (add `--cookie-secure` so the token cookie is only sent over HTTPS) or use an SSH tunnel — [docs/USAGE.md](https://github.com/k1yr5/mothlight/blob/main/docs/USAGE.md) has an nginx example.

Packaging is included in the repository:

- **systemd** — install the file where the unit expects it and enable the service (it listens on loopback, so reach it through the SSH tunnel above):

  ```bash
  sudo useradd --system --user-group --no-create-home --shell /usr/sbin/nologin mothlight
  sudo DEST=/opt/mothlight sh scripts/install.sh   # downloads mothlight.js into /opt/mothlight
  # pin it: sudo DEST=/opt/mothlight VERSION=v0.1.0 SHA256=<64 hex digits> sh scripts/install.sh
  sudo install -m 0644 packaging/mothlight.service /etc/systemd/system/mothlight.service
  sudo systemctl daemon-reload && sudo systemctl enable --now mothlight
  ```

  The unit starts `/opt/mothlight/mothlight.js` as the unprivileged `mothlight` user with `--logs /var/log/nginx/error.log --db /srv/app/data/shop.sqlite --no-open`. That user needs read access to whatever you watch (on Debian and Ubuntu, `sudo usermod -aG adm mothlight` covers nginx logs). The unit also reads optional overrides from `/etc/mothlight/mothlight.env` (token, bind host, port, `MOTHLIGHT_COOKIE_SECURE=1`), which is where a token belongs if you bind beyond loopback. Change the paths to match your server before enabling it; the comments at the top of the unit and [docs/USAGE.md](https://github.com/k1yr5/mothlight/blob/main/docs/USAGE.md#systemd) walk through the rest.

- **Docker** — build the image or use Compose. The container binds `0.0.0.0`, so a token is always required; put it in `.env` as `MOTHLIGHT_TOKEN=...` (Compose refuses to start without it) and open `http://127.0.0.1:4280/?token=<your token>` once.

  ```bash
  docker build -t mothlight .
  TOKEN="$(openssl rand -hex 16)"
  docker run --rm -p 127.0.0.1:4280:4280 -e MOTHLIGHT_TOKEN="$TOKEN" mothlight
  # open http://127.0.0.1:4280/?token=$TOKEN once
  # without -e, mothlight creates a token and prints the URL in `docker logs`
  # or
  docker compose up -d --build
  ```

  To watch host logs or databases from the container, mount them read-only and pass matching `--logs` / `--db` flags; [docs/USAGE.md](https://github.com/k1yr5/mothlight/blob/main/docs/USAGE.md#docker) has the details.

### Packages & Containers

Every release is published by [`.github/workflows/publish.yml`](https://github.com/k1yr5/mothlight/blob/main/.github/workflows/publish.yml) from the same commit as the release tag:

- **npm (npmjs.org)** — install directly without extra registry config:

  ```bash
  npm install -g @k1yr5/mothlight
  mothlight --demo
  ```

  Or run once without installing: `npx @k1yr5/mothlight --demo`.

- **npm (GitHub Packages)** — `@k1yr5/mothlight` is also mirrored on GitHub Packages. GitHub's npm registry asks for authentication even on public packages, so add a token with `read:packages` to `~/.npmrc` once:

  ```ini
  @k1yr5:registry=https://npm.pkg.github.com
  //npm.pkg.github.com/:_authToken=${GITHUB_TOKEN}
  ```

  Then install:

  ```bash
  npm install -g @k1yr5/mothlight --registry=https://npm.pkg.github.com
  mothlight --demo
  ```

  The tarball carries `mothlight.js` (as the `mothlight` binary), this README, the changelog and the screenshots it shows. There are still no dependencies. Package page: <https://github.com/k1yr5/mothlight/pkgs/npm/mothlight>.

- **Container image (GHCR & Docker Hub)** — `ghcr.io/k1yr5/mothlight` (and `docker.io/k1yr5/mothlight` when Docker Hub credentials are configured), built for `linux/amd64` and `linux/arm64`, tagged `0.1.1`, `0.1`, `latest` and `sha-<short>`:

  ```bash
  TOKEN="$(openssl rand -hex 16)"
  docker run --rm -p 127.0.0.1:4280:4280 \
    -e MOTHLIGHT_TOKEN="$TOKEN" \
    ghcr.io/k1yr5/mothlight:0.1.1
  # open http://127.0.0.1:4280/?token=$TOKEN once
  ```

  It is the same image the Dockerfile describes: `node:24-alpine`, the unprivileged `node` user, only `mothlight.js` and its paperwork inside. No `MOTHLIGHT_TOKEN`? The container creates one and prints the full URL in `docker logs`. Package page: <https://github.com/k1yr5/mothlight/pkgs/container/mothlight>.

## What it does not do

- **Not an APM.** No traces, no request metrics, no service maps, no 30-day charts.
- **No alerts or notifications.** mothlight does not page you, email you or send webhooks. It shows you what is true right now and lets you decide.
- **No long-term storage.** Sparklines come from a small ring of samples in memory (150 by default). Quit, and it's gone. Nothing is written to disk.
- **No models, no predictions.** Every observation comes from a fixed list of rules with plain thresholds in `src/insights.js`. The same snapshot always produces the same list, every time.
- **Read-only.** It never edits logs or databases, never changes configuration, never restarts a process. SQLite files are opened read-only.
- **Not a security scanner.** It tells you which ports are listening and which are reachable from outside the machine. It does not audit them, fingerprint services or check for vulnerabilities.

## How it works

| Layer | What it does |
| --- | --- |
| Collectors (`src/collectors/`) | Read system counters, sockets, processes, log files and SQLite headers on an interval (2 s by default). Pure parsers under `src/parse/` turn text into data. A failing collector never stops the others. |
| Snapshot (`src/server.js`) | One JSON document per tick: system, network, processes, logs, databases, observations and the in-memory history ring. |
| SSE (`GET /api/stream`) | Pushes each new snapshot and any new log lines to connected browsers. The page also exposes plain JSON endpoints: `/api/snapshot`, `/api/insights`, `/api/logs`. |
| One page (`src/ui/`) | A single HTML page with its own CSS, JS and inline icons. No frameworks, no CDN, no external fonts or images. |
| Single-file build (`scripts/build.mjs`) | Bundles `src/` into `mothlight.js` at the repo root. That file is the whole program. |

## Docs

- [Why mothlight](https://github.com/k1yr5/mothlight/blob/main/docs/WHY.md) — the thinking behind a small, quiet tool.
- [Usage](https://github.com/k1yr5/mothlight/blob/main/docs/USAGE.md) — every flag and environment variable, remote mode, tunnels, reverse proxy, permissions, systemd and Docker.
- [Insights](https://github.com/k1yr5/mothlight/blob/main/docs/INSIGHTS.md) — every observation rule, its thresholds and what to do about it.
- [FAQ](https://github.com/k1yr5/mothlight/blob/main/docs/FAQ.md) — honest answers to the questions people actually ask.
- [Security](https://github.com/k1yr5/mothlight/blob/main/docs/SECURITY.md) — the security posture in plain terms.
- [Demo host](https://github.com/k1yr5/mothlight/blob/main/docs/DEMO.md) — what `--demo` simulates on `kestrel-vps` and how its numbers drift.
- [Contributing](https://github.com/k1yr5/mothlight/blob/main/CONTRIBUTING.md) — how to help, and the rules that keep mothlight small.
- [Changelog](https://github.com/k1yr5/mothlight/blob/main/CHANGELOG.md)

## License

MIT — see [LICENSE](https://github.com/k1yr5/mothlight/blob/main/LICENSE).
