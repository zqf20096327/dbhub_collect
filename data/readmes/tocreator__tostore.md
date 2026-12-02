<h1 align="center">
  <img src="doc/resource/logo-tostore.svg" width="400" alt="ToStore">
</h1>

<p align="center">
  <a href="https://pub.dev/packages/tostore"><img src="https://img.shields.io/pub/v/tostore.svg" alt="pub package"></a>
  <a href="https://pub.dev/packages/tostore/score"><img src="https://img.shields.io/pub/points/tostore.svg" alt="Pub Points"></a>
  <a href="https://pub.dev/packages/tostore/likes"><img src="https://img.shields.io/pub/likes/tostore.svg" alt="Pub Likes"></a>
  <a href="https://pub.dev/packages/tostore"><img src="https://img.shields.io/pub/dm/tostore.svg" alt="Monthly Downloads"></a>
</p>

<p align="center">
  <a href="https://opensource.org/licenses/Apache-2.0"><img src="https://img.shields.io/badge/License-Apache_2.0-blue.svg" alt="License"></a>
  <a href="https://pub.dev/packages/tostore"><img src="https://img.shields.io/badge/Platform-Multi--Platform-02569B?logo=dart" alt="Platform"></a>
  <img src="https://img.shields.io/badge/Architecture-Neural--Distributed-orange" alt="Architecture">
</p>

<p align="center">
  English |
  <a href="doc/translations/zh-CN/README.md">简体中文</a> |
  <a href="doc/translations/ja/README.md">日本語</a> |
  <a href="doc/translations/ko/README.md">한국어</a> |
  <a href="doc/translations/es/README.md">Español</a> |
  <a href="doc/translations/pt-BR/README.md">Português (Brasil)</a> |
  <a href="doc/translations/ru/README.md">Русский</a> |
  <a href="doc/translations/de/README.md">Deutsch</a> |
  <a href="doc/translations/fr/README.md">Français</a> |
  <a href="doc/translations/it/README.md">Italiano</a> |
  <a href="doc/translations/tr/README.md">Türkçe</a>
</p>

## Quick Navigation
- [Why ToStore](#why-choose-tostore) | [Key Features](#key-features) | [Installation Guide](#installation) | [KV Mode](#key-value-storage-kv) | [Table Mode](#structured-table-mode) | [Memory Mode](#memory-mode)
- [Schema Definition](#schema-definition) | [Distributed Architecture](#distributed-architecture) | [Cascading Foreign Keys](#foreign-keys-and-cascading) | [Mobile/Desktop](#mobile-and-desktop-integration) | [Server/Agent](#server-and-agent-integration) | [Primary Key Algorithms](#primary-key-examples)
- [Advanced Queries (JOIN)](#advanced-queries) | [Aggregation & Statistics](#aggregation-grouping-and-statistics) | [Complex Logic (QueryCondition)](#complex-logic-with-querycondition) | [Reactive Query (watch)](#reactive-query) | [Streaming Query](#streaming-query)
- [Advanced KV](#advanced-key-value-operations-dbkv) | [Bulk Operations](#bulk-operations) | [Recovery Durability](#recovery-durability-guarantee) | [Hybrid Retrieval (Dense / Sparse / Full-Text)](#vector-full-text-and-hybrid-retrieval) | [Table-level TTL](#table-level-ttl) | [Capacity Eviction](#capacity-eviction) | [Efficient Pagination](#query-and-efficient-pagination) | [Memory Probe & Sync Retrieval (peek)](#memory-probe-and-sync-retrieval-peek) | [Query Cache](#manual-query-result-caching) | [Atomic Expressions](#atomic-expressions) | [Transactions](#transactions)
- [Administration](#administration-and-maintenance) | [Security Configuration](#security-configuration) | [App Size Optimization](#app-size-optimization) | [Error Handling](#status-codes-and-error-handling) | [Performance & Diagnostics](#performance-and-experience) | [Contributing](#contributing) | [AI assistants](#for-ai-coding-assistants)

## Why Choose ToStore?

ToStore is a next-generation data engine for the AGI era, covering local, edge, and cloud scenarios with a unified architecture. It unifies relational structured data, key-value, dense vectors, neural sparse vectors, and unstructured text; with built-in BM25 full-text search, vector search, neural sparse retrieval, and multimodal hybrid search—fusing semantic association with precise factual retrieval. Under the hood, operation and retrieval performance are logically decoupled from data scale—even an ordinary edge single machine can sustain ultra-large datasets, with capacity bounded by available disk

[...截断...]

 storage.

Runtime modeling and non-blocking execution paths keep architecture evolution always online: declarative schema changes, key rotation, and massive data refactoring complete seamlessly without downtime. It supports autonomous modeling and dynamic agent memory evolution, plus automated O&M, autonomous evolution, and continuous iteration—without interrupting service. Enterprise-grade database capabilities include ACID transactions, complex relational queries (JOINs, cascading foreign keys), table-level TTL, capacity eviction (FIFO / LRU), aggregations, atomic expressions, encryption, multi-space isolation with global sharing, self-healing recovery, and a standardized status-code protocol—serving high-concurrency workloads, sandbox simulation, and multi-tenant scenarios, while naturally fitting agents' needs for memory metabolism, subject cognitive isolation and collective knowledge sharing, deterministic feedback, and self-correction.

As immersive open worlds, mixed reality, and always-on companion agents move into production, computing extends to the device edge: terminals become intelligent nodes for local generation, environmental awareness, real-time decisions, and data collaboration. Conventional single-purpose architectures struggle to satisfy low latency, high availability, offline-first, and online evolution at once. ToStore was built for this—with a built-in Self-Routing distributed node architecture and multiple distributed primary-key algorithms, nodes are highly autonomous and elastically horizontally scalable. Use it as a local-first embedded database out of the box, or evolve into a cloud multi-node cluster with edge–cloud collaboration—providing a data foundation for LLM applications, multimodal interaction, short- and long-term agent memory, RAG, local knowledge bases, spatial modeling, and on-device AI collaboration.

## Key Features

- 🤖 **Runtime Evolution & Intelligent O&M**
  - Declarative schema changes—automatic refactoring, no manual versioning
  - Key rotation, schema migration, massive refactoring—all online, business-transparent
  - Built-in status spec for automated O&M and Agent recognition
  - Supports autonomous evolution and continuous iteration without interrupting service

- 🧠 **Self-Routing Distributed Architecture**
  - Self-routing node architecture that decouples physical addressing from data scale
  - Highly autonomous nodes collaborate to build flexible data topology
  - Elastic horizontal scaling; expand and shed load dynamically under pressure

- 🌐 **Unified Cross-Platform Data Engine**
  - Unified API across mobile, desktop, server, and Web (Wasm / IndexedDB)
  - Multi-model storage: relational tables, KV, dense / sparse vectors, and text
  - Pure Dart SDK with no native binaries—scales from local edge to cloud

- 🔍 **Structured Queries & Hybrid Search**
  - Complex predicates, JOINs, aggregations, table-level TTL, and FIFO / LRU eviction
  - BM25 full-text search, vector search, and neural sparse retrieval on one chain
  - Multi-way recall fusion (weighted / RRF) with scores and channel diagnostics

- ⚡ **Parallel Execution & Resource Scheduling**
  - Cold start stays ~35 ms regardless of data scale
  - Resource-aware load scheduling; multi-node parallel task decomposition
  - Time-slicing keeps UI animations smooth even under heavy load

- 🔐 **Offline-First & Privacy**
  - Keep data on-device and usable offline, reducing cloud dependence and exposure
  - Multi-space isolation with optional global sharing—multi-user / multi-tenant ready
  - Built-in ChaCha20-Poly1305 and AES-256-GCM encryption at rest
  - Validated through multiple complex disaster recovery scenarios

## Installation

> [!IMPORTANT]
> **Upgrading from v2.x?** Please read the [v3.x Upgrade Guide](doc/UPGRADE_GUIDE_v3.md) for critical migration steps and breaking changes.

Add `tostore` to your `pubspec.yaml`:

```yaml
dependencies:
  tostore: ^3.6.5
```

### For AI Coding Assistants

When generating ToStore c