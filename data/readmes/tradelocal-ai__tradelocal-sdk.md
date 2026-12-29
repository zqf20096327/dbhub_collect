# TradeLocal SDK (`tradelocal-sdk`)

Official **MIT-licensed SDK** for building **TradeLocal.ai** **Local Agents** and **Deterministic Plugins**.

> **Probabilistic upstream, deterministic downstream.**
> **Agents think. Plugins compute. You pull the trigger.**

*Created by Stoic Edge.*

- **SDK License:** MIT ([`LICENSE`](LICENSE)) — schemas, validator & self-test CLI, read-only MCP server, 3 Day-1 showcase Local Agents, and 21 starter Deterministic Plugins across all 11 canonical sockets.
- **Host App:** TradeLocal.ai Core is proprietary Closed-Core (**Free Core `$0` forever** with zero artificial caps on local features; optional TradeLocal Pro at `$29/mo` or `$249/yr`; users own `data/trading.db` 100% forever).
- **Zero Core Leakage:** This repository contains zero `core/`, `ui/`, `plugins_official/`, or `data/` files.

---

## Quick Start (AI-Proof Self-Test CLI)

```bash
# Run the full SDK test suite
pytest -q

# Validate + execute every deterministic starter plugin against fixture data
python3 -m tradelocal_sdk test --all plugins --json

# Validate + math-first dry-run every showcase Local Agent (with R-Only privacy check)
python3 -m tradelocal_sdk test --all agents --json

# Test a single custom plugin or Local Agent before installing it
python3 -m tradelocal_sdk test ./agents/rule-auditor --json
python3 -m tradelocal_sdk test ./plugins/ema-crossover-atr-strategy --json
python3 -m tradelocal_sdk test ./plugins/obsidian-london-orb-pack --json

# Static schema & security audit only
python3 -m tradelocal_sdk validate --all plugins --json

# Start the read-only MIT MCP server for AI coding assistants (Claude Code, Cursor, Codex, Antigravity)
python3 -m tradelocal_sdk mcp-config --json
python3 -m tradelocal_sdk mcp
```

---

## 2-Layer Extensibility Architecture (11 Canonical Sockets)

TradeLocal.ai never AI-washes deterministic utilities as "Agents." Every module declares an explicit `kind` (`"plugin"` vs. `"agent"`):

| Layer | Socket (Aliases) | Runtime | Runs On | What It Builds |
| :--- | :--- | :--- | :--- | :--- |
| **Upstream · Local Agents** (`kind: "agent"`) | **`agent`** *(`ai_pack`, `ai_prompt_pack`)* | Declarative JSON (`agent.json`) | Desktop (`Agents ⌘J`) | Bounded, math-first Local Agents invoking strictly allowlisted read-only `tradelocal-mcp` tools (`sql_access: "readonly_uri"`, `privacy_mode_default: true`, `max_steps: 1..6`, `ai_execution: false`) |
| **Downstream · Deterministic Plugins** (`kind: "plugin"`) | **`indicator`** *(`chart_study`)* | Universal JS (`indicator.js`) | Web + Desktop | Custom chart overlays, lines, shaded zones, and markers |
| | **`panel`** *(`workspace_panel`)* | Universal JS (`panel.js`) or Declarative JSON (`panel.json`) | Web + Desktop | Custom side panels & live calculators (zero-script declarative JSON runs safely under Restricted Mode ON) |
| | **`data`** *(`data_provider`, `event_source`)* | Local Python (`plugin.py`, TET contract) | Desktop | Custom OHLCV data feeds (`transform_query -> extract_raw -> normalize_records` with `as_of_ts_utc` hygiene) & chart timeline events |
| | **`broker`** *(`broker_connector`, `broker_csv_adapter`)* | Local Python (`connector.json` + `plugin.py`) or CSV `adapter.json` | Desktop | Local loopback (`127.0.0.1`) broker connectors and CSV adapters (human-in-the-loop, `ai_execution: false`) |
| | **`alert`** *(`trigger`)* | JS (`alert.js`) / Python (`plugin.py`) + `alert.json` | Web + Desktop | Background deterministic watchlist rules firing desktop notifications and local Discord/Slack/Telegram/ntfy webhooks |
| | **`strategy`** | JS (`strategy.js`) / Python (`plugin.py`) + `strategy.json` | Web + Desktop | Pure-math zero-lookahead bar-by-bar backtesters with stops, targets, sizing, equity curve, MAE/MFE, and Monte Carlo |
| | **`scanner`** *(`screener_rule`)* | JS (`scanner.js`) / Python (`plugin.py`) + `scanner.json` | Web + Desktop | Multi-symbol deterministic screening across 50 to 10,000 symbols into a clickable results table |
| | **`grader`** *(`journal_rule`)* | JS (`grader.js`) / Python (`plugin.py`) + `grader.json` | Web + Desktop | Post-import auto-tagging (`Revenge Risk`), `A+/A/B/C` playbook grading, and informational FIFO/LIFO/HIFO tax-lot summaries |
| | **`chart_tool`** | Pure JS (`chart_tool.js` via `entrypoint_chart_tool`) + `chart_tool.json` | Web + Desktop | Interactive drag-on-chart tools (`computePrimitives(drawing, bars, { ta })`) such as 1R Risk Boxes and Anchored VWAP |
| | **`pack`** | Pure JSON (`pack.json` ONLY — zero code) | Web + Desktop | 1-click theme + layout + playbook setup bundles with optional `via` referral code metadata (`Restricted Mode: ON` safe) |

---

## Day-1 Showcase Local Agents (`agents/`)

All 3 showcase Local Agents are pure Tier A declarative JSON specs safe under **Restricted Mode: ON**, **Airplane Mode: ON**, and **R-Only Privacy Mode**:

1. **`agents/rule-auditor`** — Behavioral & Rule Auditor (`post_session_debrief` + `tilt_rule_break_audit` modes; Cost of Tilt, cap breaches, MAE/MFE exit leaks).
2. **`agents/pre-market-prep`** — Pre-Market Prep (`daily_guardrail_card` <160-word checklist from drawdown headroom, session leaks, cached bars, and catalyst pins).
3. **`agents/thesis-premortem`** — Adversarial Filing & Thesis Pre-Mortem (Bull structural conditions · Bear counter-thesis · Risk Manager R-multiple audit; zero buy/sell calls).

---

## What Is Included

| Path | Contents |
| :--- | :--- |
| `schemas/manifest.schema.json` | JSON Schema Draft 2020-12 for SDK manifests (`kind: "plugin" \| "agent"`, all 11 canonical sockets + aliases, `entrypoint_chart_tool`, zero-code `pack` rules) |
| `schemas/agent.schema.json` | JSON Schema Draft 2020-12 for Tier A declarative `agent.json` specs & the 10 read-only `tradelocal-mcp` tools |
| `schemas/panel.schema.json` | JSON Schema Draft 2020-12 for zero-JS declarative `panel.json` side panels |
| `schemas/adapter.schema.json` | JSON Schema Draft 2020-12 for Tier A declarative broker CSV `adapter.json` |
| `schemas/alert.schema.json` | JSON Schema Draft 2020-12 for `alert.json` watchlist trigger rules & cooldowns |
| `schemas/strategy.schema.json` | JSON Schema Draft 2020-12 for `strategy.json` zero-lookahead backtest metadata & risk defaults |
| `schemas/scanner.schema.json` | JSON Schema Draft 2020-12 for `scanner.json` multi-symbol filter predicates & ranking |
| `schemas/grader.schema.json` | JSON Schema Draft 2020-12 for `grader.json` auto-tags, `A+/A/B/C` rubric, and tax-lot mode |
| `schemas/chart_tool.schema.json` | JSON Schema Draft 2020-12 for `chart_tool.json` interactive drag-on-chart tool specs |
| `schemas/pack.schema.json` | JSON Schema Draft 2020-12 for zero-code `pack.json` theme + layout + playbook bundles |
| `tradelocal_sdk/validator.py` | Standalone pure-stdlib schema, anti-AI-washing, zero-code `pack`, cleanroom, and AST security validator (`--json`) |
| `tradelocal_sdk/tester.py` | End-to-end self-test runner executing JS, Python TET, zero-lookahead strategy, 1k-symbol scanner, grader, `chart_tool`, pure-JSON `pack`, and Local Agent dry-runs (`--json`) |
| `tradelocal_sdk/mcp_server.py` | Read-only MIT JSON-RPC 2.0 stdio MCP server (7 resources, 4 tools, 4 prompts) |
| `tradelocal_sdk/ta.mjs` | Zero-dependency MIT technical analysis helpers (`ctx.ta`: 15 frozen functions) |
| `agents/` | 3 official Day-1 Free Core Showcase Local Agents (`rule-auditor`, `pre-market-prep`, `thesis-premortem`) |
| `plugins/` | 21 official starter Deterministic Plugins covering all plugin sockets (`ema-ribbon-study`, `session-levels-lite`, `example-declarative-panel`, `example-tet-data-provider`, `tradelocal-news-calendar`, `tradelocal-edgar-events`, `local-gateway-reference`, 6 broker CSV adapters, `trader-review-prompts`, `example-chart-study`, `watchlist-ema-rsi-alert`, `ema-crossover-atr-strategy`, `momentum-regime-scanner`, `revenge-risk-and-grade-rule`, `multi-target-1r-and-avwap-tool`, `obsidian-london-orb-pack`) |
| `tests/test_sdk.py` | Automated validation, execution, anti-AI-washing, zero-lookahead, and security boundary tests |

Contact: `TradeLocal.ai <hello@tradelocal.ai>`.
