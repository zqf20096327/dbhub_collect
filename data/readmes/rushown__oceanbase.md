# OceanBase

**A fast, replicated key-value database you talk to with plain HTTP.**

OceanBase is a distributed key-value / document store built for workloads where
the app (a Next.js route, an edge function, a Go service, a cron job) needs to
fetch and store data by key over the network, fast. It runs as one static
binary with no dependencies, scales out by adding nodes, and keeps working when
a node dies.

```bash
curl -X PUT localhost:7070/v1/kv/user:42 -H 'Content-Type: application/json' -d '{"name":"Ada"}'
curl localhost:7070/v1/kv/user:42          # → {"name":"Ada"}
```

- **HTTP-native.** Any `fetch()` is a client. No driver, no connection pool to tune, no ORM.
- **Cache-friendly fetches.** Every value has an `ETag`, so `If-None-Match` returns `304 Not Modified` with no body.
- **Distributed.** Consistent hashing, N-way replication, quorum writes, hinted handoff, read repair, and background anti-entropy that also rebalances data when nodes are added or removed.
- **Compare-and-set and transactions.** `If-Match` / `If-None-Match: *` on writes, and atomic multi-key transactions with preconditions for keys that share a `{hash tag}`.
- **Bigger than RAM.** With `-values disk` only keys stay in memory and values are read from disk, Bitcask-style.
- **Ordered prefix scans.** A sorted index per shard means a scan costs what it returns, not what's stored.
- **Durable.** A write-ahead log with group commit, snapshots, and crash recovery that truncates torn writes.
- **Batched.** 10,000 ops in one round trip. On batched reads it ran **2.1–2.4x faster than PostgreSQL**, and single writes match or beat it, in [our benchmark](#benchmarks-vs-postgresql).
- **TTL, content types, prefix scans, bearer auth, CORS, TLS, Prometheus metrics, backup and restore.** Included out of the box.
- **Secure by default.** Separate client and peer tokens, refuses unsafe startups, rejects forged versions, private data files, TLS 1.2+ with certificate hot-reload. See [Security](#security).
- **One binary, zero runtime dependencies.** It is pure Go standard library.

See [CHANGELOG.md](CHANGELOG.md) for what it does best and how it has improved over time.

---

## Start here

### Is it the right tool?

OceanBase is a narrow tool. It does one thing: storing and fetching values
by key, replicated across machines. PostgreSQL is a general-purpose
database built over decades. OceanBase does not try to replace it.

| Use OceanBase when you need… | Use PostgreSQL when you need… |
|---|---|
| get/put by key from any HTTP client, no driver | SQL, joins, ad-hoc queries, reporting |
| many keys per round trip (`/v1/batch`) | secondary indexes, queries by value |
| sessions, caches, feature flags, carts, user documents, counters (CAS) | transactions across arbitrary rows |
| to keep serving when a machine dies, without a failover procedure | schemas, constraints, foreign keys, migrations |
| one static binary to deploy | a huge ecosystem of tools, extensions and experience |

Many apps should use both: Postgres for the system of record, and
OceanBase for hot key-value data. See
[When to use PostgreSQL instead](#when-to-use-postgresql-instead) and
[Limitations](#limitations-and-roadmap) before you commit to it.

### The model in 30 seconds

```
  any HTTP client ──► any node ──► the key's replicas (RF=3 by default)
                      (coordinator)   n1   n2   n3
                                      └─ write acked once a quorum (2 of 3) has it in its WAL
```

- **Key → value.** A key is any string up to 4 KB. The value is any bytes up
  to 16 MB, with an optional content type and TTL.
- **Version / ETag.** Every write gets a version (a hybrid logical clock). If
  two writes conflict, the one with the higher version wins. Send the
  version back with `If-Match` to compare-and-set.
- **Replicas and quorum.** Each key lives on `-rf` nodes. A write succeeds
  once `-w` of them (a majority by default) have logged it. The other
  replicas catch up through hints and background repair.
- **Hash tags.** Keys sharing a `{tag}`, like `{user:42}:cart`, live on the
  same nodes, so a [transaction](#transactions) can change them atomically.
- **Tokens.** Clients send `Authorization: Bearer $OCEAN_TOKEN`, and nodes
  use a separate peer token between themselves ([Security](#security)).

### Pick your path

| I want to… | Read |
|---|---|
| try it on my laptop in 2 minutes | [Quick start](#quick-start) |
| call it from my app | [Using it from server code](#using-it-from-server-code-fetch), [HTTP API](#http-api), [Go client](#go-client) |
| run it for real | [Running in production](#running-in-production), then [Security](#security) and [Backup and restore](#backup-and-restore) |
| understand the guarantees | [How replication works](#how-replication-works), [Durability](#durability), [Compare-and-set](#compare-and-set), [Transactions](#transactions) |
| operate a cluster | [oceanctl](#oceanctl), [Adding and removing nodes](#adding-and-removing-nodes), [Configuration](#configuration) |
| read or change the code | [Architecture](#architecture), [Development](#development) |

---

## Contents

- [Start here](#start-here)
- [Quick start](#quick-start)
- [Using it from server code (fetch)](#using-it-from-server-code-fetch)
- [HTTP API](#http-api)
- [Running a cluster](#running-a-cluster)
- [How replication works](#how-replication-works)
- [Adding and removing nodes](#adding-and-removing-nodes)
- [Compare-and-set](#compare-and-set)
- [Transactions](#transactions)
- [Backup and restore](#backup-and-restore)
- [Running in production](#running-in-production)
- [Security](#security)
- [oceanctl](#oceanctl)
- [Durability](#durability)
- [Benchmarks vs PostgreSQL](#benchmarks-vs-postgresql)
- [When to use PostgreSQL instead](#when-to-use-postgresql-instead)
- [Configuration](#configuration)
- [Go client](#go-client)
- [Architecture](#architecture)
- [Development](#development)
- [Limitations and roadmap](#limitations-and-roadmap)

---

## Quick start

Requires Go 1.24+ (1.26 recommended: older releases no longer get security fixes), or use Docker, below.

```bash
make build                      # → bin/oceanbase, bin/oceanctl, bin/oceanbench
./bin/oceanbase                 # single node on 127.0.0.1:7070, data in ./data, no token needed locally
```

Or use `oceanctl`, the command-line tool:

```bash
./bin/oceanctl put user:1 '{"name":"Ada"}' -type application/json
./bin/oceanctl get user:1
./bin/oceanctl scan -values user:
./bin/oceanctl status
```

```bash
# write (Content-Type is stored and returned on read)
curl -X PUT localhost:7070/v1/kv/greeting -H 'Content-Type: text/plain' -d 'hello'

# read
curl -i localhost:7070/v1/kv/greeting

# expire after 30 seconds
curl -X PUT 'localhost:7070/v1/kv/session:abc?ttl=30s' -d 'token-data'

# delete
curl -X DELETE localhost:7070/v1/kv/greeting

# list keys by prefix
curl 'localhost:7070/v1/scan?prefix=session:&limit=100'
```

Or with Docker, a 3-node replicated cluster:

```bash
docker compose up -d            # nodes on :7071, :7072, :7073
curl -X PUT localhost:7071/v1/kv/hello -d world
curl localhost:7073/v1/kv/hello # → world (any node serves any key)
```

---

## Using it from server code (fetch)

OceanBase speaks HTTP/1.1 with keep-alive, so the built-in `fetch` in Node,
Bun, Deno, edge runtimes and browsers is a complete client.

```ts
const DB = process.env.OCEAN_URL ?? "http://127.0.0.1:7070";
const auth = { Authorization: `Bearer ${process.env.OCEAN_TOKEN}` };

// Store JSON
await fetch(`${DB}/v1/kv/user:42`, {
  method: "PUT",
  headers: { ...auth, "Content-Type": "application/json" },
  body: JSON.stringify({ name: "Ada", plan: "pro" }),
});

// Read it back (404 if missing or expired)
const res = await fetch(`${DB}/v1/kv/user:42`, { headers: auth });
if (res.ok) {
  const user = await res.json();
}

// Cache in a session with a TTL
await fetch(`${DB}/v1/kv/session:${id}?ttl=1h`, { method: "PUT", headers: auth, body: token });
```

### Conditional fetches (ETag / 304)

Every read returns `ETag` (the value's version). Send it back with
`If-None-Match` and an unchanged value costs a `304` with an empty body. This
works for polling, for in-process caches, and for HTTP caches or CDNs placed in
front of OceanBase. Responses carry `Cache-Control: no-cache`, which tells
caches to revalidate rather than serve stale data.

```ts
let etag: string | undefined, cached: unknown;

async function getConfig() {
  const res = await fetch(`${DB}/v1/kv/config:flags`, {
    headers: { ...auth, ...(etag && { "If-None-Match": etag }) },
  });
  if (res.status === 304) return cached;          // unchanged, no body sent
  etag = res.headers.get("ETag") ?? undefined;
  return (cached = await res.json());
}
```

### Many keys in one round trip

```ts
const res = await fetch(`${DB}/v1/batch`, {
  method: "POST",
  headers: { ...auth, "Content-Type": "application/json" },
  body: JSON.stringify({
    ops: [
      { op: "get", key: "user:42" },
      { op: "get", key: "user:43" },
      { op: "put", key: "visits:42", value: "17", ttl: "24h" },
    ],
  }),
});
const { results } = await res.json();
// [{ key, found: true, value, version }, { key, found: false }, { key, version }]
```

Batch, transaction and scan bodies are JSON, which cannot carry arbitrary
bytes. A value that is not valid UTF-8 is returned as `value_b64` (base64)
instead of `value`; to write one, send `value_b64` in place of `value`. Plain
`GET`/`PUT` on `/v1/kv/` are always raw bytes. The Go client does this for you.

### Calling it from the browser

Start the server with `-cors https://your-app.example` to allow browser
fetches from that origin. Never ship a token that can write to the browser.
Put a small server route in front of OceanBase for anything user-facing.

---

## HTTP API

All endpoints accept `Authorization: Bearer <token>` when the server runs with
`-token`. Errors are JSON, `{"error": "..."}`. Versions are returned as
**strings**, because they are 64-bit and would lose precision as JavaScript
numbers.

| Method & path | Description |
|---|---|
| `GET /v1/kv/{key}` | Read a value. Returns the raw bytes with the stored `Content-Type`, plus `ETag`, `X-Ocean-Version` and `X-Ocean-Expires` (if a TTL is set). Supports `If-None-Match` → `304`. Returns `404` if the key is missing or expired. Query: `consistency=one\|quorum\|all`. `HEAD` is also supported. |
| `PUT /v1/kv/{key}` | Write a value (the body, up to `-max-value-mb`). Stores the `Content-Type` header. Query: `ttl=30s` (Go duration or seconds). Returns `{"key","version"}` and an `ETag`. Conditional with `If-Match: "<etag>"`, `If-Match: *` or `If-None-Match: *`; a failed condition returns `412` with `{"current": "<version>"}`. See [Compare-and-set](#compare-and-set). |
| `DELETE /v1/kv/{key}` | Delete a key. Returns `{"key","version"}`. Accepts `If-Match` like `PUT`. |
| `POST /v1/batch` | `{"ops":[{"op":"get\|put\|delete","key","value"\|"value_b64","content_type","ttl","if_version","if_absent"}], "consistency":"one"}` with up to 10,000 ops. Returns `{"results":[...]}` in order. Each op succeeds or fails on its own; this is not a transaction. A failed condition sets `"conflict": true` and `version` to the current version. |
| `POST /v1/txn` | Atomic multi-key write with preconditions. See [Transactions](#transactions). |
| `GET /v1/scan` | `prefix`, `after` (cursor), `limit` (1–10,000, default 100). Returns `{"items":[{"key","value","version"}],"next":"<cursor>"}` in key order (binary values come as `value_b64`). An empty `next` means done. |
| `GET /v1/cluster` | Membership, replication settings, per-peer health and pending hints. |
| `GET /v1/stats` | Key count, WAL size, op counters, replication batches and hints. |
| `GET /metrics` | Prometheus text format: keys, WAL size, op counters, per-peer health and hints, repair and handoff counters. |
| `POST /v1/admin/compact` | Snapshot now and truncate the WAL. |
| `POST /v1/admin/repair` | Run an anti-entropy and handoff round now, and return what it changed. |
| `GET /v1/admin/export` | Stream every live key in the cluster (`?prefix=` to limit) as a backup file. |
| `POST /v1/admin/import` | Restore a backup file. Versions are kept, so newer data is never overwritten. |
| `GET /health` | Liveness check. Never requires auth. |
| `GET /ready` | Readiness check: `503` if this node's write-ahead log has failed (for example, the disk is full). Never requires auth. |

Keys may contain `/` (`/v1/kv/tenants/7/users/42` is the key
`tenants/7/users/42`). Percent-encode anything else that is special in a URL
path. Keys are at most 4 KB.

---

## Running a cluster

Every node gets the **same** `-peers` list (including itself) and its own `-id`:

```bash
PEERS="n1=http://10.0.0.1:7070,n2=http://10.0.0.2:7070,n3=http://10.0.0.3:7070"

export OCEAN_TOKEN=...       # clients' token:   openssl rand -hex 32
export OCEAN_PEER_TOKEN=...  # nodes' own token: openssl rand -hex 32 (a different one)

# on 10.0.0.1
oceanbase -id n1 -addr :7070 -data /var/lib/oceanbase -peers "$PEERS"
# on 10.0.0.2
oceanbase -id n2 -addr :7070 -data /var/lib/oceanbase -peers "$PEERS"
# on 10.0.0.3
oceanbase -id n3 -addr :7070 -data /var/lib/oceanbase -peers "$PEERS"
```

A node refuses to listen on a non-loopback address without a token (see
[Security](#security)); use `https://` peers outside a private network.

To try it on one machine, run `make cluster`, which starts nodes on `:7071`–`:7073`.

Send requests to **any** node, through a load balancer or with the Go client
(which spreads load and fails over by itself). Any node can coordinate any
request.

---

## How replication works

```
                client
                  │  PUT /v1/kv/user:42
                  ▼
            ┌──────────┐   hash("user:42") on the ring → replicas [n2, n3, n1]
            │ any node │   stamp a version (hybrid logical clock)
            └────┬─────┘
       ┌─────────┼──────────┐       sent in parallel; concurrent writes to the
       ▼         ▼          ▼       same peer are coalesced into one request
     ┌────┐   ┌────┐     ┌────┐
     │ n2 │   │ n3 │     │ n1 │     ack to client after W of RF replicas
     └────┘   └────┘     └────┘     (default: 2 of 3)
```

- **Placement.** Keys are spread over a consistent-hash ring with 128 virtual
  nodes per member. Every node computes the same ring from `-peers`, so any
  node routes any key in at most one hop.
- **Replication factor (`-rf`, default 3).** Each key lives on RF nodes.
- **Write quorum (`-w`, default majority).** A write is acknowledged once W
  replicas have it. With RF=3 and W=2 you can lose any one node with no write
  errors.
- **Versions and conflicts.** Every write gets a hybrid-logical-clock version
  (wall-clock nanoseconds, never going backwards, with the node ID in the low
  bits so versions never tie). Replicas keep the highest version
  (last-write-wins), so retries and replays are idempotent and replicas
  converge.
- **Hinted handoff.** If a replica is down, the coordinator keeps the writes it
  missed (up to 200k writes or 256 MB per peer) and delivers them every
  500 ms until the peer is back. Past that, anti-entropy repairs the gap.
- **Read consistency.**
  - `one` (default) is served from local memory when this node holds a replica.
    Otherwise it is forwarded to the nearest healthy replica. This is the
    fastest option, but a replica that is catching up may briefly return an
    older value.
  - `quorum` reads a majority, returns the newest version, and **repairs** any
    stale replica it saw. With the default W, `quorum` reads always see the
    latest acknowledged write (R + W > RF).
  - `all` reads every replica.
- **Anti-entropy repair.** Every `-repair-interval` (default 30s) each node
  compares a digest of the keys it shares with each peer: 4,096 buckets, each
  an XOR of `hash(key, version)`. Only buckets that differ are exchanged, and
  both sides keep the newest version of each key. This heals replicas that
  missed writes for longer than the hint buffer covers, or whose coordinator
  restarted and lost its hints. In steady state a round costs one scan of
  local memory and a 32 KB digest per peer.
- **Deletes** are tombstones, so they replicate like writes. They are dropped
  during compaction after `-tombstone-ttl` (default 24h). A replica that
  was offline for longer than that still holds values the cluster has since
  deleted and forgotten, and repair would copy them back. To prevent this,
  each node refreshes `data/ALIVE` every minute, and **a node whose data has
  been offline longer than `-tombstone-ttl` refuses to rejoin**. Wipe its data
  directory and start it empty (anti-entropy refills it), or, if you know
  nothing was deleted meanwhile, start it once with `-force-rejoin`.

---

## Adding and removing nodes

Data placement follows the `-peers` list. When it changes, each node's
repair loop moves data to match:

- Keys a node **no longer owns** are pushed to their new replicas and
  removed from memory once every new replica has acknowledged them.
- Keys a node **newly owns** arrive from the other replicas through
  anti-entropy.

**To add a node,** start it with the new `-peers` list, then restart the
existing nodes one at a time with the same list. Within one or two repair
intervals every key sits on its new replicas. Run `POST /v1/admin/repair` on
each node to do it immediately.

**To remove a node,** restart the remaining nodes with a `-peers` list that
leaves it out, wait for a repair round (or trigger one), then shut it down.
With `-rf 2` or more every key it held still has a copy on a survivor, so
nothing is lost even if it is already dead. With `-rf 1`, export its data
first, or keep it running until the survivors have pulled its keys.

While nodes disagree about membership (during the rolling restart), a `one`
read may miss a key that is moving. Use `quorum` reads during the change if
that matters.

---

## Compare-and-set

Writes can be made conditional on the version you last read:

```ts
const res = await fetch(`${DB}/v1/kv/account:7`, { headers: auth });
const etag = res.headers.get("ETag")!;
const account = await res.json();
account.balance -= 10;

const put = await fetch(`${DB}/v1/kv/account:7`, {
  method: "PUT",
  headers: { ...auth, "Content-Type": "application/json", "If-Match": etag },
  body: JSON.stringify(account),
});
if (put.status === 412) {
  // someone else changed it first: re-read and retry
}
```

| Header | Write succeeds only if |
|---|---|
| `If-Match: "<etag>"` | the key's current version is exactly that one |
| `If-Match: *` | the key exists |
| `If-None-Match: *` | the key does not exist, which makes it a lock or unique claim |

**How it is safe:** every conditional write for a key runs on that key's
primary replica, the first node on the ring. The primary takes a per-key
lock, reads the current version at quorum, checks the condition, and writes
at quorum. Two writers racing on the same version cannot both succeed, no
matter which nodes they talk to. The test suite checks this by having eight
clients increment one counter through random nodes.

**The limits:**

- If the key's primary is unreachable, conditional writes to that key return
  `503` instead of failing over. Failing over could let two nodes accept
  conflicting writes. Other keys, and unconditional writes, are unaffected.
- An *unconditional* write can still overwrite a conditional one (last write
  wins). Have every writer of a key that needs compare-and-set use
  conditional writes.
- A `503` from a write is ambiguous: the write may have reached some
  replicas. Re-read before retrying.

---

## Transactions

`POST /v1/txn` writes several keys atomically, optionally only if
preconditions hold:

```ts
await fetch(`${DB}/v1/txn`, {
  method: "POST",
  headers: { ...auth, "Content-Type": "application/json" },
  body: JSON.stringify({
    checks: [
      { key: "{acct:7}:balance", version: balanceVersion }, // unchanged since we read it
      { key: "{acct:7}:hold", absent: true },               // no hold on the account
    ],
    ops: [
      { op: "put", key: "{acct:7}:balance", value: "90" },
      { op: "put", key: "{acct:7}:ledger:1042", value: "-10", ttl: "720h" },
      { op: "delete", key: "{acct:7}:pending" },
    ],
  }),
});
// 200 {"version": "...", "keys": 3}: every written key now has this version
// 412 {"conflicts": [{"key": "{acct:7}:balance", "current": "..."}]}: nothing written
```

A check takes exactly one of `version` (must be the current version),
`absent` (must not exist) or `exists` (must exist). An op can also carry
`if_version` / `if_absent`. Up to 1,000 ops and checks per transaction.

**Keys must share a hash tag.** Only the part inside `{...}` decides where a
key is stored, so `{acct:7}:balance` and `{acct:7}:ledger:1042` always live
on the same replicas, as in Redis Cluster. A transaction whose keys have
different placements is rejected with `400`. Pick the tag as your unit of
atomicity: a user, an account, a tenant.

**How it works:** the transaction runs on the keys' primary replica. The
primary locks the keys (sharing locks with single-key compare-and-set),
reads each one at quorum, checks the preconditions, and sends every write,
with one shared version, to the replicas as **one atomic batch record**.
Each replica applies that batch all-or-nothing, both in memory (all its
shards are locked together) and on disk (one checksum covers the batch, so a
crash recovers all of it or none of it). The tests check this with
concurrent transfers between accounts through random nodes: the total never
changes and no successful transfer is lost.

**Limits:** like compare-and-set, transactions need the keys' primary to be
reachable (`503` otherwise). Reads are per key, so two separate GETs can see
one key from before a transaction and one from after it. There are no
cross-partition transactions.

---

## Backup and restore

```bash
# Back up the whole cluster into ./backups, keeping the newest 14
oceanctl backup -o ./backups -keep 14
# → backups/oceanbase-20261125T031500Z.ocean: 120000 keys, 48.2M, 3.1s

# Restore into the same or a different cluster (of any size)
oceanctl restore backups/oceanbase-20261125T031500Z.ocean
```

`oceanctl backup` downloads into a `.partial` file, verifies every record's
checksum, and only then renames it into place, so any file with the final
name is a complete backup. It tries each node in `OCEAN_URL` until one
succeeds. `oceanctl restore` verifies the whole file before sending any of
it. `deploy/oceanbase-backup.timer` runs a daily backup under systemd. Copy
backups off the machine as well.

The same thing over plain HTTP:

```bash
curl -fsS -H "Authorization: Bearer $TOKEN" localhost:7070/v1/admin/export -o backup.ocean
curl -fsS -H "Authorization: Bearer $TOKEN" --data-binary @backup.ocean localhost:7070/v1/admin/import
# → {"imported":120000,"skipped_expired":12}
```

The file uses the WAL's checksummed record format and keeps each value's
version, content type and expiry. Restoring is last-write-wins by version:
it never overwrites a key written after the backup was taken, and restoring
the same file twice is harmless. A truncated or corrupt file is rejected with
`400`, and the response reports how far the restore got. If a node fails
mid-export, the connection is aborted, so `curl -f` exits non-zero rather
than leaving a short file that looks complete.

The export is not a point-in-time snapshot. Writes made while it runs may or
may not be included. Expired keys are skipped.

---

## Durability

Each node keeps its data in memory for reads and records every change in a
write-ahead log before acknowledging it (depending on `-sync`):

| `-sync` | Acknowledged after | On power loss you can lose |
|---|---|---|
| `always` | the change is fsync'd. Concurrent writers share one fsync (group commit). | nothing acknowledged |
| `batch` (default) | the change is buffered. An fsync runs every `-sync-interval` (10 ms). | up to ~10 ms of writes on that node |
| `none` | the change is buffered. The OS decides when it reaches disk. | whatever the OS hadn't flushed |

With RF=3, an acknowledged write is already on W machines, so losing one node's
last 10 ms under `batch` normally loses nothing cluster-wide.

Once the WAL passes `-compact-mb` *and* is at least as large as the last
snapshot, the node writes a new snapshot, deletes the old log segments, and
purges expired keys and old tombstones. The second condition keeps write
amplification near 2x on large datasets: a snapshot rewrites everything
live, so it waits until at least that much has been written. The disk then
holds at most about 2x the live data plus `-compact-mb`. On startup it loads
the newest snapshot, replays newer log segments, and truncates a torn record at
the end of the log (from a crash mid-write). Every record is checksummed: a
damaged record in an older log segment (a failing disk, not a crash) is not
truncated; the node logs a `WARNING`, skips the rest of that segment, counts
the skipped bytes in `oceanbase_recovery_discarded_bytes`, and anti-entropy
repair restores the lost keys from replicas (run `oceanctl repair` to do it
at once). A data directory is locked while a node uses it, so two processes
can never write the same files.

`make crash-test` checks all of this against real processes. It runs a
3-node cluster with `-sync=always`, writes continuously, `kill -9`s random
nodes (with compactions in between) and restarts them, and then verifies
that every acknowledged write is on every replica, both before and after a
full restart from disk.

### Values on disk (datasets larger than RAM)

By default every value lives in memory. With `-values disk`, a node keeps
only keys and metadata in memory: we measured about 290 bytes per key
(13-byte keys, 1M keys, including map and index overhead).
Values of 32 bytes or more stay where they were written, in the WAL or the
latest snapshot, and are read with `pread` on demand. The OS page cache
keeps hot values in memory, so the working set is what matters, not the
total size.

| | `-values memory` (default) | `-values disk` |
|---|---|---|
| RAM needed | keys + values + ~290 B/key | keys + ~290 B/key |
| Reads | memory | page cache, or one disk read on a miss |
| Writes | the same WAL path | the same WAL path |
| Compaction | in memory | copies live values into the new snapshot, then drops old files |
| Startup | reads the snapshot and WAL | the same (rebuilds the key index) |

Compaction also reclaims the space taken by overwritten values, so keep
`-compact-mb` small enough that dead values don't pile up.

---

## Benchmarks vs PostgreSQL

`make bench-pg` (or `scripts/bench-vs-postgres.sh`) runs the same key-value
workloads against both systems on the same machine. It creates a **throwaway**
Postgres with `initdb` on port 5433 and never touches an existing server.

- **Postgres** used a table `(key text PRIMARY KEY, value bytea)`, an `INSERT … ON
  CONFLICT DO UPDATE` upsert, a point `SELECT`, prepared statements via pgx, a
  pool of 64 connections, and `shared_buffers=1GB`.
- **OceanBase** was a single node over HTTP/1.1 keep-alive.
- **Both** ran with 64 concurrent clients, 100k keys, 128-byte values, over
  loopback, and with matched durability:
  - **Durable:** Postgres `synchronous_commit=on` vs OceanBase `-sync=always`
  - **Relaxed:** Postgres `synchronous_commit=off` vs OceanBase `-sync=batch`
- **Batch** means 50 reads per round trip: pgx pipelining for Postgres, `/v1/batch` for OceanBase.

Results are the **median of 3 alternating rounds** (`ROUNDS=3 DURATION=6s`), in
ops/sec (higher is better). PostgreSQL 18.6, 8 cores, Linux, Go 1.26:

| Tier | Workload | PostgreSQL | OceanBase | Ratio | PG p99 | OB p99 |
|---|---|---:|---:|---:|---:|---:|
| durable | put | 25,106 | 25,840 | **1.03x** | 7.7 ms | 7.8 ms |
| durable | get | 38,125 | 26,691 | 0.70x | 5.8 ms | 9.4 ms |
| durable | mixed (90/10) | 34,121 | 27,313 | 0.80x | 7.7 ms | 8.9 ms |
| durable | **batch get (50/req)** | 119,083 | 253,225 | **2.13x** | 85.8 ms | 36.4 ms |
| relaxed | put | 22,656 | 32,879 | **1.45x** | 15.0 ms | 7.5 ms |
| relaxed | get | 36,259 | 35,482 | 0.98x | 7.1 ms | 7.1 ms |
| relaxed | mixed (90/10) | 36,792 | 35,020 | 0.95x | 5.6 ms | 7.1 ms |
| relaxed | **batch get (50/req)** | 130,992 | 313,483 | **2.39x** | 69.7 ms | 26.8 ms |

**How to read this honestly:**

- **Batched reads: OceanBase wins clearly (2.1–2.4x throughput, ~2.5x lower p99).**
- **Single puts: OceanBase matches Postgres when durable and is 1.45x faster when relaxed.**
  The WAL uses `fdatasync` with group commit and encodes records straight
  into the log buffer with no per-write allocation.
- **Single gets: Postgres is still ahead (0.70–0.98x).** Profiling shows about
  half of OceanBase's per-request allocation happens inside Go's `net/http`
  request parsing, not in the database. A leaner HTTP layer is the top
  performance item on the roadmap.
- **The machine was noisy** (load average 3→32 on 8 cores during the run).
  Run `make bench-pg` on your own hardware, ideally on dedicated machines.
- **The benchmark is single-node.** OceanBase also scales reads *and* writes
  by adding nodes, with automatic failover. Postgres has a single write
  primary. A multi-machine benchmark is on the roadmap.

---

## Running in production

### Setting up your own cluster, step by step

This assumes three Linux machines (`10.0.0.1`–`10.0.0.3`) running systemd.
For a single machine, use one node and leave out `OCEAN_PEERS`.

**1. Build and install** (or unpack a tarball from `make release`):

```bash
make build && sudo make install           # → /usr/local/bin/oceanbase, oceanctl
sudo useradd --system --home /var/lib/oceanbase --shell /usr/sbin/nologin oceanbase
```

**2. Certificates.** For a private CA, one way is:

```bash
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -days 3650 \
  -keyout ca-key.pem -out ca.pem -subj /CN=oceanbase-ca
for ip in 10.0.0.1 10.0.0.2 10.0.0.3; do
  openssl req -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -keyout $ip-key.pem -out $ip.csr -subj /CN=$ip
  openssl x509 -req -in $ip.csr -CA ca.pem -CAkey ca-key.pem -CAcreateserial -days 825 \
    -extfile <(printf "subjectAltName=IP:$ip") -out $ip.pem
done
```

Put `ca.pem` plus that node's certificate and key in `/etc/oceanbase/tls/`
on each node, readable by the `oceanbase` user. Keep `ca-key.pem` offline.

**3. Configure each node.** Copy `deploy/oceanbase.env` to
`/etc/oceanbase.env` (mode `0640`, group `oceanbase`). Set `OCEAN_ID`
(`n1`, `n2`, `n3`) and the certificate paths. Use the same `OCEAN_PEERS` and
`OCEAN_TOKEN` everywhere, and the same `OCEAN_PEER_TOKEN` everywhere; generate
each with `openssl rand -hex 32` (they must differ).

**4. Start:**

```bash
sudo cp deploy/oceanbase.service /etc/systemd/system/
sudo systemctl enable --now oceanbase
journalctl -u oceanbase -f
```

**5. Check it:**

```bash
export OCEAN_URL=https://10.0.0.1:7070,https://10.0.0.2:7070,https://10.0.0.3:7070
export OCEAN_TOKEN=... OCEAN_CACERT=/etc/oceanbase/tls/ca.pem
oceanctl status            # every node READY, no dropped hints
oceanctl put hello world && oceanctl get hello
```

**6. Backups:** on one machine, put the same three `OCEAN_*` variables in
`/etc/oceanbase-backup.env`, then:

```bash
sudo mkdir -p /var/backups/oceanbase && sudo chown oceanbase: /var/backups/oceanbase
sudo cp deploy/oceanbase-backup.{service,timer} /etc/systemd/system/
sudo systemctl enable --now oceanbase-backup.timer
sudo systemctl start oceanbase-backup && journalctl -u oceanbase-backup   # test it now
```

Then test a restore into a scratch node (`oceanbase -data /tmp/scratch`
and `OCEAN_URL=http://127.0.0.1:7070 oceanctl restore <file>`), so you know
restoring works before you need it.

**7. Monitoring:** scrape `/metrics` from every node (see the checklist
below), or at least run `oceanctl status` from cron. It exits non-zero if
a node is not ready or is dropping hints.

### Checklist

- [ ] 3 or more nodes, `-rf 3` (the default), on separate machines or zones.
- [ ] `OCEAN_TOKEN` and a different `OCEAN_PEER_TOKEN`, long random secrets, the same on every node, passed by environment or `-token-file` (not on the command line).
- [ ] TLS (`-tls-cert`/`-tls-key`/`-tls-ca`, peers as `https://`), or a private network.
- [ ] `-sync always` if a single machine's power loss must not lose acknowledged writes, or `batch` if RF=3 is enough.
- [ ] `-values disk` if keys plus values won't fit comfortably in RAM.
- [ ] `-tombstone-ttl` longer than the longest outage you would bring a node back from.
- [ ] Scrape `/metrics`; alert on `oceanbase_peer_up == 0`, rising `oceanbase_pending_hints`, `oceanbase_dropped_hints_total`, and `oceanbase_repair_errors_total`.
- [ ] Point the load balancer health check at `/ready`.
- [ ] Back up on a schedule (`deploy/oceanbase-backup.timer`), copy backups off the machine, and test a restore.
- [ ] Open file limit raised (the unit sets `LimitNOFILE=1048576`): every client connection uses one.

### Reference

**systemd:** `deploy/oceanbase.service` is a hardened unit (a dedicated
user, read-only filesystem except the data directory, no privilege
escalation). Configure it through `deploy/oceanbase.env`.

**Docker:** the image listens on all interfaces, so it needs a token:
`docker run -e OCEAN_TOKEN=$(openssl rand -hex 32) -p 7070:7070 oceanbase`
(the compose file is a localhost-only demo and skips this). The image runs as non-root on distroless and has a
`HEALTHCHECK` built in (`oceanbase -healthcheck` queries `/ready`, because
the image has no curl). `docker-compose.yml` starts a 3-node cluster. With
podman, build with `--format docker`, since the OCI format drops `HEALTHCHECK`.

**Rolling upgrades:** restart one node at a time and wait for `/ready`
before moving on. With RF=3 and W=2, reads and writes keep working
throughout, and the restarted node catches up through hinted handoff and
anti-entropy.

**Operational behavior**

- On SIGTERM a node stops accepting requests, finishes the ones in flight
  (up to 10 s), stops replication, and flushes and closes the log.
- If the WAL hits an I/O error, the node rejects writes and `/ready` returns
  `503`, while reads keep working.
- Request bodies must arrive within 2 minutes and headers within 5 s;
  headers are capped at 64 KB.
- The node refuses to start on a non-loopback address without a token, with a
  token shorter than 16 characters, or with `-pprof` on a non-loopback
  address (see [Security](#security)).
- A node refuses to rejoin a cluster if its data has been offline longer
  than `-tombstone-ttl` (see [How replication works](#how-replication-works)).

**When a node dies for good:** replace the machine, give the new one the
same `OCEAN_ID` and an empty data directory, and start it. Anti-entropy
copies its share of the data from the other replicas within a few repair
intervals; `oceanctl repair` speeds that up.

---

## Security

**Threat model.** OceanBase trusts its operators and its peers, and
authenticates everyone else with bearer tokens. There are no per-user
accounts or per-key permissions: a client token can read and write every
key. Put a gateway in front of it (for example OceanGate) if end users
need their own credentials.

**What it does for you**

- **Two kinds of tokens.** Client tokens (`OCEAN_TOKEN`) open the public API
  (`/v1/...`, `/metrics`). The peer token (`OCEAN_PEER_TOKEN`) opens the
  node-to-node API (`/internal/...`), which can write records with any
  version and read tombstones. With a peer token set, a leaked client token
  cannot be used to forge replication traffic, and the peer token cannot be
  used as a client. Without one, the client token is used for both, as in
  earlier releases. `/health` and `/ready` are always open.
- **Token comparison** hashes both sides and compares in constant time,
  so response timing reveals nothing about the token.
- **Rotation without downtime.** `-token-file` / `-peer-token-file` accept
  several tokens, one per line. Add the new token to every node's file
  (second line) and restart them one at a time, move clients to it, then
  make it the first line, drop the old one, and restart again. A peer
  token file sends its *first* line, so make the new peer token first
  only once every node accepts it.
- **Safe startup.** A node refuses to start on a non-loopback address
  without a token, with a token under 16 characters or still the `change-me` placeholder, with the peer token
  equal to a client token, or with `-pprof` open beyond loopback. It warns
  when tokens are passed on the command line, when a token file is
  readable by others, and when tokens would travel over plain `http://`.
  `-insecure-no-auth` allows the first two on a network you trust.
- **TLS.** TLS 1.2 or newer. The certificate and key are re-read when the
  files change (checked every 10 s), so a renewed certificate takes
  effect without a restart.
- **Stored content.** A value is returned with the Content-Type its writer
  chose, so every value response carries `X-Content-Type-Options: nosniff`
  and `Content-Security-Policy: default-src 'none'; sandbox`: an HTML or SVG
  value opened in a browser cannot run scripts on the database's origin.
  Content types must be printable ASCII, at most 255 bytes.
- **Version sanity.** Records whose version is more than an hour ahead of
  the receiving node's clock are rejected (replication, imports, reads from
  peers) and never advance the clock. Accepting one would make every later
  write to that key look stale, which a corrupt backup or a forged record
  could otherwise use to freeze keys or the whole node. Keep clocks
  synchronized with NTP; a node an hour off will have its writes refused.
- **Files.** The data directory is created `0700` and every data file `0600`;
  backups written by `oceanctl` are `0600` in a `0700` directory.
- **Limits.** Values (`-max-value-mb`), keys (4 KB), batch bodies (64 MB,
  10,000 ops), transactions (1,000 ops), scan pages (10,000), headers
  (64 KB, 5 s), and request bodies (2 min) are all bounded. Failed logins
  are counted in `oceanbase_auth_failures_total`; alert on it.

**What you still must do**

- Keep nodes on a private network or firewall the port to known clients,
  even with a token. There is no built-in rate limiting.
- Use TLS (or a private network) between nodes and clients; tokens are
  bearer credentials.
- Never ship a token to a browser: anyone holding it has full access.
- Protect backups like the data: they contain every value.
- Keep clocks in sync (NTP).

**How it is checked:** `go test` covers token separation, rotation, header
parsing, path tricks, forged future versions, content-type rules and file
permissions; `make e2e-test` repeats the important ones against a real TLS
cluster, including that unsafe startups are refused; the record decoders
are fuzzed (`make fuzz`); and `govulncheck ./...` reports no known
vulnerabilities in the code or its Go toolchain.

---

## oceanctl

```
oceanctl [flags] <command> [args]

  status                    cluster membership, readiness, keys, WAL/snapshot size, hints per node
  get <key>                 print a value to stdout
  put <key> [value]         write a value (stdin if omitted); -ttl 1h, -type application/json
  del <key>                 delete a key
  scan [prefix]             list keys in order; -values to print key<TAB>value, -limit N
  backup -o <dir> [-keep N] verified, timestamped backup; keep the newest N
  restore <file>            verify, then load a backup (never overwrites newer data)
  repair                    run anti-entropy + rebalancing now on every node in -url
  compact                   snapshot + truncate the WAL on every node in -url
```

It reads its connection settings from `-url` / `OCEAN_URL` (a comma-separated
list; requests fail over between them), `-token` / `OCEAN_TOKEN`, and
`-cacert` / `OCEAN_CACERT`. It exits non-zero on any error, including a
missing key and an unhealthy cluster in `status`, so it works in scripts.

---

## When to use PostgreSQL instead

OceanBase is not a relational database. Use Postgres (or use both) when you need:

- **SQL**, joins, aggregates, or secondary indexes (OceanBase only looks up by
  key and key prefix)
- **Transactions across arbitrary keys**, snapshot reads, or serializable
  isolation. OceanBase transactions are limited to keys sharing a hash tag.
- **Linearizability for every write.** Compare-and-set is available per key
  (see above), but unconditional writes resolve as last-write-wins.
- **Very large key counts per node.** Even with `-values disk`, every key
  is held in memory.
- Its mature ecosystem: point-in-time recovery, extensions, and tooling.

A common pattern is to keep Postgres as the system of record and put
OceanBase in front for sessions, caches, feature flags, rate limits, user
profiles and other hot data that the app fetches by key.

---

## Configuration

Flags (environment variables in brackets):

| Flag | Default | Description |
|---|---|---|
| `-id` [`OCEAN_ID`] | `node1` | Unique node ID. Must appear in `-peers` when clustered. |
| `-addr` [`OCEAN_ADDR`] | `127.0.0.1:7070` | Listen address. The default is localhost only; `:7070` listens on all interfaces and needs a token. |
| `-data` [`OCEAN_DATA`] | `./data` | Data directory. An empty value means in-memory only. |
| `-peers` [`OCEAN_PEERS`] | — | `id=url,...` for every member, including this node |
| `-rf` | `3` | Replication factor (capped at cluster size) |
| `-w` | majority | Write quorum |
| `-sync` [`OCEAN_SYNC`] | `batch` | `always` \| `batch` \| `none` |
| `-sync-interval` | `10ms` | fsync period for `batch` |
| `-values` [`OCEAN_VALUES`] | `memory` | `memory` \| `disk`: where values live (see [Values on disk](#values-on-disk-datasets-larger-than-ram)) |
| `-compact-mb` | `256` | Snapshot once the WAL exceeds this size (0 = never) |
| `-tombstone-ttl` | `24h` | How long deletes are kept for replica catch-up |
| `-timeout` | `5s` | Per-request timeout, including replication |
| `-token` [`OCEAN_TOKEN`] | — | Bearer token clients must send (also used between peers unless `-peer-token` is set). Prefer the environment variable: flags show up in `ps`. |
| `-token-file` [`OCEAN_TOKEN_FILE`] | — | File of accepted client tokens, one per line (for rotation) |
| `-peer-token` [`OCEAN_PEER_TOKEN`] | — | Separate token for node-to-node traffic; client tokens then cannot reach `/internal/` |
| `-peer-token-file` [`OCEAN_PEER_TOKEN_FILE`] | — | File of accepted peer tokens; the first one is sent to peers |
| `-insecure-no-auth` [`OCEAN_INSECURE_NO_AUTH=1`] | off | Allow a non-loopback address with no token, or short tokens |
| `-cors` [`OCEAN_CORS`] | — | `Access-Control-Allow-Origin` for browser fetches |
| `-max-value-mb` | `16` | Max value size |
| `-shards` | `256` | Lock stripes in the in-memory index |
| `-repair-interval` | `30s` | Anti-entropy and rebalancing period (0 = off) |
| `-tls-cert` [`OCEAN_TLS_CERT`] | — | Serve HTTPS with this PEM certificate |
| `-tls-key` [`OCEAN_TLS_KEY`] | — | PEM private key for `-tls-cert` |
| `-tls-ca` [`OCEAN_TLS_CA`] | system roots | CA bundle used to verify `https://` peers |
| `-pprof` | — | Serve Go profiling endpoints on this address (keep it private) |
| `-force-rejoin` | — | Start even if this node's data has been offline longer than `-tombstone-ttl` |
| `-healthcheck` | — | Query the node at `-addr` for readiness and exit 0/1 (for container health checks) |

**Security:** see [Security](#security).

**TLS:** give every node `-tls-cert` and `-tls-key`, and list peers as
`https://` URLs. If the certificates come from a private CA, pass that CA with
`-tls-ca` so nodes can verify each other:

```bash
oceanbase -id n1 -tls-cert n1.pem -tls-key n1-key.pem -tls-ca ca.pem \
  -peers "n1=https://10.0.0.1:7070,n2=https://10.0.0.2:7070,n3=https://10.0.0.3:7070"
```

**Monitoring:** `GET /metrics` is Prometheus-compatible. With `-token` set,
give the scrape job the same bearer token (`authorization: { credentials: ... }`).

---

## Go client

```go
import "oceanbase/client"

db := client.New([]string{"http://10.0.0.1:7070", "http://10.0.0.2:7070"},
    client.WithToken(os.Getenv("OCEAN_TOKEN")))

db.Put(ctx, "user:42", []byte(`{"name":"Ada"}`), "application/json", 0)
item, err := db.Get(ctx, "user:42")          // client.ErrNotFound if missing
results, err := db.Batch(ctx, []client.Op{{Op: "get", Key: "a"}, {Op: "get", Key: "b"}})
items, next, err := db.Scan(ctx, "user:", "", 100)

// Compare-and-set
_, err = db.PutIfVersion(ctx, "user:42", newValue, "application/json", 0, item.Version)
if errors.Is(err, client.ErrConflict) { /* re-read and retry */ }
_, err = db.PutIfAbsent(ctx, "lock:job-7", []byte(owner), "", 30*time.Second)

// Transaction across keys sharing a hash tag
ver, err := db.Txn(ctx,
    []client.Check{{Key: "{user:42}:cart", Version: cartVersion}},
    []client.Op{{Op: "put", Key: "{user:42}:cart", Value: "[]"},
        {Op: "put", Key: "{user:42}:order:9", Value: order}})
```

The client round-robins across nodes and retries on the next node when a node
can't be reached.

The module is named `oceanbase`. To use the client from another Go module,
point to a checkout with a `replace` directive (or rename the module to your
repository path, such as `github.com/you/oceanbase`, before publishing it):

```bash
go mod edit -require=oceanbase@v0.0.0 -replace=oceanbase=../oceanbase
```

---

## Architecture

```
cmd/oceanbase        server binary (flags, signals, graceful shutdown)
cmd/oceanctl         command-line tool (status, get/put, backup/restore, repair)
cmd/oceanbench       HTTP load generator
bench/pgcompare      same workloads against PostgreSQL (separate module: pgx)
client/              Go client
internal/storage     engine: sharded in-memory index + WAL + snapshots + HLC
internal/cluster     consistent-hash ring
internal/server      HTTP API, request coordination, replication, hinted handoff,
                     anti-entropy/rebalancing, compare-and-set, backup, metrics
scripts/             local cluster and benchmark scripts
```

**Storage engine.** Keys hash into 256 lock-striped shards, each holding a
`map[string]Entry` for point lookups, a sorted key index for scans, and an
`RWMutex`, so reads on different shards never contend. Each write updates
the map and appends to the WAL. Because replay is last-write-wins by
version, record order in the log doesn't matter, and the log append happens
outside the shard lock. With `-values disk` the order is reversed: the
record is appended first and the map stores the value's file offset.

**Ordered index.** Each shard keeps its keys in a two-level B+tree: a sorted
list of sorted chunks of up to 512 keys. A scan walks every shard's index
from the cursor in small chunks and merges them with a heap, so a page of
100 keys costs about 100 key visits whether the node holds a thousand keys
or a hundred million.

**WAL record format** (little-endian, used for the log, snapshots, backups
*and* node-to-node replication):

```
crc32c(payload) u32 | len(payload) u32 |
  op u8 | version u64 | expires_at i64 |
  uvarint klen | key | uvarint ctlen | content_type | uvarint vlen | value
```

`op` is 1 (put), 2 (delete) or 3 (batch). A batch's value is a sequence of
complete put/delete records under one outer checksum, which is what makes
transactions atomic across a crash. The decoders are fuzz-tested
(`make fuzz`).

**Replication transport.** Each peer has 8 sender workers that drain a shared
queue. A worker sends whatever has queued up (up to 512 records) in one
`POST /internal/v1/apply`. Under light load each write goes out immediately,
and under heavy load writes share requests automatically, with no added delay.

---

## Development

```bash
make test          # unit + multi-node integration tests
make race          # same, with the race detector
make check         # gofmt + vet + race tests (what CI runs)
make fuzz          # fuzz the record decoders
make crash-test    # kill -9 a real cluster under load; verify no acked write is lost
make e2e-test      # every feature against a real 3-node TLS cluster (curl, jq, openssl)
make install       # install oceanbase + oceanctl into $PREFIX/bin (default /usr/local)
make release       # static tarballs for linux/darwin × amd64/arm64, with SHA256SUMS
make bench         # load-test a running node
make bench-pg      # head-to-head vs PostgreSQL
```

The integration tests in `internal/server` run real multi-node clusters
in-process. They cover forwarding, quorum loss, node failure followed by
hinted-handoff recovery, read repair, cross-node scan pagination,
anti-entropy after total data loss on a replica, adding and removing nodes,
compare-and-set and transactions under concurrent writers on different
coordinators, the whole stack on disk-backed values, backup and restore,
metrics, and TLS between peers. The storage tests cover the ordered index
against a reference model, compaction racing reads and writes in disk mode,
and torn batches after a crash. Each concurrency test was also run with its
locking removed to confirm it catches the bug. CI
(`.github/workflows/ci.yml`) runs all of this, plus fuzzing, the crash test,
and a Docker smoke test, on every push.

---

## Limitations and roadmap

These are things OceanBase does **not** do:

- **Keys must fit in RAM.** Values don't have to (`-values disk`), but every
  key is kept in memory, at about 290 bytes per key including overhead (so
  roughly 3.5M keys per GB).
- **Transactions are per hash tag.** There are no cross-partition
  transactions and no snapshot reads across keys.
- **Membership comes from flags.** Changing it means a rolling restart (data
  then moves by itself); there is no join/leave API or gossip.
- **Hints live in memory** (bounded at 200k writes / 256 MB per peer). A
  coordinator restart loses them, and anti-entropy then repairs the gap
  within one repair interval.
- **Repair rounds scan every key.** Each round hashes every local key once
  per peer. That is fine at the default 30 s up to a few million keys per
  node; raise `-repair-interval` for much larger nodes.
- **Startup reads the whole snapshot**, even with `-values disk`, to
  rebuild the key index. Expect roughly the time it takes to read the data
  directory sequentially.
- **Single-key GETs are slower than Postgres** in our benchmark
  (0.70–0.98x). The cost is Go's `net/http` request parsing. We are
  deliberately not replacing it with a hand-written HTTP parser, because a
  robust, well-tested HTTP stack is worth more in production than a
  microbenchmark win. For read-heavy workloads use `/v1/batch`, which is
  2.1–2.4x faster than Postgres.
- No point-in-time recovery; backups are logical exports.
