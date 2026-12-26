# Clean Architecture and CQRS in Rust: Building a REST API with Axum, PostgreSQL, Kafka and Elasticsearch

**Alexander Bryksin** · [GitHub](https://github.com/AleksK1NG) · [LinkedIn](https://www.linkedin.com/in/alexander-bryksin/)

[Run with Docker Compose](documentation/docker_compose.md) · [Follow an order in Swagger UI](#running-the-application) · [Import and run the Postman collection](postman/README.md) · [License and attribution](#license-and-attribution)

## Prerequisites

- **Docker Compose** — Install Docker with the Compose plugin and GNU Make. The Docker build includes Rust.
- **IDE or Cargo** — Also install Rust 1.99 or later with Cargo, a C/C++ toolchain and Perl to build the native dependencies. On Windows, use a Linux environment such as WSL2.
- **Smoke checks** — Install Bash, `curl`, `jq` and `uuidgen` on the host.

For the full walkthrough with search and observability, I suggest starting with 4 CPUs and 10 GiB of memory allocated to Docker Desktop. In one local run, the containers together used about 6.1 GiB after startup with a single order. Allow extra memory for builds and load tests. If resources are limited, `make docker-up` runs the checkout and payment flows without search or monitoring.

## Quick start

**Use a fresh database for this version.** If you ran an older demo, stop it and run `export COMPOSE_PROJECT=orders_checkout` before using Make. Choose an unused name and keep it for all commands in the same terminal. This preserves the old volumes and avoids a SQLx checksum mismatch for migration `0001`.

**Using an IDE?** Run `make docker-compose up`, then start `orders_service` from the repository root. Open [Swagger UI on port 8080](http://127.0.0.1:8080/swagger-ui/) or select **Orders — Local** in Postman. No environment variables are required.

Run `make help` from the repository root to see all commands. To run Orders inside Docker instead, use **`make docker-up-search`** with Docker Compose and Make.

| Workflow | Start | Orders port | Stop |
| --- | --- | --- | --- |
| [IDE with search and observability](documentation/run_local.md) | `make docker-compose up`, then run `orders_service` in your IDE | 8080 | Stop Orders, then `make docker-compose down` |
| Cargo | `make local-up` or `make local-up-search` | 8080 | Ctrl+C, then `make local-down` |
| Docker Compose | `make docker-up` | 18080 | `make docker-down` |
| Docker Compose with search and observability | `make docker-up-search` | 18080 | `make docker-down` |
| [Minikube](documentation/k8s_minikube.md) | `make k8s-up`, then `make k8s-forward` | 18080 | `make k8s-stop` |

Open Swagger UI on [port 8080](http://127.0.0.1:8080/swagger-ui/) or [port 18080](http://127.0.0.1:18080/swagger-ui/).

## Introduction

Hi everyone!

This turned out to be quite a long and detailed article. I wanted to take the time to walk you through the implementation, explain the decisions I made along the way and discuss some of the problems we had to solve. I hope you’ll find it both interesting and useful, and that some of these ideas will come in handy in your own projects.

In this article, I’d like to show you how I would implement an orders microservice in Rust using Clean Architecture and CQRS. We’ll build a REST API with Axum and Tokio, store orders in PostgreSQL and use Kafka to keep a search index in Elasticsearch up to date.

To give you an idea of how I’d design this service for production, let’s look at what can happen when a customer pays for an order.

Imagine you’re ordering two MacBooks for your team. You click **Pay** and a few seconds later your bank sends you a notification that your card has been charged. You refresh the order page. It still says “Payment pending.” Would you click **Pay** again?

Now let’s look at it from our side. Billing processed the payment, but our service never received the response. How do we find out whether the customer paid? What if our service restarts in the meantime? And how do we make sure we don’t charge the custome

[...截断...]

r twice?

I find it much easier to understand the architecture of an application when I can follow one business scenario through the code. So let’s go back to the moment you placed that order. You can follow along in the [GitHub repository](https://github.com/AleksK1NG/Rust_Clean_Architecture_CQRS).

We’ll follow the HTTP request from the Axum controller to the use case. I’ll show you why I call Catalog before opening a database transaction, how the domain model calculates the total and how we save the order and its outbox event in the same PostgreSQL transaction. Then we’ll follow that event through Kafka and see how the order becomes searchable in Elasticsearch.

When we confirm the order, we’ll look at what happens if two requests try to change its status at the same time. Then we’ll come back to the **Pay** button, [make Billing drop a response](#what-happens-when-billing-loses-the-response) and watch the worker recover the payment.

Here is the architecture of the application.

<a href="assets/orders_architecture.svg"><img src="assets/orders_architecture.svg" alt="Orders HTTP and background processing with Catalog, Billing, PostgreSQL, Kafka and Elasticsearch." width="800"></a>

For simplicity I have the REST controllers, outbox publisher, Kafka consumers and billing worker in the same Rust application. We can run several instances. In the local environment Catalog and Billing are HTTP stubs. You can run the [complete example](#running-the-application) with Docker Compose.

### In this article

If you’re here for Clean Architecture, follow [the order creation flow](#creating-an-order) from the HTTP controller to PostgreSQL. If you’d like to run the example first, start with [the checkout requests](#running-the-application). For the Rust types, jump to [the domain model](#the-order-domain-model). For failure recovery, start with [the outbox](#transactional-outbox) or [payments and refunds](#payments-and-refunds).

- [Clean Architecture and CQRS](#clean-architecture-and-cqrs) and [project structure](#project-structure)
- [HTTP middleware](#http-request-processing) and [async context](#async-context-propagation)
- [Creating an order](#creating-an-order) and [calling Catalog](#http-clients)
- Confirming an order in the [HTTP controller](#confirming-an-order-the-http-controller) and the [use case](#confirming-an-order-the-use-case)
- [The order domain model](#the-order-domain-model), [newtypes and value objects](#newtypes-and-value-objects) and [ports and adapters](#ports-and-adapters)
- [PostgreSQL schema](#postgresql-schema), [persistence and transactions](#persisting-orders-in-postgresql) and [dependency injection](#wiring-everything-together)
- [Transactional Outbox](#transactional-outbox), [Kafka publisher](#domain-events-and-kafka) and [the Elasticsearch read model](#cqrs-and-elasticsearch)
- [Payments and refunds](#payments-and-refunds) and [what happens if the customer clicks Pay again](#what-happens-if-the-customer-clicks-pay-again)
- [Tracing and monitoring](#observability), [application lifecycle](#application-lifecycle) and [deployment](#docker-and-kubernetes)
- [Testing](#testing) and [running the application](#running-the-application)
- [Do we need all of this for every microservice?](#do-we-need-all-of-this-for-every-microservice)
- [Appendix: My PostgreSQL and async context libraries](#appendix-my-postgresql-and-async-context-libraries)

## Technology stack

The main dependencies I used in this project are the following.

| Dependency | Where I use it |
| --- | --- |
| Tokio, Axum and Tower | HTTP server, middleware and background tasks |
| Serde and Utoipa | Request and response DTOs, serialization and OpenAPI |
| reqwest | Catalog and Billing clients |
| deadpool-postgres and tokio-postgres | Connection pool, transactions and queries |
| SQLx | Database migrations |
| rdkafka | Kafka producer and consumers |
| Elasticsearch | Indexing commercial snapshots and searching titles, descriptions and models |
| trac