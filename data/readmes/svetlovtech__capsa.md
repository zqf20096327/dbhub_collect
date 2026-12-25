# ![capsa — project memory for your AI assistant](docs/media/capsa-cover.png)

Start a new chat and pick up where you left off. Ask your assistant to save a project decision in capsa. Tomorrow, even a different assistant connected to the project can find that decision and show you the note it came from.

New here? [QUICKSTART.md](QUICKSTART.md): ten minutes from the install to the first answer.

> **Which cover did we choose for the hiking guide?**
>
> The green cover with the mountain photograph. The title goes in white above the ridgeline. [Open the saved decision](site/example/guide-cover.md).

**[Get capsa](#get-capsa)** · [Try the example in your browser](https://svetlovtech.github.io/capsa/)

## What capsa is

**capsa** is a personal memory and knowledge base for AI agents, over one PostgreSQL instance you run yourself: nothing is hosted but the database. It is for one person or a small team and their agents, not a service for many. An agent searches it by meaning and by words, reads a concept whole, writes it under a version check and stores what it learns while the session lives. All of it goes over the Model Context Protocol: Streamable HTTP at `/mcp`, or stdio through `capsa mcp`. The components are drawn in [docs/design.md](docs/design.md#the-components).

The terms are in [the glossary](docs/glossary.md).

[![CI](https://github.com/svetlovtech/capsa/actions/workflows/ci.yml/badge.svg)](https://github.com/svetlovtech/capsa/actions/workflows/ci.yml) [![Release](https://img.shields.io/github/v/release/svetlovtech/capsa)](https://github.com/svetlovtech/capsa/releases) [![License](https://img.shields.io/github/license/svetlovtech/capsa)](LICENSE) [![Go](https://img.shields.io/github/go-mod/go-version/svetlovtech/capsa)](https://go.dev/) [![Go Reference](https://pkg.go.dev/badge/github.com/svetlovtech/capsa.svg)](https://pkg.go.dev/github.com/svetlovtech/capsa) [![Codecov](https://codecov.io/gh/svetlovtech/capsa/graph/badge.svg)](https://codecov.io/gh/svetlovtech/capsa)

[![ghcr.io/svetlovtech/capsa-server:edge](https://img.shields.io/badge/ghcr.io-svetlovtech%2Fcapsa-server%3Aedge-333333?logo=docker&labelColor=555)](https://github.com/svetlovtech/capsa/pkgs/container/capsa-server) [![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-333333)](https://modelcontextprotocol.io/specification/2026-07-28/) [![PRs welcome](https://img.shields.io/badge/PRs-welcome-00675a)](CONTRIBUTING.md)

## Why capsa

Four things a reader can check:

- **Files.** A bundle is a directory of [OKF](https://okf.md) Markdown: typed concepts with YAML frontmatter and links. `capsa import` takes the directory in, and `capsa export` gives the same files back, byte for byte. Each concept's file comes back as it was stored; `index.md` is made again from the bundle's record, without the prose an imported one may have had, and `log.md` is not written. **capsa is the store**: an agent writes a concept, a task and a task's note into it with its tools, and never a file to import later; `capsa import` is a way in once and `capsa export` a way out.
- **No model in retrieval.** A search costs one embeddings call and a sort. A raw note becomes a concept by the agent's own work and its own tokens. No model stands between a note and its store; capsa records the decision.
- **One binary, one instance.** OKF Markdown bundles live in one PostgreSQL instance — the concepts, the vectors and the words in it: a base made from now on in a database of its own by default, and a base made before in the home database until `capsa migrate-bases` moves it — where others run one store for each. `docker compose up -d` runs both, `capsa init` or the setup skill installs them, and one token connects an agent.
- **Discipline.** Typed concepts and a linter of 63 rules. An audit feed lists every write (`memory_changes`), and no answer is larger than its budget (`CAPSA_MCP_MAX_RESULT_BYTES`).


An agent's first steps are in the skills under [`skills/`](skills/). `capsa-set

[...截断...]

up` installs capsa. `capsa-resume` says where the work stood at the start of a session; `capsa-checkpoint` writes where it stands into the bundle while the session lives; [`capsa-curate`](skills/capsa-curate/SKILL.md) tidies a bundle, its plan first and a write after the user's yes.

To have an agent install capsa, give it [llms-install.md](llms-install.md): one page, from the install to the first search. A web chat that fetches the repository starts at [llms.txt](llms.txt): what capsa is, and what it is not.

capsa decides nothing for an agent, forgets nothing by itself (`stale_after` is the author's to write) and keeps no user profile. It takes text by choice: Markdown goes in. A file sent to the HTTP API goes in as written — its text is read by a reader of its format, never by a model, and becomes a concept `type: Document`; a scan or a picture is stored and not read, and the operator's OCR writes its text. What is measured is retrieval ([the benchmark](docs/benchmark.md)), not how well a conversation is answered.

A PDF, a scan or an image is not an exception to wait for. Text extraction differs too much from one production to the next — a scanned invoice, a slide deck and a photographed whiteboard are each their own problem, and a team picks the engine that solves its own — for one built into capsa to serve many: it would make capsa heavier and retrieval no better. So the reading is a reader's, never a model's. The door of a file takes the source itself: `PUT /api/v1/bundles/{slug}/files/{path}` stores it as written, under `CAPSA_FILE_MAX_MB`; reads its text — HTML, TXT, DOCX and XLSX by capsa's own readers, a PDF by the program `CAPSA_TEXT_PDF_COMMAND` names and none when it names none — and makes the text a concept `type: Document` whose frontmatter keeps the source's SHA-256 and its reader; `GET /api/v1/bundles/{slug}/files/{sha256}` answers the source back. No OCR is capsa's: a scan or a picture is stored with no text read, and the answer says so — a tool of yours, an OCR engine or a PDF-to-Markdown converter, writes what it read through the doors every writer uses. A file with OKF frontmatter goes in as it is; a plain one gets its frontmatter from an import with `--wrap` (the route's `wrap`). A directory goes in at once with `capsa import --dir` or `POST /api/v1/bundles/{slug}/import`; one file with `memory_store` over MCP or `PUT /api/v1/bundles/{slug}/concepts/{path}`.

capsa beside mem0, Zep and Basic Memory — each as its own documents state it, every fact with its link and the day it was read — is in [docs/compare.md](docs/compare.md).

## Get capsa

You can give the [setup guide](skills/capsa-setup/SKILL.md) to a coding assistant that has terminal access to your computer. To set it up yourself, you need Docker Compose and a binary of a release ([Get it](#get-it)). These three commands install it, write a small example bundle — three fictional concepts — and start capsa and its database with that bundle imported:

```bash
curl -fsSL https://raw.githubusercontent.com/svetlovtech/capsa/main/scripts/install.sh | sh
capsa example --dir ~/kb
capsa init --docker --bundle ~/kb --slug kb --client opencode --apply
```

`capsa init` makes the console's login and two tokens (`admin` and `agent`, shown once), imports the directory and hands the agent's token to the client — `opencode` above; [the other clients](#connect-an-mcp-client) take the same flags. Word search works immediately; an [embeddings endpoint](#embeddings) adds search by meaning. OpenCode reads the token from its environment: set `CAPSA_TOKEN` to the agent's token before you ask. Ask your assistant something the example holds. To save a new decision, ask it to store it. Notes live as Markdown files in your own database.

From the sources the way is a clone: the same two services, and the [weekend field guide](site/example/), a larger example bundle. The compose file reads the database's password, `CAPSA_DATABASE_PASSWORD`, from the shell's environment or the