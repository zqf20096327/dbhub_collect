# MediaRAG

Local-first news intelligence pipeline for collecting, cleaning, chunking,
embedding, clustering, summarizing, and ranking RSS-based media sources.

MediaRAG is designed for repeatable local research workflows: ingest articles
from configured sources, normalize their text, deduplicate overlapping coverage,
embed canonical chunks, cluster related stories, and produce briefing-ready
event summaries.

## Demo

https://github.com/user-attachments/assets/78283b30-a8ee-4e47-ab13-34eba51deff9

## Requirements

MediaRAG has been tested with Conda on Windows. Other Python environment
managers may work, but they are not currently part of the tested setup.

Install Python dependencies with Conda:

```powershell
conda env create -f environment.yml
conda activate mediarag
```

Machine-local secrets and executable paths belong in `.env`, copied from
`.env.example`. The `.env` file is ignored by Git and is loaded by the control
plane and PM2 config.

Proxies are optional. By default, MediaRAG runs without them. To use a private
proxy list, copy `global_utils/proxy_list.txt.example` to
`global_utils/proxy_list.txt` or set `MEDIARAG_PROXY_LIST_FILE` in `.env`.
`global_utils/proxy_list.txt` is ignored by Git.

The optional React dashboard in `control_plane/web_ui/` uses Node.js and npm.
See `control_plane/README.md` for full setup details. For a quick production
build:

```powershell
cd control_plane/web_ui
npm ci
npm run build
```

## Development Commands

Run one RSS ingestion pass:

```powershell
python -m media_rag ingest-once
```

For faster debugging, limit the number of RSS sources:

```powershell
python -m media_rag ingest-once --max-sources 1
```

Cloudflare-blocked sources are skipped by default during ingestion. Include them
only for debugging:

```powershell
python -m media_rag ingest-once --no-skip-cloudflare-blocks
```

Run pending article extraction:

```powershell
python -m media_rag extract-pending --max-articles 5
```

Run pending article parsing:

```powershell
python -m media_rag parse-pending --max-articles 5
```

Run pending article cleaning:

```powershell
python -m media_rag clean-pending --max-articles 5
```

Run pending article chunking:

```powershell
python -m media_rag chunk-pending --max-articles 5
```

Run pending chunk deduplication:

```powershell
python -m media_rag dedupe-pending
```

Run pending canonical chunk embeddings:

```powershell
python -m media_rag embed-pending --max-chunks 10
```

Run pending story clustering:

```powershell
python -m media_rag cluster-pending --max-chunks 100
```

Run pending event summarization:

```powershell
python -m media_rag summarize-pending --max-chunks 20
```

Run pending topic ranking:

```powershell
python -m media_rag rank-pending --max-chunks 20
```

Run one full serial bot cycle for debugging:

```powershell
python -m media_rag run-bot --bot-cycle-limit 1
```

Run one polling cycle for a single worker:

```powershell
python -m media_rag run-worker --worker-name extraction --worker-cycle-limit 1
```

Run the full parallel worker set with PM2:

```powershell
pm2 start ecosystem_MRAG.config.js
```

When using a Conda environment that is not the default `python` on `PATH`, set
`MEDIARAG_PYTHON_EXECUTABLE` in `.env` before starting PM2.

On some Windows setups, PM2 may launch worker processes in visible PowerShell
windows instead of fully in the background. The tested setup uses a Conda
environment Python executable for `MEDIARAG_PYTHON_EXECUTABLE`; venvs created
from Anaconda Python can behave differently because their launcher may delegate
back to the base Anaconda executable.

## Project Structure

`global_utils/` contains shared helpers: project constants, logging setup, proxy
utilities, storage helpers for JSON, pickle, and YAML, plus source-loading
helpers.

`media_rag/` contains the core news-processing pipeline: ingestion, extraction,
parsing, cleaning, chunking, deduplication, embeddings, clustering,
summarization, ranking, services, and package-local utilities.

`control_plane/` contains lightweight operational interfaces for monitoring and
controlling the pipeline through a FastAPI API and local React dashboard.

Automated regression tests live in `tests/automated/`.

Run the automated tests with:

```powershell
python -m pytest
```

## Pipeline

Current ingestion support loads RSS sources from `tech_websites.yaml`, checks
feeds for article links, and records newly discovered URLs in
`storage/db/articles.db`. Sources marked with `cloudflare_block: true` are
excluded from default ingestion and extraction flows.

Article extraction uses Newspaper4k to fetch full article text for pending RSS
URLs. Extracted article files are stored per article under
`storage/articles/<article_identity_hash>/`, with `raw.html` and `text.txt`
saved together for debugging and reprocessing.

Article parsing converts successful extractions into standardized Markdown in
the same per-article folder. Cleaning then removes obvious boilerplate and
duplicate paragraphs while preserving the article body.

Article chunking splits cleaned Markdown into embed-ready paragraph windows.
Chunks are stored in SQLite for downstream processing and written as
`chunks.jsonl` beside each article for inspection.

Chunk deduplication classifies chunks as canonical, exact duplicates, or SimHash
near duplicates. Embeddings target canonical chunks first while keeping
duplicate mappings for traceability.

Chunk embeddings use `BAAI/bge-large-en-v1.5` through SentenceTransformers.
SQLite stores embedding metadata and pipeline status; LanceDB stores vectors
under `storage/vector_db/`.

Story clustering groups embedded canonical chunks into story candidates using a
cosine-similarity graph. Event summarization then creates deterministic
extractive summaries with titles, key points, source URLs, and evidence chunk
keys.

Topic ranking scores event summaries for briefing priority using transparent
components such as freshness, article count, source diversity, cluster size,
cluster confidence, and summary richness.

The target flow is:

```text
Sources
↓
Ingestion
↓
Raw Articles
↓
Parsing
↓
Cleaning
↓
Chunking
↓
Deduplication
↓
Embeddings
↓
Story Clustering
↓
Event Summarization
↓
Topic Ranking
↓
Briefings and reports
```

## License and Status

MediaRAG is released under the GNU General Public License v3.0. See
[`LICENSE`](LICENSE) for the full license text.

This repository is shared primarily for educational and reference purposes. It
reflects a personal research workflow and is not currently maintained as a
production product, so bug fixes, support, and feature requests may be limited.
