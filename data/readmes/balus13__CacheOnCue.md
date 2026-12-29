# CacheOnCue

<!-- Build identifier for source packaging: v3.0.0-RC92 -->
![Predictive snapshot caching. Prepare data before the next visit.](docs/brand/banner.svg)

[![3.0.0 prerelease](docs/brand/version.svg)](RELEASE.md) [![Six SDKs](docs/brand/sdks.svg)](#sdks) [![Apache 2.0](docs/brand/license.svg)](LICENSE)

**98.32% of first monthly opens had a saved snapshot available in under one second** in a [simulation of 12 million accounts](docs/snapshot-study.md) with stable monthly visits and one billing source per account.

CacheOnCue prepares snapshots ahead of likely visits and limits refreshes per source. An authorized user can see the last saved snapshot while the application checks for updates in the background.

> **Source preview.** Build locally with [the SDK guide](docs/quickstart.md) and use synthetic data. A saved balance may be from a previous bill. Always confirm the current amount before accepting a payment. [Release status](RELEASE.md)

[Quick start](#quick-start) · [Architecture](#how-it-works) · [Performance](#performance-highlights) · [Documentation](DOCUMENTATION.md) · [Upgrade from 2.20.0](docs/migration-v3.md)

## Quick start

From the checkout root, run the inventory example with Python 3.11 or later. It needs no database or external packages.

```bash
PYTHONPATH=python/src python3 examples/local_read.py
```

Expect `PASS two reads, one source call`. The [example](examples/local_read.py) then invalidates the key and checks that the next read calls the source again. In your application, authorize each read and scope keys by tenant, subject, permissions and data version.

### Connect the first account screen

1. Start with a read-only screen. Separate accounts and tenants in storage keys.
2. Show a saved snapshot with its verification time. Mark a prior invoice explicitly
   while checking the current revision. If verification fails, keep that status visible.
3. Require a confirmed read for payment decisions. Never authorize a payment from a display frame.
4. Measure snapshot delivery and confirmed freshness separately. Compare each billing
   source against its own capacity before enabling scheduled preparation.

See the [paired scheduling experiments](study/invoice/README.md#shadow-experiments)
and the [local deployment guide](deploy/README.md).

### Run a forecast

With JDK 17 or 21 and Bash, run the [Kotlin example](examples/consumer/src/forecast/kotlin/Forecast.kt). Gradle downloads dependencies on first use. The first task writes artifacts to the local build directory.

```bash
bash gradlew publish
bash gradlew -p examples/consumer forecast
```

Two accounts with similar payment histories share one forecast date and generate four preparation jobs. The example plans work without contacting a billing service.

## How it works

![Visit history feeds the planner. The planner schedules source reads that populate the snapshot store. Authorized requests read the store and can trigger verification.](docs/brand/flow.svg)

| Approach | What happens on open | Main trade-off |
|---|---|---|
| Direct read | Wait for the source | Each visit adds source traffic |
| Cache-aside | Return a valid hit or load on a miss | A cold request waits |
| Scheduled refresh | Read a periodically updated copy | Unused keys can consume capacity |
| Predictive preparation | Schedule likely reads ahead of demand and apply the read policy on open | A missed prediction can still require a load |

Start with ordinary reads. Enable preparation only after comparing source cost and freshness on the same visit history. Background refresh is opt-in. See [storage](docs/storage.md), [traffic limits](docs/traffic.md) and [read policies](docs/parity.md).

## Performance highlights

In the simulation, **31,068,717 of 31,599,933** first monthly opens had a saved snapshot less than 90 days old. The model assumed those snapshots were available in under a second. [See how we measured availability and freshness](docs/snapshot-study.md#how-to-read-the-results).

A saved snapshot can contain an earlier bill. In this simulation, 67.30% of opens initially showed a previous bill. Label historical values with their verification time and require a current source check before payment.

A [separate seven-source simulation](study/invoice/screens.md) required every source on the screen to have a saved copy. Coverage was **98.02%** for stable visits, **95.25%** for mixed visits and **97.10%** under seasonal stress. In the stable calendar run, no open confirmed all seven sources in under one second.

[Study design and monthly results](docs/snapshot-study.md) · [JVM measurements](study/direct-tier.md) · [Verification by commit](docs/verification.md#rc92-readiness)

## SDKs

| Language | Local requirements | Example |
|---|---|---|
| [Kotlin](docs/framework.md) | JDK 17 or 21 | [Forecast](examples/consumer/src/forecast/kotlin/Forecast.kt) |
| [Java](docs/framework.md) | JDK 17 or 21 | [Inventory](examples/java/src/main/java/Inventory.java) |
| [Python](docs/python.md) | Python 3.11+ | [Local reads](examples/local_read.py) |
| [Go](docs/go.md) | Go 1.22+, module `/go/v2` | [Cache](go/example_test.go) |
| [TypeScript](docs/typescript.md) | Node.js 22+, npm | [NestJS](examples/nestjs/inventory.ts) |
| [C#](docs/dotnet.md) | .NET 10 SDK | [ASP.NET Core](examples/aspnet/Program.cs) |

The Go module tracks [its own version](go/VERSION). The JVM forecast runs locally. Check the [SDK guide](docs/quickstart.md) and [Prediction Engine](docs/engine.md) for integration options.

## Optional AI

The standard forecast works without a trained model. A separate experimental CatBoost module ranks preparation jobs using historical activity and billing dates. The [optional AI module](optional-ai/README.md) builds separately and runs locally. Review [training restrictions](SECURITY.md#optional-training-review) before installing Python dependencies. See the [invoice-aware display policy](docs/invoice-display.md) for the experimental read path. Compare it in shadow mode against the same source budget before enabling any extra loads. Measure forecast accuracy separately from snapshot availability.

## Project resources

[Documentation](DOCUMENTATION.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Maintainers](AUTHORS.md) · [Apache 2.0](LICENSE)
