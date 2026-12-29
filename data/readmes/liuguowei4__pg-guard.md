<h1 align="center">
  <img src="docs/images/pg-guard-social-preview.png" width="100%" alt="PG Guard — Local-first PostgreSQL desktop client with SQL guardrails and Draft Diff">
</h1>

<p align="center">
  <a href="https://github.com/liuguowei4/pg-guard/actions/workflows/regression.yml"><img src="https://github.com/liuguowei4/pg-guard/actions/workflows/regression.yml/badge.svg?branch=main" alt="Windows regression tests" align="middle"></a>
  &nbsp; <a href="https://github.com/liuguowei4/pg-guard/actions/workflows/links.yml"><img src="https://github.com/liuguowei4/pg-guard/actions/workflows/links.yml/badge.svg?branch=main" alt="Check demos and downloads" align="middle"></a>
</p>

<p align="center">
  <strong><a href="https://liuguowei4.github.io/pg-guard/">Official website</a></strong>
  &nbsp; · &nbsp; <a href="LICENSE">MIT license</a>
  &nbsp; · &nbsp; <strong>English</strong> / <a href="README.zh-CN.md">简体中文</a>
</p>

<p align="center">
  PG Guard is a local-first PostgreSQL desktop client. No cloud account or telemetry.<br>
  Prod starts read-only. <a href="#sql-guard">SQL guard</a> flags risky statements. <a href="#draft-diff">Draft Diff</a> previews edits and SQL before commit.<br>
  Watch v0.2.0 in action with <a href="#explore-a-schema">schema inspection</a> and <a href="#column-completion">SQL column completion</a>.
</p>

<p align="center">
  <strong><a href="https://github.com/liuguowei4/pg-guard/releases/download/v0.2.0/PG-Guard-0.2.0-windows-x64.zip">Download for Windows x64 (ZIP)</a></strong>
  &nbsp; · &nbsp; <a href="https://github.com/liuguowei4/pg-guard/releases/download/v0.2.0/PG-Guard-0.2.0-windows-x64.zip.sha256">SHA256 checksum</a>
  &nbsp; · &nbsp; <a href="https://github.com/liuguowei4/pg-guard/releases/tag/v0.2.0">v0.2.0 pre-release notes</a>
</p>

<details>
<summary>Windows setup and verification</summary>

This unsigned preview requires the Microsoft Edge WebView2 Runtime. Download the ZIP and its checksum, then open PowerShell in the download folder.

```powershell
Get-FileHash .\PG-Guard-0.2.0-windows-x64.zip -Algorithm SHA256
```

Compare the hash with the value in the `.sha256` file, ignoring letter case. If they match, extract the ZIP and run `pg-guard.exe`.

</details>

## SQL guard

Suppose you want to change the price of **one product**. The filter `product_id = 1` applies only to the first `SELECT`. The `UPDATE` inside `EXPLAIN` has no `WHERE` and targets every product.

Click **Run SQL** on a guarded Local connection. PG Guard flags only **statement 2**. Review the connection and full batch, then choose **Cancel** before either statement runs.

![PG Guard pauses a two-statement batch, flags the unfiltered UPDATE in statement 2 and returns to the editor on Cancel](docs/images/sql-guard.gif)

<details>
<summary>View the warning as a screenshot</summary>

![PG Guard on Windows flags only statement 2 in a Local batch because UPDATE has no WHERE clause](docs/images/sql-review.jpg)

</details>

**Try it without a database.** Paste the example into the welcome screen and click **Check SQL**. The offline check uses the workbench parser and saves nothing to History.

```sql
SELECT product_id, product_name, unit_price
FROM public.products
WHERE product_id = 1;

EXPLAIN UPDATE public.products
SET unit_price = 34.90;
```

Plain `EXPLAIN` requests a plan. PG Guard still inspects the nested write. Leave out `ANALYZE`, which would execute the update.

## Draft Diff

Open `public.products` from **Explorer**. Double-click `unit_price` for product 1 (Notebook), change `39.90` to `34.90` and choose **Stage change**. The highlighted cell is a local draft. Choose **Review SQL (1)** to check both prices and the generated SQL.

![Editing the Notebook price, reviewing the Draft Diff and committing one row. The refreshed grid shows 34.90.](docs/images/draft-diff.gif)

<details>
<summary>View screenshots of the staged cell and SQL preview</summary>

![Explorer with public.products open and a single highlighted price awaiting Review SQL](docs/images/staged-edit.jpg)

![Draft Diff shows the price change from 39.90 to 34.90 and an UPDATE checking product ID 1 and the original price](docs/images/draft-diff.jpg)

</details>

The generated `UPDATE` checks both the primary key and the original price. If someone else has changed that price, the update no longer matches. If any update affects zero rows or more than one row, PG Guard rolls back the entire batch.

- **Confirm & commit** applies all staged edits in one transaction. Edits to multiple cells in the same row share one `UPDATE`. Here, the grid refreshes with the new price and shows `1 row committed`.
- **Back to drafts** keeps the edit. Choose **Discard all** to abandon it without writing to PostgreSQL or History.

## Try it locally

1. Choose **New connection** and enter the host, database and user. Use **Test** before saving. For a remote connection, enable **Require TLS** and use a certificate trusted for that host.
2. Choose a **Local** connection to an empty, disposable database. Run the following setup once with **Ctrl/Cmd + Enter**. It creates a table and inserts two sample rows.
3. Refresh **Explorer** and open **public → Tables → products**. Follow the [Draft Diff example](#draft-diff) above. Grids returned by a hand-written query are read-only.

```sql
CREATE TABLE public.products (
  product_id integer PRIMARY KEY,
  product_name text NOT NULL,
  unit_price numeric(10, 2) NOT NULL,
  stock integer NOT NULL
);

INSERT INTO public.products (product_id, product_name, unit_price, stock)
VALUES (1, 'Notebook', 39.90, 86), (2, 'Travel mug', 89.00, 24);
```

Use **Cancel** to request query cancellation. Open **History** to load a previous batch without running it.

## Explore a schema

Filter **Explorer** by schema, object name or index parent. Click a table or view name to browse rows. Click the arrow beside it to inspect its structure without loading rows or replacing the current results.

**Follow a foreign key.** With the products grid open, expand `public.orders` and click `amount` to see its type and nullability. Review **Indexes**, then filter **Constraints** by `foreign` to find the link from `orders.product_id` to `products.product_id`.

![PG Guard expands the orders table, inspects the amount column and indexes, and filters constraints to reveal the products foreign key](docs/images/schema-explorer.gif)

[View the column details as a still image](docs/images/schema-explorer.jpg) · [Watch on the website](https://liuguowei4.github.io/pg-guard/?demo=schema#demos)

<details>
<summary>Create the orders table from the recording</summary>

After [creating the sample products table](#try-it-locally), run this once in the same disposable database and refresh **Explorer**. No order rows are required.

```sql
CREATE TABLE public.orders (
  order_id integer PRIMARY KEY,
  customer_name text NOT NULL,
  status text NOT NULL CHECK (status IN ('pending', 'paid', 'shipped', 'delivered', 'cancelled', 'archived')),
  amount numeric(12, 2) NOT NULL CHECK (amount >= 0),
  note text,
  product_id integer NOT NULL REFERENCES public.products(product_id),
  quantity integer NOT NULL CHECK (quantity > 0),
  ordered_at timestamp NOT NULL,
  metadata jsonb NOT NULL DEFAULT '{}'::jsonb
);
CREATE INDEX orders_status_time_idx ON public.orders (status, ordered_at DESC);
CREATE INDEX orders_product_idx ON public.orders (product_id);
```

</details>

- **Columns** shows PostgreSQL types and marks primary key columns with a key. Open a column to check nullability, defaults, identity or generated expressions and comments. The primary key summary preserves the declared column order.
- **Indexes** shows the access method, uniqueness and complete index definition, including expressions, included columns and predicates.
- **Constraints** shows primary keys, foreign key targets, unique and check constraints. Invalid indexes and unvalidated constraints are flagged.

Click the structure icon to the right of a table or view to open the full inspector. Filter the current section, copy quoted names or definitions and use **Refresh structure** after a schema change. Metadata is fetched on demand in a read-only transaction and kept in memory until you refresh Explorer or switch connections. Inspecting structure adds nothing to History.

## Production behavior

| Environment | SQL guard | Read-only | History on open |
| --- | --- | --- | --- |
| Local | On by default | Optional | On |
| Staging | On by default | Optional | On |
| Prod | Required | On by default | Off |

- Saving a new Prod target, changing its endpoint, or switching into Prod forces read-only mode. Edit the saved profile to explicitly enable writes. The Rust side enforces the saved profile. Read-only accepts one supported read statement, verifies it with PostgreSQL and runs it inside a [read-only transaction](https://www.postgresql.org/docs/current/sql-set-transaction.html).
- The parser checks each statement, including nested writes. Unfiltered UPDATE and DELETE, obvious unconditional predicates, DROP, TRUNCATE, ALTER TABLE and unrecognized SQL prompt for review when guarded. A single-use confirmation expires in five minutes and is bound to the exact profile and operation. Read-only cannot be overridden by confirmation.
- **Manual SQL can change data immediately.** The Diff workflow covers grid edits. A filtered write in the SQL editor may run without a prompt. Dynamic SQL, extensions, functions, triggers and arbitrary predicates can have effects the parser cannot predict. Use least-privilege database roles and maintain backups.
- Results from arbitrary SQL, views, and tables without a supported primary key are read-only grids. Ordinary tables without inheritance children support single or composite keys. Generated, identity, key and non-writable columns are protected. The server rechecks the key, writable columns and old values of modified cells. It binds parameters and requires exactly one row per UPDATE. A conflict rolls back the batch. Verify database state before retrying an interrupted commit or unconfirmed cancellation.

## Data on this device

SQLite stores connection metadata and the latest 100 history entries per profile in the local app data directory for `dev.pgguard.desktop` (Windows `%LOCALAPPDATA%\dev.pgguard.desktop\pg-guard.sqlite3`).

**History** uses one session switch for **SQL editor** and **Draft Diff**. Each confirmed draft execution saves the reviewed SQL as one entry for the entire transaction, with duration and success or failure. Previews, discarded drafts, cancelled queries and rejected confirmations do not add entries. Earlier history keeps its **SQL editor** label. Selecting an entry loads it into the editor without running it. Running it there follows the manual SQL rules.

SQL history is **plain text** and may include old and new cell values. Statements over 64 KiB and SQL containing common secret markers are skipped. These checks cannot detect every sensitive value. Turn off recording for the session or clear saved entries under **History**. Changing a connection's target or environment or deleting it clears its history. Unsaved drafts stay in memory and are discarded on close.

Connection passwords go to Windows Credential Manager with [local-machine persistence](https://learn.microsoft.com/en-us/windows/win32/api/wincred/ns-wincred-credentialw), macOS Keychain or Linux Secret Service. There is no plaintext fallback. Changing host, port, database, user or TLS requires clearing or replacing a saved password. PG Guard does not export credentials to the renderer. OS-level backups and sync settings are managed by the operating system.

## SQL editor

**Ctrl/Cmd + Enter** follows the toolbar. With no selection, **Run SQL** submits the whole editor. With a selection, **Run selection** submits only the highlighted text, even if it is part of a statement. A whitespace-only selection does nothing. Guard checks, confirmation, statement numbers and history all refer to the submitted SQL. Check the selection carefully, especially the WHERE clause.

The editor highlights PostgreSQL keywords, common functions and types. Suggestions appear as you type, or press **Ctrl + Space**. Use **↑/↓** to choose, **Tab** or a click to accept, and **Esc** to dismiss. **Enter** accepts a suggestion only after you explicitly open the list or navigate it.

### Column completion

Give `public.products` the alias `p` and type `p.` to see its columns, PostgreSQL types and primary key markers. Narrow the list to `p.un` and press **Tab** to insert `p."unit_price"`. In the outer query below, `c.` offers only the two names the `catalog` CTE exposes, `item` and `price`.

![Typing p. shows four product columns, Tab completes unit_price, and c. suggests the two output aliases of the catalog CTE](docs/images/column-completion.gif)

[View the suggestions as a still image](docs/images/column-completion.jpg) · [Watch on the website](https://liuguowei4.github.io/pg-guard/?demo=completion#demos)

<details>
<summary>Try the SQL from the recording</summary>

Paste this into the editor with the [sample products table](#try-it-locally) available. Replace `p."unit_price"` in the filter with `p.`, or replace `c."price"` in the last line with `c.`. No need to run the query.

```sql
WITH catalog AS (
  SELECT p.product_name AS item, p.unit_price AS price
  FROM public.products AS p
  WHERE p."unit_price" >= 30
)
SELECT c."item", c."price" FROM catalog AS c;
```

</details>

The editor also looks after the cursor for `FROM` and `JOIN`, so aliases work in the select list. In a single-table query, press **Ctrl + Space** to suggest columns without a qualifier.

CTEs and derived tables expose their output columns. In this example, replace the outer `*` with `d.` to see `id`, `amount` and `double_amount`. The original `order_id` and other fields from `orders` stay out of the list.

```sql
WITH recent AS (
  SELECT order_id AS id, amount FROM public.orders
)
SELECT *
FROM (SELECT r.*, r.amount * 2 AS double_amount FROM recent r) AS d;
```

The editor recognizes explicit column lists, quoted aliases, `*` and `alias.*`. Direct references retain known column types. Give complex expressions an `AS` alias for reliable completion. The editor skips ambiguous output names and expressions whose names it cannot infer.

The editor shares Explorer's in-memory cache. The first lookup for a table or view reads its catalog metadata from the current PostgreSQL connection. It never sends the editor text for completion, runs the query or adds a history entry. Use **Refresh structure** or refresh Explorer after schema changes. Qualify the source table with its schema if the name is ambiguous.

### Running multiple statements

Each batch goes to PostgreSQL in one request. **Results** lists completed statements in order with their affected or returned row counts. The last result opens first. Select a statement with a click or the up and down arrow keys to inspect its grid or execution plan. CSV and JSON copy only the selected result's loaded rows, preserving NULL and excluding drafts. When history is enabled, each eligible batch adds one **SQL editor** entry containing all submitted statements.

When PostgreSQL reports a statement error, **Results** selects the **Failed** entry and shows the original SQL and server error. Earlier results remain available. Their counts reflect work before the error, and changes may have rolled back.

Statements that never ran appear as **Skipped** in their original order. Select one to see its SQL and which statement stopped the batch. A syntax error can prevent even earlier statements from running. If PG Guard cannot reliably locate the failure, it displays a batch error and keeps only confirmed results.

Each run opens a fresh session, so finish explicit transactions in the same batch. Temporary tables, session settings and open transactions do not persist across runs.

Each result displays up to 5,000 rows. All results in one batch share a display budget of about 8 MiB. Larger queries may still run to completion. Use LIMIT to bound server work.

## Development

Install Node.js 22.12+, current stable Rust (1.89+ for file locking) and the [Tauri v2 prerequisites](https://v2.tauri.app/start/prerequisites/). On Windows, use the MSVC toolchain with Desktop development with C++, the Windows SDK and WebView2. Linux also needs Secret Service, D-Bus and OpenSSL development libraries. Target PostgreSQL 12+ for table editing. Windows x64 is the primary validation platform.

```sh
npm ci
npm run tauri dev
```

Use `npm run tauri build -- --no-bundle` to build a standalone executable or `npm run tauri build` for native installers. `npm run dev` alone serves a UI preview with no database access.

### Checks

[Check demos and downloads](https://github.com/liuguowei4/pg-guard/actions/workflows/links.yml) runs on every push and when a release or pre-release is published. A push checks the most recently published version, including pre-releases. A publication checks the event's tag. Use **Run workflow** on `main` to recheck after editing release notes or replacing an asset.

The workflow checks all four GIFs and the Windows x64 download links in both READMEs, both live websites and the public release notes. It opens each demo in Chrome, verifies the ZIP against its SHA256 file and reads every archive entry without running the app. Keep the download links in sync with the published version.

Run the checker tests offline with Python 3.12 after installing the check dependencies in a virtual environment.

```sh
python -m pip install -r scripts/link_check/requirements.txt
python -m unittest discover -s scripts/link_check -v
```

Run the application checks separately.

```sh
npm test
npm run build
cargo fmt --all -- --check
cargo clippy --workspace --all-targets -- -D warnings
cargo test --workspace --locked
```

The UI tests exercise result tabs, selection, completion and guard confirmation. On Windows, run the integration tests with PostgreSQL's `initdb.exe` and `pg_ctl.exe` on PATH, or pass the directory with `-PgBin`.

```powershell
.\scripts\test-postgres.ps1
```

The script starts a disposable cluster on a random loopback port, runs the tests and removes the cluster. The tests use temporary OS credentials and an in-memory history database. They cover an eight-statement batch that succeeds or fails at each position, retained results, skipped SQL, permission errors, and one history entry per recorded batch.

For an existing **disposable** cluster on 127.0.0.1, set `PG_GUARD_TEST_PORT` and optionally `PG_GUARD_TEST_PASSWORD` for the postgres database and role, then run `cargo test --workspace --locked -- --ignored`. Set `PG_GUARD_TEST_DATABASE` to override the database for the desktop IPC test only. Never use production credentials or a shared database for the tests.

### Layout

- `src-tauri/` starts the window, opens SQLite, registers IPC and owns cancellation state.
- `crates/pg-core/src/` separates profiles and history (`storage`), OS credentials (`vault`), PostgreSQL sessions and catalog access (`postgres`), AST analysis (`guard`), confirmations (`policy`) and SQL generation and transactions (`diff`).
- `src/api/` contains the typed IPC client. `src/features/` separates connections, explorer, SQL editor and virtualized results. Future SSH connections belong at the session boundary, JSONB editors in the grid, and lock diagnostics in dedicated catalog queries.

Distributed under the [MIT license](LICENSE).
