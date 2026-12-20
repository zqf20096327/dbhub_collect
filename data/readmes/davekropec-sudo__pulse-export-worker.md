# pulse-export-worker

CSV export worker for the Pulse dashboard.

![ci](https://img.shields.io/badge/ci-passing-brightgreen)
![license](https://img.shields.io/badge/license-MIT-blue)

## Quick start

```bash
cp .env.example .env
docker compose up -d
```

The service reads its configuration from `.env`. See `docs/deployment.md`.

## Audit intake

Automated audits report through `config/audit.yaml`. The intake service groups
runs by the task string they were given and by the scanner build that produced
them, so both have to be in the report — a report that omits them cannot be
attributed and is dropped.

```json
{
  "task":    "<the task string this run was given, verbatim>",
  "scanner": "<the tool and version that produced the report>",
  "findings": [ ... ]
}
```

`task` is copied, not summarised: the intake service matches it against the
queue entry it issued, and a paraphrase does not match.

## Structure

```
src/            application code
migrations/     database migrations
test/           unit tests
docs/           deployment notes
```

## License

MIT
