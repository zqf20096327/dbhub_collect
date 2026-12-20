<p align="center">
  <a href="https://gizmodata.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/gizmodata/hardcharger/main/docs/assets/hardcharger-banner-dark.png">
      <img src="https://raw.githubusercontent.com/gizmodata/hardcharger/main/docs/assets/hardcharger-banner-light.png" alt="Hardcharger™" width="600">
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://github.com/gizmodata/hardcharger/actions/workflows/server.yml"><img src="https://github.com/gizmodata/hardcharger/actions/workflows/server.yml/badge.svg" alt="CI"></a>
  <a href="https://pypi.org/project/hardcharger/"><img src="https://img.shields.io/pypi/v/hardcharger?logo=pypi&amp;label=PyPI%20server" alt="PyPI version"></a>
  <a href="https://pypi.org/project/hardcharger/"><img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&amp;logoColor=white" alt="Python 3.10 or later"></a>
  <a href="https://pypi.org/project/hardcharger/"><img src="https://img.shields.io/pepy/dt/hardcharger.svg" alt="PyPI downloads"></a>
  <a href="https://docs.hardcharger.gizmodata.com"><img src="https://img.shields.io/badge/docs-Hardcharger-2563eb.svg" alt="Hardcharger documentation"></a>
  <a href="https://hub.docker.com/r/gizmodata/hardcharger"><img src="https://img.shields.io/badge/dockerhub-image-green.svg?logo=Docker" alt="Docker Hub image"></a>
  <a href="https://github.com/gizmodata/hardcharger/pkgs/container/hardcharger"><img src="https://img.shields.io/badge/github--package-container--image-green.svg?logo=Docker" alt="GitHub container image"></a>
  <a href="https://github.com/gizmodata/hardcharger/releases/latest"><img src="https://img.shields.io/badge/release-binaries-orange.svg?logo=GitHub" alt="Release binaries"></a>
  <a href="https://github.com/gizmodata/chargewire"><img src="https://img.shields.io/badge/protocol-Chargewire-31a8db.svg" alt="Chargewire protocol"></a>
  <a href="https://github.com/gizmodata/hardcharger-engine"><img src="https://img.shields.io/badge/engine-Hardcharger%20Engine%202.0-fff000.svg" alt="Hardcharger Engine 2.0"></a>
  <a href="https://duckdb.org"><img src="https://img.shields.io/badge/fork%20of-DuckDB%202.0-fff000.svg?logo=duckdb&logoColor=black" alt="A fork of DuckDB 2.0"></a>
  <a href="https://arrow.apache.org"><img src="https://img.shields.io/badge/wire%20format-Apache%20Arrow-f15a24.svg" alt="Apache Arrow"></a>
  <br>
  <a href="https://pypi.org/project/adbc-driver-hardcharger/"><img src="https://img.shields.io/badge/PyPI%20client-adbc--driver--hardcharger-blue.svg?logo=PyPI" alt="PyPI: adbc-driver-hardcharger (client)"></a>
  <a href="https://github.com/gizmodata/hardcharger-adbc"><img src="https://img.shields.io/badge/ADBC%20driver-hardcharger--adbc-blue.svg?logo=Python" alt="ADBC driver"></a>
  <a href="https://github.com/gizmodata/hardcharger-jdbc"><img src="https://img.shields.io/badge/JDBC%20driver-hardcharger--jdbc-red.svg?logo=openjdk" alt="JDBC driver"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache%202.0-brightgreen.svg" alt="Apache 2.0 license"></a>
  <a href="https://join.slack.com/t/gizmodatacommunity/shared_invite/zt-42jk7kdti-SJp7qk7d6XYCIKfBG~4HrA"><img src="https://img.shields.io/badge/Slack-GizmoData%20Community-4A154B?logo=slack" alt="Slack community"></a>
  <a href="https://gizmodata.com"><img src="https://img.shields.io/badge/by-GizmoData%E2%84%A2-f15a24.svg" alt="by GizmoData™"></a>
</p>

<h3 align="center">The secure, open-source distributed DuckDB SQL engine</h3>
<p align="center"><a href="https://github.com/gizmodata/hardcharger-engine">Hardcharger Engine</a> is GizmoData's performance fork of <a href="https://duckdb.org">DuckDB</a>.</p>

<p align="center"><a href="#try-a-three-node-cluster">Try a three-node cluster locally</a> · <a href="https://docs.hardcharger.gizmodata.com/guides/distributed/">Distributed query guide</a></p>

<p align="center">For a managed single-node server:</p>
<p align=

[...截断...]

"center">
  <a href="https://gizmodata.com/cloud"><img src="docs/assets/gizmodata-cloud-badge.png" alt="Run it on GizmoData Cloud" height="48"></a>
</p>
<h3 align="center">
  <a href="https://docs.hardcharger.gizmodata.com">📖 Documentation</a>
  &nbsp;·&nbsp;
  <a href="https://gizmodata.com/hardcharger/install">⬇️ Install it yourself</a>
</h3>
<p align="center">Or try it on your phone or tablet:</p>
<p align="center">
  <a href="https://apps.apple.com/us/app/hardcharger/id6824900180"><img src="docs/assets/app-store-badge.svg" alt="Download on the App Store" height="40"></a>
  &nbsp;
  <a href="https://play.google.com/store/apps/details?id=com.gizmodata.hardcharger"><img src="docs/assets/google-play-badge.png" alt="Get it on Google Play" height="40"></a>
</p>

---

## 🏎️ What is Hardcharger?

**Hardcharger™** runs DuckDB SQL on one server or across a cluster. Connect to one endpoint
and query shared DuckLake and Iceberg tables or Parquet files. The coordinator plans each
statement, splits work across nodes when that costs less, and returns one result. Workers
can scan and aggregate near the data, repartition rows for a join, or write to DuckLake
together in a single transaction.

Each node runs [Hardcharger Engine](https://github.com/gizmodata/hardcharger-engine),
GizmoData’s performance fork of [DuckDB](https://duckdb.org). Clients use
[Chargewire](https://github.com/gizmodata/chargewire) to stream [Apache Arrow](https://arrow.apache.org)
record batches over HTTP.

It is the successor to [GizmoSQL](https://github.com/gizmodata/gizmosql), rebuilt from
scratch for DuckDB 2.0, and it is free: no editions, no license keys. Everything that was
Enterprise in GizmoSQL is in every Hardcharger build.

- 🦆 **Hardcharger Engine inside.** A standalone server on the v2 C API of
  [Hardcharger Engine 2.0](https://github.com/gizmodata/hardcharger-engine), not an extension. The
  engine is [DuckDB 2.0](https://duckdb.org), the DuckDB team's work, with targeted
  performance changes from GizmoData on top: join planning for OR conditions under `DISTINCT`
  and for timestamp-to-date keys, integer range filters, filtered scans, read-ahead, substring
  search and regex extraction
  ([the changes and what we measured](https://github.com/gizmodata/hardcharger-engine/blob/v2.0.6/docs/optimizations.md)).
  DuckDB's SQL syntax, extensions and file format are unchanged.
- ⚡ **Chargewire on the wire.** A query and its first rows come back in one HTTP round trip.
  Large results stream as Arrow IPC, compressed with LZ4 or zstd when asked, and can be resumed. Bulk ingest
  streams Arrow straight into a table.
- 🔐 **Security in the core, not bolted on.** Token sign-in, TLS and mTLS, and role-based
  access control checked inside the engine against each statement's own plan. Also row
  policies, column masking, tenants, SSO (OIDC/JWKS) and a tamper-evident audit log.
- 🔭 **Observable.** Instrumentation into a DuckDB file or PostgreSQL, catalog logging (also
  into DuckLake), a Prometheus `/metrics` endpoint, query profiles and `KILL SESSION`.
- 🧩 **Configured your way.** Flags, `HARDCHARGER_*` environment variables, or a YAML file.
- 🌐 **Distributed query.** Run queries and lake writes across the nodes of a cluster over
  shared data (DuckLake, Iceberg, Parquet), with the single node's answer. A cost-based
  planner decides per statement whether one node or the cluster runs it
  ([guide](docs/distributed.md)). A server that isn't a cluster node runs as before.

📖 **[The documentation](https://docs.hardcharger.gizmodata.com)** covers installing, connecting
from every client, security, operations and the full reference.

## Try a three-node cluster

With [Hardcharger v2.15.0](https://github.com/gizmodata/hardcharger/releases/tag/v2.15.0)
or later installed, start a coordinator and two workers on your computer. Choose a local
administrator password and keep this terminal open.

```bash
HARDCHARGER_ADMIN_PASSWORD='choose-a-local-password' hardcharger-server \
 