<p align="center">
    <a href="https://laravel.com"><img alt="Laravel 13" src="https://img.shields.io/badge/Laravel-v13-orange?logo=Laravel&color=FF2D20"></a>
</p>
<p align="center">
    <a href="https://github.com/datio-one/worker/actions/workflows/pest.yml"><img alt="Pest" src="https://github.com/datio-one/worker/actions/workflows/pest.yml/badge.svg"></a>
    <a href="https://github.com/datio-one/worker/actions/workflows/pint.yml"><img alt="Laravel Pint" src="https://github.com/datio-one/worker/actions/workflows/pint.yml/badge.svg"></a>
    <a href="https://github.com/datio-one/worker/actions/workflows/phpstan.yml"><img alt="PHPStan Level 5" src="https://github.com/datio-one/worker/actions/workflows/phpstan.yml/badge.svg"></a>
    <a href="https://github.com/datio-one/source-offeneregister/blob/main/LICENSE.md"><img alt="License" src="https://img.shields.io/github/license/datio-one/source-offeneregister?color=blue&label=license"></a>
</p>

# Datio Source OffeneRegister

Read-only access to the [OffeneRegister](https://offeneregister.de/) SQLite database for Laravel.

The package provides access to over five million company records derived from the German commercial register (Handelsregister) through a dedicated Laravel database connection named `openregister`.

The data is provided as a historical snapshot. No API key, external service, or internet connection is required once the database has been downloaded.

## Installation

Install the package via Composer:

```bash
composer require datio/source-offeneregister
```

## Database

Download the SQLite database from [OffeneRegister.de](https://offeneregister.de/#download), extract the archive, and place the database file at:

```text
vendor/datio/source-offeneregister/database/openregister.db
```

The database is not included in the Composer package and must be downloaded separately.

## Usage

Access the database using Laravel's database manager:

```php
use Illuminate\Support\Facades\DB;

$connection = DB::connection('openregister');
```

The connection is intended for read-only access. The original database should remain unchanged.

## Data Quality

The dataset is a historical snapshot, collected primarily between June 2017 and January 2019. It is not actively maintained or updated by Datio.

Company records may be outdated, incomplete, or no longer accurate. The dataset should not be considered an authoritative source of current commercial register information.

## Data License

The OffeneRegister dataset is licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

The license permits sharing, adaptation, and commercial use, provided that appropriate credit is given, a link to the license is included, and any modifications are indicated.

## Attribution

The underlying dataset is provided by the OffeneRegister project. Credit goes to:

- [OffeneRegister](https://offeneregister.de/)
- [OpenCorporates](https://opencorporates.com/)
- [Open Knowledge Foundation Deutschland](https://okfn.de/)

Datio is an independent project and is not affiliated with these organizations.

## About Datio

[Datio](https://datio.one/) provides structured data, reusable data sources, APIs, and native framework integrations for developers.