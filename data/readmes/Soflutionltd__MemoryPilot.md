<p align="center">
  <a href="https://github.com/Soflutionltd/MemoryPilot">
    <img src="https://raw.githubusercontent.com/Soflutionltd/MemoryPilot/main/static/banner.png" alt="MemoryPilot — The fastest local memory layer for AI agents" width="100%"/>
  </a>
</p>

<p align="center">
  <strong>The most advanced MCP memory server. Period.</strong><br><br>
  <sub>Hybrid search (BM25 + jina-embeddings-v5 RRF + cross-encoder rerank) · 100+ languages · Temporal Knowledge Graph · Query-aware ranking · Corpus origin detection · Agent/persona disambiguation · Topic tunnels · AAAK compression (5-10x token savings) · GraphRAG · Chunked RAG · Auto-Compaction · Auto-Classification · Memory Capsules · HTTP API · Signed automatic updates · Single binary · Zero API calls</sub>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/v4.12-latest-green" alt="v4.12"/>
  <img src="https://img.shields.io/badge/language-Rust-orange" alt="Rust"/>
  <img src="https://img.shields.io/badge/search-Hybrid_RRF_+_cross--encoder-blueviolet" alt="Hybrid RRF + cross-encoder"/>
  <img src="https://img.shields.io/badge/embeddings-jina--embeddings--v5--nano_(768--dim,_int8)-blue" alt="jina-embeddings-v5-text-nano-retrieval"/>
  <img src="https://img.shields.io/badge/rerank-multilingual--reranker--small-9cf" alt="multilingual-reranker-small"/>
  <img src="https://img.shields.io/badge/tokens-5--10x_compression-brightgreen" alt="5-10x token savings"/>
  <img src="https://img.shields.io/badge/license-Source_Available-orange" alt="Source Available"/>
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/Soflutionltd/MemoryPilot/main/static/demo.svg" alt="MemoryPilot demo — instant recall in 28 ms" width="880"/>
</p>

---

## Why

AI coding assistants forget everything between sessions. MemoryPilot gives them persistent, searchable memory with project awareness, semantic understanding, and automatic knowledge organization. Built-in AAAK compression and memory capsules reduce token consumption by 5-10x when loading context. Every memory is auto-classified with the right importance, kind, and TTL on insert. The database compacts itself automatically — zero maintenance.

<table align="center" width="100%">
  <tr>
    <td align="center" width="50%" valign="top">
      <br/>
      <img src="https://raw.githubusercontent.com/Soflutionltd/MemoryPilot/main/static/icon-install.svg" alt="Install MemoryPilot" width="120" height="120"/>
      <h3>Install MemoryPilot</h3>
      <p>One-liner install for Cursor, Claude Desktop, VS Code, Windsurf, Claude Code, Codex and ChatGPT. Single Rust binary, zero runtime dependencies.</p>
      <p><a href="#install"><b>Install the latest release →</b></a></p>
    </td>
    <td align="center" width="50%" valign="top">
      <br/>
      <img src="https://raw.githubusercontent.com/Soflutionltd/MemoryPilot/main/static/icon-docs.svg" alt="How MemoryPilot works" width="120" height="120"/>
      <h3>How it works</h3>
      <p>The 9 pillars — hybrid search, temporal knowledge graph, GraphRAG, AAAK compression, auto-classification, self-healing — explained end to end.</p>
      <p><a href="#the-9-pillars"><b>Read the architecture →</b></a></p>
    </td>
  </tr>
</table>

## Benchmarks

### LongMemEval-S (ICLR 2025) — Academic Standard

<p align="center">
  <img src="https://raw.githubusercontent.com/Soflutionltd/MemoryPilot/main/static/benchmark_chart.png" alt="MemoryPilot vs Mem0, Zep, MemPalace, mcp-memory-service on LongMemEval-S" width="820"/>
</p>

Evaluated on the 470 answerable questions of [LongMemEval-S](https://arxiv.org/abs/2410.10813) (ICLR 2025; the 30 abstention questions are left out, as the official retrieval protocol does). Turn-level index, ~50 sessions per haystack.

**What the score measures.** `R@5` here is session-level `recall_any@5`: a question counts as a hit when at least one of the top 5 retrieved turns belongs to one of its gold sessions. It is a retrieval metric, not answer accuracy, and a questi

[...截断...]

on that needs several sessions counts as a hit as soon as one of them is found (300 of the 470 questions have more than one gold session). For scale: a plain BM25 over turns, with no embeddings, scores about 93% on the same metric and 74% on `recall_all@5`. These figures were measured with v4.2 (multilingual-e5-small); the current default model has only been measured on a 100-question slice (see v4.6 below).

#### Retrieval scores (same metric family, setups differ)

| System | R@5 (recall_any, session level) | Notes | Source |
|--------|--------------------------------:|-------|--------|
| **MemoryPilot v4.2 (adaptive rerank)** | **99.1%** | 470 questions, ~900 ms/query on an M-series Mac | This repo, `--benchmark-longmemeval` |
| **MemoryPilot v4.2 (rerank off)** | **98.7%** | 470 questions, ~28 ms/query with `MEMORYPILOT_CROSS_RERANK=off` | This repo, `--benchmark-longmemeval` |
| MemPalace v3.12.0 (hybrid) | 98.4% | 450 held-out questions after tuning on 50; 96.6% raw on 500 | [MemPalace README](https://github.com/MemPalace/mempalace), read 2026-11-16 |
| ICM v0.11.5 | 97.4% | 500 questions (487 hits), no LLM, one memory per session | [rtk-ai/icm README](https://github.com/rtk-ai/icm), read 2026-11-16 |
| agentmemory v0.9 | 95.2% | 500 questions (abstention included), all-MiniLM | [github.com/rohitg00/agentmemory](https://github.com/rohitg00/agentmemory) `benchmark/LONGMEMEVAL.md` |
| mcp-memory-service v10.34.0 | 80.4% | labelled R@5; hit definition not stated | [v10.34.0 release notes](https://github.com/doobidoo/mcp-memory-service/releases/tag/v10.34.0) |

#### Answer accuracy (a different metric: an LLM reads the retrieved context and a judge grades the answer)

| System | QA accuracy | Context per question | Setup | Source |
|--------|------------:|---------------------:|-------|--------|
| Recallium (closed) | 98.4% | 12,600 tokens | Claude Opus 5.5 in an agentic harness, gpt-4o judge, whole sessions as the retrieval unit | [recallium.ai/benchmarks](https://recallium.ai/benchmarks), read 2026-11-17 |
| **MemoryPilot** | **97.2% (486/500)** | **6,047 tokens** | Claude Opus 5.5 as reader, gpt-4o-2024-08-06 judge, one search per question, no LLM call at write time | This repo, [`benchmarks/results/longmemeval-s`](benchmarks/results/longmemeval-s) |
| Maximem Synap | 95.6% | 7,400 tokens | Gemini 3.8 Flash as reader, gpt-4o judge | [maximem.ai/evals](https://www.maximem.ai/evals), read 2026-11-17 |
| Mastra (observational memory) | 94.87% | not published | see source | [mastra.ai research](https://mastra.ai/research/observational-memory), read 2026-11-17 |
| Hindsight | 94.6% | not published | see source | [vectorize-io/hindsight-benchmarks](https://github.com/vectorize-io/hindsight-benchmarks/blob/main/README.md), read 2026-11-17 |
| Mem0 (managed platform) | 94.4% (472/500) | not published | Mem0's own suite, top-200 retrieval; reader and judge not stated on the page | [mem0ai/memory-benchmarks](https://github.com/mem0ai/memory-benchmarks), read 2026-11-16 |
| Zep (cloud, 2026) | 90.2% (451/500) | 4,408 tokens (median) | gpt-5.4 as reader and as judge | [getzep.com research](https://www.getzep.com/research/memory-benchmarks/), read 2026-11-16 |
| Zep / Graphiti (2025 paper) | 63.8% / 71.2% | not published | gpt-4o-mini / gpt-4o as reader, GPT-4o judge | [arXiv 2501.13956](https://arxiv.org/abs/2501.13956), Table 2 |
| Supermemory | 85.2% / 84.6% | not published | gemini-3-pro / gpt-5 as reader, LongMemEval-S, 500 questions | [supermemory.ai research](https://supermemory.ai/research/longmembench/), read 2026-11-16 |

**MemoryPilot's end-to-end run (2026-11-18, compact search as released in v4.14.0).** All 500 questions, abstention included. MemoryPilot indexes each haystack turn by turn with no LLM call, answers one `search_memory` per question, and the 50 turns it returns go to the reader in the official LongMemEval prompt (`run_generation.py`, chain of thought on). The official judge prompts (`evaluate_qa.py`) grade t