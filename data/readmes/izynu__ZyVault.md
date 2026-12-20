# ZyVault

A local-first Windows desktop application for importing, understanding, organising,
analysing and reporting on data files. Built with Python and PySide6, every record,
original file, index and report stays on the machine it was imported on.

There is no cloud database, no mandatory account and no telemetry. The only network
request the application can make is an optional version check against the GitHub
releases API, which the user can switch off in Settings.

## What it does

- **Import Centre.** Import individual files, folders or mixed batches by drag and
  drop. Every import is analysed first: format, delimiter, encoding, column types,
  date order, identifiers, duplicates and quality problems are shown in a preview
  before anything is written. The original file is kept byte-for-byte alongside the
  parsed records.
- **Automatic organisation.** Datasets are placed in categories, columns get logical
  types and roles, relationships between datasets are proposed, duplicate records are
  detected and every import produces a quality score.
- **Data Explorer.** Browse any dataset with a paginated table, column manager, global
  search, filters, sorting and grouping. Saved views keep a filter set for later.
- **Date range management.** Every page respects one active range: today, yesterday,
  the last 7, 30 or 90 days, this or the previous week, month, quarter, year or
  financial year, a single date, or a custom range. Every export and report records
  the range it was built with.
- **Deterministic analytics.** Counts, sums, averages, medians, distinct counts,
  standard deviation, variance and period-over-period growth, computed with exact
  decimal arithmetic. No value is invented and no AI is involved.
- **Reports and exports.** Twelve export formats with real structure: XLSX, CSV,
  ODS, DOCX, PDF, HTML, TXT, PPTX, JSON, XML, Parquet and SQL. Word documents carry
  page numbers and repeating table headers; PDFs wrap long tables across pages with
  numbered pages; spreadsheets keep real dates, numbers and frozen headers.
- **Safety.** Online SQLite backups, portable `.zyvbundle` archives, vault recovery
  from an existing folder, integrity checks, and an uninstaller that removes the
  program but never the data.

## Requirements

- Windows 10 version 1809 or later, or Windows 11.
- The installer is self-contained and needs no Python installation.

## Installing

Download `ZyVault-1.0.0-Setup.exe` from the
[releases page](https://github.com/izynu/ZyVault/releases) and run it. The installer
creates a Start menu entry and a desktop shortcut. The vault (the database and the
original files) lives at `%LOCALAPPDATA%\ZyVault\vault` by default, separate from the
program directory, so uninstalling the application leaves the data in place.

## Building from source

The build must run on Windows because PySide6 and the packaged runtime are
platform-specific.

```bat
python -m venv venv
venv\Scripts\python.exe -m pip install -r requirements.txt
venv\Scripts\python.exe -m pip install pyinstaller
venv\Scripts\python.exe -m PyInstaller packaging\ZyVault.spec --noconfirm --clean
```

The application appears in `packaging\dist\ZyVault\ZyVault.exe`. To build the
installer, install [Inno Setup 6](https://jrsoftware.org/isinfo.php) and run:

```bat
"%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe" packaging\installer.iss
```

The installer is written to `packaging\dist\ZyVault-1.0.0-Setup.exe`.

## Tests

```bat
venv\Scripts\python.exe -m pytest tests -q
```

The suite covers parsing and format detection, date parsing and range resolution,
database persistence, duplicate detection, calculation accuracy, every export format,
export and import reconciliation, reports and natural-language queries, backups and
restoration, and widget construction.

## Repository layout

| Path | Contents |
| --- | --- |
| `zyvault/core` | Models, settings, paths, date parsing, utilities |
| `zyvault/db` | Schema, connections, record engine, repository |
| `zyvault/parsers` | Format detection, readers and the ZIP handler |
| `zyvault/analysis` | Column profiling, type inference, categorisation, relationships |
| `zyvault/analytics` | Query building, statistics and insight packs |
| `zyvault/services` | Vault, import, backup and integrity services |
| `zyvault/exporters` | One module per export format and the shared document model |
| `zyvault/reporting` | Report builder, templates and the natural-language query parser |
| `zyvault/ui` | Theme, glass rendering, widgets and the eleven application pages |
| `zyvault/updates` | GitHub release check and the update prompt |
| `packaging` | PyInstaller spec, Inno Setup script and icon generation |
| `site` | The project website and its build script |
| `docs` | Reference data analysis and third-party notices |

## Licence

See [LICENSE](LICENSE). Third-party components are listed in
[docs/THIRD-PARTY-NOTICES.md](docs/THIRD-PARTY-NOTICES.md).
