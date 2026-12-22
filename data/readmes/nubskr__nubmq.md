![nubmq logo](./assets/nubmq.svg)

# nubmq

An in-memory key-value store written in Go, with key expiry and built-in pub/sub. It resizes itself as the number of keys grows or shrinks.

![Architecture](./assets/nubmq_new_.png)

## Running it

Start the server (listens on `:8080`):

```bash
make build
```

In another terminal, start the client:

```bash
cd client
go run main.go
```

Or run the benchmark against the running server:

```bash
make test
```

## Commands

```plaintext
SET <key> <value>
SET <key> <value> EX <seconds>
GET <key>
SUBSCRIBE <key>
```

`SUBSCRIBE <key>` sends you every new value set for that key. Subscribe to `~Ex` to hear about key expiries.

If you're writing your own client: the server expects `EX` as an absolute unix timestamp. The bundled client converts from seconds for you.

## How it works

**Sharding and resizing.** Keys are hashed across shards, each a small custom hashtable with per-bucket locks. The store starts with 128 shards, doubles when it averages two keys per shard, and halves when it's mostly empty. To resize, it allocates a second store and migrates the keys over in the background. Reads check both stores, so they keep working during a migration, while new writes wait for it to finish.

**Expiry.** Expired keys stop being served right away. Their memory is freed at the next resize, when they're skipped during migration. A scheduler keeps keys sorted by expiry time and sleeps until the next one is due, then notifies `~Ex` subscribers.

**Connections.** Each connection has its own writer goroutine, with separate queues for command replies and notifications.

## Benchmarks

![Benchmarks](./assets/bench_285h.png)

16-core Core Ultra 9 285H, 100 concurrent clients, 1,000,000 unique keys, 75 seconds of writes followed by 75 seconds of reads.

| | Reads | Writes |
|---|---|---|
| Average throughput | 1,003,175 ops/sec | 662,489 ops/sec |
| Peak throughput | 1,131,772 ops/sec | 691,156 ops/sec |
| Average latency | 100 µs | 151 µs |

To run a benchmark yourself:

```bash
go build -o server . && ./server
make test # in another terminal
```

## Status

nubmq is a work in progress. There are still some data races and unhandled errors, and it only runs on a single node.

Bug reports and PRs are welcome.
