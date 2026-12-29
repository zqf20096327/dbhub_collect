<div align="center">

# Nyx

**Typed models and queries for Python, the same on every database. Built with Rust.**

[![Python 3.13](https://img.shields.io/badge/Python-3.13-7552FF?logo=python&logoColor=white&labelColor=131219)](pyproject.toml)
[![Rust](https://img.shields.io/badge/engine-Rust-7552FF?logo=rust&logoColor=white&labelColor=131219)](crates/nyx-engine)
[![SQLite, Postgres, Scylla](https://img.shields.io/badge/data-SQLite%20%C2%B7%20Postgres%20%C2%B7%20Scylla-7552FF?labelColor=131219)](#databases)
[![MIT](https://img.shields.io/badge/license-MIT-7552FF?labelColor=131219)](LICENSE)

[Features](#features) · [Quick start](#quick-start) · [Databases](#databases) · [Models](#models) · [Queries](#queries) · [Architecture](#architecture)

</div>

---

Nyx stores [msgspec](https://jcristharif.com/msgspec/) models in SQLite, Postgres, Scylla, a JSON file or memory. Write a query once and it gives the same answer on each of them.

```python
class Member(Model, primary_key=("guild_id", "user_id")):
    guild_id: int
    user_id: int
    xp: int = 0
    guild: Guild | None = belongs_to("guild_id")


top = await db.members.where(Member.guild_id == guild_id).order_by(desc(Member.xp)).limit(10).include(Member.guild)
await db.members.update((guild_id, user_id), xp=Member.xp + 5)
```

## Features

- **Queries in Python**: compare fields with `==`, `<` and `>=`, and combine conditions with `&` and `|`
- **Fully typed**: a query on `Member` returns `list[Member]`, with no plugin for your type checker
- **One meaning everywhere**: sorting, `None`, letter case and time zones follow the same rules on every database
- **Atomic changes**: `xp=Member.xp + 5` adds inside the database, so two updates at once both count
- **Relations**: `belongs_to`, `has_one` and `has_many`, each loaded with one extra query however many records you read
- **Transactions**: commit when the block ends, roll back if it raises
- **Safe schema updates**: `push()` adds missing tables, columns and indexes, and never drops anything

## Quick start

You need Python 3.13 and a [Rust toolchain](https://rustup.rs), since the engine is compiled when you install it.

```sh
uv add git+https://github.com/parelite/Nyx
```

```python
import asyncio

from nyx import Database, Model, PrimaryKey, Table, belongs_to, desc


class Guild(Model):
    id: PrimaryKey[int]
    name: str


class Member(Model, primary_key=("guild_id", "user_id")):
    guild_id: int
    user_id: int
    xp: int = 0
    guild: Guild | None = belongs_to("guild_id")


class Bot(Database):
    guilds = Table(Guild)
    members = Table(Member)


async def main() -> None:
    async with Bot("sqlite://bot.db") as db:
        await db.push()

        await db.save(Guild(id=1, name="Night shift"))
        await db.save(Member(guild_id=1, user_id=7, xp=40))
        await db.members.update((1, 7), xp=Member.xp + 5)

        for member in await db.members.order_by(desc(Member.xp)).limit(10).include(Member.guild):
            print(member.user_id, member.xp, member.guild)


asyncio.run(main())
```

## Databases

| URL | Where records go |
| --- | --- |
| `memory://` | This process, gone when it exits |
| `json://data/bot.json` | One readable JSON file, replaced atomically after each change |
| `sqlite://bot.db` or `sqlite::memory:` | A local SQLite file, or SQLite in memory |
| `postgres://user:password@host/name` | Postgres. Add `?sslmode=verify-full` for TLS |
| `scylla://user:password@host1,host2/keyspace` | Scylla or Cassandra. Options: `tls=true`, `replication_factor=3` |

Call `await db.push()` after connecting to create what is missing. A field you add later needs a default or `| None`, so rows that already exist have a value for it.

## Models

```python
class Warning(Model, unique=[("guild_id", "case")]):
    id: AutoId = 0
    guild_id: Indexed[int]
    case: int
    reason: str | None = None
    tags: list[str] = []
```

| Annotation | Meaning |
| --- | --- |
| `PrimaryKey[int]` | The key. For several fields, use `primary_key=("guild_id", "user_id")` on the class |
| `AutoId` | An `int` key the database assigns |
| `Unique[str]` | No two records share this value. For several fields, use `unique=[...]` on the class |
| `Indexed[int]` | Faster to filter by. For several fields, use `indexes=[...]` on the class |

Numbers, `bool`, `str`, `bytes`, `datetime`, `UUID`, enums and `Literal` get a column of their own type. Lists, dicts and nested structs are stored as JSON. The table is named after the class in snake case unless you pass `table=`.

## Queries

### Reading

```python
await db.members.get((guild_id, user_id))
await db.members.where(Member.xp >= 100, contains(Member.nick, "ann", ignore_case=True))
await db.members.where((Member.xp > 500) | is_none(Member.nick)).count()
```

A query runs when you await it. End it with `.first()`, `.count()` or `.exists()` when you want something other than a list. `get` returns `None` if there is no such record, and `get_or_raise` raises `RecordNotFound`.

As in SQL, `Member.nick != "ann"` skips members without a nick. Ask for those with `is_none(Member.nick)`.

### Writing

```python
await db.members.create(Member(guild_id=1, user_id=7))
await db.members.get_or_create((1, 8))
await db.members.upsert(Member(guild_id=1, user_id=9, xp=5), xp=Member.xp + 5)
await db.members.where(Member.xp < 10).update(xp=0)
await db.members.delete((1, 7))
```

`create` raises `UniqueViolation` if the key is taken, while `save` overwrites. Integers are 64-bit, and a result that does not fit raises `QueryError` without changing anything.

### Relations

```python
class Guild(Model):
    id: PrimaryKey[int]
    name: str
    members: list[Member] = has_many("guild_id")


await db.guilds.include(related(Guild.members, Member.xp >= 10, order_by=desc(Member.xp), limit=5))
```

`has_many` and `has_one` name the fields on the other model that point here. `belongs_to` names the fields on this model that point there. A relation you did not include is an empty list or `None`.

### Transactions

```python
async with db.transaction() as transaction:
    await transaction.members.update((1, 7), xp=Member.xp - 50)
    await transaction.members.update((1, 8), xp=Member.xp + 50)
```

In memory and in a JSON file, the commit raises `TransactionConflict` if something else changed the same table meanwhile. It is safe to run the block again.

## Errors

Every error is a `DatabaseError`.

| Error | When |
| --- | --- |
| `DatabaseUnavailable` | The URL is wrong or the server cannot be reached |
| `SchemaError` | The database cannot store a model, or `push()` cannot add a column safely |
| `QueryError` | A condition or change does not fit the model |
| `RecordNotFound` | `update` or `get_or_raise` matched nothing |
| `UniqueViolation` | The key is taken. `.fields` names it |
| `UnsupportedOperation` | This database cannot do that |
| `TransactionConflict` | Something else changed the data first |
| `TransactionClosed` | The transaction already ended |

## Scylla

Scylla works differently enough that some things are refused or slower:

- It has no transactions, no `AutoId`, and no unique fields besides the primary key.
- A filter on anything but the partition key, the clustering fields in order, or an `Indexed` field reads the whole table. Choose the partition with `partition_key=` on the class.
- An update or delete of several records is not all or nothing.
- Times are kept to the millisecond.
- If you create the keyspace yourself, add `AND tablets = {'enabled': false}`. Nyx relies on lightweight transactions, which Scylla 6 does not run on tablets.

## Development

```sh
uv sync -C build-args=--profile=dev
uv run --no-sync pytest
cargo test -p nyx-engine
```

A plain `uv sync` builds the optimised engine instead, which takes several minutes. Postgres and Scylla are skipped unless you point the tests at them:

```sh
docker compose up -d --wait
export NYX_TEST_POSTGRES=postgres://nyx:nyx@127.0.0.1:54320/nyx
export NYX_TEST_SCYLLA=scylla://127.0.0.1:59042/nyx_test
```

The Python tests empty their own `py_*` tables first, so do not point them at a database you use.

## Architecture

```
python/nyx                              models, queries and errors, with no database code
crates/nyx-native                       connects Python to the engine
crates/nyx-engine/src/schema            tables, fields, keys and relations of each model
crates/nyx-engine/src/record            one record's values, and how they are read and written
crates/nyx-engine/src/query             filters, changes and sorting
crates/nyx-engine/src/request           runs a request, loads relations and shapes the answer
crates/nyx-engine/src/backends/memory   memory and the JSON file
crates/nyx-engine/src/backends/sql      SQLite and Postgres
crates/nyx-engine/src/backends/scylla   Scylla and Cassandra
crates/nyx-engine/tests/conformance     the same requests against every database
tests                                   the same checks through Python
```

## Credits

Nyx runs on [msgspec](https://github.com/jcrist/msgspec), [sqlx](https://github.com/launchbadge/sqlx), the [Scylla Rust driver](https://github.com/scylladb/scylla-rust-driver) and [PyO3](https://pyo3.rs).
