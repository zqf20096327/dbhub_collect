# Conduit Connector PostgreSQL

The PostgreSQL connector is a [Conduit](https://github.com/ConduitIO/conduit)
plugin. It provides both, a source and a destination PostgresSQL connector.

## Compatible systems

A system is listed as compatible only when a CI job runs this connector's whole
integration suite against it (`go test -race ./...` plus the slot invalidation
run, the same as `make test`, which includes the SDK acceptance suite v2). The
jobs are in `.github/workflows/compat.yml`, the images are pinned by digest, and
`make test-compat` runs one locally. Nothing here is claimed from a vendor's
documentation.

| System | Version tested | Result | Caveats |
| --- | --- | --- | --- |
| PostgreSQL (bitnami `postgresql-repmgr`) | 17.5.0 | Pass (`test` job, every PR) | The reference. |
| TimescaleDB (`timescale/timescaledb`) | 2.32.2 on PostgreSQL 17.12 | Pass (`compat (timescaledb)`) | `TestImport_RetreatedSlotIsRefused` is skipped: servers from 17.6 refuse to move a slot back, which that test needs (stock `postgres:17.12` skips it too). The suite uses plain tables; hypertables and compressed chunks are not exercised. |
| pgvector (`pgvector/pgvector`) | 1.0.0 on PostgreSQL 17 | Pass (`compat (pgvector)`) | Same skip as above. The suite does not create `vector` columns; the connector's handling of that type is not claimed. |
| Supabase (`supabase/postgres`) | 17.12.0.006 | **Fails, not supported** | The image sets `extra_float_digits = 0`, and CDC then delivers `float4` and `float8` values rounded (3.4028235e+38 as 3.40282e+38) with no error. Tracked in [#519](https://github.com/ConduitIO/conduit-connector-postgres/issues/519). It is not in the CI matrix; `make test-compat COMPAT_COMPOSE=supabase COMPAT_PG_IMAGE=<image>` reproduces it. |
| Neon, Amazon Aurora, Google AlloyDB, Google Cloud SQL | | Untested, needs account | Not claimed. They need a cloud account, which CI does not have. |

Tests that need extra infrastructure (`test/externalstate`, `test/failover`,
`test/tls`) have their own compose files and are not part of this matrix.

<!-- readmegen:description -->
## Connection and SCRAM authentication

Source and destination connect with the `url` setting. Over TLS with SCRAM
authentication, the connector does not use channel binding unless you ask for it:
`channel_binding=prefer`, the default of the pgx driver since 5.9, is mapped to
`disable`, which is how the driver behaved in earlier releases. Channel binding
(SCRAM-SHA-256-PLUS) fails against a server with an Ed25519 certificate and behind
a proxy that terminates TLS and passes the SCRAM exchange through. Add
`channel_binding=require` to the URL, or set `PGCHANNELBINDING=require` in the
environment of the Conduit process, to require it. The driver reads
`PGCHANNELBINDING` when the URL has no `channel_binding`. An explicit `prefer`,
in the URL or in the environment, is also mapped to `disable`; `require` and
`disable` are kept.

```
postgres://user:pass@host:5432/db?sslmode=require&channel_binding=require
```

### Dialer supplied by the host

If the process that runs the connector puts a dialer on the context (see
`github.com/conduitio/conduit-commons/dialer`), the connector opens every
network connection through it: the destination connection and its reconnects,
and for the source the pool connections, the snapshot reads, the replication
connection, and the slot and publication cleanup. Host
names in the URL are then passed to the dialer unresolved, so it decides how to
resolve them. Without a host dialer, nothing changes: the driver dials and
resolves the addresses itself. A connector setting cannot supply the dialer.

### Upgrading from v0.14.x: connection string parsing

This version uses pgx 5.11, which parses connection strings like libpq does.
Most URLs are unaffected. Check yours if it relies on one of these (the full
list is in the pgx 5.11.0 changelog):

- `+` in a query value is literal, no longer a space; encode a space as `%20`.
- If a query parameter is r

[...截断...]

epeated, the last one wins (the first used to).
- An IPv6 host in a URL needs brackets: `postgres://[::1]/db`.
- In a `key=value` connection string a backslash escapes the next character,
  so a Windows path must be written `sslcert=C:\\path\\to\\cert`.
- Default locations of the client certificate, key and `.pgpass` file are
  resolved from `$HOME` instead of the OS account's home directory.

## Upgrading to v0.25.2

v0.25.2 stops at what earlier versions skipped silently, so a pipeline can fail on its
first start or at its next `TRUNCATE`:

- **`postgres.source.truncate_refused`**: the stream reached a `TRUNCATE` of a captured
  table (the error names the tables and the LSN). Earlier versions skipped it with a
  warning and the destination kept the removed rows. Fix: repair the destination
  (truncate the same tables there, or re-snapshot), then start once with
  `logrepl.allowTruncateSkip: true` and remove it afterwards; while it is set every
  `TRUNCATE` is skipped with a warning.
- **`postgres.source.publication_skips_truncate`**: the publication does not publish
  `truncate`, so Postgres would drop every `TRUNCATE` unseen. Fix: run
  `ALTER PUBLICATION <publication> SET (publish = 'insert, update, delete, truncate')`
  (the error prints it with the publication's name), or accept the loss with
  `logrepl.allowTruncateSkip: true`.
- **Debezium mode**: `debezium.skipped.operations=t` (the only supported value) means no
  truncate events are emitted; it does not skip the `TRUNCATE` any more. A pipeline that
  relied on Debezium's default of skipping truncates sets
  `logrepl.allowTruncateSkip: true` to keep that behaviour.
- **`postgres.source.slot_identity_unverified`** on the first start after upgrading from
  v0.17.4 or earlier: see "Upgrading from v0.17.4 or earlier" under "Resuming on a
  replication slot that was replaced" below.
- **`postgres.source.slot_identity_unverifiable`** on Postgres 13 or a standby: the slot
  is past the saved position, which earlier versions caused themselves by advancing an
  idle slot. This is the most likely first-start failure on those servers. If nothing
  but this pipeline uses the slot, start once with `logrepl.allowUnverifiedSlot: true`
  and remove it after the first change is delivered; otherwise re-snapshot. The setting
  accepts a slot past the position with an `UNVERIFIED SLOT ACCEPTED` warning on every
  start where it is set: if another client did advance or replace the slot, the changes
  in between are skipped and never delivered. It does not accept a position that
  carries a slot identity (`postgres.source.slot_identity_unprovable`). On those servers
  the idle slot is no longer advanced, so WAL is retained while the publication is idle:
  bound it with `max_slot_wal_keep_size` or write to a published table periodically. See
  the Postgres 13 and standby item under "Resuming on a replication slot that was
  replaced" below.
- **`postgres.destination.value_not_representable`** (destination): a float with a
  fraction, NaN, an infinity or a value outside the int64 range written to an integer
  column or integer array, or a time with a part below a microsecond written to a
  `timestamp`, `timestamptz` or `time` column. Earlier versions truncated it (2.5 was
  stored as 2) and acknowledged the record. Fix: change the column to a type that holds
  the value (`numeric` or `double precision` for a fraction), or round or truncate the
  value before the destination, for example with a processor. With
  `default_query_exec_mode=exec` or `simple_protocol` the destination does not know the
  column type, so a time with a part below a microsecond is refused for every column,
  `json`, `jsonb` and `text` included. See "Keys, columns and acknowledgements" below.
- **`postgres.destination.numeric_column_type`** (destination): a decimal (`big.Rat`)
  value written to a column whose type does not store a number as a number
  (`boolean`, `date`, `timestamp`, `timestamptz`, `interval`, `bytea