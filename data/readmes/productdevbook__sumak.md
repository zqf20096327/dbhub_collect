<p align="center">
  <br>
  <img src=".github/assets/cover.jpg" alt="sumak — Type-safe SQL query builder" width="100%">
  <br><br>
  <b style="font-size: 2em;">sumak</b>
  <br><br>
  Type-safe SQL query builder with powerful SQL printers.
  <br>
  Zero dependencies, AST-first, hookable, tree-shakeable. Pure TypeScript, works everywhere.
  <br><br>
  <a href="https://npmjs.com/package/sumak"><img src="https://img.shields.io/npm/v/sumak?style=flat&colorA=18181B&colorB=e11d48" alt="npm version"></a>
  <a href="https://npmjs.com/package/sumak"><img src="https://img.shields.io/npm/dm/sumak?style=flat&colorA=18181B&colorB=e11d48" alt="npm downloads"></a>
  <a href="https://bundlephobia.com/result?p=sumak"><img src="https://img.shields.io/bundlephobia/minzip/sumak?style=flat&colorA=18181B&colorB=e11d48" alt="bundle size"></a>
  <a href="https://github.com/productdevbook/sumak/blob/main/LICENSE"><img src="https://img.shields.io/github/license/productdevbook/sumak?style=flat&colorA=18181B&colorB=e11d48" alt="license"></a>
  <br><br>
  <a href="https://namespace.so/github-actions/?utm_source=oss&utm_campaign=productdevbook_sumak"><img alt="CI powered by Namespace" src="https://namespace.so/oss/badge.svg" height="28" /></a>
</p>

---

## Table of Contents

- [Install](#install)
- [Quick Start](#quick-start)
- [Schema](#schema)
- [SELECT](#select)
- [WHERE Conditions](#where-conditions)
- [Joins](#joins)
- [Expressions](#expressions)
- [Functions](#functions)
- [Subqueries](#subqueries)
- [Set Operations](#set-operations)
- [CTEs (WITH)](#ctes-with)
- [Conditional / Dynamic Queries](#conditional-dynamic-queries)
- [Cursor Pagination](#cursor-pagination)
- [Raw SQL](#raw-sql)
- [INSERT](#insert)
- [UPDATE](#update)
- [DELETE](#delete)
- [ON CONFLICT / Upsert](#on-conflict-upsert)
- [MERGE (SQL:2003)](#merge-sql2003)
- [Row Locking](#row-locking)
- [EXPLAIN](#explain)
- [Dialects](#dialects)
- [Schema Builder (DDL)](#schema-builder-ddl)
- [Full-Text Search](#full-text-search)
- [Temporal Tables (SQL:2011)](#temporal-tables-sql2011)
- [Compiled Queries](#compiled-queries)
- [Functions and Triggers](#functions-and-triggers)
- [Query Optimization](#query-optimization)
- [Plugins](#plugins)
- [Hooks](#hooks)
- [Transactions](#transactions)
- [Executing Queries (Driver)](#executing-queries-driver)
- [Migrations](#migrations)
- [Schema as code](#schema-as-code)
- [Introspection](#introspection)
- [CLI](#cli)
- [Benchmarks](#benchmarks)
- [Examples](#examples)
- [Architecture](#architecture)
- [Acknowledgments](#acknowledgments)
- [License](#license)

---

## Install

```sh
npm install sumak
```

## Quick Start

Describe the database with `defineSchema`, create an instance with `sumak`, and write queries. Every table, column and type comes from the schema; there is no code generation step.

```ts
import { defineSchema, serial, text, integer, boolean, jsonb, sumak } from "sumak"
import { pgDialect } from "sumak/pg"

const schema = defineSchema({
  tables: {
    users: {
      id: serial().primaryKey(),
      name: text().notNull(),
      email: text().notNull().unique(),
      age: integer(),
      active: boolean().notNull().defaultTo(true),
      managerId: integer(),
      meta: jsonb<{ plan: string; tags: string[] }>(),
    },
    posts: {
      id: serial().primaryKey(),
      userId: integer().notNull().references("users", "id"),
      title: text().notNull(),
      views: integer().notNull().defaultTo(0),
      published: boolean().notNull().defaultTo(false),
    },
  },
})

const db = sumak({ dialect: pgDialect(), schema })
```

Select. Every callback gets the tables by name, also when there is only one:

```ts
db.selectFrom("users")
  .select("id", "name")
  .where(({ users }) => users.age.gte(18))
  .toSQL()
// SELECT "id", "name" FROM "users" WHERE ("age" >= $1)
// params: [18]
```

Insert:

```ts
db.insertInto("users").values({ name: "Alice", email: "alice@example.com" }).returning("id").toSQL()
// INSERT INTO "users" ("name", "email") 

[...截断...]

VALUES ($1, $2) RETURNING "id"
// params: ["Alice","alice@example.com"]
```

`.toSQL()` returns `{ sql, params }`; values are always bound as parameters. To run a query, give `sumak()` a `driver` and end the chain with `.many()`, `.one()`, `.first()` or `.exec()` (see [Executing Queries](#executing-queries-driver)):

```ts norun
const adults = await db
  .selectFrom("users")
  .select("id", "name")
  .where(({ users }) => users.age.gte(18))
  .many()
// adults: { id: number; name: string }[]
```

> [!NOTE]
> Coming from sumak 0.5? In 0.6 a column has a TypeScript key and a database name (`casing`, `.name()`), a dialect carries the server version it targets, MariaDB is a flavor of the MySQL dialect, and a statement over a database limit throws when it is compiled. See [MIGRATION.md](./MIGRATION.md#05-to-06); it also has the guides [from 0.4](./MIGRATION.md#04-to-05), [from 0.3](./MIGRATION.md#03-to-04) and [from 0.2](./MIGRATION.md#02-to-03), with every breaking change before and after.

The examples below use the schema above, the PostgreSQL dialect, and `db` as defined here, unless a section says otherwise.

### Options of `sumak()`

`sumak()` throws `InvalidConfigError` for a key it does not know, with the nearest known one when there is one: `unknown option "optimise" (did you mean "optimize"?)`.

| Option          | Default              | What it does                                                                                                                                 |
| --------------- | -------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `dialect`       | none                 | Required. `pgDialect()`, `mysqlDialect()`, `sqliteDialect()` or `mssqlDialect()`; each takes the server version (see [Dialects](#dialects)). |
| `schema`        | none                 | Required. The `defineSchema()` value.                                                                                                        |
| `plugins`       | `[]`                 | Plugins, applied in order.                                                                                                                   |
| `hooks`         | none                 | Lifecycle hooks registered at construction; `db.hook()` adds more later.                                                                     |
| `driver`        | none                 | Enables `.many()`, `.one()`, `.first()`, `.exec()` and `db.transaction()`.                                                                   |
| `onQuery`       | none                 | Called around every driver call; errors it throws are swallowed.                                                                             |
| `normalize`     | `true`               | Exact normalisation of the final statement; `false` skips it, an object picks passes.                                                        |
| `optimize`      | none                 | `{ rules, maxIterations? }`: rewrite rules run before the plugins. No rule runs by default.                                                  |
| `maxParameters` | the database's limit | The most values one statement may bind; see [Limits](#limits).                                                                               |

## Schema

`defineSchema` takes the tables and, optionally, `casing`, enums, namespaces (`schemas`), `sequences`, `roles`, `grants`, views, functions, triggers, row level security and policies. It returns one frozen value that `sumak()`, the migration diff, the CLI and `generateSchemaCode` all read. Namespaces, sequences, roles and tables in another database are in [Migrations](#namespaces-and-sequences).

### Columns

A column is **nullable unless you say otherwise**: `.notNull()` or `.primaryKey()` makes it required. The types follow the database.

```ts
import { defineSchema, integer, serial, text, timestamp, uuid, varch