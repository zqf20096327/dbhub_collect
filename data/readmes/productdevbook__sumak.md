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
- [Requirements](#requirements)
- [Quick Start](#quick-start)
- [Schema](#schema)
- [SELECT](#select)
- [WHERE Conditions](#where-conditions)
- [Joins](#joins)
- [Relations](#relations)
- [Expressions](#expressions)
- [Functions](#functions)
- [Subqueries](#subqueries)
- [Set Operations](#set-operations)
- [CTEs (WITH)](#ctes-with)
- [Conditional / Dynamic Queries](#conditional--dynamic-queries)
- [Pagination](#pagination)
- [Raw SQL](#raw-sql)
- [INSERT](#insert)
- [UPDATE](#update)
- [DELETE](#delete)
- [ON CONFLICT / Upsert](#on-conflict--upsert)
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

## Requirements

|            | Minimum | Tested                               |
| ---------- | ------- | ------------------------------------ |
| Node       | 22.12   | 22.12, 24, 26                        |
| Bun        | 1.3.0   | 1.3.0 and the latest                 |
| Deno       | 2.0.0   | 2.0.0 and the latest                 |
| TypeScript | 5.9     | 5.9 and 7                            |
| PostgreSQL | 15      | 15 to 19                             |
| MySQL      | 8.4     | 8.4, 9.7                             |
| MariaDB    | 10.11   | 10.11, 11.4, 11.8, 12.3              |
| SQLite     | 3.45    | 3.45.0 and the one in better-sqlite3 |
| SQL Server | 2019    | 2019, 2022, 2025                     |

Cloudflare Workers: supported, no compatibility flag.

The package is ESM only. `require("sumak")` works too, because every supported Node version loads ESM from `require`. The TypeScript source and its maps are in the package, so "go to definition" opens the `.ts` file. [SECURITY.md](./SECURITY.md) says how to report a vulnerability and [CONTRIBUTING.md](./CONTRIBUTING.md) how to work on sumak.

## Quick Start

Describe the database with `defineSchema`, create an instance with `sumak`, and write queries. Every table, column and type comes from the schema; there is no code generation step.

<!-- docs:p

[...截断...]

relude shop -->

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

<!-- docs:prelude instances
import { sumak } from "sumak"
import type { Driver } from "sumak"
import { mssqlDialect } from "sumak/mssql"
import { mysqlDialect } from "sumak/mysql"
import { pgDialect } from "sumak/pg"
import { sqliteDialect } from "sumak/sqlite"

const mysqlDb = sumak({ dialect: mysqlDialect(), schema })
const sqliteDb = sumak({ dialect: sqliteDialect(), schema })
const mssqlDb = sumak({ dialect: mssqlDialect(), schema })
const driver: Driver = {
  connection: "single",
  capabilities: {
    dialect: "pg",
    transactions: "interactive",
    savepoints: true,
    isolation: ["READ COMMITTED", "REPEATABLE READ", "SERIALIZABLE"],
    stream: false,
    cancel: "none",
    namedStatements: false,
    settings: false,
    copy: false,
  },
  query: async () => [],
  execute: async () => ({ affected: 0 }),
}
const live = sumak({ dialect: pgDialect(), schema, driver })
-->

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
// INSERT INTO "users" ("name", "email") VALUES ($1, $2) RETURNING "id"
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
> Coming from sumak 0.7? In 0.8 a driver declares its `capabilities`, a database error is a `DbError`, `.stream()` never buffers and needs the `cursor` option on pg, and `sumak migrate up` applies migration files. See [MIGRATION.md](./MIGRATION.md#07-to-08); it also has the guides [from 0.6](./MIGRATION.md#06-to-07), [from 0.5](./MIGRATION.md#05-to-06), [from 0.4](./MIGRATION.md#04-to-05), [from 0.3](./MIGRATION.md#03-to-04) and [from 0.2](./MIGRATION.md#02-to-03), with every breaking change before and after.

The examples below use the schema above, the PostgreSQL dialect, and `db` as defined here, unless a section says otherwise.

### Options of `sumak()`

`sumak()` throws `InvalidConfigError` for a key it does not know, with the nearest known one when there is one: `unknown option "optimise" (did you mean "optimize"?)`.

| Option          | Default                                          | What it does                                                                                                                                             |
| --------------- | ------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `dialect`       | none                                             | Required. `pgDialect()`, `mysqlDial