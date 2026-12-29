# CIA World Factbook Archive 1971-2025

Every edition of the CIA World Factbook from 1971 to 2025 as one structured, queryable database: **55 years, 63 editions, 294 entities, 1.3 million fields**. It includes the 1971-1989 print editions, parsed from scans, and the 1990-2025 digital editions.

The Factbook was discontinued on 4 February 2026. This project preserves it.

This release holds the parsed text and the values derived from it. Page scans, maps, flags and photographs are not included; images for 1971-2025 are planned as a later addition.

**[Explore it online](https://worldfactbookarchive.org/)** · **[Download the database](https://github.com/MilkMp/CIA-World-Factbooks-Archive-1971-2025/releases/tag/v4.0)** · **[Get the app](https://worldfactbookarchive.org/apps)** · **[Documentation](https://milkmp.github.io/CIA-World-Factbooks-Archive-1971-2025/)**

| | |
|---|---|
| ![Homepage](docs/screenshots/homepage.png) | ![An entry from the January 1975 edition](docs/screenshots/archive_1970s.png) |
| ![Search](docs/screenshots/search_results.png) | ![Timeline map](docs/screenshots/timeline_map.png) |

**The offline app**

<p>
  <img src="docs/screenshots/app/home.png" alt="App: home" width="130">
  <img src="docs/screenshots/app/archive_1970s.png" alt="App: a 1975 entry" width="130">
  <img src="docs/screenshots/app/world_explorer.png" alt="App: World Explorer" width="130">
  <img src="docs/screenshots/app/held_together.png" alt="App: Held Together" width="130">
  <img src="docs/screenshots/app/game_mystery_country.png" alt="App: Mystery Country game" width="130">
</p>


## What is in it

| Years | Publication | Source | Editions |
|-------|-------------|--------|----------|
| 1971-1974 | Basic Intelligence Factbook (government-only) | Released scans, CIA Reading Room | 7 semiannual issues |
| 1975-1980 | National Basic Intelligence Factbook | Scans | 11 issues |
| 1981-1989 | The World Factbook (print) | Scans | 9 |
| 1990-1999, 2001 | The World Factbook | Project Gutenberg and CIA text files | 11 |
| 2000, 2002-2020 | The World Factbook | cia.gov HTML archives (Wayback Machine) | 20 |
| 2021-2025 | The World Factbook | factbook.json snapshots | 5 |

| Metric | Value |
|--------|-------|
| Edition entries | 14,692 |
| Data fields | 1,302,004 |
| Structured numeric sub-values | 1,859,837 |
| Field-name variants mapped | 3,118 |
| Size | 262 MB download, 753 MB open |

Upgrading from v3.5? Your queries still run, but 35,708 structured values changed scale. See the [release notes](docs/RELEASE_v4.0.md#changes-to-1990-2025).

## Quick start

Download `factbook.db.gz` from the [v4.0 release](https://github.com/MilkMp/CIA-World-Factbooks-Archive-1971-2025/releases/tag/v4.0) and unpack it. It is a plain SQLite file.

| File | Who it is for | Size |
|------|---------------|------|
| **`factbook.db.gz`** | **The download most people need.** The complete 1971-2025 Factbook in one SQLite file | 262 MB (753 MB unpacked) |
| `factbook-research-v4.0.sqlite` | Optional extra. How the 1971-1989 print issues were read and corrected; not a second copy of the Factbook | 252 MB |
| `SHA256SUMS.txt` | Checksums for both | 1 KB |

Start with `factbook.db.gz`. It already gives the source scan and page number for every 1971-1989 field. The research file adds the reading and correction record behind those fields, for people who want to audit them.

```sql
-- Egypt's population in every year it was printed, 1972-2025
SELECT c.Year, fv.NumericVal AS population
FROM Countries c
JOIN CountryFields cf    ON cf.CountryID = c.CountryID
JOIN FieldNameMappings m ON m.OriginalName = cf.FieldName
JOIN FieldValues fv      ON fv.FieldID = cf.FieldID
WHERE c.MasterCountryID = (SELECT MasterCountryID FROM MasterCountries
                           WHERE CanonicalName = 'Egypt')
  AND m.CanonicalName = 'Population' AND fv.SubField = 'total'
ORDER BY c.Year;
```

```python
import sqlite3

con = sqlite3.connect("file:factbook.db?mode=ro", uri=True)

# Full-text search across all 63 editions
rows = con.execute("""
    SELECT c.Year, e.Title, c.Name, cf.FieldName, cf.Content
    FROM CountryFieldsFTS
    JOIN CountryFields cf ON cf.FieldID = CountryFieldsFTS.rowid
    JOIN AllCountries c   ON c.CountryID = cf.CountryID
    JOIN Editions e       ON e.EditionKey = c.EditionKey
    WHERE CountryFieldsFTS MATCH ?
    ORDER BY c.Year
""", ("Helsinki",)).fetchall()
```

More examples: [queries/sample_queries.sql](queries/sample_queries.sql).

## Tables

| Table | Holds |
|-------|-------|
| `MasterCountries` | One row per entity across all years |
| `Countries` | One entry per entity per year (the year's main issue) |
| `AltCountries` | Entries from a year's second issue (1971, 1973-1979) |
| `AllCountries` (view) | Both of the above |
| `CountryCategories`, `CountryFields` | Sections and fields of each entry, text as printed |
| `FieldValues` | Numbers parsed out of the text, with units |
| `FieldNameMappings` | Raw field names mapped to canonical names |
| `Editions` | The 63 editions: title, issue month, print or digital |
| `PrintFieldSources` | Scan and page number behind every 1971-1989 field |
| `WithheldEntries` | 58 entries removed from the released 1971-1974 scans |
| `ISOCountryCodes` | ISO 3166 codes and names |

Full schema: [docs/DATABASE_SCHEMA.md](docs/DATABASE_SCHEMA.md).

## Read this before using 1971-1989

The print years come from OCR of scanned books, so they can contain misread characters, and some years have two issues. See the [v4.0 release notes](docs/RELEASE_v4.0.md) for what that means for queries, and [docs/METHODOLOGY.md](docs/METHODOLOGY.md) for how the text was checked.

## More

- [How the archive was built](docs/ETL_PIPELINE.md) and the [Python scripts](etl/)
- [Validation and known limits](docs/VERIFICATION.md)
- [How field names changed over 55 years](docs/FIELD_EVOLUTION.md)
- [Raw source files, 1990-2025](https://github.com/MilkMp/CIA-World-Factbooks-Archive-1971-2025/releases/tag/raw-sources-v1)
- [StarDict dictionaries for e-readers](https://github.com/MilkMp/CIA-World-Factbooks-Archive-1971-2025/releases/tag/v3.5-stardict) (1990-2025)
- [Executive summary, 1971-2025](docs/EXECUTIVE_SUMMARY_1971-2025.pdf) (2 pages)
- [Earlier 1990-2025 reports and release notes](archive/1990-2025-v3.5/)
- [Release history](https://github.com/MilkMp/CIA-World-Factbooks-Archive-1971-2025/releases)

## Cite

GitHub's "Cite this repository" button reads [CITATION.cff](CITATION.cff).

Milkovich, M. (2026). *CIA World Factbook Archive 1971-2025* (Version 4.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.18884612
## Licence

The World Factbook is a work of the United States Government and is in the public domain (17 U.S.C. § 105).
Code in this repository is released under the [MIT licence](LICENSE). The database is dedicated to the public domain under [CC0 1.0](LICENSE-DATA).

## About

The Factbook began in 1962 as a classified publication, and an unclassified edition followed in 1971. The 1971-1974 issues in this archive were distributed within government and were released later. This archive was built so the full run stays available to researchers, students and the public.
