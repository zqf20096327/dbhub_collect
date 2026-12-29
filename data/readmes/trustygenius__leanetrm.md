# LeanETRM: Open Source ETRM (Energy Trading and Risk Management)

LeanETRM is an open source platform for recording energy trades, valuing them and
measuring their risk. Companies that buy, sell or move energy use this kind of
software, called an ETRM, to answer everyday questions: what do we hold, what is it
worth, what happens if prices move, and what must be delivered or paid?

It covers parts of that work today for power, natural gas, crude oil and LNG:
trade capture, price curves, valuation, risk, physical scheduling and settlement.
It runs on standard, unmodified PostgreSQL, with a .NET backend and a browser
interface.

> **Status:** ready to explore and test with synthetic data, not ready for live
> trading. See [status and limits](#status-and-limits).

## Try it

You need Git and Docker. There is nothing to sign up for.

```sh
git clone https://github.com/trustygenius/leanetrm.git
cd leanetrm
docker build -f deploy/preview.Dockerfile -t leanetrm-preview .
docker run --rm -it -p 127.0.0.1:8080:8081 leanetrm-preview
```

1. When the log prints `PREVIEW_URL`, open <http://127.0.0.1:8080>. Use that exact
   address; `localhost` is refused.
2. You start as a read-only user. Open **Profile → Preview access**, choose
   **Trader** and select **Switch demo user**.
3. The Blotter, the list of trades, opens. Select **Run query** to see 33 sample
   trades.

The preview creates its own database of made-up data and deletes it when you press
Ctrl+C. On Windows, clone with `git clone -c core.autocrlf=false`, or the build fails.
To run it without Docker, see the [Quickstart](#quickstart). For a longer example, the
[PPA tester guide](docs/experimental-ppa-testing.md) books and prices a power purchase
agreement.

## Main ideas

**Trades are built from reusable parts:** Side → Instrument → Trade → Book →
Portfolio.

- A **Side** is one part of a contract, such as paying a fixed price or receiving a
  market price. It owns its schedule and its valuation.
- An **Instrument** combines Sides and is always valued for one unit. Futures and
  exchange-traded options have no Sides.
- A **Trade** holds a quantity of one or more instruments.
- A **Book** groups trades, and a **Portfolio** groups books.

See the [instrument contract](docs/instrument-contracts.md).

**Quantity stays out of the calculation.** An instrument is valued once for each
price scenario, and the result is then multiplied by the quantity of every holding.
In a [synthetic benchmark](docs/risk-benchmark.md), 50,000 holdings of one instrument
needed three valuations: base, price up and price down. The benchmark measures
calculation only, not database or service throughput.

**History is never overwritten.** Each business fact records when it applied and when
it became known. If a price for Monday is corrected on Wednesday, you can still see
what Monday looked like with Tuesday's knowledge. See
[historical context](docs/context.md).

**Risk changes the market, never the trades.** A price shock is a layer over the
original prices, and the portfolio is valued again through the same code. Curves form
a graph, so a change recalculates only what depends on it. See the
[risk engine](docs/risk-engine.md) and
[connected curves](docs/connected-calculation.md).

**People and AI agents use the same operations.** Both work within explicit
permissions, and an agent's business proposals need a person's approval. See
[assistant operations](docs/assistant-workspace.md).

The [architecture](docs/architecture.md) describes these contracts in full.

## Status and limits

LeanETRM is a working baseline, not a finished product. "Implemented" in the
inventory below means that a feature works within the limits its guide states.

Not in this version:

- **Accounting:** journals, a general ledger and period close.
- **Regulatory reporting:** no reports for any jurisdiction.
- **Power market settlement:** processing of ISO statements and charge codes.
- **Physical operations:** natural gas liquids (NGLs)

[...截断...]

, and full voyage, terminal and
  tank accounting for crude and LNG.
- **Live data:** licensed exchange, broker and market-data feeds.

Performance above 256 trades or positions has not been qualified, and any
installation needs its own qualification before production use. The
[coverage map](docs/front-to-back-coverage.md) compares what works with what remains
for each desk and commodity, and the [verified release](docs/hosted-pilot.md#verified-release-baseline)
records what has been checked in a controlled hosted deployment.

## How it is built

Most of the code is written and maintained by AI under the direction of the project's
owner. [AGENTS.md](AGENTS.md) holds the rules the AI works under. New behavior starts
with a failing test, and expected results are worked out independently of the code
being tested. [Local verification and CI](docs/verification.md) lists the checks.

## Feature inventory

Inventory checked against this source tree on **2026-12-08**, alongside the
graphical capability and roadmap matrix audited on **2026-12-08**. Implemented
capabilities are grouped below. Hosted activation is qualified separately; each
linked guide defines the supported contract and limits.

[![LeanETRM front-to-back capability and roadmap heatmap](docs/images/capability-roadmap.svg)](docs/roadmap.md)

- **GitHub zoomable breakdown (static):** [Graphical capability & roadmap map](docs/roadmap.md)
  (generated from [docs/roadmap-data.json](docs/roadmap-data.json) by `tools/render_roadmap.py`),
  with expandable tables by practitioner role and by asset class, and
  Known/Unknown Unknowns scoping gates.
- **Interactive pivot explorer:** [leanetrm.com/roadmap](https://leanetrm.com/roadmap)
  (paired site update; pivots by asset class, lifecycle stage, delivery horizon,
  Known/Unknown Unknowns and a live Desk Fit Evaluator).

### Trade capture and commercial controls

- **Trade capture:** futures, listed American and European options on futures,
  financial gas and power swaps, factor swaps, PPAs, ISO FTR/CRR/TCR/TCC
  obligations ([D561](docs/iso-ftr-obligations.md)), capability-gated ISO
  FTR/CRR options and LSE Auction Revenue Rights (ARRs)
  ([D567](docs/iso-ftr-options-arrs-credit.md)), daily operating-day ISO Virtuals &
  Convergence Bids (`INC`, `DEC`, PJM `UTC`, ERCOT `DAM PTP`;
  [D574](docs/iso-virtuals-and-utc.md), merged in PR #560), and bookable FX Forwards and
  FX Swaps (D565) with exact party references and
  retained history. **New trade** groups
  instruments by product family. From a supported
  position in the Blotter, review an amendment or run trade risk; futures and
  financial swaps also support close-out and quantity-adjustment drafts.
  General termination and novation remain open; PPA termination has its own
  supported contract. See the [Blotter workbench](docs/blotter-workbench.md)
  and [FX curves and reporting-currency P&L](docs/fx-reporting-design.md).
  Close-out creates an offsetting trade; it does not terminate the original.
  The supported futures, option, swap and PPA booking paths admit up to 100,000
  trades per workspace; the futures Blotter pivot admits up to 100,000 position
  rows (D534). Performance above 256 trades or positions remains unqualified.
- **Agreements, credit and confirmations:** versioned legal entities and
  counterparties, executed agreements with retained PDF evidence, product-specific
  credit clearance, and matched/disputed confirmations against the exact trade
  revision. Booking and economic amendments check the applicable agreement and
  clearance. Book/memo-only changes retain the earlier commercial confirmation.
  See [the commercial desk workflow](docs/gas-facility-desk.md).
- **Exchange futures:** exact product/series specifications, dated lot quantities,
  execution price provenance, long/short lots and execution P&L. Native variation
  margin, final settlement and qualified physical-delivery handoffs have explicit
  lifecycle policies. See [exchange futures](docs/e