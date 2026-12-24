# sqlite2shell

**CVE-2026-154740** is an FTS5 prefix-merge heap overflow in SQLite
(affecting SQLite through 3.55.0).  This repository contains minimal,
reproducible proof-of-concept (PoC) exploit material that turns that overflow
into shell execution against unmodified SQLite command-line shells.

> **Scope:** this is proof-of-concept vulnerability research material, not a
> remote or unauthenticated exploit.  The payloads depend on the specific
> conditions described below (notably disabled ASLR and a pseudo-terminal).
> Run them only on isolated test machines or VMs.

![demo](stock-sys/demo.gif)

## What the PoC does

1. A malicious SQLite database contains a corrupt FTS5 prefix doclist.
2. A normal-looking `SELECT ... WHERE ft MATCH ...` query makes
   `fts5MergePrefixLists()` write 52 bytes (60 bytes on macOS) past a
   16384-byte merge output buffer.
3. On Linux, the overflow corrupts an adjacent glibc heap chunk and drives
   tcache poisoning.  Crafted SQL then makes SQLite release a forged `Mem`
   object whose destructor calls `system("/bin/sh")`.
4. On macOS, the overflow corrupts an adjacent libmalloc class-16384
   `Fts5ExprNode`.  The forged node eventually calls a code gadget that runs
   `system("/bin/sh")`.

In all three cases the SQLite binary and SQLite source are unmodified; the
payload lives in the malicious database and the query.

## Important caveat: PIE and ASLR (read this first)

The PoC embeds fixed memory addresses, so it needs address randomization to
be disabled:

- **PIE (Position Independent Executable):** a binary compiled to be loaded
  at a random base address instead of a fixed one.  Modern Linux and macOS
  binaries are PIE by default.
- **ASLR (Address Space Layout Randomization):** the operating-system
  mitigation that randomizes where executables, libraries, heap, and stack
  are mapped on every run.

Because the exploit payloads contain hard-coded addresses for code gadgets,
heap chunks, and function pointers, they **do not work as-is with ASLR
enabled**.  Each target handles this differently:

| Target | PIE / ASLR handling |
|---|---|
| `cli-main/final/` | SQLite 3.53.0 is built from the unmodified sources as a **non-PIE** executable (`-fno-pie -no-pie`), and ASLR is disabled with `setarch -R`. |
| `stock-sys/` | The system `/usr/bin/sqlite3` 3.54.1 is PIE and is **not** rebuilt.  `setarch -R` fixes the PIE load base at `0xaaaaaaaa0000`, and the payload calls a gadget at a fixed offset from that base. |
| `macos/` | The stock 3.53.0 CLI build is PIE.  `lldb` sets `target.disable-aslr true` to fix the executable base (macOS arm64 ignores `-no_pie`).  `MallocMaxMagazines=1` is also set to make the libmalloc layout deterministic. |

All three targets also require a pseudo-terminal (TTY) so SQLite follows the
interactive output-mode heap layout.  The Linux runners additionally stage the
database at a fixed-length `/tmp` path because the heap layout is sensitive to
the database pathname length.  **These are deliberate PoC relaxations:** with
ASLR enabled, without a TTY, or outside the tuned environment, the included
payloads will not work as-is.

## Tested on

### Linux (Omarchy / Arch Linux ARM)

- Arch Linux ARM (`aarch64`)
- Omarchy `4.0.0.alpha` (`omarchy-dev 4.0.0.r7608.g14abc07-1`)
- Kernel `7.2.11-15-1-ARCH`
- `/usr/bin/sqlite3`: SQLite `3.54.1 2026-10-16` (package `sqlite 3.54.1-1`),
  aarch64 PIE, stripped, FTS5 enabled
- GCC `16.1.1`, Clang `23.1.4`, Python `3.14.9`, util-linux `2.42.4`
  (`script`, `setarch`)

### macOS

- macOS `26.6.2` (`25G83`), Darwin `25.6.0` arm64
- Apple clang `21.0.0`, `lldb`
- Stock SQLite `3.53.0` CLI built from the unmodified sources
- System `/usr/bin/sqlite3` is `3.51.0`; it is confirmed vulnerable to the
  overflow with AddressSanitizer, but shell execution was only achieved on the
  stock 3.53.0 CLI build.

## Targets at a glance

| Directory | Target | Result |
|---|---|---|
| `cli-main/final/` | SQLite 3.53.0 CLI built from unmodified sources (Linux aarch64, non-PIE, glibc) | `/bin/sh` via tcache poisoning -> `system@plt` |
| `stock-sys/` | Stock `/usr/bin/sqlite3` 3.54.1 (Linux aarch64 PIE, stripped) | `/bin/sh` via tcache poisoning -> system-call gadget |
| `macos/` | Stock SQLite 3.53.0 CLI built from unmodified sources (macOS 26.6.2 arm64) | `/bin/sh` via libmalloc class-16384 `Fts5ExprNode` forgery -> system gadget |

## Repository layout

```text
.
├── README.md
├── .gitignore
├── sqlite3-3.53.0/          # shared unmodified SQLite 3.53.0 sources
│   ├── sqlite3.c
│   ├── sqlite3.h
│   └── shell.c
├── cli-main/
│   ├── build.sh             # builds non-PIE ./sqlite3 from ../sqlite3-3.53.0
│   └── final/
│       ├── README.md
│       ├── proof.txt
│       ├── exploit.sql
│       ├── run.sh
│       ├── build_pwn_db.py
│       ├── base_wide.db
│       └── pwn.db
├── stock-sys/
│   ├── README.md
│   ├── proof.txt
│   ├── exploit.sql
│   ├── run.sh
│   ├── build_pwn_db.py
│   ├── base_wide.db
│   ├── base_wide_8k.db
│   ├── pwn.db
│   ├── demo.mp4
│   ├── demo.gif
│   └── demo_transcript.txt
└── macos/
    ├── README.md
    ├── proof.txt
    ├── exploit.sql
    ├── build_mac_db.py
    ├── build_mac.sh
    ├── run.sh
    ├── run_remote.sh
    ├── base_wide.db
    └── pwn_mac.db
```

## Quick start

### 1. SQLite 3.53.0 CLI (Linux, non-PIE build)

Requires GCC and Python 3.  This builds a non-PIE SQLite 3.53.0 CLI from the
unmodified sources, then runs the exploit under `setarch -R` and a
pseudo-terminal:

```sh
cd cli-main
./build.sh
printf 'id\nexit\n' | ./final/run.sh
```

Expected: a spawned `/bin/sh` prompt runs `id`, then the process exits with
SIGSEGV after the shell exits because the tcache state is intentionally
corrupted.

### 2. Stock `/usr/bin/sqlite3` 3.54.1 (Linux aarch64)

No build is needed; this uses the system SQLite binary:

```sh
cd stock-sys
printf 'id\nexit\n' | ./run.sh
```

Expected: `id` runs from a spawned `/bin/sh`, then `exit` is followed by
`free(): invalid size` / SIGABRT.

For a manual interactive run (see `stock-sys/README.md` for the path-length
caveat):

```sh
cd stock-sys
setarch -R /usr/bin/sqlite3 pwn.db "$(cat exploit.sql)"
# at the spawned shell prompt:
id
exit
```

The `stock-sys/demo.mp4` recording shows `cat exploit.sql`, the exploit command
typed key by key, `id`, and `exit` followed by the crash.  See
`stock-sys/demo_transcript.txt` for the transcript.

### 3. macOS 26.6.2 arm64

On the macOS host (or via `HOST=user@mac-host ./run_remote.sh` from Linux):

```sh
cd macos
./build_mac.sh
./run.sh
```

`run.sh` launches the stock 3.53.0 CLI under `lldb` with ASLR disabled for the
PIE executable and `MallocMaxMagazines=1` for a deterministic libmalloc heap
layout.  The process stops with `EXC_BAD_ACCESS` after the spawned shell exits.

## How to read this repository

- Start with this file, then open the README for the target you care about.
- Each target README explains the result, files, exploit chain, and exact
  conditions.
- `proof.txt` in each directory contains the recorded transcript and detailed
  notes.
- `stock-sys/demo.mp4` and `demo_transcript.txt` show the Linux system-binary
  demo end to end.

## Notes on the exploits

- No `load_extension`, no SQL injection, and no changes to `shell.c` or
  `sqlite3.c`.  The payload lives in the malicious database and the query.
- The database builders are deterministic; `pwn.db`, `pwn_mac.db`, and
  `exploit.sql` are included so the exploits can be run without rebuilding.
- The Linux heap layouts are sensitive to the absolute database pathname
  length; the Linux `run.sh` scripts stage a copy under `/tmp` at the tuned
  path length so they work from any checkout location.
- Compiled binaries (`sqlite3`, `sqlite3_asan`, `sqlite3_3530`), object files,
  Python caches, and core dumps are ignored by `.gitignore`.

## References and credit

- **CVE-2026-154740:** SQLite through 3.55.0 heap buffer overflow via FTS5
  `fts5MergePrefixLists()`, reported by Qi Qin of depthfirst —
  [CVE record](https://www.cve.org/CVERecord?id=CVE-2026-154740),
  [VulnCheck advisory](https://www.vulncheck.com/advisories/sqlite-through-3.55.0-heap-buffer-overflow-via-fts5-fts5mergeprefixlists).
- **SQLite bug report and reproduction:**
  [Heap buffer overflow in FTS5 prefix queries](https://sqlite.org/bugs/forumpost/3004005afe)
  (thread [`e3053768...`](https://sqlite.org/bugs/info/e30537681300bb6a388fe4617155cc720a7b82db38a11eb713f7166081622dfe)).
- **SQLite upstream fix for CVE-2026-154740:**
  [sqlite/sqlite commit `2e21a28e`](https://github.com/sqlite/sqlite/commit/2e21a28e8d6f579abceae3e995797a866e83356e)
  (Fossil check-in `89c3edfb3a`, 2026-12-16).
- **Related CVE-2026-145459 backup-chain research and iOS reachability
  analysis:** Antonio Cheong ([@acheong08](https://github.com/acheong08)) —
  [acheong08/CVE-2026-145459](https://github.com/acheong08/CVE-2026-145459),
  commit
  [`16e091bb893e4774978cec17f78cd9d754ec7283`](https://github.com/acheong08/CVE-2026-145459/commit/16e091bb893e4774978cec17f78cd9d754ec7283).
  That repository documents the CVE-2026-145459 MobileBackup path issue and
  chains it with a separate FTS5 prefix-list overflow in
  `fts5MergePrefixLists`.
- **SQLite upstream source:**
  [github.com/sqlite/sqlite](https://github.com/sqlite/sqlite).
