<p align="center"><img src="assets/banner.svg" alt="sql-practice-lab" width="100%"></p>

[![CI](https://github.com/oyedelemartins480-lab/sql-practice-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/oyedelemartins480-lab/sql-practice-lab/actions/workflows/ci.yml) ![16 exercises](https://img.shields.io/badge/16%20exercises-4ade80?style=flat&labelColor=0e131b) ![SQLite](https://img.shields.io/badge/SQLite-4ade80?style=flat&labelColor=0e131b) ![zero dependencies](https://img.shields.io/badge/zero%20dependencies-4ade80?style=flat&labelColor=0e131b) [![MIT](https://img.shields.io/badge/licence-MIT-8b98a9?style=flat)](LICENSE)

Reading about SQL feels like learning it, until you face an empty editor. Here you get a small shop, sixteen questions, and a checker that tells you *what's* wrong without giving the answer away.

You need Python 3.10 or newer and nothing else.

```bash
git clone https://github.com/oyedelemartins480-lab/sql-practice-lab && cd sql-practice-lab
python lab.py
```

```console
$ python lab.py
  1  Choose columns            SELECT
  2  Filter rows               WHERE
  3  Sort and stop             ORDER BY, LIMIT
  4  Missing values            IS NULL
  5  Count                     COUNT
  6  Group                     GROUP BY
  7  Filter groups             HAVING
  8  Join two tables           JOIN
  9  Do sums across tables     JOIN, SUM
 10  Keep the unmatched        LEFT JOIN
 11  Find what isn't there     NOT EXISTS
 12  A table with itself       self join
 13  By month                  dates
 14  Compare with the average  subquery
 15  Best of each group        window functions
 16  Running total             window functions
```

## How a round goes

```console
$ python lab.py show 2
2. Filter rows (WHERE)

Names of customers who live in Abuja.

$ python lab.py check 2 my.sql
Not yet. You have 0 row(s) and it should be 9.

$ python lab.py check 2 my.sql
Correct! Next: python lab.py show 3
```

Zero rows was the clue: in SQL, `'abuja'` and `'Abuja'` are different. Stuck? Add `--hint` to `show`. Really stuck? [`solutions.sql`](solutions.sql), but try first.

## The shop

```mermaid
erDiagram
  customers ||--o{ orders : places
  orders ||--|{ items : contains
  products ||--o{ items : "appears in"
  customers |o--o{ customers : refers
```

Look around with `python lab.py tables`, or try anything you like:

```console
$ python lab.py run "SELECT category, COUNT(*) AS products, MIN(price) AS cheapest FROM products GROUP BY category"
category  products  cheapest
--------  --------  --------
Kitchen   4         9500
Phone     4         2500
Study     3         1800
```

You can't break it. The database is rebuilt every time and is read only.

## Why the checker is hard to fool

Your query runs on **three different shops** with the same shape and different data. If the first shop has 4 cancelled orders and you write `SELECT 4`, the second shop gives you away.

It compares results, not text, so any correct query passes. Row order matters only when the question asks for it.

It also knows the mistakes everyone makes:

| You wrote | It says |
| --- | --- |
| `WHERE referred_by = NULL` | You have 0 rows |
| `COUNT(*)` with a `LEFT JOIN` | Right number of rows, but 8 of them differ |
| A join with no `ON` | Took too long, or far too many rows |
| Columns swapped | Right values, but the columns are in a different order |

## Add your own

One entry in [`exercises.json`](exercises.json) and one answer in `solutions.sql`. The tests check that every question has a working answer and that the answer really does change from shop to shop.

This uses SQLite. Nearly everything carries over to Postgres and MySQL; dates are the main difference, where `strftime('%Y-%m', placed)` becomes `to_char(placed, 'YYYY-MM')` in Postgres.

## Licence

MIT. See [LICENSE](LICENSE).

---

Built by [Martins Oyedele](https://wmars.live) in Lagos, Nigeria.
