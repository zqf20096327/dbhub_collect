# wedge

A small query engine for joins whose relations form a cycle, such as finding triangles and cliques in a
graph. It is written in C++20, has no runtime dependencies, and uses a worst-case optimal join.

```console
$ wedge --explain --load E=facebook-artist.txt 'Q(*) :- E(a,b), E(b,c), E(a,c).'
query        cyclic
size bound   7.41e+08
multiway     b -> c -> a  (estimate 0.177 s)
hash         (a,b) -> (b,c) -> (a,c)  (estimate 0.674 s)
executed     multiway
work         23388633
prepare      0.052231 s
join         0.073180 s
2273700
```

## Why

Databases usually join two relations at a time. For a triangle query over N edges that means first listing
every path of length two, and there can be N² of them, although there are never more than N^1.5 triangles.
On graphs with hubs the gap is real: most of the time goes into partial results that lead nowhere. Those
paths are called wedges.

A worst-case optimal join binds one variable at a time and intersects the values that all relations allow. It
never does more work than the largest possible result justifies, up to a logarithmic factor.

## Results

Median of 3 runs in milliseconds, 2 threads.

| Graph | Pattern | Matches | wedge | wedge, no split | DuckDB | Kùzu |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| facebook-artist | triangle | 2,273,700 | 109 | 110 | 1,463 | 1,277 |
| facebook-artist | 4-clique | 4,470,184 | 396 | 401 | timed out | 6,663 |
| facebook-artist | diamond | 20,203,506 | 310 | 290 | 4,595 | 10,034 |
| facebook-artist | 4-cycle | 137,217,890 | 2,525 | 4,029 | 5,285 | timed out |
| facebook-artist | 3-path | 1,555,986,720 | 41.2 | 358 | 2,822 | 1,757 |
| facebook-artist | lookup | 307 | 10.9 | 10.4 | 3.1 | 4.3 |
| github | triangle | 523,810 | 36.1 | 35.8 | 1,158 | 409 |
| github | 4-clique | 691,245 | 109 | 114 | timed out | 1,637 |
| github | diamond | 5,919,886 | 104 | 92.8 | 6,605 | out of memory |
| github | 4-cycle | 19,744,677 | 1,262 | 1,247 | 7,930 | 15,401 |
| github | 3-path | 711,025,942 | 11.8 | 241 | 1,248 | 1,111 |
| github | lookup | 1,783 | 3.4 | 3.9 | 2.0 | 2.2 |
| deezer-hr | triangle | 664,332 | 50.2 | 53.2 | 251 | 432 |
| deezer-hr | 4-clique | 633,995 | 102 | 103 | 7,068 | 1,361 |
| deezer-hr | diamond | 1,509,525 | 79.3 | 90.2 | 703 | 1,410 |
| deezer-hr | 4-cycle | 3,732,577 | 533 | 327 | 595 | 2,918 |
| deezer-hr | 3-path | 57,478,954 | 29.9 | 65.1 | 197 | 362 |
| deezer-hr | lookup | 35 | 5.6 | 6.5 | 2.4 | 2.7 |
| wiki-squirrel | triangle | 9,595,609 | 31.3 | 30.6 | 345 | 335 |
| wiki-squirrel | 4-clique | 414,477,742 | 1,864 | 1,900 | timed out | out of memory |
| wiki-squirrel | diamond | 611,425,604 | 982 | 852 | 6,030 | 4,867 |
| wiki-squirrel | 4-cycle | 1,051,524,484 | 1,599 | 2,318 | 9,553 | 28,499 |
| wiki-squirrel | 3-path | 1,667,058,505 | 7.2 | 134 | 2,736 | 838 |
| wiki-squirrel | lookup | 1,535 | 2.1 | 1.7 | 2.1 | 2.2 |

The hub graph has one vertex with an edge to and from every other, and no triangles. Each doubling of the
input quadruples the time of a two-way join and doubles wedge's. One thread, milliseconds:

| Edges | wedge | wedge work | DuckDB | Kùzu |
| ---: | ---: | ---: | ---: | ---: |
| 2,000 | 0.1 | 5,001 | 36.3 | 3.2 |
| 4,000 | 0.2 | 10,001 | 38.0 | 4.2 |
| 8,000 | 0.4 | 20,001 | 251 | 7.1 |
| 16,000 | 0.8 | 40,001 | 995 | 15.3 |
| 32,000 | 1.5 | 80,001 | 3,986 | 648 |
| 64,000 | 3.3 | 160,001 | 16,707 | 3,502 |

**Setup.** Virtual machine with 2 vCPUs (Intel Xeon, 2.10 GHz) and 7 GB of memory, Linux, GCC 13.3, DuckDB
2.0.1, Kùzu 0.11.3. DuckDB and Kùzu were limited to 3 GB each and 30 s per run. Raw timings for one and two
threads are in [bench/results](bench/results).

**What is counted.** wedge and DuckDB times include building all sorted or hashed structures from in-memory
tables. Kùzu builds its adjacency index while loading, so its times exclude that. wedge converts input values
to dense codes while loading, which is also excluded; the inputs were already small integers.

**How to read it.**

- DuckDB is a general SQL database and is not designed for this. Kùzu is the closer comparison, since it
  also has multiway joins, but its development has stopped.
- *no split* turns off the shortcut of counting independent parts separately. That column shows the join
  algorithm on its own. The shortcut is what makes the 3-path rows so fast, and paths are not cyclic.
- **DuckDB is faster on `lookup`**, by up to 3.5 times. It only touches the matching rows, while wedge indexes
  whole relations before every query.
- On the `deezer-hr` 4-cycle the shortcut picks a worse order and is 1.6 times *slower* than without it. The
  planner's estimates assume uniform data.
- Two vCPUs say little about scaling. Going from one thread to two gave 1.5 to 2.2 times on triangles, cliques
  and diamonds. Nothing larger has been measured.

## How it works

```mermaid
flowchart LR
  T[Query text] --> P[Parser]
  F[Text files] --> D[Dictionary-encoded tables]
  P --> L[Planner]
  D --> L
  L -->|cyclic or skewed| M[Multiway join over sorted tries]
  L -->|very selective| H[Hash join pipeline]
  H -->|work limit reached| M
  M --> R[Count or rows]
  H --> R
```

- **Storage.** Values become dense 32-bit codes. Each relation needed by the multiway join is radix sorted into
  a trie of flat arrays, one level per column.
- **Join.** For each variable, sorted candidate lists are intersected, shortest first. Similar lengths use SSE4.1
  or NEON; very different lengths use galloping search.
- **Planning.** A small linear program computes the AGM bound on the result size, and dynamic programming picks
  the variable order.
- **Fallback.** A hash plan that looks cheaper runs with a work limit, so a bad estimate has a bounded cost.
- **Skew.** Work on hub vertices is split between threads at the second variable.

| Step | Cost for N input rows |
| --- | --- |
| Build a trie | O(N) for a fixed number of columns |
| Multiway join | O(AGM bound · log N) for a fixed query |
| Hash pipeline | proportional to its intermediate results, up to N² for a triangle |
| Choose a variable order | at most 3^v subproblems for v variables, v ≤ 12 |

[docs/DESIGN.md](docs/DESIGN.md) covers the reasoning, the alternatives and the testing in detail.

## Build and use

You need CMake 3.24 and a C++20 compiler. Every push is tested on x86-64 Linux with GCC 13 and Clang 18, on ARM64
Linux, and on macOS with Apple silicon.

```sh
cmake -S . -B build
cmake --build build --parallel
ctest --test-dir build --output-on-failure
```

A relation is a text file of integers separated by spaces, tabs or commas, one row per line.

```sh
# 4-cliques, using every hardware thread
build/wedge --load E=edges.txt 'Q(*) :- E(a,b), E(a,c), E(a,d), E(b,c), E(b,d), E(c,d).'

# rows instead of a count, two relations, a constant and a comparison
build/wedge --load E=edges.txt --load Likes=likes.csv --rows \
  'Q(a,b) :- E(a,b), Likes(a,7), Likes(b,7), a < b.'
```

As in SQL, duplicate rows count. From C++, link the `wedge` target and call `wedge::run` in
[engine.h](src/wedge/engine.h).

## Reproduce the benchmark

```sh
python3 -m pip install -r bench/requirements.txt
python3 bench/prepare_data.py          # downloads four public graphs at pinned commits
python3 bench/run.py --output bench/results/my-machine.json --repeats 3 --timeout 30
python3 bench/table.py bench/results/my-machine.json
```

The graphs come from the [GEMSEC](https://github.com/benedekrozemberczki/GEMSEC) and
[MUSAE](https://github.com/benedekrozemberczki/MUSAE) datasets by Benedek Rozemberczki and co-authors. They are
downloaded and not included here. The script stops if any two systems return different counts.

## Limitations

- Integers only, and `x < y` between variables is the only comparison. There is no SQL, aggregation other than
  counting, or `OR`.
- At most 12 variables and 24 relations per query.
- Everything is in memory. Indexes are rebuilt for every query and never cached.
- `--rows` holds the full result in memory, and there is no query time limit.
- The planner knows only row counts and distinct counts, so it can choose poor orders on skewed data.
- The speed of the NEON code has not been measured. It passes the test suite on ARM64 Linux and Apple silicon.

## Next

1. Run as a DuckDB extension that takes over the cyclic part of a SQL query.
2. Use degree statistics in the planner, starting with the 4-cycle regression above.
3. Build tries lazily, so selective queries stop paying for rows they never visit.

## License

[MIT](LICENSE)
