<div align="center">
  <img src="assets/banner.jpg" alt="FinalHalo Banner" width="100%" />
  <h1>FinalHalo</h1>
  <p><strong>A thin, KV-cache-first Go agent harness for long-running autonomous tasks.</strong></p>
  <p>English · <a href="README_zh.md">简体中文</a></p>
  <p>
    <a href="https://github.com/hadagaga/FinalHalo/actions/workflows/ci.yml"><img src="https://github.com/hadagaga/FinalHalo/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
    <a href="go.mod"><img src="https://img.shields.io/badge/Go-1.26%2B-00ADD8?logo=go&logoColor=white" alt="Go Version" /></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-22C55E.svg" alt="License: MIT" /></a>
    <a href="scripts/build.sh"><img src="https://img.shields.io/badge/Build-Zero%20CGO-6366F1.svg" alt="Zero CGO" /></a>
  </p>
</div>

> [!WARNING]
> **Security Notice** — FinalHalo is a minimal harness with **no built-in sandbox, command approval, or privilege isolation**. `bash` and `python3` execute model-generated code directly under the current process permissions. Run it only inside an isolated Docker container or VM, mount only required files, and never expose host credentials or the Docker socket.

<details>
<summary>Full legal &amp; authorization disclaimer</summary>
<p><strong>FinalHalo is designed for general-purpose software engineering, data processing, and authorized automation workflows.</strong> Only operate on systems, repositories, and environments you own or have explicit authorization to access, and comply with all applicable laws. Use FinalHalo at your own risk; to the fullest extent permitted by law, the authors and contributors accept no liability for any losses or legal consequences arising from use, misuse, or abuse of this project.</p>
</details>

---

## Why FinalHalo?

Most agent frameworks wrap models in heavy orchestration graphs, aggressively rewrite history, and lose control of cost on multi-hour runs. FinalHalo takes the opposite approach:

| Principle | How FinalHalo Does It |
| --- | --- |
| **Thin Harness** | Single static Go binary (zero CGO, pure-Go SQLite). Minimal prompt overhead—let the model drive tools directly without fighting rigid state machines. |
| **KV-Cache-First Context** | Capacity-driven `MicroCompact` + append-only `AutoCompact` archival. Folding is delayed until window pressure actually rises, keeping the prompt prefix stable for high KV cache hit rates while preserving on-demand history lookup. |
| **Deterministic Budget & Leases** | Root tasks are bounded strictly by **total tokens** and **wall-clock time** (no brittle request/tool-count caps). Async subagents run on isolated token/time leases, park cleanly in `budget_wait` when exhausted, and resume seamlessly upon renewal. |
| **Dual Entrypoints & Full Audit** | Built-in **Bubble Tea v2 TUI** (live budget/context meters, reasoning effort toggle, full context audit modal) plus a scriptable **`run --json`** CLI backed by SQLite persistence and structured JSONL audit logs. |

---

## Architecture

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': 'transparent', 'edgeLabelBackground': 'transparent', 'lineColor': '#64748B', 'fontFamily': 'ui-sans-serif, system-ui, -apple-system, sans-serif'}}}%%
flowchart TB
  subgraph Entry["ENTRYPOINTS"]
    direction LR
    TUI["Interactive TUI<br/>Bubble Tea v2"]:::entry
    CLI["Non-Interactive CLI<br/>finalhalo run --json"]:::entry
  end

  Loop["Agent Loop<br/>Thin Orchestration Core"]:::hub

  subgraph Core["RUNTIME CAPABILITIES"]
    direction LR
    Comp["Capacity-Only Compaction<br/>Prefix-Stable Micro + Auto"]:::core
    LLM["OpenAI-Compatible Client<br/>Streaming + Usage"]:::core
    Tools["Built-in Tools<br/>bash · python3 · files · history"]:::core
  end

  subgraph Budget["DETERMINISTIC BUDGET LEDGER"]
    direction LR
    Pool["Root Budget Pool<br/>Tokens + Wall-Clock"]:::budget
    Sub["Async Subagents<br/>Leases · budget_wait · Renewal"]:::budget
  end

  subgraph Storage["PERSISTENCE & AUDIT"]
    direction LR
    DB[("SQLite<br/>Pure Go")]:::store
    Log["JSONL Audit Log<br/>Auto-Redacted"]:::store
  end

  TUI --> Loop
  CLI --> Loop
  Loop <--> Comp
  Loop <--> LLM
  Loop --> Tools
  Loop <--> Pool
  Pool <-->|Grant · Renew · Result| Sub
  Loop <--> DB
  Loop --> Log

  classDef entry fill:#0F172A,stroke:#38BDF8,stroke-width:1.5px,color:#F8FAFC,rx:8,ry:8
  classDef hub fill:#1E1B4B,stroke:#818CF8,stroke-width:2px,color:#FFFFFF,rx:10,ry:10
  classDef core fill:#111827,stroke:#6366F1,stroke-width:1.5px,color:#E2E8F0,rx:8,ry:8
  classDef budget fill:#06281E,stroke:#10B981,stroke-width:1.5px,color:#D1FAE5,rx:8,ry:8
  classDef store fill:#1E293B,stroke:#94A3B8,stroke-width:1.5px,color:#F1F5F9,rx:8,ry:8

  style Entry fill:transparent,stroke:#38BDF8,stroke-width:1px,stroke-dasharray:4 4,color:#0284C7
  style Core fill:transparent,stroke:#6366F1,stroke-width:1px,stroke-dasharray:4 4,color:#4F46E5
  style Budget fill:transparent,stroke:#10B981,stroke-width:1px,stroke-dasharray:4 4,color:#059669
  style Storage fill:transparent,stroke:#94A3B8,stroke-width:1px,stroke-dasharray:4 4,color:#64748B
```

---

## Quick Start

**Prerequisites:** Go `1.26+`, Bash, and an OpenAI-compatible API endpoint. Run inside your isolated container or VM:

### 1. Build & Configure

```sh
./scripts/build.sh
./build/finalhalo --version
cp config.toml.example config.toml
```

Edit `[llm]` in `config.toml` (`base_url`, `model`) and export your API key:

```sh
export FINALHALO_API_KEY="sk-..."
```

Interactive startup currently requires the same FINALHALO_DB_KEY on every launch (32 random bytes encoded as 64 hex digits). Keep it separately. Losing it prevents recovery. First launch imports the specified TOML into ~/.finalhalo/finalhalo.db (override with FINALHALO_DB). Relative paths use the TOML directory. Environment overrides are temporary. Personal databases cannot be exported as plaintext. Only batch run uses the following file lookup order.

> Configuration lookup order: `-config` → `$FINALHALO_CONFIG` → `./config.toml` → `~/.finalhalo/config.toml`.
> Precedence: `FINALHALO_*` environment variables > `config.toml` > built-in defaults.

### 2. Run

```sh
# First interactive launch only
./build/finalhalo --config config.toml

# Subsequent interactive launches
./build/finalhalo

# Show full CLI usage manual
./build/finalhalo help
./build/finalhalo run --help

# Run a single non-interactive task
./build/finalhalo run "Summarize the project structure"

# Scriptable JSON pipeline (optionally override built-in prompts per run via --prompts)
./build/finalhalo run --json --config config.toml --prompts domain.toml < task.txt > result.json
```

See [cmd/finalhalo/README.md](cmd/finalhalo/README.md) for session resumption, CLI flags, and structured exit codes.

---

## Configuration & Project Layout

### Configuration Reference

See [`config.toml.example`](config.toml.example) for full inline comments.

| Section | Purpose | Key Settings / Env Vars |
| --- | --- | --- |
| `[llm]` | OpenAI-compatible endpoint | `base_url` (`FINALHALO_BASE_URL`), `api_key` (`FINALHALO_API_KEY`), `model` (`FINALHALO_MODEL`), `timeout` |
| `[context]` | Window & compaction | `context_window`, `max_output_tokens`, `keep_recent` |
| `[paths]` | Storage & resources | `data_dir` (`FINALHALO_DATA_DIR`), `db_file` (`FINALHALO_DB`), `memory_dir`, `tool_dir`, `skills_dir` |
| `[tools]` | Tool execution bounds | `max_tool_output`, `exec_timeout`, `max_read_lines` |
| `[subagent]` | Subagent concurrency | `max_concurrent` (`FINALHALO_MAX_SUBAGENTS`) |
| `[exploration]` | Root budget & leases | `root_tokens`, `root_seconds`, `parent_token_reserve`, `max_lease_seconds`, `default_lease_tokens`, `default_lease_seconds` |
| `[log]` | Structured audit logs | `level`, `file` (`FINALHALO_LOG_FILE`) |

> Note: `config.toml.example` defaults to `root_tokens = 100000000` and `root_seconds = 7200` for long-horizon runs. Lower them under `[exploration]` to match your cost and time limits.

### Project Directory Structure

```text
.
├── cmd/finalhalo/        # Entrypoint (interactive TUI, `run`, `serve`, and `skill` CLIs)
├── internal/
│   ├── agent/            # Core agent loop, bootstrap, history readback & summary handoff
│   ├── api/              # HTTP JSON API & SSE event stream server (`serve`)
│   ├── budget/           # Deterministic token/wall-clock pool & subagent leases
│   ├── compaction/       # Capacity-only MicroCompact & AutoCompact archival
│   ├── config/           # TOML + env config loader
│   ├── infra/            # Run lifecycle, safe-boundary pause/resume & audit engine
│   ├── llm/              # OpenAI-compatible streaming client & usage tracking
│   ├── logging/          # Structured JSONL audit logger with redaction
│   ├── prompt/           # Minimal system prompts & profiles
│   ├── skills/           # Local skill catalog loader & LLM router prompt builder
│   ├── store/            # Pure-Go SQLite session & message persistence
│   └── tools/            # Built-in tools (bash, python3, file I/O, subagent control)
├── tui/                  # Bubble Tea v2 terminal UI & context audit modal
├── scripts/build.sh      # Zero-CGO local & linux/amd64 build script
└── config.toml.example   # Example configuration template
```

---

## Development

```sh
go vet ./...
go test ./...
./scripts/build.sh linux   # Cross-compile static linux/amd64 binary
```

## License

Released under the [MIT License](LICENSE).
