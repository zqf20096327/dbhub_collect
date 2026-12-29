<div align="center">

<img src="packaging/icone.png" width="96" alt="GigaLite icon">

# GigaLite

**A native SQLite browser and editor that stays fast on multi-gigabyte databases.**

[![Build](https://github.com/salahgroup/gigalite/actions/workflows/compiler.yml/badge.svg)](https://github.com/salahgroup/gigalite/actions/workflows/compiler.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a)](LICENSE)
![Version 1.0.1](https://img.shields.io/badge/version-1.0.1-2563eb)
![Rust 1.95+](https://img.shields.io/badge/rust-1.95%2B-b7410e)
![SQLite 3.54.1](https://img.shields.io/badge/SQLite-3.54.1-0f80cc)
![Windows, Linux, macOS](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-475569)

English · [Français](LISEZMOI.md)

</div>

![Browsing a filtered table, with the JSON cell editor open](docs/images/data-en.png)

GigaLite opens, browses, edits, queries and analyses SQLite databases. It covers the features of DB Browser for SQLite and adds tools for large files. A 2.8 GB table of 32 million rows is on screen in under half a second, using 17 MB of memory.

It is a single 25 MB executable written in Rust. There is no web view, no runtime to install, and no graphics card requirement. The interface is available in English and French.

GigaLite is an independent project. It is not affiliated with DB Browser for SQLite or with the SQLite project.

## Contents

- [Features](#features)
- [Screenshots](#screenshots)
- [Installation](#installation)
- [Quick start](#quick-start)
- [How saving works](#how-saving-works)
- [Column filters](#column-filters)
- [Keyboard shortcuts](#keyboard-shortcuts)
- [Command line](#command-line)
- [Performance](#performance)
- [Security and privacy](#security-and-privacy)
- [Configuration](#configuration)
- [Known limits](#known-limits)
- [Building from source](#building-from-source)
- [Tests](#tests)
- [Architecture](#architecture)
- [Contributing](#contributing)
- [Third-party software](#third-party-software)
- [License](#license)

## Features

### Browse and edit data

- Filter each column (`>10`, `10~20`, `/regex/`, `NULL`…), search every column at once, or write a free SQL condition.
- Sort by several columns.
- Edit in the grid, in a form, or through a view that has `INSTEAD OF` triggers.
- Copy and paste ranges to and from Excel or LibreOffice.
- Find and replace, and undo cell edits one by one.
- Freeze or hide columns, format values with date presets or any SQL expression, and colour cells with rules.
- Follow foreign keys with Ctrl+click.
- View and edit a cell as text, JSON, XML, hexadecimal or image, and load or save its content as a file.

### Design the schema

- Create and alter tables, indexes, views and triggers. The table editor tells you whether a change is immediate or needs to copy the table.
- Draw the entity-relationship diagram automatically and export it as SVG or PNG.
- Edit pragmas from a dedicated tab.

### Write SQL

- Several tabs, syntax highlighting, completion, formatting, history and query parameters.
- Find and replace, with regular expressions.
- Annotated query plan.
- Results of several million rows, exportable without running the query again.

### Import and export

| | CSV | JSON | JSON Lines | SQL | Excel | Markdown | HTML |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Import | ✓ | ✓ | ✓ | ✓ | | | |
| Export | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

- CSV import detects the separator, the encoding and the column types, and shows a preview.
- Data, results, scripts, structure and diagram can be printed. The preview opens in your web browser, where you can also save a PDF.

### Analyse

- **Disk space** used by each table and index.
- **Column profile**: distinct values, `NULL` count, range, average, distribution, most frequent values.
- **Global search** for a text in every table.
- **Database comparison**, which writes the SQL script that turns one database into the other.
- **Charts** (line, points, bars) from any table or result, saved as PNG or SVG.

### And also

- **Encryption**: open, create and re-key SQLCipher databases, or make an encrypted or decrypted copy.
- **Projects** (`.glproj`): keep queries, attached databases, filters, sorts, column layout and charts. DB Browser projects (`.sqbpro`) open too.
- Attached databases, loadable extensions, hot backup, integrity checks, `VACUUM`, `ANALYZE`.
- Command palette (Ctrl+P), dark and light themes, custom fonts and SQL colours.

## Screenshots

| SQL editor | Entity-relationship diagram |
|---|---|
| ![SQL editor with results](docs/images/sql-en.png) | ![Diagram of five linked tables](docs/images/diagram-en.png) |
| **Column profile** | **Light theme** |
| ![Statistics and distribution of a column](docs/images/analysis-en.png) | ![Table of 600,000 rows in the light theme](docs/images/light-en.png) |

The data shown is fictional.

## Installation

Packages are listed on the [Releases](../../releases) page. You can also [build from source](#building-from-source).

| System | File | State |
|---|---|---|
| Windows 64-bit | `GigaLite.exe` | Main platform, tested on Windows 11 |
| Windows 64-bit, installer | `GigaLite-installation.exe` | Same program, installs itself |
| Linux x86-64 | `gigalite-linux-x86_64.tar.gz` | Tested on Ubuntu 24.04 in a virtual machine, under X11 and Wayland |
| macOS 11 or later, Intel and Apple Silicon | `gigalite-macos.dmg` | Basic use checked on macOS 15 (Intel) and macOS 26 (Apple Silicon) |

### Windows

**Portable**: run `GigaLite.exe`. Nothing to install.

**Installed**: run `GigaLite-installation.exe`. It installs to `%LOCALAPPDATA%\Programs\GigaLite`, without administrator rights. It adds a Start menu entry and an uninstaller, and can associate `.db`, `.sqlite` and `.glproj` files.

For an unattended installation:

```powershell
.\GigaLite-installation.exe --installer --silencieux
```

To remove it:

```powershell
.\GigaLite-installation.exe --desinstaller --silencieux
```

The executable is not code-signed, so Windows may show an "unknown publisher" warning on first launch.

### Linux

```bash
tar -xzf gigalite-linux-x86_64.tar.gz
./gigalite
```

`./gigalite --installer` copies the program to `~/.local/bin` and adds it to the application menu, with file associations. To do it without a window, add `--silencieux`. To remove it, run `~/.local/bin/gigalite --desinstaller --silencieux`.

Requirements:

- glibc 2.30 or later (Ubuntu 20.04, Debian 11, Fedora 31 and newer);
- an X11 or Wayland desktop. The `-q` mode works without one;
- `xdg-desktop-portal` with a desktop backend, or `zenity`, for the file dialogs. GNOME and KDE provide it. Without either, **Open** does nothing: pass the file on the command line instead.

The tests ran in a QEMU virtual machine with the Openbox and Weston window managers. Real GNOME and KDE desktops, and a physical Linux computer, have not been tried yet.

### macOS

Open `gigalite-macos.dmg` and copy GigaLite to the Applications folder. The same file works on Intel and Apple Silicon Macs. Where this page or the application says `Ctrl`, press `⌘`.

The application is not notarized by Apple, so macOS blocks it the first time. Try to open it once, then go to **System Settings > Privacy & Security** and choose **Open Anyway**.

On every build, GitHub opens the package on both types of Mac, runs a query and saves the database. File dialogs, printing and long everyday use have not been tried yet. Please [tell us](#contributing) what happens.

## Quick start

1. Start GigaLite and press **Ctrl+O**, or drop a database onto the window.
2. Pick a table in the **Data** tab. Type in the boxes under the headers to filter, click a header to sort.
3. Press **Enter** or **F2** on a cell to edit it.
4. Open the **SQL** tab, type a query and press **F5**.
5. Press **Ctrl+S** to write your changes to the file.

**Ctrl+P** opens the command palette, which reaches any table or command.

## How saving works

Nothing is written to your database until you click **Save** (Ctrl+S). **Discard changes** goes back to the last save.

Four actions are exceptions and apply immediately:

- a change made in the **Pragmas** tab;
- `VACUUM`;
- a change of encryption key;
- an SQL script that contains `COMMIT`.

## Column filters

| Type | To keep rows where the value |
|---|---|
| `abc` | contains "abc" |
| `=abc` `<>abc` | is equal to, is different from "abc" |
| `>10` `<=5` | compares to a number or text |
| `10~20` | is between 10 and 20, inclusive |
| `a%b_` | matches a `LIKE` pattern |
| `/pattern/` | matches a regular expression |
| `NULL` `NOT NULL` | is empty, is filled in |

## Keyboard shortcuts

| Everywhere | |
|---|---|
| Ctrl+O | Open a database |
| Ctrl+S | Save changes |
| Ctrl+P | Command palette |
| Ctrl+1 … Ctrl+6 | Switch tab |

| Data | |
|---|---|
| Enter, F2 | Edit the cell |
| Delete | Set the selection to `NULL` |
| Ctrl+C, Ctrl+Shift+C | Copy, copy with headers |
| Ctrl+V | Paste cells |
| Ctrl+A | Select all |
| Ctrl+Z | Undo the last cell edit |
| Ctrl+Home, Ctrl+End | First row, last row |
| Ctrl+click on a value | Follow the foreign key |
| Shift+click on a header | Sort by one more column |
| F5 | Reload the table |

| SQL | |
|---|---|
| F5, Ctrl+Enter | Run everything, or the selection |
| Shift+F5 | Run the statement under the cursor |
| Ctrl+Space | Complete |
| Ctrl+/ | Comment lines |
| Ctrl+F, Ctrl+H | Find, replace |
| F3, Shift+F3 | Next match, previous match |
| Ctrl+T | New tab |

## Command line

```text
gigalite [options] [database | project | CSV file]

  -s, --sql <file>         Run this script after opening
  --import-csv <file>      Import this CSV file
  -t, --table <table>      Table to show, or import target
  -q, --quit               Do everything without a window, save, then quit
  -R, --read-only          Open read-only
  -S, --settings <file>    Use this settings file
  -v, --version            Show the version
  -h, --help               Show this help
```

Open a database on a given table, read-only:

```bash
gigalite -R -t customers shop.db
```

Import a CSV file, then run a script, without a window:

```bash
gigalite -q --import-csv customers.csv -t customers -s cleanup.sql shop.db
```

With `-q`:

- the database is created if it does not exist;
- CSV files are imported before scripts run, whatever the order of the options;
- the exit code is 0 on success and 1 on error;
- encrypted databases are not supported, because there is no option to pass a key.

On Windows, PowerShell does not wait for a windowed program. In a script, pipe the output to wait for the end: `.\GigaLite.exe -q -s cleanup.sql shop.db | Out-Host`.

## Performance

GigaLite was timed against six programs on 39 tests, on 26 and 27 December 2026. Its median was the best on all 39. Here is a selection; lower is better.

| Test | GigaLite | DB Browser 3.13.1 | Letos 4.0.4 | HeidiSQL 12.23 | DBeaver 26.3.1 | DbGate 7.4.0 | Beekeeper 6.3.7 |
|---|--:|--:|--:|--:|--:|--:|--:|
| Launch | **187 ms** | 560 ms | 418 ms | 781 ms | 5.4 s | 3.0 s | 2.4 s |
| Launch and show a 32 M-row table (2.8 GB) | **451 ms** | 5.4 s | 2.2 s | 4.6 s | 7.8 s | 5.4 s | 3.1 s |
| Memory with that table open | **17.3 MB** | 382 MB | 50.3 MB | 21.9 MB | 366 MB | 361 MB | 941 MB |
| Next page | **12 ms** | 19 ms | 17 ms | 22 ms | 42 ms | 22 ms | 170 ms |
| Find a text in 32 M rows, no index | **619 ms** | 5.9 s | 4.6 s | 5.5 s | 5.7 s | 5.3 s | 5.1 s |
| Join and group, 5 M rows | **2.1 s** | 9.2 s | 7.8 s | 14.5 s | 7.9 s | 4.4 s | 4.1 s |
| Update 4 M rows | **2.1 s** | 5.2 s | 2.8 s | 3.3 s | 3.3 s | 2.8 s | 2.6 s |
| Export 5 M rows to CSV | **0.56 s** | 13.2 s | 12.2 s | 33.4 s | 10.3 s | 23.9 s | 156 s |
| Import 2 M rows from CSV | **1.2 s** | 2.4 s | 31.8 s | 66 s | 7.1 s | 88 s | paid version |

**Read this before quoting the figures.**

- The tests were chosen and written by the author of GigaLite, and run on one PC: Ryzen 5 8645HS, 32 GB of RAM, NVMe SSD, Windows 11.
- They cover SQLite only. HeidiSQL, DBeaver, DbGate and Beekeeper Studio also handle MySQL, PostgreSQL and others, which GigaLite does not. Part of their weight comes from that.
- GigaLite was optimised on these same tests after a first run showed where it lost. The other programs had no such chance.
- The other programs are the free versions with default settings.
- Files were already in the Windows cache. A database larger than free memory depends mostly on your disk.
- The closest result is 1.1 times: memory with 3,000 tables, against HeidiSQL.

The raw values are in [`benchmark/mesures-comparatif.json`](benchmark/mesures-comparatif.json). The scripts are in [`benchmark/outils`](benchmark/outils). Set `GIGALITE_BENCH` to the folder that holds the test databases and the other programs.

To time the engine on your own machine, where the second argument is the number of rows to generate:

```bash
cargo run --release --example mesure -- big.db 5000000
```

## Security and privacy

**Privacy.** GigaLite collects nothing and sends nothing. The only network request it makes is the update check, which only runs when you ask for it: from the **Help** menu, or at start-up if you turn that on.

**Databases from strangers**

- Views and triggers cannot call your extensions unless you allow it in Preferences ▸ Extensions.
- Importing an SQL script refuses to open another file or change the key. The SQL tab and the `-s` option do not have this restriction: read a script before running it there.
- A project that points to another computer asks before connecting.
- When you export a CSV for Excel, tick **Neutralize formulas** if the data comes from someone you do not know.

**Encryption keys**

- Queries that contain a key are left out of the history, and the key is masked in the log.
- Keys are not saved in projects. A project does keep the exact text of your SQL tabs, so do not leave a key there.

**Extensions** are native code with the same rights as GigaLite. Only load those you trust.

**Reporting a vulnerability.** Please do not open a public issue. Use *Security ▸ Report a vulnerability* on the repository page.

## Configuration

Preferences are in the **Edit** menu: language, fonts, SQL colours, cache, row limit, extensions, updates.

| System | Settings file |
|---|---|
| Windows | `%APPDATA%\GigaLite\reglages.json` |
| Linux, macOS | `~/.config/gigalite/reglages.json` |

| Environment variable | Effect |
|---|---|
| `GIGALITE_CONFIG` | Folder that holds the settings file |
| `GIGALITE_LANG` | `en` or `fr`, overrides the preference |
| `GIGALITE_UPDATE_URL` | Default update address, read **when compiling** |

By default it is this project's releases page. The update address must use `https://`. It can be the `releases/latest` address of the GitHub API, or a JSON file such as:

```json
{"version": "1.1.0", "url": "https://example.com/download"}
```

## Known limits

- Sorting without an index reads the whole table. GigaLite then offers to create the index.
- A sorted or filtered view, or an SQL result, stops at 1 million rows by default. You can change this in the preferences (0 = no limit).
- While changes are unsaved, reads share the write connection and no longer run in parallel.
- Ctrl+Z only undoes cell edits. For the rest, use **Discard changes**.
- In a view, a row can be edited only if no other row is identical to it.
- Excel is limited to 1,048,575 rows of data per sheet. The export warns you if it is truncated.
- Printing data is limited to the first 5,000 rows.
- On macOS, double-clicking a database does not open it in GigaLite. Use **Open** instead.
- There is no DBHub.io integration.

## Building from source

You need [Rust](https://rustup.rs) 1.95 or later and a C compiler (MSVC Build Tools on Windows, GCC or Clang on Linux, Xcode Command Line Tools on macOS). SQLite and SQLCipher are compiled with the project.

```bash
git clone https://github.com/salahgroup/gigalite.git
cd gigalite
cargo build --release
```

The program is `target/release/gigalite` (`gigalite.exe` on Windows). A copy whose name contains `installation` acts as the installer.

- **`LNK1104` on Windows**: the path is too long. Set `CARGO_TARGET_DIR` to a short folder such as `C:\t`.
- **macOS app and disk image**, on a Mac: `bash packaging/macos.sh target/release/gigalite out`. This covers the Mac's own processor; the [workflow](.github/workflows/compiler.yml) shows how to build for both.
- **Continuous integration**: [`compiler.yml`](.github/workflows/compiler.yml) tests the engine and builds the three systems on each push.

## Tests

```bash
cargo test
```

There are 99 tests, one of which is ignored by default:

| Suite | Tests | Covers |
|---|--:|---|
| `--lib` | 33 (32 on Linux) | Parsing, filters, DDL, sorting, settings, updates |
| `--test moteur` | 30 | Engine: reading, writing, import, export, encryption |
| `--test interface` | 23 | The real interface, driven by clicks and keys |
| `--test securite` | 12 | Hostile databases, projects and scripts |
| `--test anglais` | 1 | No French text left in the English interface |

The suites pass on Windows 11 and on Ubuntu 24.04. On Linux, the interface tests need a Vulkan driver; `mesa-vulkan-drivers` is enough.

Set `GIGALITE_CAPTURES` to an existing folder to make the interface tests write their screenshots there.

## Architecture

```text
src/
  main.rs, cli.rs      Entry point and command line
  window.rs            Window, input and frame scheduling
  raster.rs            Software renderer
  crypto.rs            Cryptographic provider for SQLCipher
  install.rs           Built-in installer
  update.rs            Update check
  lang.rs              English translations
  db/                  Engine, no interface code
    engine.rs          Connections, background jobs, transactions
    view.rs            Paged table reading, parallel scans, editing
    psort.rs           Parallel sort
    spool.rs           Large results kept on disk
    vfs.rs             SQLite file layer with grouped reads and writes
    io.rs              Import and export
    ddl.rs, schema.rs  Table changes and schema reading
    tools.rs, sql.rs   Analysis, comparison, SQL tokenizer
  ui/                  Interface, one file per tab or panel
tests/                 Integration tests
examples/              Engine timing tools
benchmark/             Raw values and scripts
packaging/             Icons and macOS bundle
```

A few choices explain most of the speed:

- **One writer, several readers.** Writes go through one connection held in a transaction until you save. Reads use a pool of read-only connections, and large scans are split by `rowid` range across threads.
- **Only what is visible.** The grid loads pages of rows around the screen, never the whole table.
- **Large results go to disk.** A result of several million rows is written to a temporary file, then read back page by page. The file is encrypted when the database is.
- **Drawn by the processor.** [egui](https://github.com/emilk/egui) builds the interface and a small renderer draws only the areas that change. This avoids the memory and start-up time of a graphics driver.

## Contributing

Bug reports, ideas, translations and code are welcome.

**The most useful help right now** is to use GigaLite every day on macOS, or on a real GNOME or KDE desktop, and tell us what happens.

**To report a bug**, open an [issue](../../issues) with the output of `gigalite --version`, your system, the steps to reproduce, and a small sample database if you can. Never attach private data.

**To propose a change**

1. For anything large, open an issue first to agree on the idea.
2. Create a branch and keep each pull request to one subject.
3. Add a test that fails without your change.
4. Run `cargo test` and check that everything passes.

**Project conventions**

- Interface text is written in French with `tr("…")` or `trf!`, and its English version goes in `src/lang.rs`. The `anglais` test fails if one is missing on the screens it visits.
- `src/db` never depends on egui.
- Code carries no comments: names and tests explain it.
- A change that claims to be faster comes with before and after timings.

## Third-party software

GigaLite is built on, among others:

| Software | Use | License |
|---|---|---|
| [SQLite](https://sqlite.org) | Database engine | Public domain |
| [SQLCipher](https://www.zetetic.net/sqlcipher/) | Encryption | BSD-3-Clause |
| [rusqlite](https://github.com/rusqlite/rusqlite) | SQLite bindings | MIT |
| [egui](https://github.com/emilk/egui) | Interface | MIT or Apache-2.0 |
| [winit](https://github.com/rust-windowing/winit) | Windows and input | Apache-2.0 |
| [resvg](https://github.com/linebender/resvg) | SVG rendering | MIT or Apache-2.0 |
| [RustCrypto](https://github.com/RustCrypto) | AES, HMAC, PBKDF2, SHA | MIT or Apache-2.0 |

[`THIRD-PARTY-LICENSES.txt`](THIRD-PARTY-LICENSES.txt) contains the license texts of everything in the released program. Everything in the released program can be used under permissive terms. One test-only dependency, `colored`, is under MPL-2.0. The [`vendor`](vendor/README.md) folder holds four adapted copies, which avoid packages with security notices.

## License

GigaLite is released under the [MIT license](LICENSE). Unless you state otherwise, any contribution you submit is under the same license.

Third-party software keeps its own license.
