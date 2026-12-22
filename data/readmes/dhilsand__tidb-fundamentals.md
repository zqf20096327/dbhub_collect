# TiDB fundamentals

[![Test](https://github.com/dhilsand/tidb-fundamentals/actions/workflows/test.yml/badge.svg)](https://github.com/dhilsand/tidb-fundamentals/actions/workflows/test.yml)

Browse the [online guide](https://dhilsand.github.io/tidb-fundamentals/) (published via GitHub Pages once the repository is public) or open [index.html](index.html) directly in a browser. The 22 lessons use a bank's accounts to explain how TiDB 8.5 stores data, coordinates transactions and runs queries. The examples run locally without a database, build step or package installation. Only links to external documentation need a network.

To share an offline copy, keep `index.html` and the `images/` folder together. Lesson links use the URL fragment, so a reader can append `#lesson=isolation` or a complete saved exercise fragment to their own copy.

## Lessons

- **How TiDB works (1–3):** Why TiDB?, Architecture and Raft, Write hotspots
- **Transactions (4–8):** Atomic transfers, Distributed time, MVCC and snapshots, Isolation levels, Transaction modes
- **Correctness (9–13):** Pessimistic locking, Write skew, Missing rows and gaps, Distributed commit, Failures and retries
- **Query performance (14–17):** Index design, Execution plans, Resource control, Troubleshooting
- **Analytics (18):** TiFlash for reports
- **Further examples (19–21):** Report cursors, Conditional updates, Deadlocks
- **Moving from MySQL (22):** Compatibility checks

## Using the guide

- **Architecture and Raft:** Look up account 42, then take one store offline and compare that with losing two stores.
- **Distributed time:** At **Read ID 125**, switch between **Separate reads** and **Shared snapshot**. The same transfer produces a total of 160 or 140 depending on which balances the reader combines.
- **Isolation levels:** Predict B's second read, then change the isolation level to replay the same statements. In **Pessimistic locking**, compare an ordinary read with `SELECT FOR UPDATE`.

**Find** searches explanations. **Sample data** shows the three accounts and their schema. Select a dotted term for its definition, or a diagram to see the full-size image.

## Maintaining the tutorial

The lesson data, styles and browser logic live in `index.html`. Keep lesson IDs stable for saved links. [Diagram prompts](diagram-prompts.md) contains the image briefs, placement notes and checks for the examples.

Run the transaction model tests from this directory with Node.js 18 or newer:

```sh
node --test tests/*.test.mjs
```

## Contributing

Corrections and improvements are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to report a problem or send a change, [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) for community guidelines, and [SECURITY.md](SECURITY.md) for reporting a vulnerability.

## License

[MIT](LICENSE). The license covers the code, lesson text and images in this repository.

## Disclaimer

This is an independent educational project. It is not affiliated with, endorsed by or sponsored by PingCAP. TiDB, TiKV, TiFlash and PD are names of PingCAP's products and are used here only to identify them. For authoritative behavior, see the [TiDB documentation](https://docs.pingcap.com/tidb/v8.5/).
