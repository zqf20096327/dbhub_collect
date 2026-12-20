# Asaka

[![CI](https://github.com/qalainau/asaka/actions/workflows/ci.yml/badge.svg)](https://github.com/qalainau/asaka/actions/workflows/ci.yml)
[![Go Reference](https://pkg.go.dev/badge/github.com/qalainau/asaka.svg)](https://pkg.go.dev/github.com/qalainau/asaka)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)

**The Go-native Server-Driven Admin for [Laravel Go](https://github.com/laravel/go) + PostgreSQL, MySQL or SQLite + Inertia v3 + React.**

Built for Go from day one — not ported from PHP abstractions. Declare a resource once as a plain Go struct and ship a single ~55 MB binary with goroutine-parallel dashboard widgets, O(1) constant-memory streaming CSV, zero-dependency native PDF export, real-time SSE notifications, and drop-in React extensibility.

**[Live Demo (10,000 PostgreSQL rows)](https://demo.asakago.com/admin)** · **[Website & Docs](https://asakago.com/docs)**

![Asaka Dashboard](docs/dashboard.png)

![Asaka Orders Table](docs/screenshot.png)

## Documentation Guides

| Guide | What it covers |
| --- | --- |
| **[Online Docs (`asakago.com/docs`)](https://asakago.com/docs)** | Full searchable documentation organized by topic (Getting Started, Resources, Auth/RBAC, API, MCP, Workflows, Collaboration). |
| **[Sign-in Protection](docs/sign-in-protection.md)** | Account limits across IPs, password spraying alerts, TOTP setup and recovery (v0.59). |
| **[Staying on Top of Security Releases](docs/security-updates.md)** | Daily `govulncheck` in CI, checking the deployed binary, Dependabot, which announcements to watch (Go, Laravel for Go, Asaka), how to apply a fix (`toolchain` line, `go get`, npm, redeploy), and the in-panel notice `WithSecurityUpdates` (v0.58+). |
| **[Business Operations, Governance & Plugins (v0.56+)](docs/business-operations-and-plugins.md)** | `HasManySync`, UUID/ULID keys, `DocumentNumbering`, `PeriodLock`, typed `Settings`, Slack/Chatwork/LINE alerts, Permission Matrix export, Impersonation, Magic Links, `?mask=1` staging backups, `asaka:manual`, `asaka from-csv`, and `Panel.Plugin`. |
| **[Enterprise Operations & Governance (v0.55+)](docs/enterprise-operations.md)** | Multi-stage `ApprovalFlow` with delegation, transactional `dry_run=true`, Natural Language Saved Views, Channel-Aware Audit Trace, and declarative `BusinessDoctor`. |
| **[Reactive Forms, Typed Binding & Contracts (v0.53–0.54+)](docs/reactive-forms-and-contracts.md)** | Shared `Expression` AST, typed `FillUsing`/`SubmitUsing`, `lock-resolution`, `saved_without_reload`, stable-key Repeaters, `HiddenSchemaComponent`, and JSON Schema conformance. |

## Why Asaka?

- **Your model's hooks and events run when someone edits in the panel**: Bind a resource to a Laravel for Go model (`Model: asaka.Model[models.Order]()`) and every create, edit, inline edit, delete, bulk delete, soft delete and restore goes through `model.Create` / `model.Update` / `model.Delete`. Your `Creating` / `Updating` / `Deleting` hooks run and your `model.Created` / `Updated` / `Deleted` listeners fire, just as they do for writes in your own handlers. Integer, UUID and ULID primary keys work. See [Models, hooks and events](#models-hooks-and-events) for the writes that do not dispatch events.
- **Built for Go, not ported from PHP**: No trait hierarchies, magic containers, or Livewire compatibility layers — just plain, type-safe Go structs you can read in minutes.
- **Single static binary**: `go build` produces one binary with no PHP-FPM, Node runtime, headless Chromium, or Redis required for core features. The author runs it on a small VPS and has seen roughly 30–55 MB of idle RAM there; this is an observation, not something CI measures.
- **Young, PostgreSQL-first**: First public release 2026-12-03. PostgreSQL is the primary target; MySQL and SQLite are tested in CI for the features listed under [Status](#status-and-tested-databases). Includes `asaka:doctor` schema checks and the `asakatest` helpers. Th

[...截断...]

e Playwright E2E suite lives in the separate [asaka-demo](https://github.com/qalainau/asaka-demo) repository and is not run by this repository's CI.
- **Built for AI-assisted development**: Flat Go struct schemas, fast Go rebuilds, an embedded version-matched Agent Skill (`asaka install` / `asaka skill` / `laravel asaka:skill`), `--from-model` Go AST resource generation, startup operator/model validation, 3-DB `asaka:doctor --json`, and one-line `asakatest.VerifyApp` contract checks let coding agents build and self-verify complete panels in one pass.
- **Drop-in React ecosystem**: Declare 90% of your admin in Go, and plug any React component (shadcn/ui, TanStack, Recharts, WarpUI) into fields, widgets, or custom pages in 10 lines via `registerAsakaField` / `registerAsakaWidget`.

## Business Operations, Client-Work Primitives & Plugins (v0.56.0+)

See the full guide with copy-paste Go examples: **[docs/business-operations-and-plugins.md](docs/business-operations-and-plugins.md)**.

- **Atomic `HasManySync` (`Resource.HasManySyncs`)**: Sync normalized child tables inside the parent create/update transaction with optional child `Model` hooks, `OrderColumn`, `BeforeSync` server-side recalculation, `_version` optimistic locking, partial-update preservation, IDOR rejection (`422`), and View/Edit/API hydration.
- **Document Numbering & Period Closing Lock**: Declare `Resource.Numbering` (`asaka_sequences`, yearly/monthly/daily resets, `ReadOnly` guard) and `Resource.PeriodLock` (blocks CUD on closed dates with `422` `period_locked`, sets `record_meta.period_locked`, and audits `CanBypass` overrides).
- **Typed Settings & External Notifications**: Store tenant-scoped settings via `LoadSettings[T]` / `SaveSettings[T]` / `RegisterSettings[T]` (`asaka_settings`), and dispatch `ApprovalFlow` and `BusinessDoctor` alerts to Slack (`SlackWebhook`), Chatwork (`ChatworkNotifier`), and LINE (`LineMessagingNotifier`) via `Panel.WithExternalNotifiers`.
- **Governance, Partner Links & Staging Safety**: Export Resource × Role matrices (`GET {prefix}/permissions-matrix?format=markdown|csv`), audit admin impersonation (`Panel.WithImpersonation`), record authentication audit logs with IP / User-Agent / Request ID (`Panel.WithLoginLogs`), share allowlisted single records via HMAC-signed magic links (`Resource.MagicLink`), anonymize PII in staging dumps (`Field.MakeSensitive()` + `GET {prefix}/backup.sql.gz?mask=1`), generate operations manuals (`laravel asaka:manual` / `GET {prefix}/manual.md`), and scaffold prototypes from client CSVs (`asaka from-csv <table> <file.csv>`).
- **Panel Plugin API (`Panel.Plugin`)**: Register reusable `asaka.Plugin` / `asaka.RoutePlugin` extensions in one call with duplicate-ID protection and automatic route mounting.

## Product Tour & `Panel.WithProductTour`

Call `panel.WithProductTour(asaka.TourConfig{Enabled: true})` to enable a zero-dependency spotlight **Product Tour** that automatically generates permission-aware steps from your panel layout and visible resources (`welcome`, `sidebar`, `tenant-switcher`, `global-search`, `notifications`, `theme`, `resource:create`, `resource:search`). Tune it with `Version`, `DisableAutoStart`, `DisableAutoSteps`, `HideReplayButton`, `Include`/`Exclude`, custom `Steps` (matching IDs override auto steps; `Route` jumps across Inertia pages), and typography options (`TitleFontSizePx`, `BodyFontSizePx`, `MaxWidthPx`). Users can replay anytime from the header compass button or force-start any page with `?tour=1`.

## Theme Editor & `Panel.WithTheme`

Open the built-in **Theme Editor** from the admin header (palette icon) to live-tune primary color, navigation layout, dark mode, RTL direction, and **Form & Table** spacing, padding, typography, and border radius — then copy the generated Go snippet straight into your panel setup. Call `panel.WithTheme(asaka.ThemeCompact())` / `ThemeDefault()` / `ThemeComfortable()`, or pass `asaka.ThemeConfig{...}` to customize form fields and tables to