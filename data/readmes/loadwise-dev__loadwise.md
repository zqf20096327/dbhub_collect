<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/loadwise-dev/loadwise/refs/heads/main/docs/assets/brand/loadwise-wordmark-dark.svg">
    <img alt="Loadwise" src="https://raw.githubusercontent.com/loadwise-dev/loadwise/refs/heads/main/docs/assets/brand/loadwise-wordmark.svg" width="300">
  </picture>
</h1>

[![npm](https://img.shields.io/npm/v/loadwise)](https://www.npmjs.com/package/loadwise) [![check](https://github.com/loadwise-dev/loadwise/actions/workflows/check.yml/badge.svg)](https://github.com/loadwise-dev/loadwise/actions/workflows/check.yml) [![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/loadwise-dev/loadwise/badge)](https://scorecard.dev/viewer/?uri=github.com/loadwise-dev/loadwise) [![OpenSSF Best Practices](https://www.bestpractices.dev/projects/17450/badge)](https://www.bestpractices.dev/projects/17450) [![license](https://img.shields.io/npm/l/loadwise?cacheSeconds=3600)](https://github.com/loadwise-dev/loadwise/blob/main/LICENSE)

**[npm package](https://www.npmjs.com/package/loadwise)** · **[Documentation](https://loadwise.mintlify.app/)** · **[Accuracy](https://github.com/loadwise-dev/loadwise/blob/main/bench/corpus/reviews/0.13-candidate.md)** · **[Sponsor](https://github.com/sponsors/IbrahimHafez1)**

Loadwise checks TypeScript and JavaScript projects for performance, reliability, maintainability, security and accessibility problems. It runs locally without a config file or an API key. Source scans keep your code on your machine by default.

If `report.ts` loops over orders and calls `loadOrder()`, each call might run a database query in `orders.ts`. Loadwise follows the import and points to both locations. This rule is [hidden by default](https://loadwise.mintlify.app/false-positives#rules-hidden-by-default), so add `--all-findings` to see it.

```text
report.ts:6:43 [service-query-in-loop #683b1ea79177] high
  Why: `loadOrder()` can run a database call while processing an item (pool.query in orders.ts:4).
```

See [the two files and a batched rewrite](#why-use-it-alongside-an-ai-reviewer) or try the [bundled exercise](#try-it-on-a-bundled-example) without your own project code.

[Quick Start](#quick-start) · [Checkers](#what-it-checks) · [Fixes](#how-fixes-work) · [Editors](#editors) · [AI Agents](#ai-coding-agents) · [GitHub Action](#github-action) · [Commands](#command-reference) · [Rule Reference](#full-rule--checker-reference)

> **Pre-1.0.** Rule IDs, CLI flags, the JSON report and the config schema can change in a minor release (see [CHANGELOG.md](https://github.com/loadwise-dev/loadwise/blob/main/CHANGELOG.md)). False-positive reports are the most useful feedback: [open one](https://github.com/loadwise-dev/loadwise/issues/new?template=false-positive.yml).

> **Coming from 0.12?** This README describes Loadwise 0.13. If `npx loadwise --version` reports 0.12, upgrade to 0.13 once npm offers it, or [build from source](CONTRIBUTING.md#prerequisites) to try it before then. Read [Upgrade to 0.13](https://loadwise.mintlify.app/guides/upgrade-0.13) before upgrading.

## Quick start

Use **Node.js 22.24.0 or later**. Run these read-only commands from your project folder.

```sh
npx loadwise check                             # scan the project
npx loadwise explain service-query-in-loop     # understand the example above
npx loadwise explain --list --checker perf     # browse rule IDs
npx loadwise fix                               # preview automatic edits
```

To pin an exact version in the project, run `npm install --save-dev --save-exact loadwise`. Do not install with `--omit=optional`: the scan engine is an [optional package for your platform](https://loadwise.mintlify.app/checkers/performance#engine-package), and Loadwise cannot scan without it. Packages exist for Windows 10 or later, macOS 13 or later and Linux, on x64 and ARM64.

Use `npx loadwise check --uncommitted` to limit findings to locally changed lines. Opt-in crash 

[...截断...]

reporting stays off unless you run `npx loadwise --report-crashes check`, set `LOADWISE_CRASH_REPORTS=1` or configure a valid `LOADWISE_SENTRY_DSN`.

The [browser demo](https://loadwise.192-248-182-211.sslip.io/) includes a saved Loadwise 0.9.0 sample. Current versions can report differently, so compare with `npx loadwise check` on your machine.

<details>
<summary><b>See the CLI workflow in four screenshots</b></summary>

![Step 1 of 4: loadwise check --only perf,rel --all-findings reports one performance finding, array-repeated-membership in products.ts, and zero reliability findings](https://raw.githubusercontent.com/loadwise-dev/loadwise/refs/heads/main/docs/assets/cli-workflow-1-check.png)

![Step 2 of 4: loadwise fix --only perf --all-findings previews replacing allowed.includes with a Set lookup](https://raw.githubusercontent.com/loadwise-dev/loadwise/refs/heads/main/docs/assets/cli-workflow-2-preview.png)

![Step 3 of 4: loadwise fix --apply --only perf --all-findings applies the fix, and the next check reports zero findings](https://raw.githubusercontent.com/loadwise-dev/loadwise/refs/heads/main/docs/assets/cli-workflow-3-apply.png)

![Step 4 of 4: The HTML report shows zero findings across both selected checkers](https://raw.githubusercontent.com/loadwise-dev/loadwise/refs/heads/main/docs/assets/cli-workflow-4-html-report.png)

Step through it with Previous and Next buttons on the [docs site](https://loadwise.mintlify.app/).

_These excerpts use a local 0.13.0-rc.1 build and one sample project. The `--all-findings` flag includes the lower-confidence membership check. Before applying the fix, verify that the allowed list stays unchanged during the loop._

</details>

### Findings that led to upstream fixes

- When Outline removed a group from a collection, it ran two database lookups per group member. Outline now loads the collection and its memberships once and fetches users in batches of 100. [Loadwise report](https://github.com/outline/outline/issues/14902) · [Merged fix](https://github.com/outline/outline/pull/14903)
- Outline's OAuth flow called `scryptSync` on the request path, blocking the Node.js event loop. The maintainer switched the session hash to HMAC, which uses high-entropy key material. [Loadwise report](https://github.com/outline/outline/issues/14899) · [Merged fix](https://github.com/outline/outline/pull/14901)
- With Node's `--unhandled-rejections=warn` setting, Playwright's CLI could exit with status 0 and no server endpoint when the config file was missing. Playwright independently reproduced the failure and merged a fix. [Case study and reproduction](https://loadwise.mintlify.app/case-studies/playwright-launch-server) · [Merged fix](https://github.com/microsoft/playwright/pull/44451)

### Example

Use a TypeScript project with a `tsconfig.json` that includes `transfer.ts`, plus `pg` and `@types/pg`. The example typechecks, but each `pool.query()` can run on a different connection. The two updates may run outside the transaction.

```ts
// transfer.ts
import type { Pool } from 'pg';

export async function transfer(pool: Pool, fromId: string, toId: string, amount: number) {
  await pool.query('BEGIN');
  await pool.query('UPDATE accounts SET balance = balance - $1 WHERE id = $2', [amount, fromId]);
  await pool.query('UPDATE accounts SET balance = balance + $1 WHERE id = $2', [amount, toId]);
  await pool.query('COMMIT');
}
```

```text
$ npx loadwise check --only rel
Scope: . (all files)
Checkers: rel

== Reliability ==
[pg-transaction-on-pool] critical (2 findings)
  Why: Each pool.query() can run on a different connection, so BEGIN and COMMIT do not share one
       transaction. Use `const client = await pool.connect()`, run every statement on `client`, and
       call `client.release()` in finally.
  transfer.ts:5:14 #245ca194d514
```

Both findings point to the same review-marked fix. Use the first ID in your report to preview the edit. After reviewing the diff, apply it.

```sh
npx loadwise f