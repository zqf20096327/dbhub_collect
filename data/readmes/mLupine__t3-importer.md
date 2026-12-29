<img src="assets/icon.svg" width="64" height="64" alt="">

# t3-importer

Full-fidelity, strictly idempotent Rust CLI for importing existing **Claude Code**, **Codex**, **OpenCode**, **Antigravity**, and **Grok Build** sessions into [T3 Code](https://t3.codes).

> **Unofficial community tool:** `t3-importer` is an independent open-source utility and is not affiliated with or endorsed by T3 Code. It writes directly to T3 Code's local `userdata/statev2.sqlite` database and is tested against **schema migrations `163`–`188`** (minimum `163`, latest tested `188`). By default, `apply` refuses to write to newer untested schema versions unless `--allow-untested-schema` is explicitly passed. Always take a `--backup ~/.t3/backups` before bulk imports.

## Supported platforms

- **macOS** (primary target; verified locally against live `t3 serve` + WebSocket subscriptions, and covered by `.github/workflows/ci.yml`)
- **Linux** (portable Rust + bundled SQLite 3.55.0 + FTS5; covered by `.github/workflows/ci.yml`)
- **Windows** (untested experimental verbatim-path and `.exe`/`.cmd` lookup support)

## What it imports

| Category | Source (Claude Code) | Source (Codex) | Source (OpenCode) | Source (Antigravity) | Source (Grok Build) | Target (T3 Code) |
|---|---|---|---|---|---|---|
| Projects & worktrees | `cwd`, `.git` worktree detection | `threads.cwd` / `session_meta.cwd`, `.git` worktree detection | `project.worktree` + `session_v2.directory` / `session.directory` secondary worktrees | `conversation_summaries.db` `workspace_uris` + `conversations/<id>.meta` `cwd` + `cache/conversation_metadata.json` + `.git` worktree detection | `summary.json` `info.cwd` / `git_root_dir` + percent-decoded project slug + `.git` worktree detection | `projection_projects` (matched by canonical `workspace_root` first) + `project.created` event |
| Threads & metadata | `sessionId`, `custom-title`, `ai-title`, `gitBranch`, `permissionMode`, `mode`, `pr-link` | Both rotated SQLite threads (`state_*.sqlite` + `thread_history_*.sqlite`) and `.jsonl` rollouts (`sessions/` + `archived_sessions/`), `name` / `title`, `git_branch`, `approval_policy` + `sandbox_policy`, PR URLs | `opencode.db` v2 (`session_v2` + `session_message` + `session_part` & inline `content[]`), v1 (`session` + `message` + `part` + `todo`), legacy `storage/` JSON, and `opencode session export` JSON (`<providerID>/<modelID>`, `variant`, `agent` / `plan`, `permission`, `revert`, `time_archived` -> `archivedAt`, self-contained forked session history) | Multi-root `~/.gemini/{antigravity-cli,antigravity,antigravity-ide,jetski}` (deduped by physical `brain/<id>` transcript), `annotations/<id>.pbtxt`, `conversation_summaries.db`, `cache/conversation_metadata.json` (`Archived` -> `archivedAt`), `thought_level` model option normalization, PR URLs | `~/.grok/sessions/<encoded-cwd>/<session-id>/` (`summary.json` `generated_title`/`session_summary`, `head_branch`, `current_model_id` + `reasoningEffort` normalization, `current_mode_update` plan mode, `usage.json` cost) | `orchestration_v2_projection_threads` + `thread.created` event |
| Native resume binding | Claude session UUID + weak turn UUID | Codex thread UUID + strong native `turn_id` (`driver = "codex"`) | OpenCode `ses_*` ID + weak turn `msg_*` ID (`driver = "opencode"`) | Antigravity conversation UUID + weak step key (`driver = "antigravity"`) | Grok Build session UUIDv7 + weak turn key (`driver = "grok"`) | `orchestration_v2_projection_provider_{sessions,threads,turns}` + `provider_session_bindings` + `run_attempts.nativeThreadId` |
| Full timeline | DAG active-chain walk (`uuid`/`parentUuid` + `logicalParentUuid` across `compact_boundary`), thinking, Bash, Edit/Write/MultiEdit unified diffs, Read/Glob/Grep/MCP tools, TodoWrite, ExitPlanMode, AskUserQuestion, compaction, errors, queued prompts, notices | `thread_items` + `item_completed` + classic CLI `response_item` (`commandExecution` / `exec_command`, `fileChange` / `apply_patch`, `mcpToolCall`, `webSearch`, `reasoning`, `plan`, `update_plan`, `request_user_input`, `contextCompaction`, review mode notices, `thread_rolled_back`, token usage) | `shell` / `bash` (+ contained `shell/<proj>/sh_*.out` logs), `edit` / `write` / `patch` unified diffs, `reasoning`, `todowrite` / `todo`, `question`, `websearch` / `webfetch`, `execute` Code Mode / `read` / `grep` / `glob` / `skill` (+ contained `tool-output/tool_*`), mid-loop steering user messages, `compaction`, turn errors, token & cost usage | `transcript_full.jsonl` (+ live tail merge with compact `transcript.jsonl`), sorted by `step_index`, thinking, `run_command` (+ contained `.system_generated/{steps,tasks}` 256 KB spillover hydration), `edit_file` / `write_file` / `replace_file_content` / `write_to_file` unified diffs, `update_steps` / `task_boundary`, `exit_plan_mode`, `ask_question`, `search_web`, `call_mcp_tool` / `mcp_*`, `CHECKPOINT` compaction, `ERROR_MESSAGE`, token usage | ACP `updates.jsonl` (`user_message_chunk`, `interjection` steering, `rewind_marker` truncation, coalesced `agent_thought_chunk` / `agent_message_chunk`, `run_terminal_command` + `task_completed` + contained `terminal/<id>.log`, `search_replace` / `write` unified diffs, `todo_write` / `plan`, `exit_plan_mode` + `plan.md`, `web_fetch` / `Web search`, `use_tool` MCP, `auto_compact_completed`, `session_recap`, `turn_completed` usage & errors) | `orchestration_v2_projection_{runs,run_attempts,nodes,messages,turn_items,plans}` + `turn_item_positions` + FTS5 (`search_text` + `cjk_bigrams`) |
| Subagents | `<session>/subagents/**/agent-*.jsonl` + `.meta.json` (including nested workflow subagents) | `thread_spawn_edges` + `collabAgentToolCall` / `subAgentActivity` / `spawn_agent` child rollouts (stripping forked `inherited_user_message` parent history) | `session_v2.parent_id` / `session.parent_id` + `subagent` / `task` `metadata.sessionID` child sessions | `invoke_subagent` + `conversation_summaries.parent_conversation_id` / `conversation_parents` / Step-0 `SYSTEM_MESSAGE` child conversations | `subagent_spawned` / `subagent_finished` + `subagents/<child_id>/{meta,output}.json` + child `summary.json` `parent_session_id` | `orchestration_v2_projection_subagents` + recursively imported child thread (`lineage.relationshipToParent = "subagent"`) |
| Images & documents | Inline base64/text/URL `image` and `document` blocks in user turns and `tool_result`s | Inline `data:image/...;base64,...` and contained `~/.codex/attachments` `localImage` / `imageView` blocks | Inline base64 `user.files[*]` and `data:...;base64,...` tool `file` outputs (never reading arbitrary `file://` URIs) | Strictly contained `USER_INPUT` & tool `media[]` files under `<appDataDir>/{brain,media_cas}` (rejecting symlinks & outside host paths) | Inline base64 `image` content blocks in user turns and tool outputs | Content-addressed atomic writes in `~/.t3/userdata/attachments/` (without duplicating multi-MB base64 inside `turn_items`) + inline `t3-context://v1/image/...` records |
| Sidecar artifacts, memories & goals | Strictly contained, non-symlink files under `/tmp/claude*` scratchpads, `~/.claude/plans/`, `<session>/tool-results/`, `<session>/workflows/`, `~/.claude/file-history/<session>/`, `<project>/memory/` | `memories_*.sqlite` (`stage1_outputs` rollout summaries & raw memories) + `~/.codex/memories/rollout_summaries/`, `goals_*.sqlite` (`thread_goals`), and contained `~/.codex/attachments/` files | Contained `~/.local/share/opencode/tool-output/tool_*` outputs and `~/.opencode/plan/*.md` plan files | Top-level non-symlink `brain/<id>/*.md` artifacts only (strictly excluding `scratch/` and auth tokens) | Strictly contained `<session>/{plan.md,plan.json,compaction/*.md,goal/*.md}` (never `auth.json`, `agent_id`, or `*.lock`) | Atomic content-hashed mirror under `~/.t3/imported/<source>/<session-id>/` (on-disk memory files linked in place) + one trailing `system_notice` listing all files |
| Per-project settings | `~/.claude.json`, `<project>/.mcp.json`, `<project>/.claude/settings{,.local}.json` | `~/.codex/config.toml` (`model`, `reasoningEffort`, `serviceTier`, `mcp_servers`, project `trust_level`) + `<project>/.codex/config.toml` | `~/.config/opencode/opencode.json{,c}` (`model`, `permission`, `mcp` local/remote) + `<project>/opencode.json{,c}` | User-owned `~/.gemini/config/mcp_config.json`, `~/.gemini/settings.json`, and `<appDataDir>/settings.json` (`agentMode` + `trustedWorkspaces`, never repo-interior `.agents/`) | User-owned `~/.grok/config.toml` (`models`, `ui`, `mcp_servers`) + `~/.grok/trusted_folders.toml` (never repo-interior `.grok/`) | Non-destructive merge into `~/.t3/userdata/settings.json` `projectSettingsOverrides[project_id]` (respects user deletions on re-import) |

## Safety, security & idempotency guarantees

- **No separate thread ledger DB:** All importer-owned rows carry the `t3-importer:v1:` prefix, so thread ownership is derived directly from `statev2.sqlite`.
- **Five explicit thread states + external mirror dedup:** `Absent`, `Imported`, `Continued` (sealed — zero writes once T3 Code appends its own runs), `T3Owned` (deduped across the union of `provider_threads` and `run_attempts` across all provider instances), and `Deleted` (tombstones are never resurrected). Flattened Claude mirrors created by Codex Desktop (`external_agent_session_imports.json` / `external-import-turn-*`) and unmatched T3-originated sessions (`entrypoint=t3-code` / `originator="T3 Code"`) are automatically skipped by default.
- **Strict file & config trust boundaries:**
  - Claude `<persisted-output>` hydration is restricted to non-symlink regular files canonicalizing inside that session's own `tool-results/` directory and capped at 256 KB on read; Codex `localImage` / `imageView` hydration is restricted to non-symlink regular files inside `~/.codex/attachments/`; OpenCode externalized tool/shell output hydration is restricted to non-symlink regular files inside `~/.local/share/opencode/{tool-output,shell}/` (256 KB cap), and OpenCode attachments decode only inline base64 payloads rather than external `file://` URIs; Antigravity spillover hydration is restricted to non-symlink regular files inside `<brain>/<id>/.system_generated/{steps,tasks}/` (256 KB cap), Antigravity media is restricted to `<appDataDir>/{brain,media_cas}/`, and `brain/<id>/scratch/` is never imported.
  - Sidecar artifact paths reject relative paths, `..` traversal, symlinks, repo-interior files, and cross-UID `/tmp` files.
  - Servers from checked-in `<project>/.mcp.json`, `<project>/.codex/config.toml`, or `<project>/opencode.json{,c}` are imported with **`enabled: false`** (unless `.mcp.json` was explicitly approved in user-owned `~/.claude.json`).
  - Project-interior `<project>/.claude/settings{,.local}.json`, `<project>/.codex/config.toml`, and `<project>/opencode.json{,c}` can never elevate a project above `approval-required` (and Codex projects only receive elevated default runtime modes when explicitly marked `trust_level = "trusted"` in user-owned `~/.codex/config.toml`).
- **Online-safe by default:** `apply` automatically detects whether T3 Code is running (`userdata/server-owner.sqlite`). When T3 Code is live, it runs in **online mode** — diffing rows on a lock-free WAL snapshot outside `BEGIN IMMEDIATE` (taking **0 ms** write lock on no-change re-runs), committing both writes and stale-row prunes in short bounded chunks (~80 ops / ~1 MB per chunk with `SQLITE_BUSY` retries and `PRAGMA wal_autocheckpoint = 0` so T3's 5 s `busy_timeout` is never starved), re-verifying schema migration ID + ownership/deleted/continued/active-run guards inside every transaction, creating new on-disk projects via `t3 project add`, publishing created/updated threads through the live T3 server (`t3 thread configure`) so connected sidebars show them immediately, and writing post-notify `thread.created` refresh anchors for mutated top-level and child subagent threads so reconnecting/reopening an open thread tab loads the fresh snapshot (provided no subsequent live event on that thread advanced the open tab's cursor past the anchor; closing/reopening without a stale cursor always loads the full snapshot). Pass `--offline-only` to require the exclusive `server-owner.sqlite` lock.
- **Private WAL-safe backups (`0700` / `0600`):** `--backup <dir>` rejects symlinked backup directories, creates `0700` directories and `0600` database files, pins a read-only WAL snapshot, and copies `statev2.sqlite` + `-wal` via `/bin/cp -c` on macOS (instant copy-on-write clone on APFS; full copy on non-APFS volumes) or `cp --reflink=always` on Linux — falling back to a snapshot-pinned SQLite online backup when CoW clone is unavailable — and verifies the backup opens cleanly.
- **Zero-mutation re-runs & incremental sync:** Every SQLite upsert uses `ON CONFLICT DO UPDATE` with payload-change guards (never `INSERT OR REPLACE`, preserving rowids for FTS5 and count triggers). Re-running on an unchanged session performs 0 writes; re-running after new Claude turns appends only the delta while preserving user-renamed titles, model changes, PR links, pins, and settled state.

## Install

### Cargo (recommended)

Install from [crates.io](https://crates.io/crates/t3-importer) (requires Rust 1.89+):

```bash
cargo install t3-importer
```

Or install the pre-built GitHub Release binary without compiling via [`cargo-binstall`](https://github.com/cargo-bins/cargo-binstall):

```bash
cargo binstall t3-importer
```

### Manual install from GitHub Releases (pre-built signed binaries)

Pre-built tarballs for `aarch64-apple-darwin`, `x86_64-apple-darwin`, `x86_64-unknown-linux-gnu`, and `aarch64-unknown-linux-gnu` are published on [GitHub Releases](https://github.com/mLupine/t3-importer/releases) with `SHA256SUMS.txt`, keyless Sigstore Cosign bundles (`.sigstore.json`), and GitHub SLSA build provenance attestations:

```bash
# Example: macOS Apple Silicon (replace v0.1.0 with the latest release tag)
TAG="v0.1.0"
ASSET="t3-importer-${TAG}-aarch64-apple-darwin.tar.gz"
curl -fsSLO "https://github.com/mLupine/t3-importer/releases/download/${TAG}/${ASSET}"
curl -fsSLO "https://github.com/mLupine/t3-importer/releases/download/${TAG}/${ASSET}.sigstore.json"
curl -fsSLO "https://github.com/mLupine/t3-importer/releases/download/${TAG}/SHA256SUMS.txt"

# Verify SHA-256 checksum, GitHub SLSA attestation, and/or Sigstore Cosign signature
shasum -a 256 --ignore-missing -c SHA256SUMS.txt
gh attestation verify "${ASSET}" --repo mLupine/t3-importer
cosign verify-blob --bundle "${ASSET}.sigstore.json" \
  --certificate-identity-regexp "^https://github.com/mLupine/t3-importer/.github/workflows/release.yml@" \
  --certificate-oidc-issuer "https://token.actions.githubusercontent.com" \
  "${ASSET}"

tar -xzf "${ASSET}"
install -m 0755 t3-importer /usr/local/bin/t3-importer
```

### From source

```bash
cargo build --release
```

## Usage

```bash
# 1. Discover and classify sessions (read-only, safe while T3 is open)
t3-importer scan                     # Claude Code (default)
t3-importer scan --source codex      # Codex (SQLite history + rollout JSONLs)
t3-importer scan --source opencode   # OpenCode (opencode.db v2/v1 + storage JSON)
t3-importer scan --source antigravity # Antigravity (~/.gemini/{antigravity-cli,antigravity,antigravity-ide,jetski})
t3-importer scan --source grok-build # Grok Build (~/.grok/sessions)
t3-importer scan --source all        # All 5 sources (Claude Code, Codex, OpenCode, Antigravity, Grok Build)

# 2. Preview exact import / update actions (read-only)
t3-importer plan --all
t3-importer plan --source codex --all
t3-importer plan --source opencode --all
t3-importer plan --source all --all

# 3. Simulate full row-level diff without mutating any files or database (read-only)
t3-importer apply --source all --all --dry-run

# 4. Apply directly while T3 Code is running (with a private WAL-safe backup in ~/.t3/backups)
t3-importer apply --source all --all --backup ~/.t3/backups

# Or require T3 Code to be closed (exclusive lock mode)
t3-importer apply --source codex --all --offline-only

# Import or update one specific session (or an explicit transcript / rollout file)
t3-importer apply --source codex --session <thread-uuid>
t3-importer apply --file /path/to/rollout-2026-12-27-uuid.jsonl

# 5. Verify counts, positions, FTS5, events, referential integrity, and attachments (read-only)
t3-importer verify
```

### Environment variables & schema flags

| Variable / Flag | Purpose |
|---|---|
| `--source <claude\|codex\|opencode\|antigravity\|grok-build\|all>` | Source agent(s) to scan, plan, or import (default: `claude`; `--file` auto-detects Codex rollouts, OpenCode JSON exports, Antigravity transcripts, and Grok Build `updates.jsonl`) |
| `T3CODE_HOME` / `--t3-home <DIR>` | Override T3 Code data root (default: `~/.t3`) |
| `CLAUDE_CONFIG_DIR` / `--claude-home <DIR>` | Override Claude Code config root (default: `~/.claude`) |
| `CODEX_HOME` / `--codex-home <DIR>` | Override Codex data/config root (default: `~/.codex`) |
| `OPENCODE_DATA_DIR` / `--opencode-home <DIR>` | Override OpenCode data root (default: `$XDG_DATA_HOME/opencode` or `~/.local/share/opencode`) |
| `GEMINI_HOME` / `ANTIGRAVITY_APP_DATA_DIR` / `--antigravity-home <DIR>` | Override Antigravity base directory or direct app-data root (default: `~/.gemini`) |
| `GROK_HOME` / `--grok-home <DIR>` | Override Grok Build home directory (default: `~/.grok`) |
| `--include-external-mirrors` | Also import flattened Claude mirrors imported by Codex Desktop (`external_agent_session_imports.json`) |
| `--include-t3-originated` | Also import unmatched sessions originally spawned by T3 Code |
| `T3_BIN` | Override path to `t3` CLI binary used for online live notifications |
| `--strict-schema` | Refuse `apply` unless `statev2.sqlite` is at the exact latest tested migration (`188`) |
| `--allow-untested-schema` | Allow `apply` to write when `statev2.sqlite` has migrated past `188` |

### Restoring from a `--backup` snapshot

1. Quit T3 Code completely so `userdata/server-owner.sqlite` is unlocked.
2. Replace `~/.t3/userdata/statev2.sqlite` (and remove any stale `-wal` / `-shm` files before copying the backup's `-wal` if present):
   ```bash
   BACKUP_RUN_DIR="$HOME/.t3/backups/statev2-backup-<timestamp>-<id>"
   rm -f "$HOME/.t3/userdata/statev2.sqlite-wal" "$HOME/.t3/userdata/statev2.sqlite-shm"
   cp -p "$BACKUP_RUN_DIR/statev2.sqlite" "$HOME/.t3/userdata/statev2.sqlite"
   if [[ -f "$BACKUP_RUN_DIR/statev2.sqlite-wal" ]]; then
     cp -p "$BACKUP_RUN_DIR/statev2.sqlite-wal" "$HOME/.t3/userdata/statev2.sqlite-wal"
   fi
   ```
3. Relaunch T3 Code. (Optional sidecar copies live under `~/.t3/imported/` and can be removed independently if desired.)

## Testing & real-server verification

```bash
# Runs all unit & integration tests (works out-of-the-box without T3 installed via tests/fixtures/minimal_t3_schema_v188.sql,
# and automatically runs live `t3 serve` + WebSocket verification when `t3` and `node` are available)
cargo test
```

```bash
# End-to-end live server harness against isolated temp directories
./scripts/verify-with-t3.sh --session <session-uuid>
```

## License

[MIT](LICENSE)
