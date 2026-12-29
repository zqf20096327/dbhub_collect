# WellTune

**[Open WellTune](https://welltune-daylight.vercel.app)** · Try the isolated 45-minute sample week first. No account required.

[![Verify WellTune](https://github.com/ayushkamath0/welltune-daylight/actions/workflows/verify.yml/badge.svg)](https://github.com/ayushkamath0/welltune-daylight/actions/workflows/verify.yml)

A full-stack wellness app for short guided routines. Choose a focus and a time budget, build a sequence, practice at your own pace and keep a private record of the week.

[Hosted verification](docs/hosted.md) · [Release checklist](docs/release.md) · [Security](docs/security.md) · [Performance & testing](docs/benchmarks.md) · [Hosting decision](docs/hosting.md) · [Résumé notes](docs/resume.md)

![Today with Morning quiet and the weekly practice calendar](docs/desktop.png)

**Engineering highlight** — A composite MySQL index reduced median trial p95 by **90–91%** for a weekly query across two local runs on 100,000 synthetic records. [See the method, query plans and raw samples](docs/benchmarks.md).

**Ownership** · The academic team built the original app. I worked on registration validation and startup reliability. This later portfolio release adds isolated demos and practice snapshots. See the detailed credits below.

**Practice recovery** · Closing the player cancels only an unfinished practice. After an interrupted save, retry the same check-in or close to check its status. Completed history requires explicit journal deletion. Local validation passed 37 Node tests with disposable MySQL and eight browser runs across two access modes. [Regression tests](tests/core.test.mjs) · [Browser fault injection](tools/browser.mjs). The earlier release evidence below retains its original counts.

## Personal accounts

Choose **Create account** and use a pseudonymous username and a unique passphrase of 15 or more characters. Store the one-time recovery code in a password manager. Use **Sign in** to return or **Forgot passphrase?** to reset with the code. No email is collected. Your plan, private routines, saved items and journal persist between sessions. **Account → Delete account** removes your account and its active data. Avoid sensitive health information. See [privacy and limits](docs/security.md).

## Try the product

Choose **Try the demo** on the opening screen. Jamie’s sample week, bookmarks and editable routines live in an isolated MySQL account. No registration, free-text disclosure or payment details are needed. Demo access lasts 45 minutes. Reset replaces only this visitor’s records.

1. Open **Your plan**, select Energy, then save. **See steps** explains the selection and shows its real duration.
2. In **Library**, bookmark a routine or create a private mix. Add two steps and change one duration to five seconds. Save, reopen and edit it.
3. Start playback, pause and resume, advance to Finish and choose a fictional check-in or skip. Open **Journal** to see elapsed time, recorded steps and the week’s active days.
4. Delete the source routine. Its practice record remains. Remove the record separately or use Reset.
5. **End demo** deletes the sample account. Choose Sign in or Create account afterward. Demo records never transfer to a member.

Routine sharing is available only in the local development configuration.

The recommendation uses the first library page, matching focus and available time, preferring a bookmarked match. If none fit it offers a shorter option, then the shortest available routine. There is no model or medical inference. A partial session contributes its recorded time. A practice day counts once if it contains positive recorded time.

<p>
<img src="docs/mobile.png" alt="Mobile home with the weekly practice calendar" width="30%">
<img src="docs/player.png" alt="A paused step and countdown controls" width="30%">
<img src="docs/journal.png" alt="Weekly journal and fictional sessions" width="30%">
</p>

## Reproduce locally

Run all commands from this repository root. Use Node.js 24 and npm. The tested native runner is for Windows with MySQL Community Server 9.5 and `mysqld.exe` available on PATH. It does not use an existing database service, the original project or an external account.

```powershell
npm.cmd ci
npm.cmd run build
$env:DEMO_ONLY='0'
npm.cmd run local
```

Set DEMO_ONLY=1 to test the demo-only fallback. Hosted deployments require an explicit DEMO_ONLY=0 for member access.

Open **http://127.0.0.1:4178** with that exact host. First startup initializes a dedicated local data directory, creates random credentials, applies migrations, seeds 12 guided routines and starts Express. The UI and API have one origin. Use `npm.cmd run local -- background` for a background process or `npm.cmd run local -- setup` for the database alone. Stop the foreground app with Ctrl+C, then run `npm.cmd run stop`. Stop also handles the background server. Restart with the same directory to retain records.

The runner reserves loopback ports 33481 for its MySQL instance and 4178 for HTTP. It uses the local server’s generated public key and separates migration and application users. Keep `.local/` private and intact. It contains the database, generated access material and logs. No credentials are needed in React. Never reuse the original academic schema. Back up the database securely before changing its files.

### Container option

[Compose](compose.yaml) defines MySQL 8.4, a one-shot migration job and a non-root application serving the built frontend. Only loopback port 4178 is published. Use the native runner or Compose individually. The Compose model validated locally. A Docker engine was unavailable to execute the containers.

For a first run with Docker Compose v2 and Bash, use a local ignored environment file. The following creates new random passwords only if that file does not exist. Retain it with the persistent volume.

```bash
if [ ! -e .env ]; then
  umask 077
  node --input-type=module -e 'import {randomBytes} from "node:crypto"; for(const k of ["MYSQL_ADMIN_PASSWORD","MIGRATION_PASSWORD","DB_PASS"])console.log(k+"="+randomBytes(32).toString("hex"))' > .env
fi
docker compose config --quiet
docker compose up --build
```

Use `docker compose down` to stop without dropping volumes. For an independently managed database, set DB_HOST, DB_PORT, DB_USER, DB_PASS and DB_NAME on the server only. Apply `npm run migrate` once with DDL credentials. Switch to a DML-only runtime user, set exact ORIGIN and PORT, then use `npm start`. Remote connections require trusted TLS.

## Architecture

```mermaid
flowchart LR
  UI[React 18 + TypeScript] -->|same origin JSON| API[Express 5]
  API --> Auth[Session digest and origin checks]
  Auth --> Validation[Runtime schemas and access policy]
  Validation --> Domain[Routine and practice services]
  Domain -->|mysql2 pool| DB[(MySQL)]
  Migration[Versioned migrations] -->|DDL principal| DB
  API -->|compiled Vite bundle| UI
```

```mermaid
sequenceDiagram
  participant U as Browser
  participant A as Express
  participant D as MySQL
  U->>A: Start an authorized routine
  A->>D: Lock source and read ordered steps
  A->>D: Commit a private practice snapshot
  A-->>U: Practice ID and immutable step copy
  U->>U: Count active time and pause on hidden tab
  U->>A: Finish with optional mood and note
  A->>D: Lock owned practice and finalize once
  A-->>U: Saved or matching retry
  U->>A: Read week
  A->>D: Range query by owner and local date
  D-->>U: Private history via API
```

[Schema](server/migrations.mjs) · [Access policy](server/access.mjs) · [Record transactions](server/records.mjs) · [Typed browser client](src/model.ts) · [Timer](src/Player.tsx)

Routine revisions prevent lost edits. Each practice references its owner and holds an independent snapshot, while deletion of a source only nulls its optional pointer. The API rejects foreign access before returning any private steps. A guest and a member use the same backend with different data policies. The app uses HttpOnly cookies and salted scrypt, with no browser-stored JWT or fallback secret. See the [remediation report](docs/security.md).

## Verification

The member-enabled welcome screen and demo passed the guided journey on Chrome, Edge, Firefox and WebKit. [Hosted browser results](evidence/hosted-members.json) cover keyboard activation, responsive layouts, playback and reset.

The [compatibility suite](tools/parity.mjs) passed on TiDB Cloud Starter v8.5.3. [GitHub Actions](.github/workflows/verify.yml) runs the build and database checks.

Start the lab with `npm.cmd run local -- setup` if needed. The tests create and drop randomly named `wt_lab_` schemas on the dedicated server. Do not point them at real data. Keep port 4197 free and run the suites sequentially. The loopback smoke test needs the built client. Browser testing needs installed Chrome and Edge, plus the matching Firefox and WebKit builds.

```powershell
node node_modules/playwright-core/cli.js install firefox webkit
npm.cmd run verify
node tools/size.mjs
npm.cmd run bench
```

`verify` checks types, builds the production client, runs Node tests and drives the browser journeys. Use **node tools/browser.mjs --members** for the additional member browser workflow. The benchmark is separate and uses a new synthetic dataset. Evidence files are replaced on rerun. Preserve any comparison run first.

| Verified locally | Result |
|---|---|
| Strict TypeScript and production Vite build | Passed. JavaScript 55,534 bytes gzip |
| Node tests including database-backed cases | [36 reported passes](evidence/member-tests.txt) including two parent suites |
| Browser workflows | Chrome, Edge, Firefox and WebKit passed |
| axe-core in Chrome | Seven checked states without reported violations |
| Weekly query on 100,000 synthetic practices | Median trial p95 fell from 91.2 to 9.1 ms and from 339.9 to 29.8 ms on repetition |

These results apply to this local test environment. [Methods, raw timings, failures and limitations](docs/benchmarks.md) explain what the measurements establish.

## Provenance and publication boundary

WellTune started as a **team academic project**. Its shared foundations included the guided player, survey, SQL recommendations, authentication, routines, transactions, journal and community features. Ayush Kamath’s documented contributions include correcting the frontend manifest and database health probe, coordinating React and Express registration validation and paths, and consolidating startup listeners. April history explicitly credits Mayer for likes, related schema and integration changes and CSS, and Tony for major interface changes. Separate branch commits credit v-basilio with earlier login and signup validation work. Commit authorship alone does not prove exclusive ownership.

**Daylight is a subsequent AI-assisted implementation.** Ayush approved the modernization scope and Daylight direction. OpenAI Codex generated the new application, adapted the approved visual studies, implemented migrations and tests, ran local validation and prepared this documentation. These changes are separate from the academic submission. The MVP intentionally uses a fresh database and does not import former users, hashes, comments or journals.

The publication boundary is this standalone repository, with ignored material excluded. Private academic archives, historical evidence and legacy environment files are outside it. Do not publish the parent workspace, database files, runtime logs or secrets. The original repository retains its separate history.

## Current limits

No email recovery, social graph, open comments or medical features. Full-page reload does not resume an active timer. Abandoned sessions are excluded from the journal and age out on later starts. Personal notes remain visible to database administrators with the necessary access. The weekly view loads a complete week. Hosted limits include 250 member accounts, 100 routines and 200 practice records per member. [Hosting and recovery](docs/hosting.md).
