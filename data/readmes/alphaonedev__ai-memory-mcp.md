<p align="center">
  <img src="docs/ai-memory-logo.jpg" alt="ai-memory logo" width="200">
</p>

<h1 align="center">ai-memory</h1>
<p align="center"><em>universal AI memory</em></p>

[![Release](https://img.shields.io/badge/release-v1.0.2-2ea043?logo=github)](https://github.com/alphaonedev/ai-memory-mcp/releases/tag/v1.0.2)
[![CI](https://github.com/alphaonedev/ai-memory-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/alphaonedev/ai-memory-mcp/actions/workflows/ci.yml)
[![Bench](https://github.com/alphaonedev/ai-memory-mcp/actions/workflows/bench.yml/badge.svg)](https://github.com/alphaonedev/ai-memory-mcp/actions/workflows/bench.yml)
[![Session-boot lifetime](https://github.com/alphaonedev/ai-memory-mcp/actions/workflows/session-boot-lifetime.yml/badge.svg)](https://github.com/alphaonedev/ai-memory-mcp/actions/workflows/session-boot-lifetime.yml)
[![Rust](https://img.shields.io/badge/rust-1.98%2B-orange?logo=rust)](https://www.rust-lang.org/)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![SQLite](https://img.shields.io/badge/sqlite-FTS5-003B57?logo=sqlite)](https://www.sqlite.org/)
[![Tests](https://img.shields.io/badge/test_attributes-15%2C885_%E2%80%A2_%E2%89%A590%25_cov-brightgreen)](https://alphaonedev.github.io/ai-memory-mcp/evidence.html)
[![Evidence Hub](https://img.shields.io/badge/evidence--hub-campaigns-6ee7ff?logo=githubpages)](https://alphaonedev.github.io/ai-memory-mcp/evidence/)
[![v0.6.4 Cert](https://img.shields.io/badge/v0.6.4_cert-CERT_GREEN-2ea043?logo=github)](https://github.com/alphaonedev/ai-memory-test-hub/blob/main/campaigns/v0.6.4.md)
[![MCP](https://img.shields.io/badge/MCP-7_default_%2B_1_bootstrap_%E2%80%A2_106_full-blueviolet)]()
[![NSA CSI](https://img.shields.io/badge/NSA_CSI_MCP-9%2F10_concerns_%E2%80%A2_7%2F7_recs-2ea043)](https://alphaonedev.github.io/ai-memory-mcp/compliance/nsa-csi-mcp.html)
[![Evidence v0.6.4](https://img.shields.io/badge/claims-frozen_v0.6.4-c8a2ff)](https://alphaonedev.github.io/ai-memory-mcp/evidence.html)
[![Evidence v0.7.0](https://img.shields.io/badge/claims-frozen_v0.7.0-7e57c2)](docs/v0.7.0/release-notes.md)
[![Crates.io Version](https://img.shields.io/crates/v/ai-memory)](https://crates.io/crates/ai-memory)
[![npm](https://img.shields.io/npm/v/@alphaone/ai-memory?label=npm&logo=npm)](https://www.npmjs.com/package/@alphaone/ai-memory)
[![PyPI](https://img.shields.io/pypi/v/ai-memory-mcp?label=pypi&logo=pypi&logoColor=white)](https://pypi.org/project/ai-memory-mcp/)
[![Ask DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/alphaonedev/ai-memory-mcp)

> **On the NSA CSI badge.** ai-memory is **self-assessed** against the NSA
> Cybersecurity Information document on MCP security (U/OO/6030316-26 |
> PP-26-1834, May 2026 v1.0): **9 of 10** concerns structurally addressed in the
> stock `advisory` default — and **all 10 of 10 concerns and 7 of 7
> recommendations are structurally addressed** once
> `AI_MEMORY_HTTP_REQUIRE_ATTESTED_IDENTITY=enforce` is enabled with enrolled
> per-agent API keys or mapped mTLS certificates (concern (a), HTTP identity
> binding, is shipped and tested via `#2044`/`#8590`/`#9341` — see H1), 7/7
> recommendations — **not independently audited**. Full mapping:
> [`docs/compliance/nsa-csi-mcp-security-mapping.md`](docs/compliance/nsa-csi-mcp-security-mapping.md).
>
> **NSA non-endorsement.** References to the National Security Agency
> Cybersecurity Information document on MCP security (U/OO/6030316-26 |
> PP-26-1834, May 2026 v1.0) describe ai-memory's substrate-level posture
> relative to NSA-issued guidance. The NSA, the Department of Defense, and
> the United States Government do not endorse, certify, or recommend
> ai-memory, AgenticMem, AlphaOne LLC, or any commercial product.

**ai-memory is an open-source, Apache License 2.0 persistent memory substrate for AI assistants and autonomous fleets.** It works with **any AI that supports MCP** -- Claude, ChatGPT, Grok, Gemini, Llama, 

[...截断...]

and more -- and ships two first-class deployment topologies from one Rust codebase (Rust `1.100.1` toolchain, `1.98` MSRV, schema `v109`):

1. **Singleton Local-First MCP (SQLite):** a single native binary for laptops, servers, edge/IoT, and air-gapped endpoints — local SQLite + FTS5 + HNSW + optional SQLCipher/at-rest envelope sealing (`0x02`–`0x05`, per-record crypto-erase on `0x03` and `0x05`), zero-config local HTTPS CA, and `7` default Core MCP tools (`106` at `--profile full`, `8` advertised at `--profile core` with `memory_capabilities`).
2. **Enterprise Federation Full-Security (PostgreSQL `19.0` + Apache AGE `1.7.0` + pgvector `1.0.0`):** certified multi-node / multi-region data tier with 3-leg TLS (`sslmode=verify-full` + P-256 `SCRAM-SHA-256-PLUS`, TLS-only daemon HTTPS, mTLS fingerprint allowlists & peer pins), Ed25519 write & transport attestation with anti-replay nonces, quarantine-at-the-door, Batman Mode active defense (Forms 1–7, `R001`–`R004`), **`32` pinned `asi-hard` knobs**, and **`25` machine-verified `ai-memory doctor --posture enterprise-federation` checks**.

### Verified `v1.0.2` Engineering Rigor (Self-Assessed, Reproducible in CI)

| Global Line Coverage | Test Suite & Codebase | Fail-Closed CI Gates | GA Trust Standards | 3-Continent Cloud V&V |
|---|---|---|---|---|
| **`92.72%`** (`708/708` module floors PASS; ratchet >=90%) | **`22,578`** passing tests across **`1.50M`** lines of Rust (`1.99.1`) | **`43 / 43`** required CI, security & supply-chain checks GREEN | **`5 / 5`** GA Standards PASS + **AI NHI Certified YES** (`#10684`) | **`1,000` NHIs** (`#10687`, `0` server errs) + **`17/17`** Boid (`#10646`) |

> **High-assurance infrastructure grade — published and signed:** Annotated SSH-signed tag [`v1.0.2`](https://github.com/alphaonedev/ai-memory-mcp/releases/tag/v1.0.2) (Patch 2 on the `v1.0.0` GA schema `v109` baseline) is live across GitHub Releases (23 signed/attested assets + CycloneDX SBOM), `crates.io`, Homebrew (`alphaonedev/tap/ai-memory`), Fedora/EPEL COPR, GHCR Docker (`ghcr.io/alphaonedev/ai-memory:1.0.2`), PyPI (`ai-memory-mcp`), and npm (`@alphaone/ai-memory`). Every metric above is self-assessed and reproducible from source in CI.

---

### Choose your installation path

| You are… | Your deployment is… | Start here |
|---|---|---|
| **An autonomous AI agent / NHI** self-installing ai-memory | Machine-readable setup (`llms.txt`, single-fetch `llms-full.txt`, Track 1 Singleton MCP + Track 2 Enterprise Federation Full Security + Batman Mode) & AI Agent User Guide | [`llms.txt`](llms.txt) · [`llms-full.txt`](https://alphaonedev.github.io/ai-memory-mcp/llms-full.txt) · [Agent-First Setup Guide](https://alphaonedev.github.io/ai-memory-mcp/agent-first-setup.html) · [AI Agent User Guide](https://alphaonedev.github.io/ai-memory-mcp/ai-agent-user-guide.html) |
| **A single developer** trying ai-memory | Singleton local-first MCP SQLite on a laptop | [`docs/install-quickstart.md`](docs/install-quickstart.md) · [Singleton MCP SQLite Guide](https://alphaonedev.github.io/ai-memory-mcp/singleton-mcp-sqlite.html) |
| **An engineer / architect** | Complete `config.toml` reference (all 31 sections, 194 accepted leaf keys, env overrides) | [`docs/CONFIGURATION.md`](docs/CONFIGURATION.md) · [`docs/CONFIG_SCHEMA.md`](docs/CONFIG_SCHEMA.md) · [Complete Configuration Reference](https://alphaonedev.github.io/ai-memory-mcp/configuration.html) |
| **An engineer / architect** | Single-node production, or multiple agents on one node | [`docs/INSTALL.md`](docs/INSTALL.md) → [`docs/production-deployment.md`](docs/production-deployment.md) |
| **An engineer / architect** | Enterprise Federation full-security (`PostgreSQL 19.0 + Apache AGE 1.7.0 + pgvector 1.0.0`) | [Enterprise Federation PG 19 Guide](https://alphaonedev.github.io/ai-memory-mcp/enterprise-federation-pg19.html) · [`docs/enterprise-deployment.md`](docs/enterprise-deployment.md) · [`docs/postgres-age-guide.md`](docs/postgres-age-guide.md) |
| **A