# SQLite Viewer for OpenCode Desktop

A GUI plugin for OpenCode Desktop (Rune, GUI plugin contract 1.22+): browse SQLite databases, tables, views and schema, and run SQL queries without leaving the app.

Built for large databases:

- only the current page of rows (100–2000, default 500) and the columns that fit the width reach the UI;
- long values are shown as short previews; the full value (up to 64 KB) is loaded on demand when you click a row;
- SQLite runs in a separate Python 3 helper process (`sqlite3` from the standard library), so the OpenCode UI thread is never blocked;
- one helper process per open database, at most 4 at a time (idle ones are stopped);
- tables use the native `ui.table`, the object list uses `ui.virtualList`, and heavy subtrees are memoized;
- queries have a timeout and a Stop button; the helper is restarted on the next request.

![SQLite Viewer demo: browse invoices, type SE to get the SELECT suggestion, run a highlighted SQL query and open Schema](docs/screenshots/demo.gif)

Screenshots:

![SQLite Viewer showing a demo database](docs/screenshots/data.png)

| SQL query | Schema |
| --- | --- |
| ![SQL query tab with inline syntax highlighting, line numbers and a result table](docs/screenshots/sql.png) | ![Schema tab with DDL, columns, foreign keys and indexes](docs/screenshots/schema.png) |

The screenshots use the synthetic demo database in [`examples/shop.sqlite`](examples/shop.sqlite) (made-up artists, customers and invoices).

## Features

- **Data** — page-by-page browsing of tables and views, click a column header to sort, rows-per-page selector, column paging for wide tables, copy the loaded rows as CSV.
- **Row details** — click a row to see every value: types (`INTEGER`, `REAL`, `TEXT`, `BLOB`, `NULL`), full text / HEX BLOB preview (within the cache), copy a single value or the whole row.
- **SQL query** — a custom inline SQL editor with VS Code-style syntax highlighting inside the editable field, line numbers, undo/redo, selection, copy/cut/paste and an autocomplete popup: type `SE` and pick `SELECT` (keywords, functions, types, tables/views and the selected table's columns; `Tab`/`Enter` accepts, arrows navigate, `Esc` closes). Run with `Ctrl+Enter` (`Cmd+Enter` on macOS) or the Run button, multiple statements separated by `;`, result table, copy result as CSV, cancel a running query. If RGBA surfaces are unavailable, it falls back to the host `ui.field` plus a live-highlighted SQL helper panel.
- **Read-only by default** — the database is opened with `mode=ro`. Writes (`INSERT`/`UPDATE`/`DELETE`/DDL) require unchecking **Read-only** and confirming; after a write, schema and the open table refresh automatically.
- **Schema** — syntax-highlighted DDL, columns (type, `PK`, `NOT NULL`, default), foreign keys, indexes and triggers.
- **Explorer** — filter tables and views, column counts, resizable sidebar.
- **Recent databases** — stored in the plugin store.
- **Human-readable errors** — not a SQLite file, database locked, read-only write, timeout, and so on.

## Installation

The plugin is just a folder with `plugin.toml`, `init.js` and `lib/` — no build step.

1. Clone the plugin into the OpenCode Desktop plugins directory:

   - Linux: `~/.local/share/rune-opencode.stable/plugins/sqlite-viewer/`
   - macOS: `~/Library/Application Support/rune-opencode.stable/plugins/sqlite-viewer/`
   - Windows: `%APPDATA%\rune-opencode.stable\plugins\sqlite-viewer/`

   The channel in the data folder name (`stable` / `beta` / `dev`) may differ.

   ```sh
   git clone https://github.com/lemantorus/opencode-sqlite-viewer.git \
     ~/.local/share/rune-opencode.stable/plugins/sqlite-viewer
   ```

2. Restart OpenCode Desktop. On first launch the app asks to enable **SQLite Viewer** (requested capability: `process`) — allow it.

3. Open a database:
   - click a `.db`, `.sqlite`, `.sqlite3`, `.db3` or `.s3db` file in the file panel — it opens in a **SQLite Viewer** tab instead of “Binary file”;
   - or run `SQLite: Open database` (command palette / `Ctrl+Alt+Q` / `/sqlite [path]`);
   - or in the SQLite side panel click **Open database file…**, or drop a file onto the panel.

For development, run without installing:

```sh
opencode-desktop --plugin-dir /path/to/opencode-sqlite-viewer --plugin-hot
```

To load it through config, add the plugin to `plugins` in `opencode.jsonc`:

```jsonc
{
  "plugins": ["/absolute/path/to/opencode-sqlite-viewer"]
}
```

## Options

All options are optional and passed as an object entry in `opencode.jsonc`:

```jsonc
{
  "plugins": [
    {
      "package": "/absolute/path/to/opencode-sqlite-viewer",
      "options": {
        "queryTimeoutSeconds": 25,
        "queryLimit": 500,
        "pageSize": 500,
        "pythonBinary": "python3"
      }
    }
  ]
}
```

| Option | Default | Description |
| --- | --- | --- |
| `queryTimeoutSeconds` | `25` | SQL query timeout in the helper (3–120 s). When exceeded, the query is interrupted and the connection stays usable. |
| `queryLimit` | `500` | Maximum rows returned by the SQL query tab (50–2000). |
| `pageSize` | `500` | Initial page size of the Data tab (50–2000). |
| `pythonBinary` | auto | Path or name of the Python 3 interpreter. By default `python3`, `python`, and on Windows also `py -3`, are tried. |

## Requirements and limitations

- Requires Python 3.8+ with the `sqlite3` module (bundled with Python). Check: `python3 -c "import sqlite3; print(sqlite3.sqlite_version)"`.
- Works with local files on the machine running OpenCode Desktop: SQLite is read by the helper process on the client. Paths from a remote server/workspace may not be accessible.
- Runs on OpenCode Desktop hosts implementing GUI plugin contract 1.15+ (declared contract: 1.15). On hosts older than 1.22 (`ui.tabs`, `ui.table`, `ui.progressBar`, `splitPane`, `captureKeys` unavailable) the plugin automatically uses button tabs, a virtualized fallback table, and guarded optional props; `Mod+Enter`/Tab capture depends on the host version, while the Run button and Enter-to-accept autocomplete still work.
- Write queries are real and commit immediately (autocommit); there is no undo. Explicit `BEGIN`/`COMMIT`/`ROLLBACK` are supported.
- SQL query results are limited to `queryLimit` rows and the first 64 columns; select the columns you need to see more.
- Every table column is reachable through column paging in the Data tab; one page shows as many columns as fit the width.
- The row cache is bounded (up to 64 KB per cell, 6 MB per result, 24 MB total); very large BLOBs/text are shown partially and marked as truncated.
- BLOBs are copied/exported as HEX.

## Demo database

`examples/shop.sqlite` is a small synthetic SQLite database (artists, albums, tracks, customers, invoices, a view, indexes, a trigger) used for the screenshots and for quick local testing:

```sh
opencode-desktop --plugin-dir "$(pwd)" --plugin-hot
# then in a session: /sqlite /absolute/path/to/examples/shop.sqlite
```

## Project layout

```text
opencode-sqlite-viewer/
├── plugin.toml          # GUI plugin manifest (id sqlite-viewer, capability process)
├── plugin.schema.json   # manifest JSON Schema for editors
├── package.json         # exports ./gui-experimental -> ./plugin.toml
├── init.js              # model: sessions, helper process, actions, tabs, commands
├── lib/
│   ├── view.js          # all UI on @opencode/ui + memoization and column layout
│   ├── worker.js        # Python helper lifecycle, JSON-RPC over stdin/stdout, cancel
│   ├── helper.js        # embedded Python helper source (SQLite, cache, CSV)
│   ├── sql-editor.js    # custom inline SQL editor on ui.surface (tokenizer, keys, autocomplete)
│   ├── sql-font.js      # embedded 8x18 bitmap font for the editor
│   └── format.js        # formatting, column width estimates, column decoration
├── examples/shop.sqlite # synthetic demo database
├── docs/screenshots/    # screenshots used in this README
├── LICENSE
└── README.md
```

## Manual checks

1. Open `examples/shop.sqlite` in the file panel — a viewer tab with tables should open instead of a binary placeholder.
2. Select a table; try sorting, the next row page and the next column page.
3. Click a row — the row values dialog opens.
4. Resize the panel or switch the app theme — the SQL editor surface re-renders to match.
5. On **SQL query**, type `SE` and accept the `SELECT` suggestion with `Tab`; check inline highlighting, run `SELECT sqlite_version();`, then an `UPDATE ...` while **Read-only** is on (it should fail), turn writes on and run it again.
6. On **Schema**, check the DDL, columns, indexes and foreign keys.
