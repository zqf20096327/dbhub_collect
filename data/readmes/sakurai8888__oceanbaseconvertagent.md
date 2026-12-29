# Oracle-to-OceanBase DDL Migration & Validation Agent

An autonomous agent, CLI (`ob-migrator`), dual Model Context Protocol (MCP) servers (`oracle-ddl-mcp` and `oceanbase-ddl-mcp`), and Antigravity customization bundle (plugin, skills, and rules) that converts **Oracle DDL** into valid **OceanBase DDL** (supporting both **OceanBase MySQL-compatible mode** and **OceanBase Oracle-compatible mode**), verifies 100% execution validity in isolated ephemeral databases, applies DDL with deterministic self-repair, and validates both structural schema parity and cross-database data parity.

---

## Architecture

```text
oracle-to-oceanbase-agent/
├── AGENTS.md                                    # Workspace rules enforcing safe DDL migration & prechecks
├── .agents/
│   ├── plugins/oracle-oceanbase-migrator/       # Antigravity plugin bundle (plugin.json, mcp_config.json, rules/)
│   └── skills/
│       ├── oracle-to-oceanbase-ddl-conversion/  # Skill + references/ + scripts/ for Oracle->OB DDL conversion
│       └── oceanbase-ddl-apply-and-validation/  # Skill + references/ + scripts/ for MCP apply & data validation
├── src/ob_migrator/
│   ├── config.py                                # Environment-driven Oracle & OceanBase configuration
│   ├── converter/
│   │   ├── parser.py                            # PL/SQL-, q-quote-, and SQL*Plus-aware Oracle DDL splitter & classifier
│   │   ├── dependency.py                        # Phase + Kahn topological dependency sorter (parent tables -> child -> views -> triggers)
│   │   ├── rules_mysql.py                       # Oracle -> OceanBase MySQL-mode dialect & data type transformer
│   │   ├── rules_oracle.py                      # Oracle -> OceanBase Oracle-mode physical clause & type sanitizer
│   │   └── engine.py                            # Comment indexing, topological ordering, and ConversionReport builder
│   ├── db/
│   │   ├── oracle_client.py                     # python-oracledb Thin-mode DBMS_METADATA & stats client (+ offline snapshot mode)
│   │   └── oceanbase_client.py                  # OceanBase tenant inspector, ephemeral dry-run, auto-repair applier, metadata/stats client
│   ├── validator/
│   │   ├── syntax_validator.py                  # Static balanced-token, residual-Oracle-clause, and partition-PK checks
│   │   ├── schema_validator.py                  # Live INFORMATION_SCHEMA table/column/PK/index & view SELECT probe validator
│   │   └── data_validator.py                    # Row count parity, Decimal-tolerant MIN/MAX/SUM/COUNT, SHA-256 sample row checksums
│   ├── mcp_servers/
│   │   ├── oracle_mcp.py                        # `oracle-ddl-mcp` server (stdio & streamable-http)
│   │   └── oceanbase_mcp.py                     # `oceanbase-ddl-mcp` server (stdio & streamable-http)
│   └── agent/
│       ├── pipeline.py                          # End-to-end MigrationAgentPipeline + Markdown/JSON audit artifact writer
│       └── cli.py                               # `ob-migrator` Typer/Rich CLI
├── examples/
│   └── enterprise_oracle_schema.sql             # Realistic Oracle 19c/23ai e-commerce & partitioned billing schema
├── tests/                                       # Unit, stdio MCP protocol, and live OceanBase 4.4.2-lts integration tests
├── docker-compose.yml                           # Local OceanBase CE 4.4.2-lts & optional Oracle Free 23ai testbeds
└── mcp_config.example.json                      # Ready-to-use MCP server configuration
```

---

## Key Capabilities

1. **Dual OceanBase Dialect Support (`auto` | `mysql` | `oracle`)**:
   - Automatically queries `SHOW VARIABLES LIKE 'ob_compatibility_mode'` on the connected OceanBase tenant.
   - **MySQL-compatible mode** (OceanBase CE & Enterprise MySQL tenants): maps `VARCHAR2`/`NVARCHAR2`, `NUMBER(p,s)`, `DATE -> DATETIME`, `TIMESTAMP WITH TIME ZONE -> DATETIME(6)`, `CLOB -> LONGTEXT`, `BLOB -> LONGBLOB`, `RAW -> VARBINARY`; converts `GENERATED ... AS IDENTITY` and `DEFAULT seq.NEXTVAL` to `NOT NULL AUTO_INCREMENT`; rewrites `NVL -> IFNULL`, `SYSDATE -> CURRENT_TIMESTAMP`, `TO_DATE -> STR_TO_DATE`, `|| -> CONCAT(...)` in virtual columns/checks/views; merges `COMMENT ON TABLE/COLUMN` inline; converts `BITMAP INDEX` to B-tree and `PARTITION BY RANGE` with `TO_DATE` to `PARTITION BY RANGE COLUMNS`.
   - **Oracle-compatible mode** (OceanBase Enterprise/Cloud Oracle tenants): strips incompatible physical storage/tablespace/segment/LOB/editioning clauses, upgrades `LONG -> CLOB` and `LONG RAW -> BLOB`, converts `BITMAP` indexes, and flags `BFILE`/`SDO_GEOMETRY`/`DBMS_JOB` incompatibilities while preserving native PL/SQL, sequences, and synonyms.

2. **100% Execution Validity Guarantee**:
   - **Topological Dependency Ordering**: Automatically orders parent tables before child foreign-key tables (even when out-of-order in source scripts), followed by `ALTER TABLE`, indexes, views, routines, and triggers.
   - **Static Syntax & Rule Validation**: Verifies balanced quotes/parentheses, zero residual Oracle physical clauses, and OceanBase partition key constraints before connecting.
   - **Isolated Ephemeral Schema Dry-Run**: Executes the entire converted DDL batch inside a temporary OceanBase database (`_ob_mig_dryrun_<timestamp>`) and drops it afterward—guaranteeing zero partial-DDL pollution of your target database.
   - **Deterministic Self-Repair**: Automatically repairs OceanBase engine constraints such as Error `1503` (appending partitioning column(s) to `PRIMARY KEY`), Error `1118` (promoting wide `VARCHAR` to `TEXT`), and Error `1071` (adding prefix lengths on wide `utf8mb4` index keys).

3. **Post-Apply Schema & Cross-DB Data Parity Validation**:
   - Verifies every expected table, column list, primary key, secondary index, view (`SELECT * FROM <view> WHERE 1=0`), and optimizer query plan (`EXPLAIN SELECT * FROM <table> LIMIT 1`).
   - Compares Oracle vs. OceanBase table row counts, `MIN`/`MAX`/`SUM`/`COUNT` numeric column aggregates (with `Decimal` precision tolerance), `CHECKSUM TABLE`, and normalized `SHA-256` sample row digests.

---

## Quick Start

### 1. Install Dependencies

```bash
uv venv .venv
uv pip install --python .venv/bin/python -e ".[dev]"
cp .env.example .env
```

### 2. Launch Local OceanBase CE (Optional Testbed)

```bash
docker compose up -d oceanbase
.venv/bin/ob-migrator inspect-ob
```

### 3. Convert, Dry-Run, Migrate & Validate via CLI

```bash
# Convert Oracle DDL to OceanBase MySQL-mode SQL + JSON report
.venv/bin/ob-migrator convert examples/enterprise_oracle_schema.sql --mode mysql --out /tmp/ob_mysql.sql --report /tmp/report.json

# Convert Oracle DDL to OceanBase Oracle-mode SQL
.venv/bin/ob-migrator convert examples/enterprise_oracle_schema.sql --mode oracle --out /tmp/ob_oracle.sql

# Live dry-run inside an isolated ephemeral OceanBase database
.venv/bin/ob-migrator dry-run examples/enterprise_oracle_schema.sql

# Full end-to-end migration (Convert -> Ephemeral Precheck -> Auto-Repair Apply -> Schema & DML Validation -> Audit Report)
.venv/bin/ob-migrator migrate --ddl-file examples/enterprise_oracle_schema.sql --database mig_test

# Migrate directly from a live Oracle schema (via python-oracledb Thin mode DBMS_METADATA)
.venv/bin/ob-migrator migrate --from-oracle-schema APP_OWNER --database mig_test

# Validate applied OceanBase schema against Oracle DDL
.venv/bin/ob-migrator validate-schema examples/enterprise_oracle_schema.sql --database mig_test

# Validate cross-DB data parity (row count, MIN/MAX/SUM aggregates, SHA-256 row checksum)
.venv/bin/ob-migrator validate-data --table payment_ledger --database mig_test --numeric-cols AMOUNT --order-by ledger_id
```

---

## Model Context Protocol (MCP) Servers

Both MCP servers support `stdio` (default) and `streamable-http` transports and are pre-configured in `.agents/plugins/oracle-oceanbase-migrator/mcp_config.json` and `~/.gemini/config/mcp_config.json`.

### 1. `oracle-ddl-mcp` Tools
- `oracle_test_connection`: Verify live Oracle Thin-mode connection or offline DDL snapshot.
- `oracle_list_objects`: Inventory tables, indexes, sequences, views, materialized views, triggers, packages, procedures, functions, types, and synonyms.
- `oracle_get_object_ddl`: Extract clean DDL via `DBMS_METADATA.GET_DDL` (with storage/tablespace clauses stripped and dependent indexes/comments included).
- `oracle_export_schema_ddl`: Export complete schema DDL in dependency order.
- `oracle_parse_and_analyze_ddl`: Parse and topologically sort raw Oracle DDL scripts.
- `oracle_inspect_table_metadata`: Inspect columns, PK/UK/FK/CHECK constraints, and indexes from `ALL_TAB_COLUMNS` / `ALL_CONSTRAINTS` / `ALL_INDEXES`.
- `oracle_get_table_validation_stats`: Compute row count, numeric `MIN`/`MAX`/`SUM`/`COUNT` aggregates, and `SHA-256` sample row digest.
- `oracle_execute_readonly_query`: Execute read-only `SELECT` / `WITH` / `EXPLAIN` diagnostics.

### 2. `oceanbase-ddl-mcp` Tools
- `oceanbase_inspect_tenant`: Detect OceanBase version, `ob_compatibility_mode` (`mysql` vs `oracle`), and charset.
- `oceanbase_convert_oracle_ddl`: Convert Oracle DDL and run static syntax/rule checks.
- `oceanbase_dry_run_ddl`: Execute converted DDL inside an isolated ephemeral OceanBase database (`_ob_mig_dryrun_*`) and drop it automatically.
- `oceanbase_apply_ddl`: Pre-verify, apply with idempotency and auto-repair, and run post-apply schema & optimizer DML smoke checks.
- `oceanbase_list_objects`: List tables and views in target OceanBase schema.
- `oceanbase_inspect_table_metadata`: Inspect columns, constraints, indexes, and `SHOW CREATE TABLE`.
- `oceanbase_validate_schema`: Verify all expected objects, columns, PKs, indexes, and views exist and compile cleanly.
- `oceanbase_get_table_validation_stats`: Compute row count, `CHECKSUM TABLE`, numeric aggregates, and `SHA-256` sample digest.
- `oceanbase_compare_oracle_and_oceanbase_data`: Compare Oracle validation stats JSON against live OceanBase data.
- `oceanbase_execute_query`: Run read-only (default) or controlled validation queries (with `OB_ALLOW_DROP=false` destructive guard).

---

## Antigravity Skills & Rules

- **Workspace Rules**: [AGENTS.md](./AGENTS.md)
- **Skill 1 — DDL Conversion Guide**: [.agents/skills/oracle-to-oceanbase-ddl-conversion/SKILL.md](./.agents/skills/oracle-to-oceanbase-ddl-conversion/SKILL.md)
  - Type & syntax matrix: [type-mapping-matrix.md](./.agents/skills/oracle-to-oceanbase-ddl-conversion/references/type-mapping-matrix.md)
  - OceanBase error code repair catalog: [common-ob-errors-and-repairs.md](./.agents/skills/oracle-to-oceanbase-ddl-conversion/references/common-ob-errors-and-repairs.md)
- **Skill 2 — MCP Apply & Data Validation Runbook**: [.agents/skills/oceanbase-ddl-apply-and-validation/SKILL.md](./.agents/skills/oceanbase-ddl-apply-and-validation/SKILL.md)
  - Cross-DB data parity playbook: [data-validation-playbook.md](./.agents/skills/oceanbase-ddl-apply-and-validation/references/data-validation-playbook.md)

---

## Running Tests

```bash
.venv/bin/pytest -v
```
