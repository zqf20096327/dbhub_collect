<div align="center">

<img src="assets/logo.svg" alt="Antigravity SSD Shield Logo" width="88" height="88" />

# Antigravity SSD Shield

**Cross-platform SSD write-amplification shield, 32 KiB SQLite WAL auditor, and native Antigravity plugin for [google-antigravity/antigravity-cli#1641](https://github.com/google-antigravity/antigravity-cli/issues/1641) and [#1486](https://github.com/google-antigravity/antigravity-cli/issues/1486).**

**English** | [Русский](docs/i18n/README.ru.md) | [中文](docs/i18n/README.zh.md) | [Español](docs/i18n/README.es.md) | [Deutsch](docs/i18n/README.de.md) | [日本語](docs/i18n/README.ja.md)

[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-0EA5E9?style=flat-square)](#manual-install)
[![Python](https://img.shields.io/badge/python-3.10%2B%20(0%20deps)-10B981?style=flat-square)](#manual-install)
[![License](https://img.shields.io/badge/license-MIT-64748B?style=flat-square)](LICENSE)
[![AI Agent Ready](https://img.shields.io/badge/AI%20Agent-LLMS.txt%20%7C%20AGENTS.md%20%7C%20SKILL.md-22D3EE?style=flat-square)](#install-via-ai-agent)

<br />

<img src="assets/hero-banner.png" alt="Antigravity SSD Shield Hero Banner" width="100%" />

</div>

---

## Install via AI Agent

Drop this URL into **Antigravity**, **Claude Code**, **Codex**, **Cursor**, or **Gemini CLI**:

```text
Install https://github.com/MakeHorizont/antigravity-ssd-shield and audit my Antigravity SSD wear.
```

The repository ships with [`LLMS.txt`](LLMS.txt), [`AGENTS.md`](AGENTS.md), [`plugin.json`](plugin.json), and [`skills/antigravity-ssd-shield/SKILL.md`](skills/antigravity-ssd-shield/SKILL.md) so any coding agent installs, audits, and configures OS-optimal offloading automatically.

---

## Manual Install

Requires **Python 3.10+** (standard library only, **zero third-party dependencies**).

### Linux & macOS (1-Command)
```sh
curl -fsSL https://raw.githubusercontent.com/MakeHorizont/antigravity-ssd-shield/main/install.sh | sh
```

### Windows (PowerShell 1-Command)
```powershell
irm https://raw.githubusercontent.com/MakeHorizont/antigravity-ssd-shield/main/install.ps1 | iex
```

### Clone or `pipx` / `uv`
```bash
git clone --depth 1 https://github.com/MakeHorizont/antigravity-ssd-shield.git ~/.gemini/config/plugins/antigravity-ssd-shield
python3 ~/.gemini/config/plugins/antigravity-ssd-shield/ssd_shield.py install
python3 ~/.gemini/config/plugins/antigravity-ssd-shield/ssd_shield.py audit
```

<div align="center">
  <img src="assets/cli-install-demo.gif" alt="CLI & AI Agent Install Demo" width="92%" />
</div>

---

## Why Antigravity Wears Out SSDs (5 Reverse-Engineered Engines)

Cleanroom static analysis of `language_server` (`2.40.0`, `253,227` Go functions) and live SQLite WAL frame forensics revealed **five compounding disk-write engines** (see [`docs/ROOT_CAUSE_AND_UPSTREAM_FIX.md`](docs/ROOT_CAUSE_AND_UPSTREAM_FIX.md) and cleanroom Go patch [`upstream_fix/task_log_append.go`](upstream_fix/task_log_append.go)):

<div align="center">
  <img src="assets/architecture-5-engines.png" alt="5 Write-Amplification Engines Architecture" width="100%" />
</div>

| # | Engine in `language_server` | Physical Write Amplification | How SSD Shield Mitigates It |
| :-: | :--- | :--- | :--- |
| **1** | `commandOutputStreamer` (`150 ms` / `6.67 Hz`) -> `dbtrajectory.SetStep` (`32 KiB` SQLite pages + `synchronous=FULL` + 2 indexes rewritten on ~93% of commits) | `~149 KiB` + hardware `fsync` per commit; hundreds of GB on `\r` spinners | Standalone `\r` spinner coalescing + `64 KiB` pipe cap + offline `WAL TRUNCATE` & drive offload |
| **2** | `jetbox_summaries_store.runWatcher` (`fsnotify` on `conversations/`) -> re-reads `.db`/`.db-wal` -> `conversations_fts` (`prefix='1 2 3'`) + `agyhub_summaries_proto.pb` | Multi-GB reads & continuous FTS5 segment-merge writes | Relocate `~/.gemini/antigravity` onto high-endurance / secondary storage (`relocate`) |
| **3** | `transcriptLogDecorator.SetStep` -> `TranscriptAppender.Rewrite` | Full `O_TRUNC` rewrite of multi-MB `transcript*.jsonl` + `100 KiB` chunks | Pipe cap bounds step payload growth; stale `brain/` sessions archived to CRC-verified `.zip` |
| **4** | `waitInBackground.func1` (`1 Hz`) -> `taskImpl.LogProgress` (`O_TRUNC` rewrite from byte 0) + silent `O_TRUNC` fallback in `fs.Path.AppendFile` on `BattleModeFS`/`FSWithLogging` | Quadratic `O(N^2)`: **287 GB in 3.5h** for a 25 MB log | `64 KiB` pipe cap triggers `memequal` early return -> **0 B/s** `task-*.log` rewrites; 100% output goes via `O_APPEND` to RAM/offload |
| **5** | 6x output fan-out (`task.log`, `steps/output.txt`, SQLite, transcripts, chunks, FTS5) + `1 MiB+` `gen_metadata` + `<15%` free-space FTL GC | Multiplies total NAND writes by an extra `3x-5x` | `audit` flags low free space (`<15%`); `optimize` & `relocate` reclaim GBs safely |

<div align="center">
  <img src="assets/write-amplification-demo.gif" alt="Quadratic O(N^2) vs Shielded 0 B/s Write Amplification Demo" width="92%" />
</div>

---

## Cross-Platform Offload Strategies

| OS | Live `O_APPEND` Stream Offload | Full Data Dir Offload (`~/.gemini/antigravity`) |
| :--- | :--- | :--- |
| **Linux** | Automatic `tmpfs` RAM (`$XDG_RUNTIME_DIR` or `/dev/shm`) -> **0 SSD bytes** | `python3 ssd_shield.py relocate --target /mnt/data/antigravity --wait-close` (POSIX symlink) |
| **macOS** | Unprivileged RAMDisk (`python3 ssd_shield.py ramdisk --mount --size-mb 512`, zero `sudo`) | `python3 ssd_shield.py relocate --target /Volumes/External/antigravity --wait-close` (POSIX symlink) |
| **Windows** | Secondary / Enterprise SSD (`python ssd_shield.py install --stream-dir "<DRIVE>:/AntigravityData/streams"`) | `python ssd_shield.py relocate --target "<DRIVE>:\AntigravityData\antigravity" --wait-close` (zero-admin NTFS Junction `mklink /J`) |

---

## CLI Reference

Every command supports `--json` (for AI agents) and `--lang en|ru|zh|es|de|ja`:

```bash
agy-ssd-shield audit [--json] [--lang ru]
agy-ssd-shield install [--stream-dir DIR] [--archive-dir DIR] [--mode auto|always]
agy-ssd-shield status [--json]
agy-ssd-shield ramdisk --mount --size-mb 512      # Linux tmpfs / macOS RAMDisk
agy-ssd-shield optimize --older-than-days 14      # Offline WAL TRUNCATE + CRC-verified .zip archive
agy-ssd-shield relocate --target <DIR> --wait-close
agy-ssd-shield uninstall
```

## Safety & Verification

- Never patches or modifies proprietary `language_server` / `agy` binaries.
- Never touches open SQLite `.db` / `.db-wal` files while `language_server` or `agy` is running.
- Never deletes historical `brain/` sessions without writing and CRC-verifying (`testzip()`) a `.zip` archive first.
- Preserves `# orig: <command>` on rewritten `CommandLine` so downstream security hooks remain 100% effective.
- Run tests: `python -m unittest discover -s tests -v`.
