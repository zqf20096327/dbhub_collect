<div align="center">
  <a href="https://docs.apimaker.dev">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="docs/assets/logo-on-dark.svg"/>
      <img width="220" src="docs/assets/logo-on-light.svg" alt="API Maker logo"/>
    </picture>
  </a>

  <h1>docs.apimaker.dev</h1>

  <p><strong>The documentation of API Maker®, the open source Supabase alternative.</strong></p>

  <a href="https://docs.apimaker.dev/v4/docs/supabase/index.html">
    <img src="docs/assets/images/og-supabase.png" width="720"
         alt="API Maker, the open source drop-in replacement for Supabase: keep supabase-js, change one import. REST, Auth, Storage, Realtime, Edge Functions.">
  </a>

  <p><b>Run your Supabase app on your own server. Keep supabase-js. Change one import.</b></p>

  <p>
    <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-0C53A4?style=flat-square" alt="License: Apache-2.0"></a>
    <a href="https://docs.apimaker.dev/v4/docs/supabase/compatibility.html#checked"><img src="https://img.shields.io/badge/Supabase%20drop--in-191%20tests%2C%20same%20answers-3ECF8E?style=flat-square&logo=supabase&logoColor=white" alt="Supabase drop-in: 191 tests, same answers"></a>
    <img src="https://img.shields.io/badge/MkDocs-Material-526CFE?style=flat-square&logo=materialformkdocs&logoColor=white" alt="MkDocs with Material for MkDocs">
    <a href="https://docs.apimaker.dev/llms-supabase.txt"><img src="https://img.shields.io/badge/for%20AI%20agents-llms--supabase.txt-6741D9?style=flat-square" alt="For AI agents: llms-supabase.txt"></a>
  </p>

  <p>
    <a href="https://docs.apimaker.dev"><strong>Documentation</strong></a> ·
    <a href="https://docs.apimaker.dev/v4/docs/supabase/index.html">Move from Supabase</a> ·
    <a href="https://docs.apimaker.dev/v4/docs/supabase/compatibility.html">Compatibility</a> ·
    <a href="https://apimaker.dev">Website</a> ·
    <a href="https://github.com/SAVA-Info-Systems-Pvt-Ltd/api-maker">Source code, in Rust</a> ·
    <a href="CONTRIBUTING.md">Contributing</a>
  </p>
</div>

---

Source of [docs.apimaker.dev](https://docs.apimaker.dev), the documentation of [API Maker®](https://apimaker.dev): an
open source backend, [written in Rust](https://github.com/SAVA-Info-Systems-Pvt-Ltd/api-maker#written-in-rust), that
gives every table of your databases ready APIs, runs your own logic in TypeScript, and is a
**drop-in replacement for Supabase, on your own server**.

API Maker answers the APIs of Supabase: `/rest/v1`, `/auth/v1`, `/storage/v1`, `/realtime/v1`, `/functions/v1` and
`/graphql/v1`. Your app keeps supabase-js. Your data stays in PostgreSQL, and your Row Level Security policies still decide
who reads what. It is free and open source, under the Apache License 2.0: you host it, so there is no plan and no meter.

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Moving a Supabase app?</h3>
      Start at <a href="https://docs.apimaker.dev/v4/docs/supabase/index.html">Run a Supabase app on API Maker</a>, or <a href="#find-the-page-you-need">find the page you need</a>.
    </td>
    <td width="50%" valign="top">
      <h3>Working on the docs?</h3>
      Jump to <a href="#requirements">Requirements</a> and <a href="#quick-start">Quick start</a>.
    </td>
  </tr>
</table>

## Contents

- [Move a Supabase app in three commands](#move-a-supabase-app-in-three-commands)
- [Find the page you need](#find-the-page-you-need)
- [How close is it to Supabase?](#how-close-is-it-to-supabase)
- [For AI agents and assistants](#for-ai-agents-and-assistants)
- [About this repository](#about-this-repository)
- [Requirements](#requirements)
- [Quick start](#quick-start)
- [Build the site](#build-the-site)
- [Scripts](#scripts)
- [Repository layout](#repository-layout)
- [How the pages are organised](#how-the-pages-are-organised)
- [Maintainer scripts](#maintainer-scripts)
- [Help the project grow](#help-the-project-grow)
- [Contributing and security](#contributing-and-security)
- [License](#license)

## Move a Supabase app in three commands

In the folder of your Supabase app:

```sh
npm install @sava-info-systems/api-maker-client   # the client, and the engine of this machine
npx api-maker supabase import --plan              # what the move does, what to answer first; nothing changes
npx api-maker supabase import                     # the move: restore point, api_maker/, a copy of the database
npx api-maker dev                                 # runs the engine of the project
```

In a file which imports supabase-js, one line changes:

```ts
import { createClient } from '@sava-info-systems/api-maker-client'   // was '@supabase/supabase-js'

const supabase = createClient(process.env.SUPABASE_URL!, process.env.SUPABASE_ANON_KEY!)
```

The import may also stay as it is: the engine answers on Supabase's URL, so supabase-js itself works against it.
[Keep supabase-js](https://docs.apimaker.dev/v4/docs/supabase/keep-supabase-js.html) shows how.

> [!TIP]
> **Going back is one command too.** `npx api-maker supabase restore` puts the project back at its restore point.
> `API_MAKER=off` makes the client plain supabase-js again, against `SUPABASE_URL`.

## Find the page you need

Every page of the **Supabase** tab of the docs, by what you want to do. The last column is its source in this repository.

| You want to… | Page | Source |
|---|---|---|
| See the whole picture first | [Run a Supabase app on API Maker](https://docs.apimaker.dev/v4/docs/supabase/index.html) | [index.md](docs/v4/docs/supabase/index.md) |
| Keep supabase-js, and change no code | [Keep supabase-js in your app](https://docs.apimaker.dev/v4/docs/supabase/keep-supabase-js.html) | [keep-supabase-js.md](docs/v4/docs/supabase/keep-supabase-js.md) |
| Migrate a Supabase project of your computer, and go back | [Migrate from Supabase in one command, and back](https://docs.apimaker.dev/v4/docs/supabase/migrate.html) | [migrate.md](docs/v4/docs/supabase/migrate.md) |
| Move a project of supabase.com: schema, rows, users, files | [Move a supabase.com project to your own server](https://docs.apimaker.dev/v4/docs/supabase/hosted.html) | [hosted.md](docs/v4/docs/supabase/hosted.md) |
| Self-host the backend of a Lovable, Bolt, v0 or Cursor app | [Lovable, Bolt, v0 and Cursor apps](https://docs.apimaker.dev/v4/docs/supabase/lovable.html) | [lovable.md](docs/v4/docs/supabase/lovable.md) |
| Self-host an open source AI chat, moved and tested, 9 import lines changed: Zola | [Zola, a real app moved](https://docs.apimaker.dev/v4/docs/supabase/zola.html) | [zola.md](docs/v4/docs/supabase/zola.md) |
| See an open source design canvas moved and tested, 24 import lines changed: Grida | [Grida, a real app moved](https://docs.apimaker.dev/v4/docs/supabase/grida.html) | [grida.md](docs/v4/docs/supabase/grida.md) |
| See an open source CRM moved and tested, 2 import lines changed: Atomic CRM | [Atomic CRM, a real app moved](https://docs.apimaker.dev/v4/docs/supabase/atomic-crm.html) | [atomic-crm.md](docs/v4/docs/supabase/atomic-crm.md) |
| See a real Supabase app moved and tested: Midday | [Midday, a real app moved](https://docs.apimaker.dev/v4/docs/supabase/midday.html) | [midday.md](docs/v4/docs/supabase/midday.md) |
| Go live: keys, HTTPS, start at boot, backups | [Self-host a Supabase app on your own server](https://docs.apimaker.dev/v4/docs/supabase/production.html) | [production.md](docs/v4/docs/supabase/production.md) |
| Query the database: selects, embeds, filters, upserts, RPC, sums | [Supabase REST API (PostgREST)](https://docs.apimaker.dev/v4/docs/supabase/rest.html) | [rest.md](docs/v4/docs/supabase/rest.md) |
| Sign people in: passwords, magic links, OAuth, SAML, passkeys, MFA | [Supabase Auth (GoTrue API)](https://docs.apimaker.dev/v4/docs/supabase/auth.html) | [auth.md](docs/v4/docs/supabase/auth.md) |
| Keep your Row Level Security policies | [Row Level Security](https://docs.apimaker.dev/v4/docs/supabase/policies.html) | [policies.md](docs/v4/docs/supabase/policies.md) |
| Store files: buckets, signed URLs, image transformations, TUS, S3 | [Supabase Storage on your server or S3 bucket](https://docs.apimaker.dev/v4/docs/supabase/storage.html) | [storage.md](docs/v4/docs/supabase/storage.md) |
| Listen to changes: database changes, broadcast, presence | [Supabase Realtime](https://docs.apimaker.dev/v4/docs/supabase/realtime.html) | [realtime.md](docs/v4/docs/supabase/realtime.md) |
| Run your Edge Functions, in Deno | [Supabase Edge Functions](https://docs.apimaker.dev/v4/docs/supabase/functions.html) | [functions.md](docs/v4/docs/supabase/functions.md) |
| Use GraphQL (pg_graphql) | [Supabase GraphQL](https://docs.apimaker.dev/v4/docs/supabase/graphql.html) | [graphql.md](docs/v4/docs/supabase/graphql.md) |
| Use queues (pgmq) | [Supabase Queues](https://docs.apimaker.dev/v4/docs/supabase/queues.html) | [queues.md](docs/v4/docs/supabase/queues.md) |
| Send the mails and SMS of Auth with your own provider | [Auth emails and SMS](https://docs.apimaker.dev/v4/docs/supabase/mail.html) | [mail.md](docs/v4/docs/supabase/mail.md) |
| Find a supabase-js call fast | [supabase-js cheat sheet](https://docs.apimaker.dev/v4/docs/supabase/supabase-js-cheat-sheet.html) | [supabase-js-cheat-sheet.md](docs/v4/docs/supabase/supabase-js-cheat-sheet.md) |
| Fix an error like `PGRST116`, `42501` or `23505` | [Supabase error codes](https://docs.apimaker.dev/v4/docs/supabase/error-codes.html) | [error-codes.md](docs/v4/docs/supabase/error-codes.md) |
| Know the `api_maker/` folder and `config.toml` | [The api_maker folder](https://docs.apimaker.dev/v4/docs/supabase/project-mode.html) | [project-mode.md](docs/v4/docs/supabase/project-mode.md) |
| Type the Supabase CLI commands you know | [Supabase CLI commands on API Maker](https://docs.apimaker.dev/v4/docs/supabase/cli.html) | [cli.md](docs/v4/docs/supabase/cli.md) |
| Read what the move found | [The import report](https://docs.apimaker.dev/v4/docs/supabase/import-report.html) | [import-report.md](docs/v4/docs/supabase/import-report.md) |
| Use the client package, shadow mode, `API_MAKER=off` | [The client package](https://docs.apimaker.dev/v4/docs/supabase/client.html) | [client.md](docs/v4/docs/supabase/client.md) |
| Call it from Python, Go, Rust, C#, Kotlin, Java or PHP | [Supabase SDKs of other languages](https://docs.apimaker.dev/v4/docs/supabase/languages.html) | [languages.md](docs/v4/docs/supabase/languages.md) |
| Replace Supabase Studio | [The admin panel](https://docs.apimaker.dev/v4/docs/supabase/panel.html) | [panel.md](docs/v4/docs/supabase/panel.md) |
| Know what works, and what does not yet | [Compatibility](https://docs.apimaker.dev/v4/docs/supabase/compatibility.html) | [compatibility.md](docs/v4/docs/supabase/compatibility.md) |
| Get answers before you decide | [Questions and answers](https://docs.apimaker.dev/v4/docs/supabase/questions.html) | [questions.md](docs/v4/docs/supabase/questions.md) |

New to API Maker itself? The **Getting started** tab is a path of seven steps, from how it works to a server:
[docs.apimaker.dev](https://docs.apimaker.dev).

## How close is it to Supabase?

TeamBoard is a Supabase app made to test the move. It uses most of Supabase: 14 tables, 26 SQL functions, 44 policies,
4 triggers, 2 views, 6 Edge Functions, 2 cron jobs, a database webhook, secrets of Vault and three buckets.

1. Its 191 tests ran against Supabase itself (CLI 3.6.0, supabase-js 2.120.0). The answers were kept.
2. Supabase was stopped. The same tests ran on API Maker, with the same code.
3. The answers are the same on a Mac, on a Linux server and on Windows 11. Last run: 16 December 2026.

What is not done yet is listed whole, part by part, on [Compatibility](https://docs.apimaker.dev/v4/docs/supabase/compatibility.html#not-yet).
The main ones: a phone as the second factor, CAPTCHA, `Supabase.ai` in Edge Functions, `explain()`, `geojson()` and `listV2()`
of supabase-js, branching and Supabase's Management API.

## For AI agents and assistants

The docs are written to be read by machines too:

- **[`llms-supabase.txt`](https://docs.apimaker.dev/llms-supabase.txt)**: the whole Supabase tab in one text file. Give it to
  your assistant before it moves an app.
- **[`llms.txt`](https://docs.apimaker.dev/llms.txt)** and **[`llms-full.txt`](https://docs.apimaker.dev/llms-full.txt)**:
  the map of the docs, and every page in one file. One file for each tab too.
- **A Markdown copy of every page**: the buttons **View Markdown** and **Copy as Markdown** on each page.
- **The skill `api-maker-moving-from-supabase`**: an agent such as Claude Code, Codex, Cursor, Copilot or Gemini CLI moves a
  Supabase app with it. It knows the commands of the move, the import report, shadow mode and what is not the same.
  [Skills for AI agents](https://docs.apimaker.dev/v4/docs/ai/skills.html#supabase).

## About this repository

- [MkDocs](https://www.mkdocs.org) with the [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) theme.
  Every page is a Markdown file under `docs/`.
- A small TypeScript step after `mkdocs build` writes what search engines and AI assistants read: the sitemap,
  `llms.txt`, `llms-full.txt`, a Markdown copy of every page and the public pack of skills for AI agents.

## Requirements

| Tool | Version |
|---|---|
| Python | 3.11 or newer (Markdown 3.11 of `requirements.txt` needs it) |
| Node.js | 18 or newer; 22 is the version of `.nvmrc` (`nvm use` reads it) |
| git | A clone of this repository, not a ZIP download (the sitemap takes the last change date of a page from `git log`) |

The Python packages are pinned in `requirements.txt` and the Node.js packages in `package-lock.json`.

## Quick start

```sh
git clone https://github.com/SAVA-Info-Systems-Pvt-Ltd/api-maker-docs.git
cd api-maker-docs

python3 -m venv .venv
.venv/bin/pip install -r requirements.txt

nvm use
npm ci

.venv/bin/mkdocs serve           # http://127.0.0.1:8000
```

`mkdocs serve` rebuilds a page when its file changes. After every build it also writes the Markdown copy of each page,
`llms.txt` and `llms-full.txt` (`build/mkdocs_hooks.py`), so the **View Markdown** and **Copy as Markdown** buttons work
on the local preview too.

## Build the site

```sh
.venv/bin/mkdocs build           # the HTML site, in site/
npm run build                    # the sitemap, llms.txt, the Markdown copies and the skills pack, in site/
```

> [!IMPORTANT]
> Run both, in this order. `site/` is then the whole site, as it is served at docs.apimaker.dev.

The docs of API Maker v1 to v3 are a second site in the folder `v1/` (see [Repository layout](#repository-layout)). It is
built the same way, from the root of the repository, into `v1/site/`:

```sh
.venv/bin/mkdocs build -f v1/mkdocs.yml
npm run build-v1
```

## Scripts

| Command | What it does |
|---|---|
| `npm run build` | Finishes a site built by `mkdocs build` (see `build/Build.ts`). |
| `npm run build-test` | The same, with the address of a test site. |
| `npm run build-v1` | Finishes the site of the docs of v1 to v3, built by `mkdocs build -f v1/mkdocs.yml` (see `v1/build/Build.ts`). |
| `npm run build-v1-test` | The same, with the address of a test site. |
| `npm run tsc-watch` | Compiles `docs/assets/ts/utils.ts` (the behaviour of the pages) on every change. |
| `npm run tsc-analytics` | Compiles `docs/assets/ts/analytics.ts`. |
| `npm run test-skills` | Tests the pack of skills (`build/SkillsPack.ts`). |
| `python3 build/release_notes_summary.py` | Writes the summary page of the release notes. `mkdocs build` and `mkdocs serve` run it too. |

> [!CAUTION]
> The `.js` files next to the `.ts` files of `docs/assets/ts/` are compiled output, committed so that `mkdocs` alone
> builds a working site. Change the `.ts` file and compile it again: do not edit the `.js` file by hand.

## Repository layout

| Path | What it holds |
|---|---|
| `docs/index.md` | The home page. |
| `docs/v4/docs/` | The pages, one folder per subject. The path of a file is the URL of its page. |
| `docs/v4/docs/supabase/` | The **Supabase** tab: moving a Supabase app, and a page for each of its APIs. |
| `docs/v4/common/` | Parts that several pages include (`--8<--`): snippets, diagrams and screenshots. Not pages of their own. |
| `docs/v4/examples/`, `docs/v4/extensions/` | Examples of code and pages about extensions. |
| `docs/assets/` | CSS, the scripts of the pages, fonts, images and video thumbnails. |
| `theme_overrides/` | Templates that change or extend the Material theme. |
| `skills/` | The skill for AI agents that call the APIs of an API Maker backend. |
| `build/` | The hooks of MkDocs and the steps after the build. |
| `mkdocs.yml` | The navigation, the redirects of old addresses, the theme and the Markdown extensions. |
| `v1/` | The docs of API Maker v1 to v3, a second MkDocs project (`v1/mkdocs.yml`, `v1/docs/`, `v1/build/`, `v1/theme_overrides/`) served at `docs.apimaker.dev/v1/`. It shares `node_modules/` with the root. Its pages live in `v1/docs/v1/`. `v1/build/lastmod-before-move.json` keeps the sitemap date of each page from before these docs moved into this repository (a page which is changed gets its date from `git log` again). |

> [!IMPORTANT]
> Page URLs never change: every page keeps its file path (`use_directory_urls: false`, so
> `docs/v4/docs/schema/schema.md` is `https://docs.apimaker.dev/v4/docs/schema/schema.html`). When a page moves or is
> removed, add its old address to `extra.am_redirects` of `mkdocs.yml`.

## How the pages are organised

### The learning path

The first pages of the **Getting started** tab are a path of seven steps: how it works, install (API Maker Launchpad),
the admin panel, the first API, the first custom API, security, a server. `extra.am_learn` of `mkdocs.yml` lists them in
the order of the nav: each of them gets a bar of the steps above its title and a "Next step" card under it
(`theme_overrides/partials/content.html`). Change both lists together.

### The Supabase tab

The pages of `docs/v4/docs/supabase/` form the **Supabase** tab of the nav: the move, the APIs, the project. The build
writes the whole tab into one file, `llms-supabase.txt`, as it does for every tab.

Each page starts with a `title`, a `description` and `keywords`. `theme_overrides/main.html` turns them into the title of
the page, its description, its `keywords` meta tag and its cards for social networks. Write them the way people search:
"Supabase Auth on Your Own Server", not "Auth".

### Pages about API Maker Enterprise

A page is about API Maker Enterprise when its Markdown holds the sentence "This page is about [API Maker Enterprise]".
`build/mkdocs_hooks.py` and `build/Build.ts` then mark the links to it on the other pages by themselves.

### Screenshots

Pages show real screens of Launchpad and of the admin panel, with numbered boxes on what to look at. A page includes
one with `--8<-- "docs/v4/common/screens/<name>.html"`. `build/screens/shots.json` lists every shot: its frame, its crop,
its boxes and the line under each box.

## Maintainer scripts

> [!NOTE]
> These scripts read the other repositories of API Maker or private recordings, which are not part of this repository.
> They do not work on a plain clone, and a normal change of the docs does not need them.

- `build/screens/make.mjs` makes the screenshots from frames of the video recordings
  (`SHARP=<folder of the sharp package>` and `CAPTURES=<folder of the recordings>`).
- `build/videos.json` is generated by the video tool of the website: do not edit it by hand.
- The skills pack also takes the skills of the API Maker engine, when its repository is next to this one. Without it,
  `npm run build` says so and the pack has the skills of this repository only.
- `build/page_speed.py` is used by the hooks to keep the pages fast; it needs no setup.

## Help the project grow

- **Star this repository** so more people find an open source way to run their Supabase app.
- **A Supabase call answers differently on API Maker?** [Shadow mode](https://docs.apimaker.dev/v4/docs/supabase/client.html#shadow-mode)
  finds it. Tell us at [contact@apimaker.dev](mailto:contact@apimaker.dev): we want to know.
- **A page is wrong, old or unclear?** Open an issue with the form "Wrong or old information".
- **A page is missing?** Open an issue with the form "Idea or missing page".

## Contributing and security

- Read [CONTRIBUTING.md](CONTRIBUTING.md) before you open a pull request.
- Report a security problem in private, as [SECURITY.md](SECURITY.md) says. Do not open a public issue for it.
- Everyone who takes part follows the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

The text and the code of this repository are licensed under the [Apache License 2.0](LICENSE).

The API Maker® name and logo, the other logos and marks, and the images of this repository are **not** covered by that
license: [NOTICE](NOTICE) lists them, together with the third-party software in this repository and its license.

API Maker® is a trademark of SAVA Info Systems Private Limited.

API Maker is made by SAVA Info Systems. It is not part of Supabase, and Supabase does not endorse it. Supabase is a
trademark of its owner.

<p align="right"><a href="#readme">Back to top</a></p>
