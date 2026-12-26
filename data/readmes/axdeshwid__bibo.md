# Bibo

[![CI](https://github.com/axdeshwid/bibo/actions/workflows/ci.yml/badge.svg)](https://github.com/axdeshwid/bibo/actions/workflows/ci.yml)

**English** | [Türkçe](README.tr.md)

> New to Bibo and speak Turkish? [`docs/tr/getting-started.md`](docs/tr/getting-started.md) is a step-by-step beginner guide (in Turkish), with a ready-to-edit `first_program.bibo` and a double-clickable `bibo.cmd` launcher.

**Website: [axdeshwid.github.io/bibo](https://axdeshwid.github.io/bibo/)** shows every web release with a live browser preview and its source code, the full release timeline, speed and ease comparisons and a short language tour. The website is built by Bibo itself: [`docs/website/site.bibo`](docs/website/site.bibo) and the templates in [`docs/website/templates/`](docs/website/templates/) produce it on every push to `main`. It is bilingual: English at the root and Turkish under `tr/`, with a language switch on every page.

Bibo is a small programming language written from scratch in Python. I started it to learn how programming languages work, and I am growing it in public one version at a time.

The implementation is about 10,800 lines of Python 3.10+ with no dependencies: a lexer, a parser, a bytecode compiler, a reference stack VM, a fast Python backend, `web` and `sqlite` standard library engines, a template engine, a REPL and a module loader. The standard library is about 1,900 lines of Bibo in ten modules (`math`, `text`, `lists`, `random`, `maps`, `files`, `json`, `time`, `web`, `sqlite`), and the test suite has 648 tests. The VS Code extension in `tools/vscode/` has its own 12 Node.js checks.

**Current version: v1.0.0** is the first stable release. It adds the fast `bibo/launcher.py` (used by `bibo.cmd`), the final speed work and benchmark protocol that meet the v1.0 targets (0.8x-1.1x of CPython on the compute benchmarks and 0.055 s launcher startup through the launcher; the `python -m bibo` startup row stays as a 1.6x reference), and complete documentation for the whole language, the ten standard library modules, the hardened web toolkit (body limits, CSRF, passwords, `for-else`), the sets/bitwise/slice-step/`finally` language pack, the Bibo-built website and the VS Code extension 0.5.0. Changes for each release are listed in [CHANGELOG.md](CHANGELOG.md).

Version labels such as v0.10.0 and v0.12.0 elsewhere in the repository are historical: they mark the release that introduced a web feature, the old release notes in `docs/github/` and the benchmark files kept for comparison. They are not the current version. v1.0.0 includes all of those features, and the current results are in `tools/benchmarks/results/v1.0.0-python.json` and `v1.0.0-vm.json`. The VS Code extension is versioned separately (0.5.0); the language and installer report `1.0.0`.

## Bibo vs Python at a glance

Want to compare Bibo with Python quickly? Start here:

- **[COMPARISONS.md](docs/comparisons.md)**: speed and ease tables, what Bibo makes easier and where Python is still better.
- **[Benchmarks](tools/benchmarks/README.md)**: benchmark programs, methodology and raw results in `tools/benchmarks/results/`.
- **[Ease comparison](docs/comparisons/ease.md)**: the same small web app in Bibo and Python side by side, with line counts and real error output.

| Quick comparison | Bibo main branch | Python 3.11 | Source |
|---|---:|---:|---|
| Recursive `fib(25)` | 0.086 s | 0.077 s | [benchmarks](tools/benchmarks/README.md) |
| `while` loop, 200,000 iterations | 0.074 s | 0.088 s | [benchmarks](tools/benchmarks/README.md) |
| Launcher startup | 0.055 s | 0.057 s | [benchmarks](tools/benchmarks/README.md) |
| Small web app code size | 36 lines (22 code) | 63 lines (52 code) | [docs/comparisons/bibo/hello_web.bibo](docs/comparisons/bibo/hello_web.bibo) vs [docs/comparisons/python/hello_web.py](docs/comparisons/python/hello_web.py) |
| Dependencies for that web app | none, `web` is built in | standard library only in the compared file; Flask/FastAPI need p

[...截断...]

ip | [docs/comparisons/ease.md](docs/comparisons/ease.md) |

Bibo does not have Python's ecosystem, but through its launcher the fast backend now runs the benchmark programs in 0.8x to 1.1x of CPython's time. It is a small, readable language built from scratch for learning, small scripts and web apps whose whole implementation you can study. The web route style is Bibo's own: routes are a map, handlers are functions, templates escape values by default, and a complete notebook website in [`examples/web/notes_site.bibo`](examples/web/notes_site.bibo) shows templates, static files, SQLite, sessions and a JSON API working together.

## About this project

I am building Bibo to learn how languages are made, so the code is kept small enough to read from start to finish. A few choices follow from that goal:

- The implementation is eighteen small Python files with plain code and no parser generator.
- The standard library is written in Bibo itself (`bibo/lib/`), so it uses the same engines as your programs and doubles as reading material; only the low-level `web` and `sqlite` helpers use Python's standard library.
- Blocks use `{ }` only, so indentation does not matter. A line can continue on the next line after an operator, inside `( )` / `[ ]` or inside a map literal.
- Bibo is less strict than Python in small ways: any value can be a condition (`0`, `""`, `[]`, `{}` and `null` count as false), `+` joins text with numbers, and `*` repeats text and lists.
- Errors show the file, line, column, the source line and the exact character. When the error is inside an imported module, the file shown is that module.
- Every release includes tests, examples and a benchmark, and the numbers in the docs are the ones that were measured.

With the default fast backend and the v1.0 launcher, Bibo runs the benchmarks below in 0.8x to 1.1x of CPython's time (process startup included), down from about 3 to 40 times slower in v0.6.0. The `python -m bibo` fallback adds Python's `runpy` startup cost and is reported separately. It still does not introduce a new programming paradigm. If you need maximum speed or a large ecosystem today, Python, JavaScript or Rust are better tools. Bibo is meant for learning, small scripts and anyone curious about how a compiler, a virtual machine, a second execution backend and a tiny web framework work.

## What is in v1.0.0

- **Fast launcher (`bibo/launcher.py`):** `bibo.cmd` and the benchmark harness run the CLI with `python -S bibo/launcher.py`, skipping Python's `runpy` and `site` startup work. `python -m bibo` stays as a fallback
- **v1.0 speed results:** through the launcher every compute benchmark is 0.8x-1.1x of CPython 3.11 (`fib(25)` 0.086 s vs 0.077 s, loops 0.074-0.075 s, closures 0.081 s, string build 0.058 s, map ops 0.103 s) and launcher startup is 0.055 s vs 0.057 s; all v1.0 targets are met. The `python -m bibo` startup row (0.094 s, 1.6x) stays in the docs as a reference
- **Final speed work:** pure-integer twins share one depth check across self-calls in the same statement, and top-level calls to a leaf function returned by a known factory skip the generic call checks; error lines, columns, traces and recursion limits stay identical to the VM
- **Tests:** 648 tests on both engines; `tests/test_v10.py` adds cases for leaf factory calls, shared depth-check errors and the fast launcher
- **Request body limits:** `web.max_body_size(app, bytes)` caps request bodies and uploads with `413 Payload too large` (2 MB by default; `0` or `null` turns the limit off). The local server checks `Content-Length` before reading the body and `web.handle` follows the same rule; `web.on_error(app, 413, fn)` customizes the page
- **CSRF protection:** `web.csrf_token(req)`, `web.csrf_field(req)` and `web.check_csrf(req)` protect session forms; the token can come from a form `_csrf` field, a JSON body's `_csrf` or the `X-CSRF-Token` header. Bibo Notes now includes the hidden field in its forms, checks every form POST and shows