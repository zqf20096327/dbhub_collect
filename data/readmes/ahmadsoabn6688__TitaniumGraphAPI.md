# gqlgate

**YAML in → GraphQL out.** gqlgate is a Go package that connects to a
**TiDB** database, introspects the tables of one schema, and serves an
auto-generated, role-aware GraphQL API — with GraphiQL in dev. Everything is
driven by a single YAML file that defines how JWTs are verified and what each
role may see and do (RBAC down to rows and columns).

Built for TiDB specifically: collection reads use **keyset cursor pagination**
on the clustered primary key (a range scan, no sort, constant cost per page —
viable over billions of rows), plus **aggregates**, TiDB JSON/REGEXP filter
operators, and native **vector (similarity) search**. TiDB is the only
supported (and tested) database: several features use TiDB-specific SQL
(`APPROX_COUNT_DISTINCT`, `AUTO_RANDOM` keys, `VECTOR` distance functions).

gqlgate only **verifies** tokens. Signup / login / token issuance is your
application's job — issue JWTs with the same secret (or key pair) and a role
claim, and gqlgate takes it from there. Until your auth service exists, the
CLI can mint dev tokens (`-print-token`).

```
┌────────────┐   Authorization: Bearer <jwt>   ┌─────────────────────────┐
│ any client │ ──────────────────────────────► │ gqlgate                 │
│ / GraphiQL │ ◄────────────────────────────── │  verify JWT → role      │
└────────────┘        GraphQL JSON             │  role schema → SQL      │
                                               │  RBAC filters → TiDB    │
                                               └─────────────────────────┘
```

## Features at a glance

| Area | What gqlgate generates / supports | Configured by | Details |
|---|---|---|---|
| Reads | `<t>_connection` (keyset cursor pages on the PK, `total_count`), `<t>_by_pk`, lookups by every unique key (`users_by_email`), bounded `<t>_list` for keyless tables/views | automatic | [Generated API](#generated-api-per-table-role-permitting), [Pagination](#pagination--cursor-only-keyset) |
| Filtering | `where` with `_and/_or/_not`, comparison, `_in`, `_is_null`, `_like`/`_ilike`, regex, literal `_contains`/`_starts_with`/`_ends_with` (+ case-insensitive), JSON `_contains`/`_has_key`, custom SQL-template operators, filters through object and array relationships | `schema_gen.custom_operators` | [Filter operators](#filter-operators), [Relationship filters](#filtering-through-relationships) |
| Aggregates | `count`, `sum`, `avg`, `min`/`max`, per-column and distinct counts (exact or approximate), stddev/variance; nested `<rel>_aggregate` on every array relationship; optional 64-bit counts | `schema_gen.count_type` | [Aggregates](#aggregates) |
| Relationships | from foreign keys or declared in YAML (no FK needed), batched (no N+1), nested `where`/`order_by`/`limit`/`offset` on array relationships | `tables.<t>.relationships` | [Declared relationships](#declared-relationships), [Dataloader](#relationship-batching-dataloader) |
| Modeling | read-only views, logical keys for views and keyless tables, renamed types/fields/root fields, descriptions (YAML or DB `COMMENT`s), `@deprecated`, typed JSON columns | `tables:`, `json_types:`, `schema_gen.descriptions_from_comments` | [Modeling](#modeling-views-keys-relationships-names) |
| Native queries | parameterized read-only `SELECT`/`WITH` as root fields with typed arguments, `where`, per-role columns, row filters, argument presets, cursor connection, relationships | `native_queries:`, `roles.<r>.native_queries` | [Native queries](#native-queries) |
| Mutations | insert (many / one), update and delete (by filter, by PK, by unique key), `returning` with relationships, column presets, write `check`s, coded DB errors | `roles.<r>.tables.<t>.insert/update/delete`, `schema_gen.mutation_response` | [Mutation results](#mutation-results-returning), [Write checks](#write-checks), [Errors](#errors) |
| Subscriptions | live queries over WebSocket (`graphql-transport-ws`) on the read root fields and native queries, pushed only on change, re-authenticated while ope

[...截断...]

n | `server.subscriptions`, `select.subscribe`, `tables.<t>.subscriptions` | [Subscriptions](#subscriptions-live-queries) |
| Auth & RBAC | alg-pinned JWT verification, role from a claim, the users table or a Go hook, per-request role selection header, per-role schemas, row filters with `:jwt.<claim>` parameters, column lists, restricted filter surface | `jwt:`, `roles:` | [YAML config](#the-yaml-config), [RBAC semantics](#rbac-semantics), [Role selection](#role-selection-allowed-roles) |
| Vector search | `<t>_nearest_by_<col>` top-K over `VECTOR` columns (cosine, L2, L1, inner product) | automatic | [Vector search](#vector-search-similarity--nearest) |
| Extensibility | compiled-in Go hooks: mutation lifecycle hooks, custom root fields, computed fields on table types, custom role resolution | `hooks/`, `hooks:` | [Custom hooks](#custom-hooks--fields-the-hooks-directory) |
| Operations | concurrent query root fields, depth limit, body limit, response row/byte limits, query timeout, hot config reload, GraphiQL | `server:` | [Concurrent root fields](#concurrent-root-fields), [Response limits](#response-limits), [Hot reload](#hot-config-reload-dev) |

### Compared with Hasura v3

gqlgate shares many of Hasura's concepts — role-aware generated CRUD,
`where` boolean expressions, aggregates, argument presets, allowed roles with
a role header, native queries, write checks, per-role filter surfaces — and
keeps the familiar snake_case names (`<t>_by_pk`, `<t>_aggregate`,
`<t>_bool_exp`, `returning`, `_eq`/`_ilike`/…). Hasura v3 generates
camelCase names such as `postsById` by default; in gqlgate most type, field
and root-field names can be changed under `tables:`. It is a much smaller
tool: one TiDB schema behind one gateway, configured by one YAML file, not a
supergraph of data connectors. It covers a useful subset of what Hasura DDN
(v3) offers for a single SQL database and differs on purpose in places:

- **Pagination is cursor-only.** Top-level collections have no `offset` and
  no `order_by`; they page by the primary key (or a declared key), which is
  a range scan on TiDB at any depth.
- **Subscriptions poll.** TiDB has no `LISTEN/NOTIFY` or triggers, so each
  subscription re-runs its query on an interval; identical subscriptions are
  not multiplexed, and there are no streaming (`_stream`) subscriptions.
- **Custom logic is Go code** compiled into the gateway (`hooks/`), not
  connectors, lambdas or webhooks.
- **Not (yet) available:** upserts, nested inserts, update operators other
  than `_set` (`_inc`, JSON append, …), `update_many`, `GROUP BY` and
  aggregate predicates in `where`, `distinct_on`, native mutations, inherited
  roles, Relay global IDs, Apollo Federation, persisted queries / allow-lists,
  response caching and rate limiting. See [Limitations](#limitations-deliberate-v1).

## Highlights

- **One GraphQL schema per role.** Introspection (and GraphiQL autocompletion)
  only shows the tables/columns that role can access — hidden columns aren't
  "denied", they simply don't exist in that role's schema.
- **Hasura-style query surface** per table: `posts_connection(first, after,
  where)` (keyset cursor pages), `posts_by_pk(id)`, `posts_aggregate(where)`,
  and mutations
  `insert_posts`, `insert_posts_one`, `update_posts(_by_pk)`,
  `delete_posts(_by_pk)` — each generated only if the role is allowed.
  Bulk mutations return `affected_rows` plus **`returning { … }`** (with
  relationships), and every UNIQUE index gets lookups and point mutations:
  `users_by_email(email)`, `update_users_by_email`, `delete_users_by_email`.
- **Relationships from foreign keys — or declared in YAML.** `posts { author
  { name } }` and `users { posts(where: …) { … } }` are generated from FK
  metadata; schemas without FKs (common on TiDB) declare them by column
  mapping. The target table's RBAC (column set + row filter) applies to
  nested data too.
- **Views and keyless tables.** Views are exposed read-only to the roles that
  name th