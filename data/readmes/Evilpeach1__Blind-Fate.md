> **AI has made it possible for people who can’t code to build software. Who’s going to help them maintain it?**

# Blind Fate

*Follow the will of blind fate.*

### Maintain the software you built with AI, even if you don’t write code.

[中文说明](README.zh-CN.md) · [Compatibility](docs/compatibility.md) · [Ecosystem](docs/ecosystem.md) · [A prompt to get started](#a-prompt-to-get-started) · [Quick start](#run-a-session-and-recover-it) · [Design](docs/design.md) · [Changes](CHANGELOG.md)

## Why I built Blind Fate

When you first ask an AI to build something, you describe what you want. A few months later, you open a new chat with a different model and try to remember **what it absolutely must leave alone**.

Maybe it took a dozen tries to get one rule right. You remember fixing the bug, but the two sentences explaining why the fix works are buried somewhere in hundreds of messages. The new agent tells you everything still works. How do you check that if you can’t read the code?

**If I deleted every chat and handed the project to another AI, could it pick up where I left off?**

I built Blind Fate to give those rules a home in the project itself. Years later, you should be able to point a new agent at an example and say, “This is what broke last time. Run it again and show me what happens.”

## What does the next agent need?

Blind Fate is a Python state kernel. It processes inputs in order and can record what happened at each step. Your application supplies the rules.

Say Claude helped you build an alarm system with Blind Fate. Months later, you ask Codex how often the alarm went off last week. Show it how to read the saved records in SQLite and which field identifies an alarm. It can then write a separate reporting plugin without touching the code that decides when the alarm goes off.

| Question | Where to look |
| --- | --- |
| Where does the new feature go? | Read the [plugin guide](docs/plugins.md), look at the [report plugin](examples/report/) or [try it out](docs/plugins.md#试运行报表). |
| Which interfaces can I use? What depends on this module? | The [public signatures](tools/api/) list parameters and return types. The [dependency graph](docs/CODEGRAPH.md) shows how the kernel modules fit together. |
| Does the app still behave the same way? | Run the [tests](tests/) for specific cases and [replay saved history](tests/replay_demo.py) to check past results one step at a time. |

Someone still has to write down why a rule exists. I’d ask the agent to leave a runnable example in the project and a sentence or two explaining why the result is right. Those files will still be there when you start a new chat.

## A prompt to get started

Give your coding agent access to your project and the Blind Fate repository. Replace the last line with what you want to build.

```text
I want to use Blind Fate to maintain this Python project. I don’t write code.
Explain changes using examples I can check myself.

Read README.md, docs/plugins.md, docs/design.md and examples/report/ first.
Look at my project. Tell me what already works, where you plan to make changes
and which behaviors should stay the same. Ask me about any unclear business rules.

Use a separate module and public interfaces where possible.
If you need to change the kernel, explain why first.
Before editing, capture an example of the current behavior.
Afterward, run the tests and show me the actual results.
If saved history is available, replay a copy. Tell me what you haven’t verified.

Leave the agreed rules, relevant file paths and test commands in the app’s docs
so the next agent can pick up the work.

Here’s what I want to do…
```

For a specific module, give the agent the [full implementation prompt in Chinese](docs/plugins.md#给-ai-的模块实现提示词).

## What replay catches and what it misses

In the [sensor example](tests/sensor.py), the alarm goes off after **two consecutive readings** above 100. The app reads 101, restarts, then reads 102. The alarm should go off on the second reading.

Suppose the agent changes the rule to fire on the first high reading. Both versions end with the alarm on and exactly one alert in the report. The total looks right, but the timing is wrong. By default, when you reopen the journal with the same session identity, Blind Fate replays the saved readings under the new rule. The very first result differs, so Blind Fate refuses to open the journal.

Now change only `> 100` to `>= 100`. Replay passes because both readings exceed 100. It takes another test with 100 and 101 to catch the extra equals sign.

Run both experiments from the repository root with CPython 3.11 through 3.15 and SQLite. The [demo](tests/replay_demo.py) prints its results in Chinese. It needs no extra packages and removes its temporary database on exit.

```sh
python -B -X utf8 -m tests.replay_demo
```

## The ecosystem I want to build

I want Blind Fate to stay dependable as the projects around it grow. The kernel should do a small set of jobs well and keep its contracts stable. Versioned SDKs give plugins and application modules clear ways to add capabilities. Storage backends, compatibility layers, reports, and project-specific features can grow as separate parts of one ecosystem.

When you describe a feature to an AI, it should be able to look for a module that already fits or build one against the right SDK contract. The new capability can join the application while the kernel stays steady. That gives each project room to grow without asking the core to absorb every new idea.

Two extensions are already available. [`blind-fate-compat`](https://github.com/Evilpeach1/blind-fate-compat) helps move existing pure Python state logic onto SDK v2. [`blind-fate-store-postgresql`](https://github.com/Evilpeach1/blind-fate-store-postgresql) adds shared PostgreSQL storage for multiple writers. Their current compatibility limits and installation details are on the [ecosystem page](docs/ecosystem.md). Both packages use the MIT License.

## Build it with me

I would like this ecosystem to grow with people who build and use it. If you are working on a plugin, adapter, storage backend, or an application module, you are welcome to join. A real integration story, a careful bug report, an example, or a small pull request can all move the project forward.

Start with the [ecosystem overview](docs/ecosystem.md) and [module guide](docs/plugins.md). Open an issue to talk through an idea, or send a pull request with a test and a runnable example. I will be glad to hear what you are trying to build and where the current contracts get in your way.

## Where the project stands

Blind Fate is [MIT licensed](LICENSE). Its built-in SQLite journal is local and allows one writer per journal. The [PostgreSQL extension](https://github.com/Evilpeach1/blind-fate-store-postgresql) lets multiple processes or hosts write to the same PostgreSQL database and schema. Database replication, high availability, and failover remain deployment responsibilities.

The project is still young. The demo shows what happens when an alarm rule changes. How much work this saves over years of switching between agents is still an open question. If you’ve handed a project from one agent to another, [tell me what made the handoff difficult](https://github.com/Evilpeach1/Blind-Fate/issues).

## Run a session and recover it

Use CPython 3.11 through 3.15. The built-in journal and reader require SQLite 3.37.0 or later. Check the linked version with `python -c "import sqlite3; print(sqlite3.sqlite_version)"`. For the AI guide, examples and tests, use a full repository checkout.

Activate a fresh virtual environment outside the repository. From the root of a separate source copy, run `python -m pip install .` and `python -m pip check`. Local builds can leave `build/` and `*.egg-info/` directories that fail repository checks. The core and runtime use only the standard library.

Save this as `quickstart.py` outside the checkout and run `python quickstart.py`. The first result is computed in memory. The writer then commits the same input to a temporary file. Reopening the file checks the history before returning the saved state.

```python
from pathlib import Path
from tempfile import TemporaryDirectory

from blind_fate import Change, Decoded, Sample, Session, SessionConfig, Source
from blind_fate.runtime import Plugin, Runtime


def decode(sample):
    return Decoded(int(sample.content))


class Total:
    def initial(self):
        return 0

    def advance(self, state, previous, current):
        return Change(state + current.value, (current.value,))


if __name__ == "__main__":
    source = Source("run", "local", 1, "meter", "synthetic")
    config = SessionConfig(source, "total.v1")
    item = Sample(source, 1, 10, b"7")
    session = Session(config, decode, Total())
    expected = session.accept(item)
    session.close()
    plugin = Plugin(config, decode, Total())
    with TemporaryDirectory() as folder:
        path = Path(folder) / "total.db"
        with Runtime(plugin, path) as writer:
            committed = writer.accept(item)
            assert committed == expected
        with Runtime(plugin, path) as restored:
            assert restored.history() == (expected,)
            print(committed.status, restored.snapshot().state, committed.events)
```

Expected output is `accepted 7 (7,)`. Keep worker entry points importable and launch the runtime under the main guard. Replace the temporary path with a persistent one for real data and continue with a new sequence number.

Each `Decoded.value` can contain 65,536 nodes by default. To double that, import `ValueLimits` from `blind_fate` and set `values = ValueLimits(decoded_nodes=131_072)`. Pass `limits=values` to `Session` and its recovery methods. For `Runtime`, import `Limits` from `blind_fate.runtime` and pass `limits=Limits(values=values)`. Start a new journal for custom limits and reopen it with the same settings. Call `limit_violations()` after processing to see usage and paths. The [limits table](docs/design.md#limits) covers initial state, new state, events, their combined budget and nesting depth.

## Choose an input path

| Path | Guarantee | Application responsibility |
| --- | --- | --- |
| `Latest` | One replaceable frame, one successful claim before expiry | Call `latest.claim(token)` immediately before acting. Drop the result if it returns false. |
| `Session` | Deterministic transitions for pure rules, with the old state preserved on failure | Keep history and snapshots if recovery is needed. Retry a busy call in order. |
| `Runtime` | The caller receives results only after a successful commit. A batch of 1–32 inputs commits together. | Reopen and check the last committed offset after a storage error. Deduplicate external actions by event ID. |

Send replaceable frames to `Latest`. Reserve `Runtime` for events that must survive a restart. Replay checks stored observations without calling the decoder or publishing events. An independent reader can deliver a committed event again after a restart.

### Choose how much to record

The existing `Runtime(plugin, path)` keeps a journal for recovery. To control diagnostic logging, instantiate `RecordingRuntime` with one of these modes when the application starts.

| Mode | What it writes |
| --- | --- |
| `debug` | Every confirmed result as JSON at INFO, plus operation errors at ERROR. |
| `errors` | Error diagnostics only. |
| `off` | No diagnostics. |

```python
import logging
from logging.handlers import RotatingFileHandler

from blind_fate.runtime import RecordingRuntime

logger = logging.getLogger("myapp.blind_fate")
logger.setLevel(logging.INFO)
handler = RotatingFileHandler(
    "blind-fate.log", maxBytes=1_048_576, backupCount=2, encoding="utf-8", delay=True
)
logger.addHandler(handler)

with RecordingRuntime(plugin, mode="errors", logger=logger) as app:
    result = app.accept(item)
```

The runtime never reads diagnostic logs. All three modes keep working state in memory and start a new session when the application restarts. They can replace a failed worker within the running application. Configure the logger to accept INFO to retain debug results. Raw inputs and exception text are excluded. See [recording modes](docs/design.md#记录模式).

### Recover long histories

The default `Journal` replays all history. For long histories, native rules without `FullReplay` can use `CheckpointJournal`. Rules from `connect()` ignore those checkpoints. For these rules, import `VerifiedJournal` from `blind_fate.runtime` and use `Runtime(plugin, path, store_factory=VerifiedJournal)`. The first reopen of a short journal may still replay everything. Once a checkpoint exists for the same replay revision, the runtime reads and verifies the rows it covers and replays only the remaining rows.

For quicker startup with trusted local storage, use `Runtime(plugin, path, store_factory=FastVerifiedJournal)`. Each successful commit updates the fast checkpoint. With a matching `VersionedRules.replay_revision`, the next startup checks the checkpoint and last result without scanning older rows. The first use on an older journal and changes to the replay revision still require verification. Use `VerifiedJournal` on a copy when you want to check the complete history. See [fast startup](docs/design.md#从已核验的最新提交快启).

For a nonempty `VerifiedJournal`, `writer.stats().startup_mode` reports `verified_checkpoint` when a checkpoint was used. Both `full_replay` (missing checkpoint or changed revision) and `verified_fallback` (unknown replay revision from `connect()`) replay all rows. `startup_replay_rows` counts rows replayed, including gaps. `worker_replacements` counts successful replacements. The `startup_ms` deadline covers worker startup and replay, excluding host storage opening and checkpoint verification. See [recovery details](docs/design.md#检查点与重放).

## Extend an existing application

From the installation copy, run `python -m pip install . ./sdk ./sdk/hooks ./sdk/bridge`, then `python -m pip check`. Discover providers with `blind-fate-modules list`. Only explicitly selected modules run. The [report example](examples/report/) reads committed results in a separate process. Installing it leaves the writer and its database unchanged. The [plugin guide](docs/plugins.md) covers names, contracts and removal.

## Scope and security

Use trusted local modules. The built-in SQLite journal allows one writer per history. For multiple writers, the PostgreSQL extension requires them to share one database and schema. The worker isolates crashes and timeouts. It runs with your account's permissions. The journal checks accidental corruption and conflicting writes. It cannot defend against a writer that alters both history and checksums. Report security issues privately to the repository owner with a minimal reproducer and synthetic data.

Applications own domain models, recognition, devices, rendering, game logic, UI, operations and networking. The kernel does not coordinate multiple hosts or provide cross-host database replication. The PostgreSQL extension supports multiple writers against one shared database, while database high availability and failover remain outside the kernel. There is no plugin marketplace yet.

The journal is append-only. Blind Fate does not compact or delete committed history, because recovery, pages and event positions depend on a complete log. Applications that archive data must keep archived material outside the active journal and define their own retention boundary.

## Contribute

Use a clean checkout and a separate development environment outside it. From the checkout root, run `python -m pip install -r requirements-dev.txt`, then `python -B -X utf8 -m tools.verify`. Include a failing regression first. Review the [dependency graph](docs/CODEGRAPH.md), public signatures and [release rules](docs/design.md) before changing any contract. For reproducible local measurements use `python -B -S -m tools.bench`.
