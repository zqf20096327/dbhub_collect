# Second Look

[![tests](https://github.com/yaren-atici/second-look/actions/workflows/tests.yml/badge.svg)](https://github.com/yaren-atici/second-look/actions/workflows/tests.yml)

**AI writes SQL in seconds. When it gets it wrong, you don't see an error, you see a number that looks fine.**

Second Look catches most of these mistakes before the number ends up in your report.

<img src="docs/demo.gif" alt="A query about Slovakian gas stations forgets the country. It is caught in 2.6 seconds, then the right answer, 35.7% and not 25%, is shown next to it. The same check runs in the terminal and as an MCP server">

| Results | |
|---|---|
| Wrong queries it caught, 300 benchmark queries | **94%** (137 of 146) |
| Wrong queries it caught, written by a strong 2026 model | **65%** (58 of 89, first look only) |
| Right when it says a query is fine | **93%** |
| GPT-4 answers that were right | **63%** without it, **94%** when three other models agree |
| Time for the first look | about **3 seconds** on my laptop |
| Price | free, it runs on your own computer |

Strong models make fewer mistakes, and the ones that are left are harder to catch. The tool is also careful, so in the 300 queries it stopped at about one in four right ones. You can [repeat both tests](benchmark/README.md) from the saved answers, without a graphics card.

You can also [try some examples](https://yaren-atici.github.io/second-look/) in the browser, without installing anything.

## How it works

You give it your question and the query you already have. First it checks the query against the real data, and a small model on your computer reads it once. If something looks wrong, it tells you what. If not, a model writes its own query for the same question without seeing yours, and Second Look compares the two results. If they don't match, it shows both and asks which one you meant.

## Architecture

It is a RAG pipeline with two model roles, a judge and a writer, and plain Python checks around them. Both roles run on a local model through Ollama.

```mermaid
flowchart TD
    Q["Question and SQL"] --> C["Data checks on the real database"]
    C -->|problem found| W["Warning with the reason"]
    C -->|nothing found| J["Judge: a model reads the query"]
    J -->|does not fit| W
    J -->|fits| G["Writer: a model writes its own query"]
    G --> X["Run both read only, compare the results"]
    X -->|same| A["They agree"]
    X -->|different| K["Show both and ask"]

    subgraph RAG["Retrieval (RAG)"]
        S[("Schema, values, dbt notes, glossary")] --> R["Search: BM25, optional embeddings"]
    end
    M[("Answers you confirmed before")] --> G
    R --> J
    R --> G
```

| Part | How it works | Code |
|---|---|---|
| Retrieval | BM25 over tables, columns and notes, a lookup of words from the question in the data, and embeddings if you want them | `search.py`, `notes.py` |
| Memory | answers you confirmed before are added to the prompt for similar questions | `memory.py` |
| Judge and writer | prompts, one retry when the query fails, votes when there is more than one model | `review.py`, `model.py` |
| Data checks | 24 rules on the parsed query, tested by running small changes of it | `checks.py` |
| Comparison | compares the results and not the SQL text, then explains the difference | `compare.py`, `explain.py` |
| Ways to use it | browser page, terminal, MCP server | `web.py`, `cli.py`, `server.py` |

The writer never sees your query, so it can not copy its mistake.

## How to run it

You need [Python](https://www.python.org/downloads/) 3.11 or newer and [Ollama](https://ollama.com), both free. Get the model once:

```
ollama pull hf.co/mradermacher/flash-sqlite-4b-GGUF:Q4_K_M
```

**Windows:** download this repo (Code, then Download ZIP), unzip it and double click `start.bat`. The first start installs what it needs, then the page opens in your browser. Pick a file, write your question, paste the query.

**Mac and Linux:** I only tried the program on Windows and Linux, but it should also work on a Mac.

```
git clone https://github.com/yaren-atici/second-look.git
cd second-look
python3 -m venv .venv
.venv/bin/pip install -e .
.venv/bin/second-look-web
```

**From the terminal.** The commands below are for Mac and Linux, on Windows write `.venv\Scripts\` instead of `.venv/bin/`.

```
.venv/bin/second-look shop.db "How many customers live in Gdynia?" --sql "SELECT count(*) FROM customers"
```

**PostgreSQL** needs one more package and another model. Use an account that can only read.

```
ollama pull qwen2.5-coder:7b
.venv/bin/pip install -e ".[postgres]"
.venv/bin/second-look-web postgresql://reader@localhost/shop
```

**In Cursor and other MCP programs:** run `.venv/bin/pip install -e ".[mcp]"` and add this to the MCP settings, with your own full paths. On Windows the program is `second-look-mcp.exe` in `.venv\Scripts`, and every `\` in the paths has to be written twice.

```json
{
  "mcpServers": {
    "second-look": {
      "command": "/full/path/second-look/.venv/bin/second-look-mcp",
      "args": ["/full/path/shop.db"]
    }
  }
}
```

## What it checks

- **Filters:** a value that is never in the data ("Gdynya"), a year or code from the question that the query does not use, AND and OR mixed without brackets.
- **Counting:** joins that count the same row twice, rows counted when the question asks about people, whole number division.
- **Lists:** ties cut off by LIMIT, missing values sorted first, no sorting when the question asks for an order.
- **Types:** numbers and dates saved as text, where 99 is bigger than 227.
- **Empty answers:** no rows, only empty values, or a zero that nobody expected.

When it finds something, it says what and where, for example "city is never 'gdynia' in the data. It is written 'Gdynia'." If a check could not finish in time, it says that too.

## What else it can do

- Reads SQLite, CSV and Excel files and PostgreSQL. Numbers like $4,000 and dates like 31/12/2024 are cleaned up, and the page lists every change. A date that can mean two days, like 03/04/2024, stays as it is.
- Uses your dbt yml files or a markdown glossary, so it knows what a column means.
- Remembers which answer you picked and uses it for similar questions.
- Asks up to three models when the number matters, and shows which answer is most likely right.

## Does it help

I tested it on questions from the BIRD benchmark, which has 11 real databases. The queries below were written by GPT-4 and published by other researchers. None of these questions were used to write the checks that were there at that time.

| 846 GPT-4 queries | Right, when the tool lets it pass | Stops to ask |
|---|---|---|
| No check | 62.6% | 0% |
| Second model | 78.3% | 34% |
| Second model and data checks | 87.5% | 43% |
| Three other models and data checks | 93.7% | 57% |

So an answer that passes with three other models was right 94% of the time, up from 63% without any check. That is the careful mode, and you choose how many models look at a query. When all three agree with each other but not with you, the first answer was right in only 19% of the cases, so the tool says that yours is probably wrong.

I repeated the test with a newer system, RSL-SQL with GPT-4o, on 496 questions where [other researchers corrected the answers](https://github.com/uiuc-kang-lab/text_to_sql_benchmarks). 31.2% of its queries were wrong. After a second system and the data checks 6.7% got through, and with three systems 2.0%. I looked at the mistakes in this set to write some of the newer checks, so these two numbers are a bit optimistic.

The next test asks the tool itself. In [NL2SQL-BUGs](https://github.com/HKUSTDial/NL2SQL-Bugs-Benchmark) people marked queries as right or wrong. I picked 300 of them at random that the models on my laptop had never seen. With one model 84.7% of the decisions were right. It noticed 137 of the 146 wrong queries, and it also stopped at 37 of the 154 right ones. When it said a query was fine, it was right 93% of the time. After this test I changed one rule, and with the same saved answers it is now 86.0% and 33 of the right ones. The paper reports 76.8% for GPT-4o, but on the whole set, so the two numbers are not from the same questions.

Newer models make fewer mistakes, and the mistakes are harder to see. I took the [published answers](https://github.com/ashishsinha1602/schemagate) of one of the strongest models of 2026 to the same 496 corrected questions. 89 of them were wrong. The data checks alone, without any model, noticed 37 of these and stopped at 7 of the 407 right ones. I wrote two of the checks after reading some of its mistakes, before that it was 34. The whole first look, with the small model reading the query too, noticed 58 of the 89 and stopped at 41 of the 407 right ones.

The page answers in two steps. The first look runs the data checks and lets the model read the query once, which takes about 3 seconds. If it finds a problem, the answer is ready, because on 800 queries the second step never changed that. Otherwise a second query is written and compared. This way it takes about 10 seconds on average instead of 21, with the same decisions. In the terminal `--quick` stops after the first look. That is 84% right on the same queries instead of 86%, but it lets twice as many wrong queries through.

For reading files I used 2,108 tables from Wikipedia. The first version read some cells wrong in 270 of them, now it is 2. I also saved the same tables in old Windows encodings, and 98% of them come back without a wrong letter.

Then I took 200 questions that people asked about these tables, with files I had not opened before. The second model alone answered 111 of them right, and 122 after it got one chance to fix its query. I fixed the problems I saw there, and now it is about 130, but that number is not a clean test any more. With the fixed version the first look noticed 54 of the 75 wrong queries it was given and stopped at 21 of the 125 right ones.

Questions do not have to be in English. [TURSpider](https://github.com/alibugra/TURSpider) has Turkish questions, tables and column names. In the bigger databases the word search found all the needed tables for 73% of the questions, because Turkish words change their endings, and now it finds them for 93%. On 120 of these questions the second model was right in 88. I also ran the checks on 9,599 queries from that set, which were written by people. Among the warnings were real mistakes, like a year that is different from the question and salaries counted five times.

Finding the right columns also helps the second model itself. On 150 questions, a 7B model on my laptop went from 47% right with only the table names to 55% right with the search results added.

Search by meaning, with an embedding model, can be added with `--embed`. On 498 questions the search then found all the needed columns for 75% of the questions instead of 73%. It made no difference when the question already explained its terms.

While testing the double counting check I also found questions where the benchmark's own answer counts the same patient many times.

## Limits

- Models can make the same mistake. With one extra model about one in eight answers that pass is still wrong, with three about one in sixteen.
- It also stops at some right queries. That is fine for a number that goes into a report, but it can be too much for a quick look.
- The order of the rows is only compared when the question asks for an order, and only the first sorting column.
- On big or slow databases some data checks can run out of time. Then you see which ones, and the answer is never called fine.
- An answer of zero always gets a warning, even when zero is right.
- The table above was measured on SQLite. On PostgreSQL I ran a smaller test with the same databases and five older models. With three other models, 90 to 94% of the answers that passed were right.
- The benchmark queries come from older models, so the numbers will be different for newer ones.

## Safety

The database is opened read only, and anything that is not a SELECT is refused. Queries are stopped after 10 seconds. PostgreSQL superusers are refused, a password is never accepted inside the address, and system tables stay closed.

The browser page answers only to this computer and needs a key that changes every time it starts. A file you pick there is copied to a temporary folder, and the copy is deleted when you stop the program with Ctrl+C. If you just close the window, the copy can stay, and it is deleted at a start after three days.

The model has to run on the same computer, so the data does not leave it and there is nothing to pay for. The only thing saved is your own choices, in a small file in your home folder.

The MCP server needs more care, because the program that calls it usually sends what it gets to its own model online. So it leaves out the rows, and it hides values that were not already in the question or the query. Table and column names are still visible. If you want to share the rows too, set `SECOND_LOOK_SHOW_ROWS` to 1.

## Data

Benchmark questions and databases: [BIRD](https://bird-bench.github.io/), CC BY-SA 4.0. The examples in `docs` come from it. The Wikipedia tables are from [WikiTableQuestions](https://github.com/ppasupat/WikiTableQuestions), CC BY-SA 4.0.
