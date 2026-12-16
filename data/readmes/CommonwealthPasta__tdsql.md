# tdsql

An async Microsoft SQL Server client for Rust, built on
[tds-driver](https://github.com/CommonwealthPasta/tds-driver).

Connect once, run statements on that connection, and read columns back as ordinary
Rust types:

```rust,no_run
use tdsql::{Client, Config};

#[tokio::main]
async fn main() -> tdsql::Result<()> {
    let mut client = Client::connect(
        &Config::new()
            .host("localhost")
            .port(1433)
            .database("master")
            .auth("sa", "YourStrong!Passw0rd")
            .trust_cert(),
    )
    .await?;

    let rows = client
        .query("SELECT id, name FROM users WHERE id > @P1", &[&10i32])
        .await?;

    for row in &rows {
        let id: i32 = row.get("id");
        let name: String = row.get("name");
        println!("{id}: {name}");
    }

    Ok(())
}
```

## Installation

```toml
[dependencies]
tdsql = "1.0.0"
tokio = { version = "1", features = ["macros", "rt-multi-thread"] }
```

## Connecting

Use the `Config` builder shown above, or pass an ADO.NET-style connection
string:

```rust,no_run
use tdsql::Client;

# async fn f() -> tdsql::Result<()> {
let mut client = Client::connect_str(
    "Server=tcp:localhost,1433;Database=master;User Id=sa;\
     Password=YourStrong!Passw0rd;TrustServerCertificate=true",
)
.await?;
# Ok(())
# }
```

- **Connection strings:** [`Config::from_jdbc_string`] parses JDBC strings too.
  Named instances without a port (such as `Server=host\SQLEXPRESS`) are resolved
  through SQL Server Browser.
- **Timeouts:** Connecting times out after 15 seconds unless changed with
  `Config::connect_timeout` (or `Connect Timeout` in a connection string).
- **Concurrency:** A `Client` is a single connection running one statement at a
  time. Use a pool such as [`bb8`](https://crates.io/crates/bb8) or
  [`deadpool`](https://crates.io/crates/deadpool) to share connections across
  tasks.

## Queries

Parameters are positional: `@P1` is the first argument, `@P2` the second.

```rust,no_run
# use tdsql::Client;
# async fn f(client: &mut Client) -> tdsql::Result<()> {
// Every row of the first result set.
let rows = client.query("SELECT id, name FROM users", &[]).await?;

// Exactly one row (errors on 0 or 2+).
let row = client
    .query_one("SELECT name FROM users WHERE id = @P1", &[&7i32])
    .await?;

// Zero or one row (errors on 2+).
let maybe = client
    .query_opt("SELECT name FROM users WHERE id = @P1", &[&7i32])
    .await?;

// First column of a single row.
let count: i32 = client
    .query_scalar("SELECT COUNT(*) FROM users", &[])
    .await?;

// Rows affected.
let updated = client
    .execute("UPDATE users SET active = 0 WHERE last_login < @P1", &[&"2024-01-01"])
    .await?;
# Ok(())
# }
```

## Reading values

`get` takes a column name or zero-based index and converts to the requested
type:

```rust,no_run
# use tdsql::Row;
# fn f(row: &Row) -> tdsql::Result<()> {
let id: i32 = row.get("id");
let name: String = row.get(1);

// `try_get` returns an error instead of panicking.
let id: i32 = row.try_get("id")?;

// Nullable columns read as `Option<T>`.
let note: Option<String> = row.try_get("note")?;
# Ok(())
# }
```

Values are never silently truncated, and reading `NULL` into a non-`Option` type
returns an error. See [Types](#types) for the supported Rust types.

## Named parameters and stored procedures

Use `Command` for stored procedures or named parameters. Stored procedures run
over RPC with parameters sent by name (not interpolated into an `EXEC` string):

```rust,no_run
use tdsql::rust_decimal::Decimal;
# use tdsql::{Client, Command};
# async fn f(client: &mut Client) -> tdsql::Result<()> {
let cmd = Command::stored_procedure("sp_upsert_order")
    .param("id", 1001)
    .param("status", "PAID")
    .param("amount", Decimal::new(1299, 2));

let affected = client.execute_command(&cmd).await?;
# Ok(())
# }
```

Text queries support named parameters too. Matching is case-insensitive (`@Id`
matches `"id"`), and `None` binds SQL `NULL`:

```rust,no_run
# use tdsql::{Client, Command};
# async fn f(client: &mut Client) -> tdsql::Result<()> {
let cmd = Command::query("UPDATE users SET note = @note WHERE id = @id")
    .param("note", None::<String>)
    .param("id", 7);

let affected = client.execute_command(&cmd).await?;
# Ok(())
# }
```

## Transactions

Call `client.transaction()` to start a transaction and `commit()` to keep the
work. Dropping a `Transaction` without committing rolls it back automatically,
so early returns with `?` are safe:

```rust,no_run
# use tdsql::Client;
# async fn f(client: &mut Client) -> tdsql::Result<()> {
let mut tx = client.transaction().await?;

tx.execute("INSERT INTO orders (id) VALUES (@P1)", &[&1i32]).await?;
tx.execute("UPDATE stock SET qty = qty - 1 WHERE id = @P1", &[&7i32]).await?;

tx.commit().await?; // or tx.rollback().await?
# Ok(())
# }
```

You can also pick an isolation level and create savepoints (nested scopes whose
rollback leaves the outer transaction open):

```rust,no_run
# use tdsql::{Client, IsolationLevel};
# async fn f(client: &mut Client) -> tdsql::Result<()> {
let mut tx = client
    .transaction_with_isolation(IsolationLevel::Serializable)
    .await?;

{
    let mut sp = tx.savepoint("before_risky").await?;
    sp.execute("DELETE FROM audit WHERE id = @P1", &[&5i32]).await?;
    sp.rollback().await?; // undone; `tx` is still open
}

tx.commit().await?;
# Ok(())
# }
```

If the server aborts the transaction on its own (for example, on a deadlock),
further calls on that handle return `Error::TransactionAborted` instead of
running outside the transaction.

## Sharing helpers with `Executor`

Take `&mut impl Executor` in helper functions so they work with both `&mut Client`
and `&mut Transaction`:

```rust,no_run
# use tdsql::{Client, Executor, Result, Row};
async fn load_user(db: &mut impl Executor, id: i32) -> Result<Row> {
    db.query_one("SELECT id, name FROM users WHERE id = @P1", &[&id])
        .await
}

# async fn f(client: &mut Client) -> Result<()> {
// Directly on a client...
let user = load_user(client, 1).await?;

// ...or inside a transaction.
let mut tx = client.transaction().await?;
let user = load_user(&mut tx, 1).await?;
tx.commit().await?;
# Ok(())
# }
```

`Executor` mirrors `Client`'s statement methods. Calling `db.transaction()`
starts a transaction on a `Client` and a savepoint on a `Transaction`, so
helpers can open their own atomic scope either way.

## Streaming large results

`query` buffers every row before returning. Use `query_stream` to process rows
as they arrive with bounded memory:

```rust,no_run
# use tdsql::Client;
# async fn f(client: &mut Client) -> tdsql::Result<()> {
let mut rows = client
    .query_stream("SELECT id, name FROM events WHERE day = @P1", &[&"2024-06-01"])
    .await?;

// Column metadata is available before the first row arrives.
for column in rows.columns() {
    println!("{}: {:?}", column.name(), column.sql_type());
}

while let Some(row) = rows.try_next().await? {
    let id: i64 = row.get("id");
    println!("{id}");
}
# Ok(())
# }
```

`RowStream` borrows the client until dropped (preventing overlapping requests),
implements `futures::Stream`, and cancels the query on the server if dropped
early.

## Cancelling

Dropping a query's future—via `tokio::time::timeout`, `select!`, task abort, or
dropping a `RowStream` early—cancels the query on the server. The server stops
work, releases its locks, and the connection remains usable:

```rust,no_run
# use std::time::Duration;
# use tdsql::Client;
# async fn f(client: &mut Client) -> tdsql::Result<()> {
let report = tokio::time::timeout(
    Duration::from_secs(5),
    client.query("SELECT region, SUM(total) FROM orders GROUP BY region", &[]),
)
.await;

if report.is_err() {
    // The timed-out query is cancelled, so the next statement runs cleanly.
    let count: i32 = client.query_scalar("SELECT COUNT(*) FROM orders", &[]).await?;
    println!("{count} orders; the report timed out");
}
# Ok(())
# }
```

Cancelling stops the statement, not any surrounding transaction, and commits and
rollbacks always run. Wrap statements that must succeed or fail together in a
transaction.

## Raw batches

Parameterized statements run through `sp_executesql`. DDL statements like
`CREATE PROCEDURE`, `CREATE VIEW`, and `CREATE TRIGGER` must be the first
statement in their own batch, so use `batch` to send raw SQL untouched:

```rust,no_run
# use tdsql::Client;
# async fn f(client: &mut Client) -> tdsql::Result<()> {
client
    .batch("CREATE PROCEDURE dbo.sp_demo @x INT AS BEGIN SELECT @x; END")
    .await?;
# Ok(())
# }
```

`batch` returns the rows of the first result set (use `batch_dataset` for all
result sets). Never interpolate untrusted input into `batch`; use parameters
instead.

## Multiple result sets

When a batch or stored procedure returns more than one result set, use
`query_dataset` (or `batch_dataset`). Result sets arrive in server order:

```rust,no_run
# use tdsql::{Client, Command};
# async fn f(client: &mut Client) -> tdsql::Result<()> {
let ds = client
    .query_dataset(&Command::query("SELECT 1 AS a; SELECT 2 AS b"))
    .await?;

let first: i32 = ds[0][0].get("a");
let second: i32 = ds[1][0].get("b");
# Ok(())
# }
```

## Errors

All fallible operations return [`Error`] (which is `Send + Sync + 'static`, so
`?` works with `anyhow`, `eyre`, etc.). Printing an error includes the statement
and SQL Server's message; structured accessors let you handle specific failures
without parsing text:

```rust,no_run
use tdsql::{Client, Error};

# async fn f(client: &mut Client) {
match client.query_one("SELECT name FROM users WHERE id = @P1", &[&7i32]).await {
    Ok(row) => println!("{}", row.get::<String, _>("name")),
    Err(Error::UnexpectedRowCount { found }) => eprintln!("expected 1 row, got {found}"),
    Err(e) if e.is_deadlock() => { /* error 1205: retry the transaction */ }
    Err(e) if e.is_connection_lost() => { /* open a new connection */ }
    Err(e) => {
        if let (Some(code), Some(msg)) = (e.code(), e.server_message()) {
            eprintln!("SQL Server error {code}: {msg}");
        } else {
            eprintln!("query failed: {e}");
        }
    }
}
# }
```

## Blocking client

For synchronous programs, enable the `blocking` feature:

```toml
[dependencies]
tdsql = { version = "1.0.0", features = ["blocking"] }
```

`tdsql::blocking::Client` has the same API without `async`/`.await` (and shares
`Row`, `DataSet`, `Command`, and `Error`):

```rust,no_run
use tdsql::blocking::Client;

fn main() -> tdsql::Result<()> {
    let mut client = Client::connect_str(
        "Server=localhost;Database=master;User Id=sa;\
         Password=YourStrong!Passw0rd;TrustServerCertificate=true",
    )?;

    let n: i32 = client.query_scalar("SELECT @P1", &[&42i32])?;

    let mut tx = client.transaction()?;
    tx.execute("INSERT INTO orders (id) VALUES (@P1)", &[&n])?;
    tx.commit()?;

    Ok(())
}
```

Each blocking client owns a small Tokio runtime, so don't use it from async
code—use `tdsql::Client` there instead.

## Types

SQL Server types map to standard Rust types (`u8`, `i16`, `i32`, `i64`, `f32`,
`f64`, `bool`, `String`, `Vec<u8>`) plus `rust_decimal::Decimal`, `uuid::Uuid`,
and `jiff` date/time types. Import those three crates through `tdsql` so
versions always match:

```rust
use tdsql::jiff::Timestamp;
use tdsql::rust_decimal::Decimal;
use tdsql::uuid::Uuid;
```

See [docs/types.md] for the full type table, time zones, legacy `datetime`
columns, `NULL` binding, and query-plan tips.

## Learn more

- [`examples/`] — runnable examples (basic queries, stored procedures,
  transactions, blocking client)
- [docs/types.md] — full type mapping and SQL Server type quirks
- [docs/how-it-works.md] — connection lifecycle, streaming, cancellation,
  rollback-on-drop, and blocking runtime rules
- [docs.rs/tdsql](https://docs.rs/tdsql) — full API reference

## License

MIT. See [LICENSE](https://github.com/CommonwealthPasta/tdsql/tree/master/LICENSE).

[`Error`]: https://docs.rs/tdsql/latest/tdsql/enum.Error.html
[`Config::from_jdbc_string`]: https://docs.rs/tdsql/latest/tdsql/struct.Config.html#method.from_jdbc_string
[`examples/`]: https://github.com/CommonwealthPasta/tdsql/tree/master/examples
[docs/types.md]: https://github.com/CommonwealthPasta/tdsql/blob/master/docs/types.md
[docs/how-it-works.md]: https://github.com/CommonwealthPasta/tdsql/blob/master/docs/how-it-works.md
