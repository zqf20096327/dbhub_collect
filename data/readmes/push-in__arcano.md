# Arcano

[![Packagist](https://img.shields.io/packagist/v/pushinbr/arcano?label=packagist)](https://packagist.org/packages/pushinbr/arcano)
[![CI](https://github.com/push-in/arcano/actions/workflows/ci.yml/badge.svg)](https://github.com/push-in/arcano/actions/workflows/ci.yml)
![PHP 8.4+](https://img.shields.io/badge/php-8.4%2B-777bb4)
[![License: MIT](https://img.shields.io/github/license/push-in/arcano)](LICENSE)

Data mapper ORM for PHP 8.4+, derived from [Cycle ORM](https://github.com/cycle/orm)
2.18.1 and [Cycle Database](https://github.com/cycle/database) 2.23.3. The API
stays Cycle-compatible under the `Arcano\ORM` and `Arcano\Database` namespaces;
the hot paths (hydration, heap, eager loading, unit of work) were rewritten.
It runs in plain PHP and in long-lived [PAM](https://github.com/push-in/pam) workers.

[Install](#install) · [Usage](#usage) · [Untrusted input](#untrusted-input) · [Tests](#tests) · [Cycle docs](https://cycle-orm.dev/docs) · [Performance notes](docs/performance-plan.md)

## Install

```bash
composer require pushinbr/arcano
```

Drivers: SQLite, MySQL, PostgreSQL and SQL Server. Includes the schema builder,
attribute entities and migrations (forks of the matching Cycle packages).

## Overhead

ORM time minus raw PDO time, SQLite in memory, PHP 8.5 with JIT
(`benchmarks/compare.sh`). Ratio = other ORM overhead / Arcano overhead. See
[the benchmark reproduction guide](benchmarks/README.md) for Arcano-only runs
and the full Cycle ORM/Eloquent comparison.

- vs Cycle ORM: insert 6.8x, select_all 9.5x, find_pk 7.2x, eager 5.7x,
  update 6.3x, small_queries 6.1x.
- vs Eloquent 12: insert 6.4x, select_all 2.4x, find_pk 15x, eager 4.5x,
  update 8.9x, small_queries 7.7x.

Arcano keeps an identity map and a change snapshot per entity; Eloquent keeps
neither, which bounds the select_all gap. Details in
[docs/performance-plan.md](docs/performance-plan.md).

## Usage

```php
use Arcano\Annotated\Annotation\{Column, Entity};
use Arcano\Annotated\Annotation\Relation\HasMany;

#[Entity(role: 'author')]
class Author
{
    #[Column(type: 'primary')]
    public ?int $id = null;

    #[Column(type: 'string(120)')]
    public string $name = '';

    /** @var list<Post> */
    #[HasMany(target: Post::class, collection: 'array')]
    public array $posts = [];
}
```

Compile the schema once (cache the array in production) and build the ORM:

```php
use Arcano\Annotated\{Entities, MergeColumns, MergeIndexes, TableInheritance, Embeddings};
use Arcano\Annotated\Locator\{TokenizerEmbeddingLocator, TokenizerEntityLocator};
use Arcano\Database\Config\DatabaseConfig;
use Arcano\Database\Config\SQLite\FileConnectionConfig;
use Arcano\Database\Config\SQLiteDriverConfig;
use Arcano\Database\DatabaseManager;
use Arcano\ORM\{EntityManager, Factory, ORM, Schema};
use Arcano\Schema\{Compiler, Registry};
use Arcano\Schema\Generator as G;
use Spiral\Tokenizer\{Config\TokenizerConfig, Tokenizer};

$dbal = new DatabaseManager(new DatabaseConfig([
    'default' => 'default',
    'databases' => ['default' => ['connection' => 'sqlite']],
    'connections' => [
        'sqlite' => new SQLiteDriverConfig(connection: new FileConnectionConfig(database: __DIR__ . '/app.sqlite')),
    ],
]));
$classes = (new Tokenizer(new TokenizerConfig(['directories' => ['src/Entities']])))->classLocator();

$schema = (new Compiler())->compile(new Registry($dbal), [
    new G\ResetTables(),
    new Embeddings(new TokenizerEmbeddingLocator($classes)),
    new Entities(new TokenizerEntityLocator($classes)),
    new TableInheritance(),
    new MergeColumns(),
    new G\GenerateRelations(),
    new G\GenerateModifiers(),
    new G\ValidateEntities(),
    new G\RenderTables(),
    new G\RenderRelations(),
    new G\RenderModifiers(),
    new G\ForeignKeys(),
    new MergeIndexes(),
    new G\GenerateTypecast(),
]);

$orm = new ORM(new Factory($dbal), new Schema($schema));

$author = $orm->getRepository(Author::class)->select()->load('posts')->wherePK(1)->fetchOne();
(new EntityManager($orm))->persist($author)->run();
```

[`examples/sqlite-quickstart.php`](examples/sqlite-quickstart.php) runs all of
this on an in-memory SQLite database after `composer install`: it saves an
author with two posts and loads it back with `->load('posts')`. The MySQL,
PostgreSQL and SQL Server configs (`MySQLDriverConfig`, `PostgresDriverConfig`,
`SQLServerDriverConfig`) take a TCP or DSN connection config the same way.

Migrations: `Arcano\Migrations\Migrator` runs the files of a directory, and
`Arcano\Schema\Generator\Migrations\GenerateMigrations` (added to the
generators above) writes a migration with the difference between the entities
and the database. In PAM HTTP, `ArcanoServiceProvider`, `ArcanoSchemaCompiler`
and `ArcanoMigrationManager` wire all of this.

Schemas, relations, mappers, typecasting, attributes and migrations follow the
Cycle documentation ([ORM](https://cycle-orm.dev/docs),
[attributes](https://cycle-orm.dev/docs/annotated-prerequisites),
[migrations](https://cycle-orm.dev/docs/database-migrations)) with the
`Arcano\` namespaces.

## Dates and times

The `timezone` option of a connection (UTC by default) is the zone in which the
database holds its date and time values.

- **`datetime` and `timestamp` columns hold instants.** A `DateTimeInterface`
  value is converted to the connection's zone when it is written, and read back
  in that zone.
- **`date` and `time` columns hold calendar values.** The ORM writes the day
  or the time of day that the value shows in its own zone, without converting
  it: `new DateTimeImmutable('2026-12-01 22:30')` in `America/Sao_Paulo` is
  stored as the day `2026-12-01` (`2026-12-01 00:00:00` in SQLite, as before).
  The ORM's `where` compares these fields the same way. They are read back at
  midnight, or at that time of day, in the connection's zone.
  - Read them with `->format('Y-m-d')` or `->format('H:i:s')`.
  - `setTimezone()` on a date value can change the day it shows.
  - This needs the `date` and `time` typecast rules, which `GenerateTypecast`
    gives `date` and `time` columns since 0.2.12. A schema compiled with an older
    release has `datetime` for them, so compile it again (clear the cached
    schema).
- **The query builder does not know column types.** A `DateTimeInterface`
  parameter is an instant and is converted to the connection's zone. For a
  `date` column, anchor the value in that zone, as the ORM does:
  `new \DateTimeImmutable($date->format('Y-m-d'), $database->getDriver()->getTimezone())`.

## Untrusted input

- Values always go to the database as bound parameters (`where`, `limit`, `offset`, `IN` lists).
- `where` operators must be one of the known SQL operators; anything else needs an `Expression`.
- `orderBy()` and `groupBy()` accept a plain string only when it is a column name, `table.column`, `@.column` or a JSON path (`data->key`). A function call or any other SQL must be passed as a `Fragment`, so a sort key read from the query string cannot inject SQL. Still map user input to an allowlist of columns: an unknown column is a database error.
- Column names given to `where()`, `columns()` and joins are trusted input and may contain expressions. Never pass user input there.
- A request value must be a string or an integer before it reaches a condition: an array changes the condition instead of failing. `where('code', $value)` and `where('code', '=', $value)` with a list compile to `code IN (?, ?, ...)`, so one request with `{"code": ["000000", ..., "029999"]}` tests 30,000 one-time codes at once. In the array form (`where(['code' => $value])`, and the ORM's `findOne()`, `findAll()` and `select()->where()`), a map such as `{"!=": ""}` or `{"like": "a%"}` becomes the operator, chosen by the client, and matches any row or answers prefix questions. Validate the type (a `string` or `integer` rule, or `is_string()`) and reject anything else. A cast is not a check: `(string) $array` is `'Array'` with a warning.

  ```php
  $code = $body['code'] ?? null;          // decoded JSON: may be a list or a map
  if (!\is_string($code)) {
      throw new InvalidArgumentException('code must be a string');   // answer 422
  }
  $row = $db->select()->from('otp_codes')->where('code', $code)->fetchAll();
  ```
- `limit()` and `offset()` refuse negative numbers. An empty `IN` list compiles to `1=0` (`NOT IN`: `1=1`).
- In a long-lived worker (PAM, RoadRunner, Swoole), call `$dbal->rollbackOpenTransactions()` and `$orm->getHeap()->clean()` at the end of every request.

## Tests

`vendor/bin/phpunit --testsuite <unit|sqlite|mysql|postgres|sqlserver>`. The
server suites expect MySQL on 13306, PostgreSQL on 15432 and SQL Server on
11433 (see `tests/bootstrap-*.php`). `docker-compose.yml` starts them with the
images, ports and credentials the CI uses, published on `127.0.0.1` only: the
credentials are public test values.

```bash
docker compose up -d --wait
vendor/bin/phpunit --testsuite postgres
docker compose down
```

## License

MIT. See [LICENSE](LICENSE) and [NOTICE](NOTICE).

## Contributing

Issues labelled [good first issue](https://github.com/push-in/arcano/labels/good%20first%20issue)
are a good place to start; questions go to
[Discussions](https://github.com/push-in/arcano/discussions). If Arcano is
useful to you, a star helps other PHP developers find it.
