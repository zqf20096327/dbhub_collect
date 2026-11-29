# Beankeeper

The accounting runtime for AI agents. `bk` enforces balanced posting, scoped
permissions, and tamper-evident audit history while your assistant manages
your books.

A CLI backed by SQLCipher-encrypted SQLite, with an embeddable Rust library underneath.

See [beankeeper.app/developers](https://beankeeper.app/developers/) for the
product overview, source repositories, and verified release files.
[Beankeeper Desktop](https://beankeeper.app/) adds a background service,
optional local browser views, and AI extension packaging under a separate
[source-available license](https://github.com/Govcraft/beankeeper-desktop/blob/main/LICENSE.md).
The ledger, CLI, and MCP server in this repository remain MIT/Apache-2.0 open source;
you can use them independently of Desktop.

## Accounting workflows

| Workflow | What to use |
| --- | --- |
| Customers, vendors, invoices and bills | Maintain counterparty records, issue documents, allocate payments and credits, and age open balances by due date. [Counterparties](docs/beankeeper/references/commands.md#customers-and-vendors) · [Invoices and bills](docs/beankeeper/references/commands.md#invoices-and-bills) |
| Bank feeds and payments | Review staged Plaid transactions, collect invoices through Stripe, and reconcile approved vendor payments through Wise. [Bank feeds](docs/bank-feeds.md) · [Stripe collections](docs/payment-collection.md) · [Vendor disbursements](docs/disbursements.md) |
| Cash reporting | Run cash-basis income statements and compare cash forecasts built from postings, open items, and schedules. [Cash basis and forecasts](docs/beankeeper/references/commands.md#cash-basis-and-cash-forecast) |
| Operating records | Track project costs and billable time, reconcile employee expenses, depreciate fixed assets, and value FIFO stock. [Projects](docs/beankeeper/references/commands.md#project-accounting) · [Expense claims](docs/expense-claims.md) · [Fixed assets](docs/fixed-assets.md) · [Inventory](docs/inventory.md) |
| Payroll and tax | Import reviewed aggregate payroll, reconcile UK VAT on GBP documents, and prepare a 2025 US contractor worksheet. [Payroll](docs/beankeeper/references/commands.md#import-finalized-payroll) · [UK VAT](docs/document-vat.md) · [Contractor worksheet](docs/contractor-tax.md) |

The CLI and MCP tool catalog expose these workflows with their applicable
grants. Provider credentials and private evidence files are configured on the
host. See [what changed and how to upgrade](CHANGELOG.md).

## Why Beankeeper?

AI assistants can already categorise expenses, reconcile bank feeds, and generate financial reports. The missing piece is a backend that makes those operations *safe* -- one where the agent physically cannot produce an unbalanced ledger, silently duplicate a transaction, or corrupt the audit trail.

hledger, ledger-cli, and beancount are built around plain-text files a human edits by hand. That's the right design for manual bookkeeping. `bk` is built for when an agent is doing it.

### The backing store is a database, not a file

SQLite (optionally encrypted with SQLCipher) is the source of truth, not a `.journal` file. That means the agent can post transactions, query balances, and generate reports through a stable CLI contract without worrying about file locking, merge conflicts, or parse errors.

### The agent cannot create an unbalanced transaction

The CLI’s private transaction writer requires a validated `Transaction` and proof
that its company’s posting date falls in an open period. `JournalEntry` checks
entry currency as entries are added, and `JournalEntry::post()` requires at least
two entries with equal debit and credit totals. Account lookup, journal
validation, and the period check run in the savepoint that writes the posting.
Balance and closed-period failures return `VALIDATION` (exit code 3).

### Retries are safe

Agents retry. Import scripts fail mid-batch. `--reference` takes a non-empty string (a bank reference number, a stateme

[...截断...]

nt row hash, whatever), trims surrounding whitespace, and stores it verbatim as a key unique per company. Subsequent posts with the same reference in that company are rejected with the existing transaction ID, or skipped with `--on-conflict skip`. Retrying a referenced post does not create duplicates.

### The agent gets structured feedback, not text to parse

JSON command responses use the same envelope, except for successful `export` output, which uses the file format described below:

```json
{ "ok": true,  "meta": { "command": "txn.post", "company": "acme", "timestamp": "..." }, "data": { ... } }
{ "ok": false, "meta": { "command": "txn.post", "company": "acme", "timestamp": "..." }, "error": { "code": "NOT_FOUND", "message": "..." } }
```

Monetary JSON fields retain integer minor units and add decimal-string companions,
for example `"amount": 180000, "amount_display": "1800.00"` for USD.
`txn list` and `audit log` keep their data arrays and expose
`meta.pagination` with filtered totals and `has_more`; table mode warns on stderr
when more rows exist. Audit pages default to 50 rows and accept up to 100. For
the next page, pass `meta.pagination.next_offset` to `--offset` with the same
filters. MCP tools expose the same amounts and put pagination in the tool
result’s `_meta.pagination`.

Named error codes (`NOT_FOUND`, `VALIDATION`, `DATABASE`, etc.), `meta.command` in dot notation, consistent field presence. The agent can handle `bk` output reliably without parsing human-readable text or guessing at shapes.

A successful `bk export --output-format json` writes a standalone `{"beankeeper_export": {"version": 1, "companies": [...]}}` object, without `ok`, `meta`, or `data`, even with `--json`. Read its companies with `jq '.beankeeper_export.companies'`.

### The audit trail is tamper-evident

Database triggers reject changes to posted financial fields, entry details, and audit records, including deletion and replacement. Transaction metadata and entry clearance status remain mutable for correlation, reversals, and reconciliation. Supported mutations append an actor, timestamp, and before/after snapshots in the same atomic operation.

Every new posting, including imports and reversals, stores `posted_by` and a `create` audit record containing its immutable transaction and entry details. Set the actor label with `--actor NAME` or `BK_ACTOR` on the CLI or MCP server. Both use the verified agent URI as the actor when a token is present and no label is configured. `bk txn show` displays the poster; JSON transaction output includes `posted_by`. Legacy transactions have an unknown poster (`null` in JSON).

`bk verify` checks every company in one ledger snapshot. It reports currency-by-currency
debit and credit totals, row counts, named checks, and the SHA-256 audit-chain head
after recomputing every row hash. Use `bk --json verify` or the MCP `verify` tool for
the same structured evidence. Failures identify the first failed check and the
affected record where available (`DATABASE`, exit code 4).
See [verification and its limits](docs/audit-integrity.md#verification-and-limits).

These protections detect tampering against the stored chain; they are not signatures or an external trust anchor. Someone with unrestricted database access can remove triggers and rewrite the ledger, hashes, and sequence together, or restore an older complete database. See [audit integrity](docs/audit-integrity.md) for the format, migration behavior, and limits.

### Verified agent identity and capability enforcement

`bk key init` creates a local trust root inside an encrypted ledger.
`bk agent issue --name claude --public-key "$AGENT_PUBLIC_KEY" --ttl 8h` issues
an attestation. Supply it with `--agent-token` or `BK_AGENT_TOKEN` to record its
verified `agent_uri` and `token_jti` on new postings and audit rows. `txn show`,
`audit log --agent URI`, and JSON `meta.agent` expose attribution; `agent list`
and `agent revoke URI_OR_JTI` manage issued tokens. Stdio