# CO²mpensa Aí • GreenFlight

**English** · [Português](./README.pt-BR.md)

## About

Built by team latam-hackathon-007 for the TiDB × AWS hackathon in São Paulo. The prototype estimates flight emissions, lets passengers explore offset projects and Green Points, and aggregates results for an airline ESG dashboard.

## Screenshots across devices

![CO²mpensa Aí • GreenFlight · Desktop](./docs/screenshots/desktop.jpg)

| Tablet | Mobile |
| --- | --- |
| ![CO²mpensa Aí • GreenFlight · Tablet](./docs/screenshots/tablet.jpg) | ![CO²mpensa Aí • GreenFlight · Mobile](./docs/screenshots/mobile.jpg) |

## Technologies and structure

| Location | Responsibility |
| --- | --- |
| [`tidb-hackathon/backend`](./tidb-hackathon/backend) | FastAPI serves the API and the compiled React client. The database adapter uses TiDB Cloud when configured and SQLite for local runs. Carbon calculations and offset records live in separate modules. |
| [`tidb-hackathon/DESIGN.md`](./tidb-hackathon/DESIGN.md) | The design notes complement the implementation. The cloud path supports vector search and Bedrock explanations. The local path lets reviewers inspect the core flow without cloud credentials. |

```mermaid
flowchart LR
  React --> FastAPI --> DB{Database adapter}
  DB --> SQLite
  DB --> TiDB[TiDB Cloud]
  FastAPI --> Carbon[Carbon calculations]
  FastAPI --> AI[Amazon Bedrock]
```

[Original project notes and acknowledgments](https://github.com/paulfms/tidb-hackathon-aws/blob/1c9e5715b19adf32f8768190ef576e4a2e30ba71/README.md)

## How to test locally

Use Python 3.10+ and Node.js 22 with npm. The local database needs internet access on first startup to retrieve the sample airport dataset. Leave cloud credentials unset for SQLite. Open <http://localhost:8000> and inspect <http://localhost:8000/api/health>.

```sh
cd tidb-hackathon/backend
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cd ../frontend
npm ci
npm run build
cd ../backend
.venv/bin/uvicorn main:app --port 8000
```

**Dataset availability.** The original S3 dump returned HTTP 403 during verification. A fresh SQLite install needs access to that dump, an existing compatible airportdb.sqlite in backend/data, or an initialized TiDB database. To inspect the interface independently, run the command below from the repository root and open <http://localhost:8000>. This serves the same frontend used for the screenshots. The [recorded walkthrough](./tidb-hackathon/docs/demo/greenflight-demo.mp4) shows the integrated flow.

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory tidb-hackathon/frontend/dist
```
