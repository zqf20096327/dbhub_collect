# rano

<div align="center">
  <img src="rano_illustration.webp" alt="rano - network observer for AI CLI processes">
</div>

<div align="center">

[![Release](https://img.shields.io/github/v/release/Dicklesworthstone/rano?sort=semver)](https://github.com/Dicklesworthstone/rano/releases)

</div>

rano is a **network observer for AI CLI processes** that tracks observed sockets owned by Claude Code, Codex CLI, Gemini CLI, and their descendants—live in your terminal and durably in SQLite when logging is enabled.

This README describes the current `v0.2.2` release (and development source on `main`; see [GitHub Releases](https://github.com/Dicklesworthstone/rano/releases)). Independent verification and whole-project sustained resource qualification remain open; see [the dated reality check](docs/reality-check.md) for the original failures and proof requirements.

<div align="center">

### Quick Install

```bash
curl -fsSL https://raw.githubusercontent.com/Dicklesworthstone/rano/main/install.sh | bash
```

</div>

---

## TL;DR

**The Problem**: AI CLI tools spawn subprocesses and open sockets you can’t easily attribute back to a provider or process in real time.

**The Solution**: rano polls Linux `/proc` (or macOS libproc), maps sockets to PIDs, and prints observation events with provider tags while logging the observed history to SQLite. Connections that open and close between polls can be missed.

### Why Use rano?

| Feature | What It Does |
|---------|--------------|
| **Provider-aware** | Tags observed endpoint episodes as `anthropic`, `openai`, `google`, or `unknown`. |
| **Descendant-aware** | Follows child processes automatically. |
| **Live stats** | In-terminal summaries with top IPs/domains and provider totals. |
| **SQLite logging** | Queryable history with built-in aggregate views. |
| **Flexible output** | Pretty or JSON output + optional file logging. |

---

## Quick Example

```bash
# Observe default AI CLIs (claude/codex/gemini)
./rano

# Narrow to Codex + log JSON
rano --pattern codex --json --log-file /tmp/rano.log

# Run with per-run log files
rano --log-dir /tmp/rano-logs --log-format json

# Track a specific PID (no descendants)
rano --pid 1234 --no-descendants

# Emit a single poll and exit
rano --once

# View SQLite aggregates
sqlite3 observer.sqlite "select * from provider_counts;"
```

---

## Design Philosophy

1. **Explicit attribution**: preserve observed socket owners, monitored roots and provider-match origins; a shared owner does not prove who initiated a socket.
2. **Low overhead**: polling `/proc` (Linux) or libproc (macOS) avoids ptrace or intrusive hooks; workload measurements and their limits are documented below.
3. **Human-first output**: readable live output with clear provider tags and colors.
4. **Durable observed history**: enabled SQLite logging reports persistence and loss explicitly; polling can miss sockets between observations.

---

## How rano Compares

| Feature | rano | lsof + grep | ss/netstat | tcpdump/wireshark |
|---------|------|-------------|------------|-------------------|
| PID → socket mapping | ✅ Built-in | ✅ but manual | ⚠️ limited | ❌ not PID-aware |
| Provider attribution | ✅ tags | ❌ | ❌ | ❌ |
| Live stats | ✅ | ❌ | ⚠️ basic | ⚠️ manual |
| Durable history | ✅ SQLite | ❌ | ❌ | ✅ (pcap) |
| Low privileges | ✅ (PTR mode) | ✅ | ✅ | ❌ (often root) |

**When to use rano:** monitor AI CLI network behavior during dev or audits.

**When it might not fit:** you need full packet capture, payload inspection, or decrypted TLS analysis.

---

## Installation

### Quick Install (Recommended)

```bash
curl -fsSL https://raw.githubusercontent.com/Dicklesworthstone/rano/main/install.sh | bash
```

**With options:**

```bash
# Specific version
curl -fsSL https://raw.githubusercontent.com/Dicklesworthstone/rano/main/install.sh | bash -s -- --version v0.1.0

# System-wide (requires sudo)
curl -fsSL https://raw.githubusercontent.com/Dicklesworthstone/rano/main/install.sh | sudo bash -s

[...截断...]

 -- --system

# Auto-update PATH in shell rc files
curl -fsSL https://raw.githubusercontent.com/Dicklesworthstone/rano/main/install.sh | bash -s -- --easy-mode

# Build the exact release tag from source
bash install.sh --from-source --version v0.2.0 --verify

# Explicit development source ref; resolved commit and binary checksum are reported
bash install.sh --from-source --ref main --verify
```

An unresolved latest release or failed archive download exits unsuccessfully; the installer never invents a prerelease version or silently substitutes a different source HEAD. `--from-source --version` selects that exact tag, while `--ref` explicitly selects a source branch, full ref (such as `refs/tags/v0.2.0`) or commit and cannot combine with `--version`. A bare non-commit name denotes a branch. Source builds use Cargo's emitted executable path, including redirected `CARGO_TARGET_DIR` and target triples. They require Git, Cargo and Python 3 for artifact metadata parsing.

Archive installation requires a valid SHA256 using `sha256sum` or stock macOS `shasum`, a supported regular-file archive layout and a binary whose reported version matches the selected release. `--artifact-url`, `--checksum` and `--checksum-url` support explicit archives and checksum sidecars. Candidates are verified before installation, and verification failures return nonzero; prior destination bytes and temporary/source files are retained for recovery. `--quiet` suppresses ordinary output, and startup files are changed only with explicit `--easy-mode`. The updater completes its installer download before execution and passes custom OWNER/REPO and literal arguments to the installer process.

Both archive and source installs stage the executable beside the destination,
verify the staged bytes and version, and run the requested self-test before an
atomic rename activates it. A failed copy, failed verification, or interruption
before activation leaves the installed executable untouched. A previous
executable is copied into retained recovery files before replacement, and failed
staging files are also retained. Readers of the installed path see a complete
old or new executable throughout activation.

### Platform support

Native monitoring has two backends with the same events and output:

- **Linux** reads `/proc`: process records, each target thread's `/proc/<pid>/task/<tid>/fd` socket links and the `/proc/net/{tcp,tcp6,udp,udp6}` tables.
- **macOS** (since 0.2.1) reads the whole process table with `sysctl(KERN_PROC_ALL)` and arguments with `KERN_PROCARGS2`. For each target it lists socket descriptors with `proc_pidinfo(PROC_PIDLISTFDS)` and reads each socket's TCP/UDP endpoints and state with `proc_pidfdinfo(PROC_PIDFDSOCKETINFO)`.

The monitor checks its backend before starting capture or creating SQLite/file output, and refuses with an actionable error (`backend_unavailable` in JSON diagnostics) if the check fails:

- **Linux:** readable self process identity, descriptors, network namespace and the selected TCP/UDP tables. IPv4-only kernels may omit `tcp6`/`udp6`; missing IPv4 tables, unreadable tables and invalid headers still fail explicitly. Socket-table headers are checked on every poll so a failed read cannot masquerade as all sockets closing.
- **macOS:** its own process record, plus a loopback UDP probe socket (connected, never sent on) that must decode with the expected addresses, ports and protocol. A future kernel with a different socket record layout therefore fails closed instead of reporting zero sockets.

Target-specific visibility failures during monitoring remain explicit observation errors and may coexist with valid observations of other targets. On macOS, an unprivileged observer cannot list the descriptors of other users' processes (root daemons, for example). Each such target is reported as an observation error, like an unreadable `/proc/<pid>/fd` on Linux.

To observe a Linux process inside a container or network sandbox, use a PID
visible in 