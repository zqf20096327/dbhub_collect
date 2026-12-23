# LeanETRM: Open Source ETRM (Energy Trading and Risk Management)

**An open source ETRM being built for front-to-back commodity trading.**

The product scope spans **power, gas, crude, LNG and NGLs, in multiple currencies**:
trade capture, physical operations, valuation and risk, settlements, inventory
costing and financial accounting. Current implementation covers bounded parts
of that workflow. NGL operations, full parcel/cargo accounting, ISO charge
reconciliation remain planned, alongside
the accounting gaps below. See the [practitioner coverage map](docs/front-to-back-coverage.md).

The Daybreak sunrise in the sidebar links to the workspace home page.
Choose **Theme** in the workspace header for Daybreak Grid (the default),
Foundry Daybreak or Energy Grid. All three are free and each has a light and
dark mode. See the [visual system](docs/blotter-desk.md#visual-system).

LeanETRM runs on a standard, unmodified PostgreSQL database. Exact quantity and
cash arithmetic, explicit numerical policies and retained source lineage make
calculations auditable; corrections never overwrite history. Traders, schedulers,
risk, settlements and accounting teams—and their authorized AI agents—share the
same retained business facts and explicit capability boundaries.

> **Status:** an implemented baseline with a controlled hosted deployment and
> bounded verification. See the [verified release](docs/hosted-pilot.md#verified-release-baseline)
> for the deployed version and limits. Use synthetic data for local previews;
> broader workflows and installation-specific production qualification remain open.

For a worked PPA example, follow the [PPA tester guide](docs/experimental-ppa-testing.md)
for synthetic booking, graphical break-even pricing and settlement previews.

Merged on `master` (PR #531 and PR #554; deployment qualification remains
separate):
[P&L](docs/trading-pnl.md) supports original endpoint knowledge, common-cutoff
restatement, table-backed FX reporting and North American/European reporting
clocks; [D552](docs/decisions.md#d552--first-class-user-supplied-fx-tables-connected-fx-conversion-symmetric-fx-risk-and-the-fx-markets-workspace)
adds persisted user-supplied FX spot/forward tables (`0520`), explicit
money/unit-price conversion, connected `fx_convert` curves, base/up/down FX
Delta and Gamma, Blotter/P&L/Portfolio Risk reporting translation and the
**Markets → FX markets** workspace;
[D553](docs/decisions.md#d553--positive-quote-multipliers-across-regional-commodity-modules-captured-iana-dst-gas-day-clocks-and-multi-currency-display-hygiene)
admits positive sub-unit quote multipliers (such as UK NBP pence/`therm_ec`) and
captured IANA DST gas-day clocks (`0521`) across regional commodity modules;
[D563](docs/decisions.md#d563--durable-fx-risk-job-table-pinning-and-persisted-fx_convert-custom-curve-nodes)
adds durable `risk.jobs` / `risk-worker` FX table pinning and persisted
`fx_convert` custom curve nodes (`0529`);
[D564](docs/decisions.md#d564--regional-exchange-intake-quote-multipliers-exact-therms-and-dst-power-interval-import)
adds positive `quote_multiplier` exchange intake, exact `therm_ec`/`therm_us`
(refusing bare `"therm"`), regional CSV/JSON settlement parsers/proxies
(AECO/NBP/TTF/EEX) and EPEX SPOT 60m/15m 23h/24h/25h DST power interval import
(`0530`); and
[D565](docs/decisions.md#d565--cross-currency-sidedinstrument-legs-and-bookable-fx-forward-and-fx-swap-hedges)
adds cross-currency `SidedInstrument` legs (`CurrencyCashSide`), bookable
`FxForwardInstrument` and `FxSwapInstrument` hedges with D417/D516 cross-book
unit reuse, D542 `trading_ledger.fx_trade_revisions` + official view,
`MultiCurrencyDefaultDiscounting`, Blotter explicit `fxValuation`, FX-only
sensitivity risk with durable `instrument_fx_v1` worker pinning and the
presentation-only FX deal ticket / inspection UI (`0531`). Cross-currency
commodity settlement, quanto/compo/cross-currency HRCO payoffs (Phase 4A), FX
maturity cash-settlement lifecycle,

[...截断...]

 full
[lifecycle/population qualification](docs/pnl-lifecycle-qualification.md) and
hosted deployment remain open.

The mandatory [instrument contract](docs/instrument-contracts.md) requires every
financial product to derive from `Instrument`. Futures and exchange-traded options
are the only Side-free products; all others must compose concrete Sides that own
their schedules and PV. Independent signed memberships and trade quantities remain
separate. Implemented composition and remaining qualification work are
recorded in [the plan](docs/plan.md).

Scoped API access (`D531`), bounded market reads (`D530`, `D560`), exchange file
intake and live `Risk → Margin` views (`D532`), crude parcels and custody
measurement (`D533`), landed-cost stages F1–F5 (`D544`, `D554`, `D566`, `D573`), ISO
topology/LMPs and FTR/CRR obligations, options, ARRs and credit (`D548`, `D561`,
`D567`), Raw SVI volatility surfaces with static-arbitrage checks (`D559`), and
timezone presentation are merged on `master`. Margin estimates retain exact
currency versions; daily VM requires explicit evidence. Computed crude
measurements require trusted service attestation at the native write boundary.
Hosted deployment qualification is tracked separately in [the plan](docs/plan.md).

## Core architecture

Four foundational contracts govern storage, pricing and risk across every desk:

1. **Bi-temporal ledger on stock PostgreSQL:** Every business fact and relationship
   retains independent effective-time (`effective_from`/`effective_to`) and
   commit-certified knowledge-time (`known_from`/`known_to`) coordinates on
   unmodified PostgreSQL with `track_commit_timestamp=on`—never overwriting
   history and never leaking later corrections or closes into earlier views
   (D22–D26, D375). See [historical context and temporal data](docs/context.md)
   and [architecture §7](docs/architecture.md#7-persistence-revisions-and-historical-replay).
2. **Connected calculation graph:** Primitive quotes, basis spreads, rolling
   contract selectors and custom curve recipes compile into one acyclic dependency
   graph (`DependencyPlan` / `GraphSession<T>`) with lazy paged memoization,
   reverse affected-closure traversal and copy-on-write frame advances. See
   [connected curve calculation](docs/connected-calculation.md) and the
   [graph kernel benchmark](docs/connected-graph-benchmark.md).
3. **Immutable scenario layers and ephemeral runtime contexts:** Financial
   contexts are constructed per authorized operation and released before commit
   (no saved context stores, D434–D435). Price, clock and volatility shocks are
   immutable sparse overlay layers (up to 64 levels deep) over admitted inputs;
   risk applies shocks once to a shared scenario and asks the portfolio to value
   through its normal `PV` contract. See [valuation context layers](docs/valuation-context-layers.md),
   [runtime context cutover](docs/ephemeral-context-cutover.md) and
   [nested scenarios](docs/risk-engine.md).
4. **Unit instruments, reusable Sides and external quantity scaling:** Every
   instrument values one normalized unit; signed quantities, books, parties and
   lifecycle state stay outside on `Trade`. Economic parameters marked with
   `[EconomicDefinition]` / `[IdentityField]` establish canonical equivalence so
   identical instruments (and shared immutable `Side`s across instruments) are
   evaluated once per affected scenario and scaled across applicable trades and
   books (D11, D145–D147, D417, D516). See
   [unit instruments and trade bindings](docs/instrument-contracts.md),
   [architecture §3.1 & §5.2](docs/architecture.md#31-definition-identity-and-versions)
   and the [shared scenario benchmark](docs/risk-benchmark.md).

## Feature inventory

Inventory checked against this source tree on **2026-12-08**, alongside the
graphical capability and roadmap matrix audited on **2026-12-08**. Implemented
capabilities are grouped below. Hosted activation is qualified separately; each
linked guide