<p align="center">
  <img src="assets/banner.svg" width="100%" alt="Reiji-Maigo · Search past conversations and decisions" />
</p>

<h1 align="center">Reiji-Maigo (零时迷子)</h1>

<p align="center">
  <a href="https://github.com/zanex-dev/reiji-maigo/actions/workflows/ci.yml"><img src="https://github.com/zanex-dev/reiji-maigo/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/version-v0.4.0-be123c" alt="Version v0.4.0" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-PolyForm%20Noncommercial%201.0.0-e11d48.svg" alt="License: PolyForm Noncommercial 1.0.0" /></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/python-3.15%2B%20(0%20deps)-3776AB.svg" alt="Python 3.15+ (0 deps)" /></a>
</p>

<p align="center">
  <a href="README.md"><strong>English</strong></a> · <a href="README_ZH.md"><strong>简体中文</strong></a> · <a href="https://github.com/zanex-dev/reiji-maigo/blob/ba67ba865c1a14d07f0c651392d03c9aae9621ba/README.md"><strong>📖 Original README</strong></a> · <a href="#quick-start">Try it</a> · <a href="PROTOCOL.md">Protocol</a> (<a href="PROTOCOL_ZH.md">中文</a>) · <a href="AGENTS.md">Architecture &amp; Agent Map</a> · <a href="CHANGELOG.md">Changelog</a>
</p>

**“Where did we say we’d go stargazing?”**

You remember talking about the stars. The place, the day and even the chat window have slipped your mind. Reiji-Maigo lets your assistant search the conversations you’ve saved on your computer and find the line you wanted. “Let’s go stargazing by the lake on Saturday.”

What if you later pick the hilltop? Keep the plan on a memory card and update it when you change your mind. The card shows where you’re going now. The old conversation is still there if you want to know why you first picked the lake.

<a id="quick-start"></a>

## Try searching for just “stargazing”

Use **Python 3.15 or later**. [Download the source](https://github.com/zanex-dev/reiji-maigo/archive/refs/heads/main.zip), unzip it and open a terminal in the folder containing `pyproject.toml`. This example uses the Python standard library and runs without a model or API key.

```bash
python -m reiji_maigo --home ../reiji-demo turn --episode demo --role user --content "Let’s go stargazing by the lake on Saturday."
python -m reiji_maigo --home ../reiji-demo recall --query "stargazing" --json
```

The first command saves the message in `reiji-demo` next to the source folder. The second searches for just “stargazing.” Close the terminal and come back another day. Running the second command from the same folder will still find your plans.

Look for this line under `deep_hits`.

```text
"content": "Let’s go stargazing by the lake on Saturday."
```

**Is `cards` empty?** That’s expected. You’ve saved a message so far. Making a memory card is a separate step. Keep `--json` in this example to see the words themselves. Without it, you’ll just get their location.

## Connect your assistant

Install the command-line tool from the source folder. If you prefer Git, run `git clone https://github.com/zanex-dev/reiji-maigo.git` and open the `reiji-maigo` directory.

Run the commands below to check the database location and model status, then print the connection settings. MCP is the interface your assistant uses to call local tools.

```bash
python -m pip install -e . --no-deps
reiji status
reiji swarm status
reiji companion mcp-config --json
```

Add the generated `reiji-maigo` entry to your client's MCP settings, keeping your existing servers. Reload the client and ask it to “use `reiji_pool_snapshot` to show my current working memory.”

**The assistant opens a separate database by default.** Without `--home`, Reiji-Maigo uses `~/.reiji_maigo` or the directory in `REIJI_MAIGO_HOME`. To continue with the demo, set `REIJI_MAIGO_HOME` to the absolute path of `reiji-demo` in the server's environment. To restrict access to reading an existing database, append `"--read-only"` to the generated `args` list.

The assistant can search records you supply. For conversations from another window, the client needs to pass those messages to Reiji-Maigo or you can import them yourself.

## Which record should I look at?

| Question | Where to look |
| --- | --- |
| What were the exact words? | `reiji recall --query "stargazing" --json` searches the original text. With a card ID, `reiji recall --evidence <card-id>` returns the supporting turns. |
| Where did we end up deciding to go? | `reiji cards` lists memory cards. `reiji rerank recall "stargazing"` ranks relevant ones. Cards track validity dates so superseded and revoked decisions drop out of current results. |
| Where did I leave off? | `reiji pool` shows recent work. `reiji pool --triage` previews the next round of cleanup. |

**When do I need a model?** Storing and searching messages works locally. For automatic curation, configure a model for the three “bees.” The Scribe captures progress, the Scout looks for evidence, and the Archivist turns progress into cards and handles conflicting or outdated decisions. If you just add “Let’s go stargazing on the hill instead,” a search for “stargazing” can return both messages.

**Try a short conversation first.** Version 0.4.0 is still a prototype. If several windows send long logs and every attempt at a fix, the sentence you care about can get buried. [Section 2 of the integration guide](PROTOCOL.md) covers the limits and plans for filtering noisy input.

<details>
<summary><strong>Import handoffs, chat history or an older database</strong></summary>

Review your files first. Pick one command and substitute the path to your data. The importer checks fingerprints for duplicates and can create initial cards from Markdown handoffs.

```bash
reiji import checkpoints ./workspace/.agents/checkpoints --domain proj
reiji import transcript ./session.jsonl
reiji import sqlite ./legacy_memory.db
```

Check the result with `reiji import status`. Try a small sample in a separate data directory before importing a large archive.

</details>

<details>
<summary><strong>Model access, privacy and offline evaluation</strong></summary>

- **Data flow.** Records live in a local SQLite database. `reiji mcp` communicates over standard input and output. `reiji serve` listens on `127.0.0.1` only. Your assistant can see text returned by its tools. Before using a remote model for retrieval or curation, check which records you can share with the provider.
- **Credentials and records.** The [input filter](reiji_maigo/security/sanitizer.py) masks common credentials and media paths and distinguishes user, assistant and external sources. Keep secrets out of the input. The [credential store](reiji_maigo/security/vault.py) uses DPAPI on Windows and file permissions of `0600` on POSIX. `reiji audit verify` checks card HMACs and the audit chain. `reiji audit pending` lists changes awaiting approval.
- **Offline evaluation.** `reiji bench run --markdown` tests direct recall, cross-conversation evidence, expiry, changed decisions, missing evidence and misleading input. `reiji roi status` estimates costs and savings at configured rates. Check your provider's bill for actual charges.
- **Optional model connection.** Use `REIJI_FLASH_BASE_URL` and `REIJI_FLASH_API_KEY` for a compatible endpoint or see `reiji vault set-flash --help`. Once configured, use `reiji curate` to organize records or `reiji bench run --mode live --markdown` for a live evaluation. Model calls may incur costs.

</details>

<details>
<summary><strong>How storage, retrieval and the three bees fit together</strong></summary>

Reiji-Maigo takes its name from *Shakugan no Shana*. The “midnight” Archivist reflects the idea of organizing memories during quiet periods. The CLI or a host application can start a curation pass.

```mermaid
flowchart LR
    H["CLI, MCP or host"] --> T["Conversation turns"]
    T --> S["Scribe"] --> P["Recent work · ActivePool"]
    P --> A["Archivist"] --> C["Long-term cards · CardStore"]
    C --> Q["Scout"]
    T --> Q
    Q --> E["Briefing with sources"]
```

- **Traceability.** A `SourceSpan` identifies the conversation and range of turns. `ActivePool` limits events and text volume while preserving references through compaction. `CardStore` tracks when a decision took effect and when it was recorded, including replacements and revocations. Cards use five domains, `proj`, `infra`, `research`, `companion` and `life`.
- **Retrieval.** SQLite WAL and FTS5 support CJK bigrams. Tags, graph relationships (PPR) and rank fusion (RRF) help find related cards. A deeper search can return raw turns and queue missing details for later curation. The default setup needs no vector database or embedding model. Use the `reranker` provider for alternative ranking.
- **Integration.** Hosts can append retrieved text to a conversation while keeping the system prompt prefix stable. `reiji mcp` supports NDJSON and Content-Length framing, with eight tools and three read-only resources by default. Shinobu and desktop panel bridges are also available. See the [module map](AGENTS.md) and [integration guide](PROTOCOL.md).

</details>

<details>
<summary><strong>Command, plugin and environment reference</strong></summary>

### Commands

| Command | Purpose | Common Subcommands / Example |
|---|---|---|
| `reiji status` | Check database location, record counts and status | `reiji status --json` |
| `reiji pool` | Inspect recent progress, events and the cleanup plan | `reiji pool` / `reiji pool --triage` |
| `reiji recall` | Look up cards by tag or search messages by keyword or source | `reiji recall --query "SQLite WAL" --json` |
| `reiji turn` | Filter common sensitive data and save one message | `reiji turn --episode ep-1 --role user --content "..."` |
| `reiji cards` | List or search cards, optionally including older versions | `reiji cards --include-inactive` |
| `reiji curate` | Run automatic curation with a configured model | `reiji curate` |
| `reiji swarm` | Check status or run the Scribe, Scout or Archivist | `reiji swarm status` / `scribe` / `scout` / `midnight` |
| `reiji audit` | Check the audit chain and card signatures or review pending changes | `reiji audit verify` / `pending` / `approve` |
| `reiji vault` | Manage model credentials and signed backups | `reiji vault set-flash ...` / `export-key` / `export` / `import` |
| `reiji serve` | Run the HTTP service on the local machine | `reiji serve --port 18721` |
| `reiji mcp` | Run the MCP server with optional read-only access | `reiji mcp` / `reiji mcp --read-only` |

### Built-in plugins

| Plugin | CLI Command | Subcommands | Capability |
|---|---|---|---|
| `roi_ledger` | `reiji roi` | `status` / `reconcile` / `record-saving` / `set-pricing` | Estimate model costs and reconcile usage to 7 decimal places |
| `epoch_vault` | `reiji epoch` | `scan` / `seal` / `verify` / `restore` | Archive and restore old records with `SHA-256` verification |
| `thermal_sync` | `reiji radar` | `status` / `probe` / `sync` | Track cache age and context usage from recent log entries |
| `companion` | `reiji companion` | `status` / `install` / `uninstall` / `mcp-config` | Generate MCP settings, install or remove an integration |
| `hybrid_reranker` | `reiji rerank` | `recall` / `foresight` / `dream` | Rank cards by tag, relevance and validity |
| `bootstrap_importer` | `reiji import` | `status` / `transcript` / `sqlite` / `checkpoints` | Import existing records and skip duplicates using `SHA-256` fingerprints |
| `bench_harness` | `reiji bench` | `run` / `list-cases` | Run six memory checks and report results in Markdown |

### Environment variables

| Variable | Default | Description |
|---|---|---|
| `REIJI_MAIGO_HOME` | `~/.reiji_maigo` | Root directory for SQLite WAL database, audit chain & vault |
| `REIJI_MAIGO_DISABLE_PLUGINS` | `0` | Set `1` / `true` to disable plugin loading |
| `REIJI_MAIGO_DISABLED_PLUGINS` | *(empty)* | Comma/semicolon-separated plugin opt-out list (e.g. `roi_ledger,thermal_sync`) |
| `REIJI_MAIGO_EPOCH_VAULT_DIR` | `<HOME>/epoch_vault` | Custom directory for the append-only cold epoch vault |
| `REIJI_COMPANION_CONFIG_DIR` | `~/.gemini/config` | Target config directory override for `reiji companion` |

### Find network and process calls in the source

```powershell
# PowerShell
Get-ChildItem .\reiji_maigo -Recurse -Filter *.py | Select-String -Pattern "HTTPConnection|urlopen|subprocess|socket|0\.0\.0\.0|shell=True"
```

```bash
# Linux / macOS
grep -rnE "HTTPConnection|urlopen|subprocess|socket|0\.0\.0\.0|shell=True" ./reiji_maigo
```

</details>

---

## 📜 License & Commercial Authorization

Except for MIT-exempt materials and third-party materials with their own notices, all other repository files use the [PolyForm Noncommercial License 1.0.0](LICENSE) (`PolyForm-Noncommercial-1.0.0`, Noncommercial Source-Available). Noncommercial use is permitted under its terms; uses outside its Permitted Purpose require prior written authorization from zanex-dev.

- **Free for Noncommercial Use**: Personal study, individual developer workflows, academic research, educational institutions, public research organizations, and non-profit charities.
- **Commercial Licensing Scope**: Authorization is required for uses of PolyForm NC materials outside its Permitted Purpose; MIT-exempt materials are excluded.

Public protocol specifications (`*PROTOCOL*.md`) are licensed under [MIT](https://spdx.org/licenses/MIT.html); retain the copyright and permission notice when copying or redistributing the specification, templates, or substantial portions thereof. Copyright (c) 2026 zanex-dev.

`Required Notice: Copyright (c) 2026 zanex-dev (https://github.com/zanex-dev) | Source: https://github.com/zanex-dev/reiji-maigo. Licensed under PolyForm Noncommercial License 1.0.0. For PolyForm Noncommercial License 1.0.0 materials only, uses outside its Permitted Purpose require prior written authorization from zanex-dev. MIT materials in Dual-License Scope are excluded.`

**Contributions**: Issues and discussions are welcome; without a prior written contributor license agreement granting `zanex-dev` commercial dual-licensing rights, external code pull requests are not merged and external copyrightable patches or contributions submitted via Issues, Discussions, or other channels are not incorporated (factual feedback may be independently re-implemented).
