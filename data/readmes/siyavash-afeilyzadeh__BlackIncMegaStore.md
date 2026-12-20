# 🏬 BlackIncMegaStore

### Store operations, brought together in one application

BlackIncMegaStore is a Jakarta EE monolithic MVC application for managing the operational workflows of a multi-category commerce business. Its browser-based administration interface and REST API are delivered together as one deployable WAR.

[![Java 25](https://img.shields.io/badge/Java-25-orange?logo=openjdk&logoColor=white)](https://openjdk.org/)
[![Jakarta EE 10](https://img.shields.io/badge/Jakarta%20EE-10-blue)](https://jakarta.ee/specifications/)
[![Apache TomEE 10.3.0](https://img.shields.io/badge/Apache%20TomEE-10.3.0-d22128?logo=apachetomcat&logoColor=white)](https://tomee.apache.org/)
[![Maven WAR](https://img.shields.io/badge/Maven-WAR-C71A36?logo=apachemaven&logoColor=white)](https://maven.apache.org/)
[![PostgreSQL 19](https://img.shields.io/badge/PostgreSQL-19-4169E1?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Docker Compose](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)](https://docs.docker.com/compose/)

Built with JSP, Jakarta REST, CDI, and JPA, the application groups store workflows into domain-focused modules backed by PostgreSQL.

## Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Implemented modules](#implemented-modules)
- [Package guide](#package-guide)
- [Technology stack](#technology-stack)
- [Database and persistence](#database-and-persistence)
- [Security](#security)
- [Docker deployment](#docker-deployment)
- [Local development](#local-development)
- [Environment configuration](#environment-configuration)
- [File storage and Redis](#file-storage-and-redis)
- [Contributing](#contributing)
- [License](#license)
- [Author and copyright holder](#author-and-copyright-holder)

## Overview

BlackIncMegaStore is a **monolithic MVC application** packaged as one Maven WAR and deployed to Apache TomEE WebProfile. The browser UI uses JSP, HTML, CSS, and vanilla JavaScript. Jakarta REST resources expose the API under `/api/v1`; the UI and API share the same application services and persistence model.

Business code is organized by feature. Each domain package brings together the REST resources, services, repositories, mappers, DTOs, and entities relevant to that domain. The application deploys as one unit and uses a shared persistence unit.

## Architecture

The MVC responsibilities are organized within the monolith. JSP pages provide the browser views. JAX-RS resources form the HTTP controller boundary for REST requests. There is no separate MVC controller package responsible for rendering JSP pages.

```mermaid
flowchart TB
    Browser[Browser]

    subgraph View[View]
        JSP[JSP pages and shared fragments]
        Assets[HTML, CSS, and vanilla JavaScript]
    end

    subgraph Controller[REST controller boundary]
        Resources[JAX-RS resources<br/>/api/v1]
    end

    subgraph Model[Application model and business layer]
        Services[CDI services<br/>business workflows and transactions]
        Mappers[MapStruct mappers]
        Repositories[JPA repositories and EntityManager]
        Entities[JPA entities and relationships]
    end

    subgraph Persistence[Persistence]
        Hibernate[Hibernate ORM and JTA]
        PostgreSQL[(PostgreSQL)]
    end

    subgraph Integrations[Integration components]
        TomEE[TomEE resources and Hikari datasource creator]
        Redis[(Redis cache<br/>selected organization lookups)]
        Files[Filesystem attachment storage]
    end

    Browser --> JSP
    JSP --> Assets
    Assets -->|REST / JSON| Resources
    Resources --> Services
    Services --> Mappers
    Services --> Repositories
    Mappers --> Entities
    Repositories --> Entities
    Entities --> Hibernate
    Hibernate --> PostgreSQL
    TomEE --> Hibernate
    Services -. selected cache operations .-> Redis
    Services -. attachment content .-> Files
```

JAX-RS resources route API calls and bind/validate DTOs. CDI services coordinate business operations and transactions. Repositories access persistence through the container-managed `EntityManager`, while MapStruct mappers convert between DTOs and entities. Hibernate uses the `storePU` JTA persistence unit. TomEE supplies runtime resources; Redis and filesystem storage support selected integrations. This is one deployable application, not a set of independently deployed services.

For the request flow, component responsibilities, and full package map, see [Architecture](docs/architecture.md). Persistence details are in [Database](docs/database.md), and runtime settings are in [Configuration](docs/configuration.md).

## Implemented modules

| Module | Responsibilities |
| --- | --- |
| **Users** | User records, profiles, roles, and role relationships. |
| **Organization** | Organizations, branches, departments, and department membership. |
| **Catalog** | Product categories, parent/child categories, and products. |
| **Orders** | Order headers and items, order lifecycle actions, and delivery coordination. |
| **Inventory** | Inventory records, product quantities, low-stock queries, and stock transactions. |
| **Courier & Deliveries** | Courier records, delivery tracking, and delivery status transitions. |
| **Finance** | Banks, accounts, cashiers, cash/card/cheque payments, and financial transactions. |
| **Tickets** | User-owned tickets and ticket message history. |
| **Attachments** | Attachment metadata and filesystem-backed content upload and retrieval. |
| **Dashboard** | Operational record totals retrieved from the REST API. |

The UI supports English (LTR) and Persian (RTL) language selection. See the [frontend guide](src/main/webapp/README.md) for page structure, design conventions, and API usage.

## Package guide

Java sources are rooted at `src/main/java/com/black/blackincmegastore/`. Feature packages group REST resources, services, repositories, mappers, DTOs, and entities by business domain. The [architecture guide's package map](docs/architecture.md#package-map) explains the package structure and request flow in detail.

| Top-level package | Responsibility |
| --- | --- |
| `attachments` | Attachment metadata, REST operations, and filesystem-backed file storage. |
| `config` | CDI configuration, including the persistence context producer. |
| `core` | Shared entities, paging, API response support, exception mapping, repositories, and security utilities. |
| `delivery` | Courier and delivery operations and delivery lifecycle coordination. |
| `financials` | Banks, accounts, cashiers, payments, and financial transactions. |
| `integration.tomee` | TomEE datasource, environment, database, and JTA integration. |
| `inventories` | Inventory records, items, and stock transactions. |
| `orders` | Orders, order items, and order lifecycle operations. |
| `organization` | Organizations, branches, departments, department membership, and selected DTO caching. |
| `products` | Product categories, category hierarchy, and products. |
| `tickets` | Tickets and ticket message history. |
| `users` | Users, profiles, roles, permissions, and user-role associations. |

## Technology stack

| Area | Technology |
| --- | --- |
| Language and runtime | Java 25 |
| Enterprise platform | Jakarta EE 10 |
| Application server | Apache TomEE 10.3.0 WebProfile |
| Packaging and build | Maven WAR |
| REST | Jakarta REST (JAX-RS) |
| Persistence | Jakarta Persistence, Hibernate ORM, JTA |
| Database | PostgreSQL 19 |
| Connection pooling | HikariCP through a TomEE `DataSourceCreator` |
| Mapping | MapStruct |
| Cache | Optional Redis accessed with Jedis |
| Web UI | JSP, HTML, CSS, vanilla JavaScript |
| Container workflow | Dockerfile and Docker Compose |

## Database and persistence

`storePU` is a JTA persistence unit configured in [`persistence.xml`](src/main/resources/META-INF/persistence.xml). TomEE resources in [`resources.xml`](src/main/webapp/WEB-INF/resources.xml) provide `PostgresDS` and `PostgresNonJtaDS`; the custom datasource creator configures Hikari using environment-based database settings.

Entities inherit identity, optimistic-lock version, audit timestamps, and soft-delete state from `BaseEntity`. Domain relationships are represented with JPA associations and join tables. Hibernate currently uses `hbm2ddl.auto=update`, and the persistence unit declares an SQL load resource. Review [Database](docs/database.md) before deploying against an existing database; `update` is not a substitute for a reviewed migration and backup process.

## Security

The application hashes passwords through its Jakarta Security `PasswordHash` implementation backed by BCrypt. REST resources include declarative role annotations in selected areas, including user/role administration, inventory operations, and attachment operations.

These annotations express application access rules; effective enforcement depends on a correctly configured TomEE identity and security environment. The project does not define a login page or identity store in `web.xml`. Review [Security](docs/security.md) before exposing an instance beyond a trusted development network.

## Docker deployment

The multi-stage [Dockerfile](Dockerfile) builds the WAR using Java 25 and deploys it to the pinned TomEE WebProfile runtime. [Compose](compose.yaml) defines the `app` and `postgres` services; Redis is optional through the `cache` profile, with its health dependency supplied by [compose.cache.yaml](compose.cache.yaml).

```powershell
Copy-Item .env.example .env
# Edit .env locally with suitable values; never commit it.
docker compose config
docker compose up --build -d
```

By default, the application is available at `http://localhost:8080/` and the API base URL is `http://localhost:8080/api/v1`. Set `APP_PORT` in `.env` to select a different host port; Compose maps that loopback-only host port to container port `8080`. For example, `APP_PORT=8090` makes the application available at `http://localhost:8090/`.

To run with Redis and wait for its health check:

```powershell
docker compose -f compose.yaml -f compose.cache.yaml --profile cache up --build -d
```

PostgreSQL data and uploaded files use the named volumes `postgres-data` and `uploads-data`. PostgreSQL and Redis host ports bind to loopback. `docker compose down` stops and removes containers while retaining named volumes; avoid `down --volumes` unless data removal is explicitly intended. See [Docker deployment](docs/docker-deployment.md) and [Backup and restore](docs/backup-and-restore.md).

## Local development

Prerequisites are Java 25, Apache TomEE 10.3.0 WebProfile, and PostgreSQL. Build with Maven or the included Maven Wrapper:

```powershell
Copy-Item .env.example .env
# Set local values in .env before starting the application.
.\mvnw.cmd -DskipTests package
```

The WAR is written to `target/BlackIncMegaStore.war`. Choose one of these runtime modes:

### Run TomEE on the Windows host

Deploy the WAR to the local TomEE installation with `WEB-INF/resources.xml` available to TomEE. Configure the TomEE process with the database settings described in [Configuration](docs/configuration.md). The database host and port in `STORE_DB_URL` must be reachable from Windows. For PostgreSQL installed on the same machine, a typical URL is:

```text
STORE_DB_URL=jdbc:postgresql://localhost:5432/blackincmegastore_dev
```

Here, `5432` is only an example; use the port configured for your local PostgreSQL server. If PostgreSQL runs in Docker, connect through a host-published port reachable from Windows. The Compose service hostname `postgres` is DNS for containers on the Compose network; it is not generally resolvable by TomEE running directly on the Windows host.

Redis is optional. When TomEE runs on Windows, set `STORE_REDIS_HOST` and `STORE_REDIS_PORT` to the address and port reachable from the host. For Redis running locally, this is typically `localhost` and its configured listening port. The Compose hostname `redis` is intended for containers on the Compose network.

### Run the application with Docker Compose

Use the Docker workflow described above. Compose supplies `STORE_DB_URL` with the `postgres` service hostname and internal PostgreSQL port, so the application container can reach the database over the Compose network. Redis remains optional and is enabled with the `cache` profile.

The application initializer checks for the configured database and may attempt to create it if absent. Provision the database before starting with a least-privilege plan appropriate to the target environment.

## Environment configuration

The Docker setup uses `.env` for Compose interpolation. `.env.example` contains safe placeholders and is intended to be copied, not used as production credentials. The project `.gitignore` excludes `.env`.

Key settings include `STORE_DB_URL`, `STORE_DB_USER`, `STORE_DB_PASSWORD`, `STORE_DB_NAME`, `APP_PORT`, and `STORE_UPLOAD_DIR`. Compose supplies the internal Redis address as `redis:6379`; the local host publication ports are configurable. Full precedence and runtime behavior are documented in [Configuration](docs/configuration.md).

## File storage and Redis

Attachment bytes are written to the filesystem under generated internal names; metadata is stored in PostgreSQL. `STORE_UPLOAD_DIR` selects the storage directory. Compose mounts `uploads-data` at `/var/lib/blackinc/uploads`, so replacing the app container does not remove uploaded files.

Redis caches organization and department DTOs for a limited time. Cache failures fall back to persistence reads; Redis is not the system of record. The default Compose workflow leaves Redis disabled. Use the cache profile when you want the service running.

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. For security-sensitive reports, follow [SECURITY.md](SECURITY.md).

## License

This project is licensed under the [MIT License](LICENSE).

Copyright (c) 2026 Siyavash Afeilyzadeh.

The MIT License permits use, copying, modification, distribution, sublicensing, and commercial use, subject to its terms and conditions.

Third-party components and dependencies remain subject to their respective licenses.

## Author and copyright holder

- **Project:** BlackIncMegaStore
- **Author / copyright holder:** Siyavash Afeilyzadeh
- **License:** MIT
