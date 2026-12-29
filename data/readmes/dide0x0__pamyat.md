# Память

[![CI](https://github.com/dide0x0/pamyat/actions/workflows/ci.yml/badge.svg)](https://github.com/dide0x0/pamyat/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/dide0x0/pamyat?color=2dd4bf)](https://github.com/dide0x0/pamyat/releases)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-3776ab.svg)](pyproject.toml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

[العربية](README.ar.md) · **English**

![Память — search your WhatsApp, Telegram, Discord, and Signal chats locally](docs/assets/banner.svg)

> **Search years of WhatsApp, Telegram, Discord, and Signal chats in natural language — without your data leaving your device.**

**Память** (Russian for "memory") is a fully local command-line tool. It imports chat exports from WhatsApp, Telegram, Discord, and Signal, builds a hybrid index (keywords + semantic) inside one SQLite file, and answers your questions in natural language. Use it from the terminal, or connect local agents through the built-in MCP server. No account, no API, no keys, and no connection outside your device.

```bash
pip install pamyat
pamyat demo
```

`pamyat demo` builds a sample database in seconds and answers a first question — with no setup.

![pamyat demo terminal output](docs/assets/demo.svg)

---

## The problem

- Literal search gets lost among thousands of messages: you type one word and cannot find what you need.
- Natural questions like "When did we agree on the travel date?" or "What did Ahmed promise about the project?" get no answer from traditional search.
- Most tools upload your chats to the cloud.
- Existing tools are either for one system (macOS) or do not combine WhatsApp, Telegram, Discord, and Signal with good Arabic support.

**Память** solves all of this in one light tool: export file + SQLite + hybrid search + local summaries.

## Features

| Feature | Description |
|---|---|
| Flexible import | WhatsApp `.txt` (Android and iOS, Arabic/English, multi-line messages), Telegram `.json`, Discord (DiscordChatExporter JSON), and Signal Desktop `.txt` |
| Hybrid search | FTS5 (BM25) + vectors (`sqlite-vec` or a portable fallback) + RRF fusion; optional `--since` / `--until` date range and `--sender` in every mode |
| Topic timeline | `pamyat topics` splits each chat into bursts separated by quiet gaps and labels every topic with keywords, participants, message count, and its first message; optional `--chat`, `--platform`, `--since` / `--until`, `--gap`, and `--limit` |
| Natural language search | "موعد السفر" or "وعود أحمد" with context, date, and sender |
| Arabic dialects | Keyword search expands common dialect words and phrases ("ابغى" → "أريد", "شلون" → "كيف", "وين" → "أين", "شو" → "ماذا") |
| Arabic summaries | Through local Ollama (`granite3.2:8b`) with fixed, skimmable Arabic sections |
| Commitment extraction | "Who promised what and when" as a structured JSON array |
| 100% local | No network except `localhost` for Ollama, and `pamyat doctor` checks that |
| Fallback index | Works fully without model downloads: word and n-gram matching with one command |
| JSON | `--json` for every command that fits integration and automation |
| Local agents (MCP) | `pamyat mcp` serves search, chats, summaries, and tasks to MCP clients over stdio through the optional `pamyat[mcp]` extra |

## Quick start

### 1. Install

Install from PyPI:

```bash
# Core (light)
pip install pamyat

# Real semantic search + sqlite-vec
pip install "pamyat[semantic]"
```

Or install straight from source:

```bash
git clone https://github.com/dide0x0/pamyat.git
pip install "./pamyat[semantic]"
```

Requires Python 3.11 or newer. The core depends only on `typer`, `rich`, and `httpx`. Install the optional extras only if you need them, for example `pamyat[semantic]` for embeddings.

### 2. Try it in 30 seconds

```bash
pamyat demo
```

It imports two sample chats (WhatsApp and Telegram), builds the index, and prints the best results for the question "موعد السفر".

### 3. Import your chats

**WhatsApp:** From the app: open the chat → menu → "More" → "Export chat" → "Without media". You get a `.txt` file.

**Telegram (Telegram Desktop):** Settings → Privacy and Security → "Export my data" → select "Chats" → JSON. You get a `result.json` file.

**Discord:** Use [DiscordChatExporter](https://github.com/Tyrrrz/DiscordChatExporter) (GUI or CLI) to export a channel as JSON. You get a `.json` file.

**Signal (Signal Desktop):** Open the chat → menu → "Export chat" to save it as a `.txt` file.

```bash
pamyat import chat.txt
pamyat import result.json --chat "فريق العمل"
pamyat import general.json --platform discord
pamyat import signal-chat.txt
pamyat import *.txt --platform whatsapp
```

Import is safe to repeat: importing the same file again adds no duplicate messages.

### 4. Build the semantic index

```bash
pamyat embed
```

- With `[semantic]`: uses `fastembed` and the `intfloat/multilingual-e5-small` model (384 dimensions). The model is downloaded once, then works without a network.
- Without it: uses the `hash` fallback index (words + letters) at once.

### 5. Ask

```bash
pamyat search "متى اتفقنا على موعد السفر؟"
pamyat search "وعود أحمد" --chat "العمل" --limit 5
pamyat search "خطة التسويق" --mode semantic
pamyat search "تقرير المشروع" --since 2024-05-01 --until 2024-05-31
pamyat search "موعد السفر" --sender "أحمد"
pamyat search "التقرير" --json
```

`--since` and `--until` take `YYYY-MM-DD`, include both boundary days, and work with `--mode`, `--chat`, `--limit`, and `--json`. `--sender` takes the full name as search results show it, and works with all of these. The same date bounds work with `pamyat export`, for example `pamyat export --chat "Team" --since 2024-05-01 --until 2024-05-31 --format csv`.

### 6. See topics over time

```bash
pamyat topics
pamyat topics --chat "رحلة العمل" --gap 12
```

## MCP server for local agents

```bash
pip install "pamyat[mcp]"
pamyat mcp
```

`pamyat mcp` runs an MCP server over stdio that exposes Память's index to local agents (Claude Desktop, Cursor, Continue, and other MCP clients). It provides `search_chats`, `list_chats`, `get_chat_messages`, `get_message_context`, `summarize_chat`, `extract_commitments`, and `get_stats`.

Configure your client to run `pamyat mcp` (or `python -m pamyat.mcp_server`). See `docs/mcp.md` for the exact setup snippets.

## How it works

1. **Import** — messages are stored in a SQLite file (`~/.pamyat/pamyat.db` by default, or `--db`).
2. **Normalization** — Arabic spelling variants and diacritics are normalized before indexing, so "موعد" and "مَوعد" match.
3. **FTS5** — keyword search with BM25 ranking, with Arabic synonym and dialect expansion.
4. **Vectors** — optional semantic search through `sqlite-vec` or a portable fallback.
5. **Fusion** — hybrid search combines FTS5 and vectors with Reciprocal Rank Fusion (RRF).
6. **Summaries** — through a local Ollama instance, with fixed skimmable Arabic sections.

## Commands

| Command | Description |
|---|---|
| `pamyat import <file>` | Import a chat export |
| `pamyat search <query>` | Search messages |
| `pamyat topics` | Show topic bursts over time |
| `pamyat summarize <chat>` | Summarize a chat |
| `pamyat commitments <chat>` | Extract commitments |
| `pamyat export` | Export messages to CSV or JSON |
| `pamyat embed` | Build the semantic index |
| `pamyat chats` | List imported chats |
| `pamyat doctor` | Check the environment |
| `pamyat demo` | Run a demo with sample chats |
| `pamyat mcp` | Start an MCP server for local agents |
| `pamyat db-path` | Print the database path |

## Configuration

Environment variables:

| Variable | Default | Description |
|---|---|---|
| `PAMYAT_DB` | `~/.pamyat/pamyat.db` | Database location |
| `PAMYAT_OLLAMA_URL` | `http://127.0.0.1:11434` | Ollama URL |
| `PAMYAT_OLLAMA_MODEL` | `granite3.2:8b` | Ollama model |

## Troubleshooting

For install and first-run problems, see [Troubleshooting](docs/troubleshooting.md).

## FAQ

For common questions, see the [FAQ](docs/faq.md).

## Project layout

```
pamyat/
├── pyproject.toml
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── src/pamyat/
│   ├── cli.py              # Typer commands
│   ├── config.py           # Settings and localhost checks
│   ├── mcp_server.py       # MCP server for local agents
│   ├── models.py           # Message
│   ├── storage.py          # SQLite + sqlite-vec loading
│   ├── textnorm.py         # Shared Arabic normalization
│   ├── topics.py           # Local topic timeline and keywords
│   ├── data/               # Sample chats
│   ├── importers/
│   │   ├── base.py
│   │   ├── whatsapp.py
│   │   ├── telegram.py
│   │   ├── discord.py
│   │   └── signal.py
│   ├── index/
│   │   ├── schema.sql
│   │   ├── embedder.py
│   │   └── indexer.py
│   ├── search/
│   │   ├── fts.py
│   │   ├── vector.py
│   │   ├── hybrid.py
│   │   └── service.py
│   └── summarize/
│       └── ollama_client.py
├── tests/
└── docs/
```

## Roadmap

- [x] WhatsApp, Telegram, Discord, and Signal importers + FTS5 + hybrid search + RRF
- [x] Arabic summaries and commitment extraction through Ollama
- [x] `demo` and `doctor` commands and tests
- [x] Arabic dialect and spelling variants in keyword search
- [x] Search date filters and structured Arabic summary sections
- [x] Sender filter, CSV export, and export `--since`/`--until` date filters
- [x] MCP server to use Память from local agents
- [x] Topic timeline
- [ ] Arabic OCR for screenshots (optional)
- [ ] Tauri v2 desktop interface
- [ ] PyPI release

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md).
Look for open [good first issues](https://github.com/dide0x0/pamyat/labels/good%20first%20issue), or open a discussion with an idea for search, summaries, or a new importer.

Questions and ideas are welcome in [Discussions](https://github.com/dide0x0/pamyat/discussions).
For common questions, see the [FAQ](docs/faq.md).
For install and first-run problems, see [Troubleshooting](docs/troubleshooting.md).

## Contributors

Thanks to everyone who has contributed:

- [@kr1shhna](https://github.com/kr1shhna) — the `pamyat export` command
- [@k9ddo](https://github.com/k9ddo) — export `--output` and `--platform` options, the Discord and Signal importers, Arabic dialect search, and `search --since`/`--until` date filters
- [@iam-shivanshu](https://github.com/iam-shivanshu) — fixed-section Arabic summary prompt
- [@Song-d-s](https://github.com/Song-d-s) — importer edge-case tests
- [@Kartikey22196](https://github.com/Kartikey22196) — `search --sender` filter and SQL-side search filtering
- [@moaedsamer](https://github.com/moaedsamer) — CSV export for `pamyat export`
- [@maxlongartist](https://github.com/maxlongartist) — `--since`/`--until` date filters for `pamyat export`

## License

MIT — see [LICENSE](LICENSE).
