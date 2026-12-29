# Flywheel Tools in Assembler

<div align="center">

[![License: MIT](https://img.shields.io/badge/License-MIT%2BOpenAI%2FAnthropic%20Rider-blue.svg)](./LICENSE)
[![Assembly](https://img.shields.io/badge/assembly-arm64%20%7C%20x86--64-orange.svg)](br/)
[![Native cases](https://img.shields.io/badge/native%20cases-1%2C675%20of%2026%2C130-yellow.svg)](#commands)
[![Wrong answers](https://img.shields.io/badge/wrong%20answers-0-green.svg)](#how-it-is-checked)

</div>

Ports of the [Agent Flywheel](http://agent-flywheel.com/tldr) tools to hand-written machine code, for arm64 and x86-64. The first is
[`br`](https://github.com/Dicklesworthstone/beads_rust) 0.7.6, the local-first issue tracker that AI coding agents call hundreds of
thousands of times a month.

[Quick Start](#quick-start) | [Commands](#commands) | [How It Is Checked](#how-it-is-checked) | [Limitations](#limitations) | [FAQ](#faq)

> **This is an early work in progress, and not a replacement for `br` yet.** It answers 3,803 of 26,128 captured cases of `br` (14.6 %), on
> arm64 and on x86-64, and none with another status or standard output. 1,389 of them are wrong command lines, where the answer is `br`'s
> error message. The other 2,414 are reads and `init`, the only command that writes so far. There is no Windows build. What isn't ported
> says so and ends with status 97.

---

## Why This Project Exists

Coding agents run `br` all day: `show`, `list`, `ready`, `comments add`, one short process after another. Each call starts a program, opens
a SQLite database, answers a small question and ends. In work like that, starting up and getting to the data can cost more than the answer.

Two earlier projects made it practical to go below the compiler:

1. **[beads_rust](https://github.com/Dicklesworthstone/beads_rust)** is `br` itself, the behavior to match.
2. **[beads_rattle](https://github.com/Dicklesworthstone/beads_rattle)** is a port of `br` to
   [Rattle](https://github.com/anthropics/rattle), a language close to Rust whose compiler checks proofs. It has a written spec of what
   `br` does and 26,130 captured cases to test a port against (two of them test nothing, so the counts here are of 26,128).

With a spec and that many cases, the question became how far the same behavior can go in hand-written assembly: SIMD scans, the
processors' SHA-256 instructions, a SQLite file read in place, no runtime and no allocator. This repository tries it on `br`. If it
works out, the other flywheel tools follow.

---

## TL;DR

### The Problem

Hand-written assembly is fast and easy to get wrong. A port of a real tool also has years of edge cases to match, and a port that covers the
easy part can look finished long before it is.

### The Solution

**One binary per platform, which answers exactly as `br` does or says that it can't yet.**

```bash
br/out/mac-arm64/br ready --json     # ported: the same bytes as br 0.7.6
br/out/mac-arm64/br stats            # not ported: says so, status 97
```

Coverage is counted and never estimated. Each of the 26,128 cases is `native` (the same status and standard output as `br`), `missing`
(status 97) or `WRONG` (anything else). `WRONG` has to be 0.

### Where It Stands

| | arm64 | x86-64 |
|---|---|---|
| Cases answered as `br` does | **3,803** of 26,128 | **3,803** of 26,128 |
| .. of these, wrong command lines (status 2) | 1,389 of 1,389 | 1,389 of 1,389 |
| .. all others | 2,414 of 24,739 | 2,414 of 24,739 |
| Cases answered otherwise | **0** | **0** |
| Commands with ported forms | `ready`, `blocked`, `show`, `list`, `search`, `comments ID`, `dep cycles`, `dep tree`, `dep list`, `init`, `--version` | The same |
| Text output at a terminal | Not yet, but for `init`: only piped text, JSON and TOON | The same |
| Commands that write | `init` | `init` |
| Platforms | macOS, Linux | Linux. The Intel Mac build links, and hasn't been run yet |

Counted at commit [`cd2bae8`](https://github.com/Dicklesworthstone/flywheel_tools_assembler/commit/cd2bae8) on Linux, x86-64 on a real
processor and arm64 under qemu. A gate of beads_rattle compared standard error too, on x86-64. It is the same, except in two kinds of
case. In six with `-v`, `br` prints its log, and the port prints nothing. In one, `show --format text` with `BR_OUTPUT_FORMAT=json` on a
damaged file, the error comes as JSON where `br` prints text. The cases can't show two more differences, because their terminal always has 80
columns, and standard error is never one: see [Known Differences](#known-differences).

---

## Quick Example

The tracker here was made by the real `br`. The port reads the same `.beads/` folder:

```bash
# Build it
git clone https://github.com/Dicklesworthstone/flywheel_tools_assembler
cd flywheel_tools_assembler
bash br/build.sh mac-arm64          # or linux-x64, linux-arm64
ASM=$PWD/br/out/mac-arm64/br

# In any repository that br tracks
cd ~/my-project
# Text works only into a pipe. At a terminal it ends with 97
$ASM ready | cat
# 📋 Ready work (1 issue with no blockers):
#
# 1. [● P1] [task] my-project-lqo: Set up database schema

$ASM show my-project-lqo --json
$ASM list --json --status open --limit 20
$ASM search auth --format toon
$ASM dep cycles --json

# The same bytes as br
diff <($ASM ready --json) <(br ready --json) && echo same

# Not ported yet
$ASM stats; echo $?
# br: this port doesn't do that yet
# 97
```

---

## Design Philosophy

### 1. One Binary, a True Drop-In

The goal is one file, `br/out/TARGET/br`, that does everything `br` 0.7.6 does: every command, option and format, reads **and writes** of
the SQLite database and `issues.jsonl`, on macOS, Linux and then Windows. It never starts another build of `br`. Early commits handed what
they couldn't do to a second, larger program. That design is gone, because it hid how much was missing.

### 2. A Gap Is Better Than a Wrong Answer

An unknown option, an odd date, a config key that could change the answer: whenever a handler isn't sure, it returns `NOT_MINE`. The
program then prints one line to standard error and ends with 97, with nothing on standard output.

### 3. The Original Is Run, Not Remembered

What `br` does comes from its captured output and from the spec that was tested against it. Nobody edits a captured answer to make a test
pass.

### 4. No Number Without Its Count

A partial program is smaller and faster than a whole one for uninteresting reasons. Speed and size are given here only next to the number
of cases that are native.

### 5. Vectors Where It Is Long, Plain Code for the Rest

NEON on arm64 and AVX2 on x86-64 do the scans, comparisons and UTF-8 checks. Substring search is vectorized too, and SHA-256 uses the
processor's own instructions, with plain code for an x86-64 processor that has none. The logic around them is ordinary assembly, with a
comment above each global function that says what it takes and returns.

---

## Comparison vs br and beads_rattle

| | `br` (beads_rust) | beads_rattle | This port |
|---|---|---|---|
| Written in | Rust | Rattle, with proofs in AnTT | Assembly |
| Works today as your `br` | **Yes** | Partly (Linux, with named differences) | **No** |
| Coverage of the 26,128 cases | The reference | Almost all | 3,803 |
| Writes | Yes | Yes | `init` only |
| Correctness rests on | Tests | Proofs of a spec, and tests of that spec against `br` | Tests against both, and a proof for one kernel so far |
| Platforms | Linux, macOS, Windows | x86-64 Linux | macOS and Linux |

**When to use this port:** to read it, to measure it, or to work on it.

**When not to:** for your actual issues. Use [`br`](https://github.com/Dicklesworthstone/beads_rust).

### Speed

Processor time of the whole process at `1ddbcd7`, median of 9 runs each, taking turns with `br` 0.7.6 on a synthetic tracker of 1,000
issues with its database (Apple silicon). Both programs gave equal output in the same run, which `br/test/bench.py` requires before it
times anything.

| Command | This port | `br` 0.7.6 | Ratio | Peak memory |
|---|---|---|---|---|
| `show ID --json` | 6.3 ms | 64.0 ms | 10.2x | 4.4 MB vs 35.6 MB |
| `search TEXT --json` | 8.2 ms | 79.7 ms | 9.8x | 8.0 MB vs 48.3 MB |
| `ready --json` | 8.4 ms | 68.9 ms | 8.2x | 8.3 MB vs 48.4 MB |
| `list --json` | 7.8 ms | 54.2 ms | 6.9x | 8.6 MB vs 31.1 MB |
| `dep cycles --json` | 8.2 ms | 51.1 ms | 6.2x | 7.9 MB vs 29.0 MB |

Read it with these limits in mind:

- These are five reads out of a port that covers a small part of `br`. They say nothing about writes, of which only `init` exists.
- The machine was heavily loaded with other work, so the table has processor time and not wall time. Expect other numbers on yours.
- Binary sizes aren't compared, because a program that lacks most commands is small for that reason alone.

---

## Installation

There is no installer, package or prebuilt binary, and there won't be one until the port can stand in for `br`. Don't put it on your
`PATH` as `br`: agents and scripts would hit status 97 on most commands.

### From Source

| You need | For |
|---|---|
| `clang` (on Apple silicon, Homebrew's LLVM is picked up if it is there) | Every target |
| `ld.lld` | The two Linux targets |
| `llvm-mc` and `python3` | The two x86-64 targets, which are translated from the arm64 source |
| Xcode Command Line Tools | The two macOS targets, which only build on a Mac |

```bash
# macOS: all four targets
brew install llvm lld
bash br/build.sh

# Linux, here Debian or Ubuntu: the two Linux targets
sudo apt install clang lld llvm python3
bash br/build.sh linux-arm64 linux-x64
```

`CLANG`, `LLD` and `MC` in the environment name other tools to use. Homebrew's `llvm-mc` is found by itself only in `/opt/homebrew`. On an
Intel Mac, set `MC=$(brew --prefix llvm)/bin/llvm-mc`.

### Processors

| Target | Minimum |
|---|---|
| `mac-arm64` | Apple silicon, macOS 12 |
| `linux-arm64` | armv8-a with the crypto and CRC extensions |
| `linux-x64`, `mac-x64` | x86-64-v3 (AVX2, BMI) |

### Verify the Build

```bash
bash br/test/smoke.sh br/out/mac-arm64/br
# ok    --version
# ok    -V behind --now
```

The smoke test copies the program to an empty folder and runs it with an empty `PATH`, so it also shows that nothing else is needed beside
it.

---

## Quick Start

1. **Build** the target for your machine: `bash br/build.sh mac-arm64`, or `linux-x64`, `linux-arm64`.
2. **Point it at a tracker** that `br` made: with `ASM=$PWD/br/out/mac-arm64/br`, run `$ASM ready --json` anywhere below a folder with
   `.beads/`.
3. **Compare** it with `br`: `diff <($ASM ready --json) <(br ready --json)`.
4. **Time both**, where the answers are equal:

```bash
python3 br/test/bench.py $ASM br ~/my-project --cpu "ready --json" "list --json"
```

---

## Commands

Cases of each command that the program answers as `br` 0.7.6 does, at `cd2bae8`. The rest end with 97.

| Command | Answers | Wrong use | Cases | What works |
|---|---|---|---|---|
| `list` | 722 | 100 | 2,914 | With the common filters, `--sort`, `--limit`, `--offset`, `--all` |
| `show` | 469 | 19 | 1,074 | With `--format`. Text is wrapped by Unicode width |
| `ready` | 431 | 47 | 1,165 | With the common filters, `--sort`, `--limit`, `--include-deferred` |
| `dep` | 293 | 118 | 1,589 | `dep cycles`, also with cycles, `dep tree`, `dep list` |
| `blocked` | 163 | 19 | 377 | With `--type`, `--priority`, `--label`, `--limit`, `--detailed` |
| `init` | 136 | 11 | 153 | With `--prefix`, `--force`, `--json`. It writes the folder, the database and the files |
| `search` | 90 | 37 | 431 | ASCII search texts, with `--all` and `--limit` |
| `comments` | 82 | 53 | 3,388 | `comments ID` and `comments list ID`. Most of the others are `comments add` |
| Everything else | 28 | 985 | 15,037 | Of the answers 25 are `--version` and `-V` |
| **Total** | **2,414** | **1,389** | **26,128** | |

Each of these prints JSON with `--json`, and text into a pipe or a file. `list`, `ready`, `blocked`, `search` and `show` have
`--format json` and `--format toon` too, and `BR_OUTPUT_FORMAT=toon` works with all of them. Text at a terminal, where `br` draws panels
and colors, isn't ported and ends with 97, also with `--no-color`. JSON, TOON, `--version` and `init` work there.

arm64 and x86-64 answer the same cases: both programs come from one source (see [Files](#files)).

### Global Flags

| Flag | Meaning |
|---|---|
| `--json` | JSON output |
| `--no-db` | Answer from `issues.jsonl` alone |
| `--quiet`, `-q`, `--no-color`, `--no-daemon` | As in `br` |
| `--no-auto-import`, `--no-auto-flush`, `--allow-stale`, `--actor`, `--lock-timeout` | As in `br`, for the reads that are ported |
| `--verbose`, `-v` | The answer is the same, but `br` prints its log to standard error, and the port doesn't |
| `--db PATH` | Another database, as in `br` |
| `--now N` | The clock, in seconds since 1970. This one isn't in `br`: tests need it to get the same answer every time |

### Exit Codes

| Status | Meaning |
|---|---|
| 97 | This port doesn't do that yet. The line on standard error is `br: this port doesn't do that yet` |
| Any other | What `br` 0.7.6 returns for the same call |

---

## Configuration

The port reads the tracker that `br` made and has no settings of its own. It finds `.beads/` upwards from the working directory.

| Source | Today |
|---|---|
| `config.yaml`, and the user's `~/.config/beads/config.yaml` | Read, in `br`'s order. YAML with a mistake ends with 97, and so do `no-db: true` with `show`, and `display: color: true` with text |
| `BEADS_DIR`, `BEADS_DB`, `BEADS_JSONL`, `BD_ACTOR`, `BR_AGENT_NAME` | Read |
| A `redirect` in `.beads/` | Followed |
| `policy.yaml` | Status 97 |
| `routes.jsonl` | Status 97 with `show`, `comments` and `dep` |
| Any `FSQLITE_*` variable | Status 97 |
| `BR_OUTPUT_FORMAT`, `TOON_DEFAULT_FORMAT`, `TOON_STATS` | Read |
| `RUST_LOG` | Not read. `br` prints its log to standard error with `info` or `debug`, and the port doesn't |

---

## Architecture

```
┌──────────────────────────────────────────────────────────────┐
│  main.S, line.S          the command line, and its handler   │
└──────────────────────────────────────────────────────────────┘
                               │
                               ▼
┌──────────────────────────────────────────────────────────────┐
│  setup.S                 .beads/, config, odd leftovers      │
└──────────────────────────────────────────────────────────────┘
                               │
              ┌────────────────┴────────────────┐
              ▼                                 ▼
┌───────────────────────────┐     ┌────────────────────────────┐
│  db.S, rows.S             │     │  jsonl.S                   │
│  beads.db and its WAL,    │     │  issues.jsonl, one pass,   │
│  mapped and read in place │     │  texts point into the file │
└───────────────────────────┘     └────────────────────────────┘
              └────────────────┬────────────────┘
                               ▼
┌──────────────────────────────────────────────────────────────┐
│  store.S                 one view of the issues              │
│  cmd_*.S                 ready, blocked, show, list, ...     │
│  record.S, plain.S        JSON and text output               │
│  toon.S                   a JSON answer as TOON              │
└──────────────────────────────────────────────────────────────┘
        kernels: kern.S  text.S  find.S  sha256.S  shablock.S  order.S
        system:  rt.S, the only file that makes system calls
        writes:  btree.S  commit.S  export.S  file.S  tables.S  newdb.S (so far only for init)
```

### Files

| Path | What it is |
|---|---|
| `br/arm-64/` | The modules. Each is written once, for arm64 |
| `br/tools/a2x.py` | Translates a module to x86-64 when it is built. A line that it doesn't know stops the build |
| `br/tools/calls.py` | Finds registers that a call destroys while they are still needed, and stops the build |
| `br/x86-64/` | What is written by hand for x86-64: `rt`, `kern`, `text` and `shablock`. The other three files there are older, and aren't built |
| `br/include/layout.h`, `br/include/api.h` | Struct offsets, and every function that one module offers another |
| `br/include/handlers.h` | The list of commands with ported forms |
| `br/include/line.h` | The commands of `br` and their options, for `line.S` |
| `br/build.sh` | Assembles and links all targets |
| `br/test/` | Smoke test, case counter, kernel tests, benchmark |
| `br/proofs/` | The kernels that Rattle proves |

### Safety Model

| Guard | How |
|---|---|
| Your tracker isn't changed | `init` is the only command that writes, and it makes a new tracker, or with `--force` does what `br init --force` does. No other command that writes is ported. Reads print to standard output and standard error, and map files read-only. A few of the database's side files are opened for writing, as `br` does, and nothing is written to them |
| A stale database doesn't answer | `store_ready` checks for unimported and unflushed changes as `br` does, and returns `NOT_MINE` if `br` would import first |
| A commit during a read is noticed | `store_unchanged` checks again before the answer goes out |
| Nothing half-done is printed | The answer is collected in memory and written at the end |
| Memory | One arena, nothing freed, gone when the process ends |

The Linux programs are static and make their system calls directly. The macOS programs link only `libSystem`.

---

## How It Is Checked

Each claim here belongs to one of three classes, and they aren't mixed:

| Class | What it covers |
|---|---|
| **Proved** | Only what a Rattle verdict covers, on x86-64 Linux. So far that is one kernel, `k_line`, written in AVX2 as an `asm fn` with the contract of beads_rattle's own function. The program has the same function in `kern.S`. That both have the same bytes isn't shown yet |
| **Compared on every input** | The display width of each Unicode code point, against beads_rattle's function |
| **Tested** | Everything else, all arm64 code included |

The tests:

| Test | What it does |
|---|---|
| `br/test/native.py` | Runs the captured cases and counts `native`, `missing` and `WRONG`. It compares the status and standard output, and not standard error |
| `br/test/a2x_test.py` | Runs each instruction line of the modules on random states, as arm64 and as translated for x86-64, and compares them |
| `br/test/kernels.c` | Kernels on random texts, against beads_rattle's own functions. Each text ends right before an unreadable page, so a read past the end is a crash |
| `br/test/kern.c` | Kernels against a plain C version of each, with unreadable pages on both sides |
| `br/test/plain.c` | Widths, wrapping and SHA-256 against beads_rattle and the system |
| `br/test/toon.c` | TOON of JSON texts, to compare with another encoder |
| `btree.c`, `commit.c`, `export.c`, `file.c`, `tables.c`, `newdb.c`, `sys.c` in `br/test/` | The parts for writing. Of the commands only `init` uses some of them yet |
| `dates.c`, `jsonv.c` in `br/test/` | Dates as people type them, and JSON values, against libc and `br` |
| `br/test/smoke.sh` | The program works alone, in an empty folder |
| `br/test/bench.py` | Times both programs, only where their status, output and standard error are equal |

**Two of the 26,130 cases test nothing.** They have a word that the test harness doesn't know, so it stops before it starts any program.
`native.py` leaves them out, so it counts 26,128.

**You can't run the whole count from this repository alone.** `native.py` needs a checkout of
[beads_rattle](https://github.com/Dicklesworthstone/beads_rattle) for the cases, and the `cases.py` of the `porting-to-rattle` skill, which
isn't public. `kernels.c` and `plain.c` need a library made from beads_rattle's source with another script of that skill. The build,
`smoke.sh`, `kern.c` and `bench.py` need neither.

---

## Troubleshooting

### `br: this port doesn't do that yet`

The command, an option, or something in the tracker isn't ported. Run the same line with the real `br`. To see which part it is, start from
the plain command and add options one at a time.

### It works in a pipe and not at a terminal

Text output at a terminal isn't ported. Add `--json`, or pipe it: `$ASM ready | cat`.

### It works with `--no-db` and not without

`br` would probably import or repair something before it answers, for instance after `issues.jsonl` changed. The port can't do that yet. Run
any `br` command once, and try again.

### `ld.lld` or `llvm-mc` is missing

Only the Linux targets need `ld.lld`, and only the x86-64 targets need `llvm-mc`. Both belong to LLVM: see [From Source](#from-source).
`bash br/build.sh mac-arm64` needs neither.

### `Illegal instruction`

The processor lacks an extension from the [table above](#processors). There is no fallback for older ones.

### An answer differs from `br`

That is a bug, always. Please [open an issue](https://github.com/Dicklesworthstone/flywheel_tools_assembler/issues) with the command line,
both outputs, and a tracker that shows it, if you can make one without private data.

---

## Limitations

| Missing today | Notes |
|---|---|
| **Every write but `init`** | `create`, `update`, `close`, `comments add`, `sync` and the rest |
| **Most commands** | `br` has 101. See [Commands](#commands) |
| **Intel Macs** | The program is built, and has never been run |
| **Windows** | Planned, not started |
| **Text at a terminal** | Panels, tables and colors. Pipe the output, or use `--json` |
| **CSV output** | `--format csv` |
| **Error messages of `br`** | Wrong command lines get `br`'s message. Many other failing calls still end with 97 |
| **The log of `br`** | `-v`, `RUST_LOG=info` and `RUST_LOG=debug` print nothing here |
| **Older processors** | No fallback without the extensions in [Processors](#processors) |

### Known Differences

Everywhere else, what isn't ported ends with 97. In these places the port answers, and not quite as `br` does:

| Where | `br` | This port |
|---|---|---|
| `-v`, `RUST_LOG=info`, `RUST_LOG=debug` | Prints its log to standard error | Prints nothing there |
| A wrong command line, with standard error at a terminal | The message in color | The same message without color |
| `init` at a terminal | A panel as wide as the window | The panel is always made for 80 columns |
| `init`, beside the new database | Leaves the side files of its database engine | Leaves none. `br` makes them when it opens the database |

---

## FAQ

### Q: Can I use this instead of `br` today?

No. It can't create or change an issue, and most commands end with 97.

### Q: Why assembly, and not better Rust?

To find out what it is worth. `br` pays for generality that a port with a fixed target can skip: a full SQLite engine and a command-line
parser for every option, for instance. How much of the gain is left once everything is ported is the open question, which is why each number
here comes with its count.

### Q: Is it proved correct?

No, apart from one kernel. beads_rattle is proved equal to its spec, and this port is tested against the same cases. Testing covers those
cases and nothing beyond them.

### Q: Why status 97 instead of calling the real `br`?

A program that quietly calls another one looks complete while it isn't. With 97 the gaps are countable, and so is the progress.

### Q: Who writes the assembly?

AI coding agents, under the rules in [AGENTS.md](AGENTS.md). That is also why the checks are strict: a gap isn't closed
until its cases are native and none is wrong.

### Q: Which tools come next?

`br` has to be a complete drop-in first.

---

## AI Agent Integration

Agents that work on this repository start with [AGENTS.md](AGENTS.md). It has the rule about one binary, the order of sources for what `br`
does, the calling conventions, and how to coordinate.

The open work is tracked in this repository's own `.beads/`, with the released `br`. It covers all of `br` 0.7.6, not only the next steps:

```bash
br ready --json          # what can be worked on
br show fta-k3a          # one gap, with the cases that have to become native
```

---

## About Contributions

Please don't take this the wrong way, but I do not accept outside contributions for any of my projects. I simply don't have the mental bandwidth to review anything, and it's my name on the thing, so I'm responsible for any problems it causes; thus, the risk-reward is highly asymmetric from my perspective. I'd also have to worry about other "stakeholders," which seems unwise for tools I mostly make for myself for free. Feel free to submit issues, and even PRs if you want to illustrate a proposed fix, but know I won't merge them directly. Instead, I'll have Claude or Codex review submissions via `gh` and independently decide whether and how to address them. Bug reports in particular are welcome. Sorry if this offends, but I want to avoid wasted time and hurt feelings. I understand this isn't in sync with the prevailing open-source ethos that seeks community contributions, but it's the only way I can move at this velocity and keep my sanity.

---

## License

MIT License (with OpenAI/Anthropic Rider). See [LICENSE](LICENSE) for details.

---

<div align="center">
  <sub>Written in assembly. Tested against br. Counted, not estimated.</sub>
</div>
