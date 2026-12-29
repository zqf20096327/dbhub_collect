<div align="center">

<img src="docs/logo.png" alt="Bloodforge" width="92" />

<h1>Bloodforge</h1>

<p><strong>Measure HTTP/1.1 throughput, latency, and errors from one native executable.</strong></p>

<p>Run repeatable simulations, watch live load tests in a GPU dashboard, or enforce latency and error budgets in CI — with local SQLite history and instant report exports.</p>

<p>
  <a href="https://github.com/anomalyco/blood/releases/tag/v0.0.23"><img src="https://img.shields.io/badge/Blood-0.0.23-dc1f3a?style=for-the-badge&labelColor=18181b" alt="Blood 0.0.23" /></a>
  <a href="windows/build.ps1"><img src="https://img.shields.io/badge/Platform-Windows%20x64-27272a?style=for-the-badge&labelColor=18181b" alt="Windows x64" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-27272a?style=for-the-badge&labelColor=18181b" alt="License MIT" /></a>
</p>
<p>
  <a href="#dashboard"><img src="https://img.shields.io/badge/Dashboard-Direct3D%2012%20GPU-dc1f3a?style=for-the-badge&labelColor=18181b" alt="Dashboard Direct3D 12 GPU" /></a>
  <a href="#history-and-diff"><img src="https://img.shields.io/badge/Storage-SQLite%20History-27272a?style=for-the-badge&labelColor=18181b" alt="Storage SQLite History" /></a>
</p>

<p>
  <a href="https://github.com/luciaans/Bloodforge/releases/download/v0.1.0/bloodforge-v0.1.0-windows-x64.zip"><strong>Download v0.1.0 for Windows x64</strong></a> ·
  <a href="https://github.com/luciaans/Bloodforge/releases/download/v0.1.0/bloodforge-v0.1.0-windows-x64.zip.sha256">SHA-256</a> ·
  <a href="#windows-zip">Verify and extract</a> ·
  <a href="https://github.com/luciaans/Bloodforge/actions/workflows/ci.yml">Bloodforge CI</a>
</p>

<p>
  <a href="#quick-start">Quick start</a> ·
  <a href="#build-from-source">Build</a> ·
  <a href="#first-live-test">Live HTTP</a> ·
  <a href="#scenarios">Scenarios</a> ·
  <a href="#cli-reference">CLI</a> ·
  <a href="#dashboard">Dashboard</a> ·
  <a href="#history-and-diff">History</a> ·
  <a href="#export-reports">Reports</a> ·
  <a href="#github-actions">CI</a> ·
  <a href="#troubleshooting">Troubleshooting</a>
</p>

</div>

![Bloodforge showing a seven-second staged simulation, throughput, latency percentiles, response counts and success rate](docs/dashboard.png)

**Status** — Experimental. The compiler is pre-alpha. Windows x64 is the tested platform. Bloodforge accepts plain HTTP only, including redirect destinations. Use a local test fixture or a service you have explicit permission to test. Keep production credentials and sensitive data out of scenarios.

## Quick start

Already have `bloodforge.exe`? Open PowerShell in the repository root. Otherwise [build it](#build-from-source) first. The example files are included in this repository.

```powershell
.\bloodforge.exe run --config examples/stages.json --dry-run --seed 42
```

The dashboard opens on the final results. The simulation schedules **120 requests in seven seconds of virtual time** without contacting a server. Expect a peak of 40 req/s, an average of 17.143 req/s and zero errors. Press Esc to close.

To get a machine-readable report and exit immediately, run the shorter health scenario.

```powershell
.\bloodforge.exe run --config examples/health.json --dry-run --seed 42 --no-ui --out report.json
$LASTEXITCODE
Get-Content report.json -Raw | ConvertFrom-Json | Format-List
```

With this seed the [reference report](examples/health.baseline.json) contains 1,000 requests, p95 of 4,319 µs, p99 of 4,479 µs and exit code 0. These numbers come from the mock transport. They say nothing about the speed of your server.

## Windows ZIP

The [0.1.0 release notes](CHANGELOG.md) describe the Windows x64 package. If you have the ZIP and checksum file, place both in the same directory. In PowerShell, verify the ZIP before extracting it into a fresh directory.

```powershell
$zip = 'bloodforge-v0.1.0-windows-x64.zip'
$expected = ((Get-Content "$zip.sha256" -Raw) -split '\s+')[0]
if ((Get-FileHash -Algorithm SHA256 $zip).Hash -ne $expected) { throw 'Checksum mismatch' }
Expand-Archive $zip -DestinationPath .\bloodforge-v0.1.0
Set-Location .\bloodforge-v0.1.0
.\bloodforge.exe run --config examples/health.json --dry-run --seed 42 --no-ui
```

Use a checksum from a trusted source. The ZIP is unsigned. If Windows reports a missing `VCRUNTIME140.dll`, install the [Microsoft Visual C++ x64 Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist?view=msvc-170). The ZIP includes the executable, examples, usage documentation and notices. Source links and build instructions below refer to the full repository.

## Build from source

### Windows x64

Install Git, [Blood 0.0.23](https://github.com/anomalyco/blood/releases/tag/v0.0.23), LLVM with Clang 16+ and `lld-link`, Visual Studio Build Tools with **Desktop development with C++**, and a Windows 10 or 11 SDK. See the [upstream Windows guide](https://github.com/anomalyco/blood/blob/v0.0.23/docs/windows-bootstrap.md). Open an x64 Developer PowerShell with Blood and LLVM on PATH.

```powershell
git clone https://github.com/luciaans/Bloodforge.git
Set-Location Bloodforge
blood --version
clang --version
blood pkg fetch
blood check
blood test --frozen
blood lint --frozen
.\windows\build.ps1
```

`package.blood` pins the compiler and `package.lock` records the dependencies. The first fetch requires network access. Run `blood check` once before using `--frozen` in a fresh workspace. Some tests start an HTTP listener on an ephemeral loopback port.

The [Windows build script](windows/build.ps1) builds a release executable and embeds [nine icon sizes](windows/bloodforge.ico). Close older instances before replacing the binary. A plain `blood build --release -o bloodforge.exe` skips the icon step. The desktop renderer uses Direct3D 12. Running the executable does not require a separate database server or a Blood compiler.

To package the current build, run `.\windows\package.ps1` with the official Blood SDK on PATH. It writes the ZIP and its SHA-256 file to `dist/`. Successful main-branch builds also save these files in the `bloodforge-portable-windows-x64` Actions artifact.

### Linux, WSL2 and macOS

These builds have not been validated for this project. For WSL2, run `wsl --install -d Ubuntu` in elevated PowerShell and open Ubuntu. Follow the [Blood installation guide](https://github.com/anomalyco/blood/tree/v0.0.23) for your platform and use version 0.0.23. The executable links Blood UI even with `--no-ui`. Linux therefore needs the [UI native libraries](https://github.com/anomalyco/blood/blob/v0.0.23/pkg/ui/package.blood), including Vulkan and wgpu-native.

```sh
blood pkg fetch
blood check
blood test --frozen
blood build --release -o bloodforge
./bloodforge run --config examples/health.json --dry-run --seed 42 --no-ui
```

## First live test

Use two terminals. In the first, start this optional Node.js fixture. It serves a two-byte response on loopback and does not expose files from your working directory.

```powershell
node -e "require('node:http').createServer((req,res)=>res.end('ok')).listen(8080,'127.0.0.1')"
```

In a second PowerShell window, confirm that the server responds, then start with a small load.

```powershell
curl.exe -i http://127.0.0.1:8080/health
.\bloodforge.exe run http://127.0.0.1:8080/health --rate 5/s --max-in-flight 2 -d 10s --error-rate-pct-lt 1 --min-rps 4
```

The target is 50 requests. Watch the dashboard, then close it and check `$LASTEXITCODE`. Add `--no-ui` to return to the prompt automatically. Stop the fixture with Ctrl+C in its own terminal when finished.

## Scenarios

| Question | Load model | Example |
| --- | --- | --- |
| How much work can eight clients complete? | Closed loop | `-c 8 -d 10s --think-time 20ms` |
| Can the service keep up with a fixed arrival rate? | Open loop | `--rate 100/s --max-in-flight 20 -d 30s` |
| What happens during a spike and recovery? | Staged open loop | `--config examples/stages.json` |

In a **closed loop**, each virtual user waits for its response and optional think time before starting the next request. Throughput can fall as the server slows down.

In an **open loop**, arrivals follow an absolute schedule. Reported latency includes waiting for capacity. Requests that cannot start before the deadline are omitted. Pair an error threshold with `--min-rps` so a run with too little traffic cannot pass on error rate alone.

### JSON configuration

The following is the complete [health example](examples/health.json). Unknown fields are rejected. CLI options override corresponding JSON settings.

```json
{
  "name": "local-health",
  "target": {
    "method": "GET",
    "url": "http://127.0.0.1:8080/health",
    "timeout_ms": 2000
  },
  "load": {
    "mode": "open_loop",
    "duration": "1s",
    "target_rps": 1000,
    "max_in_flight": 50
  },
  "thresholds": {
    "p95_ms_lt": 80,
    "p99_ms_lt": 150,
    "error_rate_pct_lt": 0.5,
    "min_rps": 980
  }
}
```

### Staged open-loop load

```powershell
.\bloodforge.exe run --config examples/stages.json --dry-run --seed 42 --no-ui --out stages.csv
```

| Virtual time | Target rate | Scheduled requests |
| --- | --- | ---: |
| 0–2 s | Ramp from 0 to 20 req/s | 20 |
| 2–4 s | Hold 20 req/s | 40 |
| 4–4.5 s | Rise to 60 req/s | 20 |
| 4.5–5 s | Return to 20 req/s | 20 |
| 5–7 s | Ramp down to zero | 20 |

The example schedules 120 requests over seven seconds. The expected counts per second are 5, 15, 20, 20, 40, 15 and 5. Remove `--no-ui` for the dashboard. For live traffic, start a local service at the configured URL and remove `--dry-run`.

Each `load.stages` entry specifies a positive `duration` and the `target_rps` at its end. Rates change linearly from the previous target, starting at `load.target_rps` (default zero). Repeat a target to sustain it, use short ramps for a spike, or repeat zero for an idle interval. The scheduler places requests at the midpoints of the cumulative request count and carries fractions across stages. An exact half request at the end is rounded down.

Use `open_loop` and omit `load.duration`, `--duration`, `--rate` and `--vus` with stages. The combined duration is limited to 24 hours and rates to 0–1,000,000 requests/s. The concurrency cap and thresholds apply to the whole run, including idle intervals.

## CLI reference

```text
bloodforge run [URL] [--config FILE] [OPTIONS]
bloodforge history [--limit N] [--db FILE]
bloodforge diff BASE_ID CURRENT_ID [--db FILE]
bloodforge export RUN_ID [--format json|md|csv|html] [--out FILE] [--db FILE]
```

### Request and load options

| CLI option | Scenario field | Meaning and default |
| --- | --- | --- |
| `--config FILE` | — | Read a JSON scenario. `name` defaults to `benchmark`. |
| `URL` | `target.url` | Required HTTP URL, either positional immediately after `run` or in JSON. |
| `-X`, `--method` | `target.method` | GET by default. Also HEAD, POST, PUT, PATCH and DELETE. |
| `-H "Name: value"` | `target.headers` | Repeat for multiple headers. JSON uses a string-to-string object. |
| `--body TEXT` | `target.body` | Inline request body. Choose one body source. |
| `--body-file FILE` | `target.body_file` | Read bytes relative to the current working directory. |
| `--timeout 2s` | `target.timeout_ms` | Per-hop timeout, 1–3,600,000 ms. Default 2,000 ms. |
| JSON only | `target.max_redirects` | 0–20, default 0. HTTPS redirects are blocked. |
| `-c N`, `--vus N` | `load.vus` | Closed loop, 1–1,000 users. Default 1. |
| `--think-time 10ms` | `load.think_time_ms` | Closed-loop wait, default 0. |
| `--rate N/s` | `load.target_rps` | Open loop, 1–1,000,000 requests/s for a constant rate. |
| `--max-in-flight N` | `load.max_in_flight` | Open-loop concurrency cap, 1–1,000. Default 50. |
| `-d`, `--duration` | `load.duration` | Default 10s, maximum 24 hours. Use integer `ms` or `s`. |
| `--dry-run` | — | Use the deterministic mock transport and virtual clock. Successful bodies have 128 bytes. Service times range from 500 to 4,500 µs. |
| `--seed N` | — | Unsigned simulation seed, default 0. |
| `--no-ui` | — | Run in the terminal and return after reporting. |
| `--out FILE` | — | Choose the report format by filename extension. |
| `--db FILE` | — | Select the SQLite history file. Default `.bloodforge/history.db`. |

### Thresholds and exit codes

**A PASS only means the configured thresholds passed.** There are no implicit thresholds. With none set, even a run with all requests timing out can return 0. The dashboard labels that case `ALL FAILED`. Set an explicit error limit for automation.

| Flag | JSON under `thresholds` | Passing condition |
| --- | --- | --- |
| `--p95-ms-lt 80` | `p95_ms_lt` | p95 < 80 ms |
| `--p99-ms-lt 150` | `p99_ms_lt` | p99 < 150 ms |
| `--error-rate-pct-lt 1` | `error_rate_pct_lt` | Error percentage < 1 |
| `--min-rps 90` | `min_rps` | Requests/s ≥ 90 |

| Exit | Meaning |
| ---: | --- |
| 0 | Completed and passed all configured limits, or a successful history, diff or export command. |
| 1 | Invalid input, operational error or interrupted benchmark. |
| 2 | Completed with at least one threshold violation. The report is still available. |

HTTP 200–399 counts as success. Other statuses and transport failures count as errors. Timeouts are a subset of errors. Bytes count response payloads. Rates use the scheduled duration or elapsed time for an interrupted run. The bounded histogram has 7,424 counters with 128 steps per doubling. Percentiles use the selected bucket's upper bound capped at the observed maximum.

## Dashboard

| Control | Effect |
| --- | --- |
| Space | Freeze or resume the display. Live traffic continues. After completion, toggle the rotating globe. |
| Zoom + | Narrow the visible time range, down to one second. |
| 1 / 2 / 3 or click p50 / p95 / p99 | Isolate one latency percentile. Repeat to restore all curves. |
| R | Reset zoom and percentile focus. |
| Esc or close | Stop a live test and save a partial report, or close completed results. |

The dashboard samples every 100 ms and plots up to 60 seconds. The legend describes the whole run. The globe uses white for successful requests and red for errors. Latency appears in **milliseconds** on the dashboard and **microseconds** in exported metrics. Divide µs by 1,000 to get ms.

## History and diff

Each run including simulations writes to `.bloodforge/history.db` relative to the current directory. Use `--db FILE` on run, history, diff or export to select a separate database. The database contains the scenario name, HTTP origin, load and threshold settings, results, per-second buckets, non-empty histogram bins and grouped errors. Request headers, URL paths and queries, body data and file names are omitted. Keep scenario names free of secrets.

```powershell
.\bloodforge.exe history --limit 10
.\bloodforge.exe diff run_123 run_456
```

`history` defaults to 10 entries and accepts limits from 1 to 1,000. Replace both IDs with values from history. The first is the baseline. Diff reports absolute and relative changes for throughput, latency and error percentage. A zero baseline has no defined percentage change. Lower latency and error rates are improvements. Higher throughput is an improvement.

## Export reports

Use `--out` during a run or export a saved run without sending more HTTP requests. Replace `RUN_ID` with an ID from `history`. Use the same `--db FILE` for all commands if you use a custom database.

```powershell
.\bloodforge.exe run --config examples/health.json --dry-run --seed 42 --no-ui --out report.html
.\bloodforge.exe history --limit 1
.\bloodforge.exe export RUN_ID --format csv --out series.csv
.\bloodforge.exe export RUN_ID --format md
.\bloodforge.exe export RUN_ID --out report.json
```

`export` infers the format from the file extension. If both options are present they must agree. Without `--out`, specify `--format` to write to stdout. A successful export exits with 0 even if the original benchmark failed.

HTML includes the summary, threshold violations and per-second table in one offline file. CSV contains `sec_offset,rps,errors,p50_us,p95_us,p99_us` in chronological order. Offsets start at zero. The final interval uses its actual duration to calculate requests per second. JSON and Markdown contain the summary.

## GitHub Actions

The [CI workflow](.github/workflows/ci.yml) runs on pull requests, pushes to `main` and manual dispatch. It checks the Windows SDK archive against the pinned SHA-256, fetches locked packages, checks, tests, lints, builds the Windows executable and exercises the report action. The benchmark runs headlessly with `examples/health.json`, `--dry-run` and seed 42.

Find the Markdown comparison under **Actions → Bloodforge CI → run summary**. The `bloodforge-windows-x64` artifact contains `bloodforge.exe` and `report.json` for seven days. A threshold failure still produces the report and marks the build failed. An invalid scenario or broken build can stop the job before an artifact exists. CI artifacts are unsigned development builds.

**What the comparison measures.** The reference is the checked-in [seeded JSON report](examples/health.baseline.json). This checks the simulation and reporting pipeline. Use live HTTP for server performance testing. The delta is current minus baseline. Higher throughput and lower latency or errors are improvements. A relative change from zero is shown as `n/a`. Only the configured thresholds determine the benchmark exit code.

The action marks apparent speedups for `review` if the error rate or timeout count increased. Failed requests contribute to throughput and latency. For example, the following command simulates 874 timeouts in 1,000 requests. The p95 falls to 1 ms because of the timeout. Expect exit code 2 and a saved report.

```powershell
.\bloodforge.exe run --config examples/health.json --dry-run --seed 42 --timeout 1ms --no-ui --out report.json
$LASTEXITCODE
```

### Reuse the report action

The [bloodforge-action](action.yml) consumes JSON strings from a previous step. It requires no npm install. The benchmark executable and scenario must already be available. This example uses a Windows runner with the checkout and the executable in the workspace. Replace `FULL_COMMIT_SHA` with a reviewed commit containing the action when using it from another repository. Inside this repository use `uses: ./`.

```yaml
- name: Read the report and baseline
  id: metrics
  shell: pwsh
  run: |
    "current=$(Get-Content report.json -Raw | ConvertFrom-Json | ConvertTo-Json -Compress)" >> $env:GITHUB_OUTPUT
    "base=$(Get-Content examples/health.baseline.json -Raw | ConvertFrom-Json | ConvertTo-Json -Compress)" >> $env:GITHUB_OUTPUT
- uses: luciaans/Bloodforge@FULL_COMMIT_SHA
  with:
    report: ${{ steps.metrics.outputs.current }}
    baseline: ${{ steps.metrics.outputs.base }}
```

| Input | Required | Purpose |
| --- | --- | --- |
| `report` | Yes | Completed JSON report. Partial runs are rejected. |
| `baseline` | No | Enables the diff. Mode, dry-run flag and duration must match. Use the same workload, seed and environment for meaningful comparisons. |
| `token` | No | Enables one updatable bot comment on same-repository `pull_request` events. Omit it for summary-only use. |

For PR comments, follow the separate `comment` job in the [workflow](.github/workflows/ci.yml). Only that job requests `pull-requests: write`. It checks out the PR **base** commit and passes `github.token` to the trusted action. The renderer publishes numeric results and fixed labels only. Forks and Dependabot get the build summary without a comment. The base branch needs the action and baseline before comments can appear. No release is published by this workflow.

### Refresh the baseline

Only regenerate after reviewing intentional changes to the simulation or scenario. Check the diff before committing. Keep the seed and input flags in sync with CI.

```powershell
.\bloodforge.exe run --config examples/health.json --dry-run --seed 42 --no-ui --out examples/health.baseline.json
git diff -- examples/health.baseline.json
```

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| `blood` is not recognized | Reopen the x64 developer shell. Run `Get-Command blood, clang, lld-link` and verify Blood 0.0.23. |
| Missing package provenance receipt | Run `blood pkg fetch`, then `blood check` without `--frozen` to initialize the workspace. |
| Missing SDK headers or linker errors | Confirm the C++ workload, Windows SDK and LLVM are installed, and use an x64 Developer PowerShell. |
| No window or a graphics error | Use `--no-ui`. Check GPU driver support for Direct3D 12 before trying the dashboard again. |
| All requests time out | Confirm the exact URL and port with `curl.exe -i`. Try the loopback fixture above at 5 req/s. Check the server logs and response size before increasing concurrency. |
| `PASS` with errors | Configure `--error-rate-pct-lt 1` and a realistic `--min-rps`. Thresholds are optional. |
| Run missing from history | Check the working directory and pass the same `--db FILE` to each command. |
| CLI stays open after the report | Close the dashboard or use `--no-ui` in scripts. |

## Project map

| Path | Responsibility |
| --- | --- |
| [src/main.blood](src/main.blood), [config](src/config.blood) | Commands, scenario parsing, validation and exit codes |
| [scheduler](src/scheduler.blood), [lifecycle](src/lifecycle.blood), [reactor](src/reactor.blood) | Arrival deadlines, worker admission, cancellation and HTTP connections |
| [effects](src/effects.blood) | Live and simulated transport |
| [metrics](src/metrics.blood), [gate](src/gate.blood) | Latency histogram, summaries and thresholds |
| [telemetry](src/telemetry.blood), [dashboard](src/dashboard.blood) | Snapshots and native rendering |
| [storage](src/storage.blood), [exporter](src/exporter.blood) | SQLite history, diff and four report formats |
| [windows](windows) | Windows icon packaging and a small native window-icon bridge |

## Validation and performance

The verification suite explores scheduler admission, completion, cancellation and drain transitions with a limit of 1,000. Tests also cover staged arrivals, deterministic results, loopback HTTP, serialization and dashboard state. These checks do not establish network timing or OS scheduling guarantees.

On a Ryzen 7 6800H Windows machine, the median of three five-second loopback runs was 35,117.6 req/s for Bloodforge, 35,864.8 for oha and 29,086.4 for k6. The Bloodforge and oha ranges overlap. See the [measurements and reproduction steps](docs/benchmarks.md) and [raw data](docs/comparison.csv) before drawing conclusions. Long-duration stability and cross-platform behavior remain unverified.

## Contributing and license

Read [CONTRIBUTING.md](CONTRIBUTING.md) for local checks and the PR checklist. Bloodforge is distributed under the [MIT License](LICENSE).
