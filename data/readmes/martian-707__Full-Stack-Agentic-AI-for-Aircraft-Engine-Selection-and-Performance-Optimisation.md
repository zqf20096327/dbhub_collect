# Vector 707 | Agentic AI for aircraft engine selection

Which documented engine configuration meets a specified rating, and does it remain the preferred option when fuel prices or operating assumptions change?

Vector 707 is a local decision-support application for preliminary fleet studies. It combines aircraft and engine reference data with a user-supplied mission. A bounded agent checks the evidence, runs comparisons and tests the result under alternative objectives. Every analysis exposes the tools used, input assumptions and source links.

![Vector 707 illustrative Dreamliner comparison and turbofan schematic](docs/overview.svg)

[One-page case study](examples/Vector-707-case-study.pdf) · [Engineering method](docs/method.md) · [Source register](docs/sources.md) · [API and agent](docs/agent.md) · [Example results](examples/Dreamliner-results.csv) · [GitHub upload guide](docs/github.md)

## Run locally

**Quick preview** — Download the repository ZIP, extract it and open [dist/Vector-707.html](dist/Vector-707.html) in a browser. It contains the data, intent model, calculation tools, fonts and interface. It works offline. Download the HTML before opening it, as GitHub displays the source.

**Full stack** — Install [Node.js 24 or later](https://nodejs.org/). On Windows, double-click `START-WINDOWS.bat`. Alternatively, open a terminal in the extracted folder and run

```sh
node server.mjs
```

Open [127.0.0.1:7077](http://127.0.0.1:7077). Stop the server with Ctrl+C. The core application has no package installation step and needs no account or API key.

| Capability | Single HTML file | Local server |
|---|---|---|
| Published catalogue, conditional screening and charts | Yes | Yes |
| Intent classifier, policy agent and decision review | Yes | Yes |
| CSV input, HTML report, CSV and JSON export | Yes | Yes |
| Saved runs | Browser storage if permitted, up to 30 | SQLite, most recent 100 listed |
| HTTP API and optional Ollama tool calling | No | Yes |

The first view is a local worked example. Click **Run analysis** to record a run. Only the full server edition connects to a configured language model.

## Five-minute walkthrough

1. Start with the Boeing 787-10. Open **View inputs** to inspect the fictional fuel and other costs. The stated rating screen is 340 kN per engine.
2. Select **Review alternative objectives**. The lowest-fuel option uses 1,400 kg less fuel in the example but costs USD 84.56 more per flight. Both options are on the cost and CO₂ frontier.
3. Choose **Fuel at $1.02/kg** and review the proposal before accepting it. The lowest-cost choice changes. A **Test price** button also runs the corresponding price case.
4. Ask for `787-9 highest thrust`. The tool preserves tied ratings. Open a row for its build assumptions. Next choose the 777-9 and run a compatibility review. Vector reports the GE9X family and withholds a model ranking.
5. Choose **Examples** for the A320neo and A350-900 cases. Inspect **Agent trace** for executed actions. **Export report** creates a portable HTML report, a results CSV or a full run JSON. The HTML report can be printed to PDF.

These cases demonstrate the method. Fuel, payload, mass assumptions, prices and non-fuel costs are fictional. The examples cannot establish actual savings or a commercial preference between manufacturers.

## Analyse your own mission

Choose an aircraft, then **New case**. Enter a mission name, sector length in nautical miles, payload in tonnes and a source or assumption set. A fresh case clears previous flight inputs. Switching aircraft also clears them.

Enter total block fuel consumed by the aircraft in kg and comparable other cost in USD per flight for each candidate. Exclude fuel and carbon from other cost. Use **CSV template** for a batch, preserve the identification columns, then **Import inputs**. Review the data before applying it. Set the objective, prices and optional minimum thrust. Use the same route, payload, weather, build assumptions and cost boundaries across candidates.

For a reproducible import, choose 787-10 and use [the example CSV](examples/Dreamliner-inputs.csv). Enter 4,200 nm, 32 t payload, 230 t take-off mass, 340 kN, USD 0.85/kg and USD 60/t CO₂. Label the source as fictional. The example menu already supplies these inputs with an illustrative flag.

## Coverage and boundaries

The [catalogue](data/aircraft_engine_catalogue_707.csv) covers 13 aircraft models across five families. The extra A320neo selector compares two documented factory configurations.

| Aircraft | Scope in this version |
|---|---|
| A320-251N and A320-271N | LEAP-1A26 and PW1127G-JM on their respective aircraft |
| A350-900 and A350-1000 | Trent XWB-75, -84 and -84EP on the -900 with the applicable configuration, -97 on the -1000 |
| 787-8, -9 and -10 Dreamliner | 46 aircraft and model records across the GEnx-1B and Trent 1000 families |
| 777-8 and -9 | GE9X family information only |
| 737-7, -8, -9 and -10 | LEAP-1B family information only |

The 52 specific pairings are drawn from selected published data sheet revisions. The remaining six entries are manufacturer programme descriptions. A family description cannot establish an individual installation, status or in-service availability. The snapshot does not cover every certified modification. Check the current data before relying on a pairing.

## Optional language model

The default agent uses a small supervised intent classifier, explicit field parsing and a state-dependent tool policy. For language-model proposals and tool selection, run [Ollama](https://docs.ollama.com/capabilities/tool-calling) locally with a model that supports tools. Choose a locally installed model and restart the server. In PowerShell

```powershell
ollama list
$env:OLLAMA_MODEL = Read-Host "Exact local tool-capable model name"
node server.mjs
```

In a POSIX shell

```sh
ollama list
printf 'Local model name: '
read -r OLLAMA_MODEL
export OLLAMA_MODEL
node server.mjs
```

The status button shows whether a model name is configured. Check the trace to see which actions the model actually selected. The local tool policy continues if a model is unavailable or returns an invalid action. The optional model can see submitted prompts and analytical observations. Use a local model suitable for your data. [Details of model inputs and limits](docs/agent.md).

## Reproduce and check

```sh
npm run check
```

This rebuilds the portable file, runs the Node tests and regenerates the calculated example outputs and overview figure. The PDF is a static companion. The suite covers all aircraft selectors, data gaps, units, Pareto dominance, ties, robustness, export safety, CSV validation, API behaviour, persistence and tool routing. The Ollama tests use a simulated HTTP transport. [Prompt checks](examples/prompt-checks.json) are developer-written regression cases. They give no independent estimate of language accuracy.

This application binds to loopback for single-user research. Keep the database and proprietary exports private. Never use this screening tool for dispatch, certification, installation approval or flight planning.

Fonts are DM Sans and DM Mono, with selected Lucide icons. Their notices are included in [web/assets](web/assets/). The turbofan illustration is an original schematic and carries no dimensional information.
