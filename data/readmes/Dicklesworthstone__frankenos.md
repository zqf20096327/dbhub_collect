# frankenos

<div align="center">

[![License: MIT + Rider](https://img.shields.io/badge/License-MIT_+_OpenAI/Anthropic_Rider-blue.svg)](./LICENSE)
[![Rust Edition](https://img.shields.io/badge/Rust-2024_Edition-orange.svg)](https://doc.rust-lang.org/edition-guide/rust-2024/)
[![toolchain: nightly](https://img.shields.io/badge/toolchain-nightly-purple.svg)](./rust-toolchain.toml)
[![unsafe: ledgered boundary crates only (design rule)](https://img.shields.io/badge/unsafe-ledgered_boundary_crates_only-informational.svg)](./COMPREHENSIVE_PLAN_FOR_FRANKENOS.md)
[![deps: closed universe](https://img.shields.io/badge/deps-closed_universe-black.svg)](./COMPREHENSIVE_PLAN_FOR_FRANKENOS.md)
[![QEMU: x86_64 and aarch64](https://img.shields.io/badge/QEMU-x86__64_%C2%B7_aarch64-blue.svg)](#what-boots-today)

**A new operating system in memory-safe Rust: a new kernel, a capability-native service plane built on asupersync and FrankenSQLite, unmodified Linux applications running inside confined zones, and AI agents as first-class principals. FrankenOS is where the whole FrankenSuite comes together.**

</div>

> **[Boot the guest console](#boot-the-guest-console)** · [What boots today](#what-boots-today) · [Run a lab experiment](#run-the-first-lab-experiment) · [Comprehensive plan](./COMPREHENSIVE_PLAN_FOR_FRANKENOS.md) · [Agent rules](./AGENTS.md)

## What boots today

FrankenOS boots its own Rust kernel under QEMU on **x86_64 and aarch64**. UEFI hands off to the kernel, two workers take turns on timer interrupts, and a program enters user mode. On the way out, the kernel checks that the program's handles are stale and the parent recovered its unused budget.

The [guest console](#boot-the-guest-console) lets you run a program, replace a service and follow the effects through the journal in one boot. Three separate tests cover more of the system.

* **Run a Linux program without a Linux kernel.** The [disk test](./scripts/test_rel01_e2e.py) loads an ordinary [static Linux executable](./crates/frame/fos-boot/examples/linux_hello.rs) from ext4. It reads its own file, starts children, talks over pipes, sleeps while another process computes and transfers 300,000 bytes to a local TCP peer. The [development boot policy](./docs/spec/boot.md#a-pinned-linux-program-on-the-data-volume) requires an authorized slot that pins the program and its arguments.
* **Watch a service get a new lifetime.** In the [supervised boot test](./scripts/test_frm02_e2e.py), the guest stops the first instance at a yield, closes its region and waits before granting a fresh region to the replacement. Both architectures have produced the sequence `start → ready → fault → closed → grant → restart → ready → stop`.
* **Check both ends of a network request.** The [network test](./scripts/test_guest_nic_tcp_http.py) boots a guest, checks a TCP echo and serves a fresh response to `GET /os-release`. The host checks the request and the guest reports the response digest. A second boot checks refusal on a closed port.

These are development observations on virtual hardware. The default boot still runs a fixed program. The independent test workloads do not establish a general-purpose Linux environment, production signing, bare-metal support or a passed release gate. See [status](#status) for the scope of the kernel and QEMU tests.

## Boot the guest console

On a development machine with QEMU, EDK2, Python 3.11+, OpenSSL, the [authorized development root](./docs/spec/boot.md#a-pinned-linux-program-on-the-data-volume) and trusted builds in `$out`, run either command from the repository root. The public fixture only permits validation.

```sh
python3 -IB scripts/guest_console.py --artifacts "$out" --arch x86_64
python3 -IB scripts/guest_console.py --artifacts "$out" --arch aarch64 --tour
```

Both architectures support both modes. Without `--tour`, type commands at `fos>`. The host edits lines and colours the output. The [shell](./crates/tools/fos-sh/examples/guest.rs) runs inside the VM. 

[...截断...]

A single pinned, static Linux executable supplies the shell, applications and workers. Each launch starts a new process under Graft.

| Type one command at a time | What to watch |
|---|---|
| `run primes 10000`, `run file` | One child counts 1,229 primes. Another reads its own executable on ext4 and totals the bytes. |
| `start`, `ping 42`, `restart`, `ping 42` | The service answers over pipes. The shell kills and waits for the first PID before accepting a reply from its replacement. |
| `tree`, `inspect` | Two more workers form a pipeline. Compare their reservations with the session budget, tool grants and Warden allowances from guest procfs. |
| `cancel`, `ping 7`, `stop`, `inspect` | The shell waits for both pipeline children and releases their 8,192 bytes of worker buffers. The service still answers until you stop it. Filesystem operations already spent stay charged. |
| `witness`, `atlas 2`, `witness atlas_query` | Find six directory checkpoints, ask what was visible at sequence 2, then find the query itself in the journal. |
| `quit` | Drain any remaining jobs and check the kernel's exit and resource-return markers. |

The [tour](./scripts/guest_console.py) drives the same prompt with a fresh numeric challenge. It checks both child results, PIDs and wait statuses, budget changes, Atlas replay and all seven Witness records against the disk. It also checks that the judge rejects damaged observations. The final line points to a private scratch directory with `report.json`, `console.log` and `serial.log`. Keep that directory private because the image builder also uses it for development signing material. A missing prerequisite exits 2, and so does a guest that is not ready in time. On a busy machine give it longer with `--timeout SECONDS`.

`--history-tour 0`, `45` or `441` starts on a journal that already has that many records. It asks Atlas about each side of the oldest record it still knows, restarts, asks again and compares every answer with the records on the disk. Atlas refuses a time whose records are gone and says which ones it can still answer for.

The job owns a fixed two-stage pipeline. Its reservations count application buffers. The kernel accounts for pages separately. Witness records the actual filesystem checkpoints and the Atlas query. The wait results establish which processes exited. This [bounded interface](./docs/spec/shell.md) exposes the guest's scoped Atlas view, with no arbitrary SQL or host command execution.

<details>
<summary>Build the three inputs for one architecture</summary>

Use a fresh output directory and the pinned nightly with Rust sources and the matching musl target on the build worker. The macOS host build also needs cargo-zigbuild on the worker. Repeat the two guest builds with `arch=aarch64` for the other guest.

```sh
out=$(mktemp -d "${BIG_SCRATCH:-${TMPDIR:-/tmp}}/fos-console.XXXXXXXX")
host=$(rustc -vV | awk '/^host:/{print $2}')
case "$host" in *-apple-darwin) build=zigbuild ;; *) build=build ;; esac
CARGO_TARGET_DIR="$out/target-rel01" rch exec --require-remote -- cargo "$build" \
  --manifest-path crates/tools/fos-image/Cargo.toml --locked --offline --bin fos-image \
  --target "$host" --config unstable.build-dir-new-layout=false

arch=x86_64
CARGO_TARGET_DIR="$out/target-frame-$arch" rch exec --require-remote -- cargo build \
  --manifest-path crates/frame/fos-boot/Cargo.toml --target "$arch-unknown-uefi" \
  --release -j 1 -Zbuild-std=core,alloc,compiler_builtins \
  -Zbuild-std-features=compiler-builtins-mem --config unstable.build-dir-new-layout=false

target="$arch-unknown-linux-musl"
CARGO_TARGET_DIR="$out/target-guest-$arch" rch exec --require-remote -- cargo build \
  --manifest-path crates/tools/fos-sh/Cargo.toml --locked --offline --example guest \
  --target "$target" --release -j 1 --config "target.$target.linker=\"rust-lld\"" \
  --config 'profile.release.strip=true' --config unstable.build-dir-new-layout=false \
  --config "target.$target.rustflags=[\"-Crelocat