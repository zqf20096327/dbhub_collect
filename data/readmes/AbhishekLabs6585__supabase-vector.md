<h1 align="center">Supabase Vector - Vector Search Toolkit for Windows 10/11</h1>

<p align="center"><img src="https://img.shields.io/badge/Status-Active-3fb950?style=flat&labelColor=24292e" alt="Status Active">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Windows-10%20%7C%2011-0a65c2?style=flat&logo=windows&logoColor=white&labelColor=24292e" alt="Windows 10 | 11">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Type-Reference-6366f1?style=flat&labelColor=24292e" alt="Type Reference">&nbsp;&nbsp;<img src="https://img.shields.io/badge/License-MIT-4c9a2a?style=flat&labelColor=24292e" alt="License MIT">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Version-2026-4c9a2a?style=flat&labelColor=24292e" alt="Version 2026"></p>

<p align="center"><i>Supabase Vector, pgvector indexing, metadata filters, hybrid search, Windows AI apps</i></p>

<p align="center"><img src="./assets/cover.png" alt="Supabase Vector on Windows, reference page banner" width="100%"></p>

<h2 align="center">⬇️ Install on Windows 10/11</h2>
​
<p align="center">
  <a href="https://abhisheklabs6585.github.io/supabase-vector/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/Click-dark.svg">
      <img src="./assets/Click-light.svg" alt="Open reference page" width="300">
    </picture>
  </a>
</p>

## The user

A backend engineer building retrieval features for a document Q&A product, using Supabase Vector for about two years. Most days involve embedding pipelines, similarity queries against Postgres, and tuning result quality for a small support team.

## Opening question

> Q: What does a normal day with Supabase Vector actually look like?

Most mornings start with a batch of documents going through the embedding pipeline. The part I touch constantly is the `match_documents` RPC, where the similarity query, metadata filter, and row limit live together. Tuning the match threshold there is usually the first thing I do when answers feel vague.

## On the workflow

> Q: How do you start a new project with it?

I create the `vector` extension, then define tables with an `embedding vector(1536)` column and a few metadata columns. The SQL editor in Supabase is where I iterate on the schema first. My rule: pick the embedding dimension before writing migration one, because changing it later means re-embedding everything.

> Q: What happens in the middle of a working session?

When recall feels off, I open the SQL editor and run explain analyze on the similarity query. More often than not the fix is an index choice: an HNSW index when latency matters, IVFFlat when the table is large and rebuilds are rare. I also keep a tiny eval set of twenty queries to score changes.

> Q: How do you finish and hand off the work?

Before anything ships, I wrap the query and filter logic in a Postgres function so the app calls one RPC instead of stitching SQL together in code. Then I export the migrations and a seed script. If the index settings are not in the migration, they do not exist as far as the next engineer is concerned.

## Hot takes
​
| Topic | Hot take |
| --- | --- |
| Chunking | worth obsessing over early |
| HNSW | default to it and move on |
| Hybrid search | worth adding sooner than expected |
| Embedding dimension | pick once, never revisit |
| Metadata filters | push into SQL, not your app |

## Closing question

> Q: What would you tell someone starting with Supabase Vector today?

Build a small eval set of real queries on day one, before tuning anything. Twenty labeled queries with expected document IDs will tell you more about thresholds and index settings than any amount of reading. Add it to the repo alongside the migrations, so every change gets scored against it.

## Notes

Supabase Vector runs on Supabase and Postgres with the pgvector extension. Supabase, Postgres, and pgvector are trademarks of their respective owners. Query behavior and index options depend on your Supabase project version and plan.

<!-- m:81db213b77 -->

