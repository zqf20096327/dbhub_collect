# 📦 Courier Logistic Tracking System — REST API

![Java](https://img.shields.io/badge/Java-21-orange?logo=openjdk&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring%20Boot-4.1.0-6DB33F?logo=springboot&logoColor=white)
![Spring Data JPA](https://img.shields.io/badge/Spring%20Data-JPA-6DB33F?logo=spring&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.x-4479A1?logo=mysql&logoColor=white)
![OpenAPI](https://img.shields.io/badge/OpenAPI-Swagger%20UI-85EA2D?logo=swagger&logoColor=black)
![Maven](https://img.shields.io/badge/Build-Maven-C71A36?logo=apachemaven&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-31%20passing-brightgreen)

A backend **REST API for a courier and logistics tracking system** built with **Java 21** and **Spring Boot 4**. It manages customers, warehouses, delivery agents, shipments, parcels, payments, and tracking history — from shipment creation and automatic price calculation to status updates, delivery-agent assignment, and full tracking timelines.

The project follows a clean **layered architecture** (`Controller → Service → Repository → Entity`), uses **Bean Validation** for request validation, and returns every response in a consistent `ResponseStructure<T>` envelope.

---

## 📑 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Architecture](#-architecture)
- [Database Design](#-database-design)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Configuration](#-configuration)
- [Deployment](#-deployment)
- [Live Demo — Verify the Deployed API](#-live-demo--verify-the-deployed-api)
- [API Reference](#-api-reference)
- [Sample Requests](#-sample-requests)
- [Shipping Price Calculation](#-shipping-price-calculation)
- [Shipment Status Lifecycle](#-shipment-status-lifecycle)
- [Validation & Business Rules](#-validation--business-rules)
- [Error Handling](#-error-handling)
- [Tests](#-tests)
- [Roadmap](#-roadmap)
- [Author](#-author)

---

## ✨ Features

- 👤 **Customer Management** — create, fetch, search by email or phone, partially update, and delete customers.
- 🏬 **Warehouse Management** — create, fetch, update, delete, and filter warehouses by location or minimum capacity.
- 🚚 **Delivery Agent Management** — manage agents with vehicle details, availability, and ratings; search by phone, vehicle, or minimum rating.
- 📦 **Shipment Management** — create shipments with nested parcel and payment details, fetch by tracking number, customer, warehouse, delivery agent, status, route, or delivery date.
- 💰 **Automatic Shipping Price Calculation** — the server calculates the shipping cost from parcel weight and fragility; the client never sends the amount.
- 🔄 **Validated Shipment Lifecycle** — status transitions are enforced through a state machine (`PENDING → PICKED_UP → IN_TRANSIT → OUT_FOR_DELIVERY → DELIVERED`, with `CANCELLED` allowed before completion).
- 🧾 **Tracking History** — every shipment automatically gets a `SHIPMENT_CREATED` event, and new tracking events can be added and queried per shipment or by tracking number.
- 💳 **Payments** — payment records are created with each shipment and their status can be updated (`PENDING`, `SUCCESS`, `FAILED`, `REFUNDED`).
- 🧩 **Parcels** — parcel details (type, weight, fragile flag) are stored with the shipment and can be queried or filtered by type.
- ✅ **Bean Validation & Global Exception Handling** — request validation on entities plus a centralized `@RestControllerAdvice` that maps every exception to the right HTTP status.
- 🔐 **Audit & Concurrency Fields** — every entity inherits `createdAt`, `updatedAt`, and an optimistic-locking `version` from `BaseEntity`.
- ⚡ **Optimized Queries** — `@EntityGraph` on shipment lookups fetches related entities in a single query, with database indexes on status, dates, and foreign keys.
- 🗄️ **Profile-Based Configuration** — separate `dev`, `prod`, and `test` profiles with environment-variable overrides.
- 📖 **OpenAPI / Swagger UI** — interactive API documentation generated with springdoc.
- 🩺 **Actuator Health Endpoints** — health, info, and metrics endpoints for monitoring.
- 🧪 **Automated Tests** — 31 JUnit 5 tests covering pricing rules, status transitions, error handling, and API integration flows on an in-memory H2 database.

---

## 🛠️ Tech Stack

| Category | Technology |
|---|---|
| **Language** | Java 21 |
| **Framework** | Spring Boot 4.1.0 (Spring Web MVC) |
| **Data Access** | Spring Data JPA, Hibernate ORM |
| **Database** | MySQL 8.x (H2 in-memory database for tests) |
| **Validation** | Jakarta Bean Validation (`spring-boot-starter-validation`) |
| **API Documentation** | springdoc-openapi 3.1.1 (Swagger UI) |
| **Monitoring** | Spring Boot Actuator (`health`, `info`, `metrics`) |
| **Boilerplate Reduction** | Lombok |
| **Build Tool** | Apache Maven (Maven Wrapper included) |
| **Testing** | JUnit 5, Mockito, AssertJ, Spring MockMvc, H2 |
| **Developer Tooling** | Spring Boot DevTools |
| **Architecture** | Layered — Controller, Service, Repository, Entity |
| **Response Format** | Generic `ResponseStructure<T>` wrapper |

---

## 🏗️ Architecture

```text
Client (Postman / Swagger UI / cURL)
               │
               ▼
      Controller Layer             @RestController  (/api/**)
   Customer, Warehouse, DeliveryAgent, Shipment,
       Payment, Parcel, TrackingHistory
               │
               ▼
        Service Layer              Business rules, pricing, validation,
   @Transactional boundaries       status-transition checks
               │
               ▼
       Repository Layer            Spring Data JPA (+ @EntityGraph)
               │
               ▼
        MySQL Database
```

**Cross-cutting concerns**

- **`ResponseStructure<T>`** — every response uses `{ "statusCode", "message", "data" }`.
- **`GlobalExceptionHandler`** — `@RestControllerAdvice` that converts domain exceptions, validation errors, malformed JSON, and data-integrity conflicts into structured error responses.
- **`BaseEntity`** — mapped superclass providing `createdAt`, `updatedAt`, and `@Version` optimistic locking on every entity.
- **Constructor injection** — controllers and services use `@RequiredArgsConstructor` with `final` dependencies.
- **`PricingService`** — isolated, unit-tested pricing logic using `BigDecimal` for money.

---

## 🗄️ Database Design

```mermaid
erDiagram
    CUSTOMER ||--o{ SHIPMENT : "places"
    WAREHOUSE ||--o{ SHIPMENT : "handles"
    DELIVERY_AGENT ||--o{ SHIPMENT : "delivers"
    SHIPMENT ||--|| PAYMENT : "has"
    SHIPMENT ||--|| PARCEL : "contains"
    SHIPMENT ||--o{ TRACKING_HISTORY : "logs"

    CUSTOMER {
        int customer_id PK
        string customer_name
        string customer_email UK
        string customer_phone_number UK
        string customer_address
    }

    WAREHOUSE {
        int warehouse_id PK
        string warehouse_name
        string warehouse_location
        int capacity
        string warehouse_phone_number UK
    }

    DELIVERY_AGENT {
        int delivery_id PK
        string name
        string phone_number UK
        string vehicle_number UK
        boolean available
        decimal rating
    }

    SHIPMENT {
        int shipment_id PK
        string tracking_number UK
        string source
        string destination
        datetime shipment_date_time
        date delivery_date
        string status
        int customer_id FK
        int warehouse_id FK
        int delivery_agent_id FK
    }

    PARCEL {
        int parcel_id PK
        string parcel_type
        boolean fragile
        int weight
        int shipment_id FK
    }

    PAYMENT {
        int payment_id PK
        decimal amount
        string payment_type
        string payment_status
        datetime payment_date_time
        int shipment_id FK
    }

    TRACKING_HISTORY {
        int tracking_history_id PK
        string location
        string remarks
        string tracking_status
        int shipment_id FK
    }
```

**Relationships**

- `Customer → Shipment` — **One-to-Many** (a customer can have many shipments).
- `Warehouse → Shipment` — **One-to-Many** (a warehouse handles many shipments).
- `DeliveryAgent → Shipment` — **One-to-Many** (an agent can be assigned many shipments).
- `Shipment ↔ Parcel` — **One-to-One** (cascade `ALL`).
- `Shipment ↔ Payment` — **One-to-One** (cascade `ALL`).
- `Shipment → TrackingHistory` — **One-to-Many** (cascade `ALL`, `orphanRemoval = true`).

**Database indexes**

- `shipment`: `status`, `delivery_date`, `customer_id`, `warehouse_id`, `delivery_agent_id`
- `tracking_history`: `shipment_id`, `tracking_status`

**Audit columns (all entities)**

| Column | Purpose |
|---|---|
| `created_at` | Set automatically on insert (`@CreationTimestamp`) |
| `updated_at` | Updated automatically on every change (`@UpdateTimestamp`) |
| `version` | Optimistic locking (`@Version`) |

---

## 📁 Project Structure

```text
Courier-Logistic-Tracking-System/
├── .mvn/
│   └── wrapper/
├── .dockerignore
├── .env.example
├── Dockerfile
├── docker-compose.yml
├── mvnw
├── mvnw.cmd
├── pom.xml
├── README.md
└── src/
    ├── main/
    │   ├── java/com/logistic/courier/
    │   │   ├── CourierLogisticTrackingSystemApplication.java
    │   │   ├── config/
    │   │   │   └── WebConfig.java
    │   │   ├── controller/
    │   │   │   ├── CustomerController.java
    │   │   │   ├── DeliveryAgentController.java
    │   │   │   ├── ParcelController.java
    │   │   │   ├── PaymentController.java
    │   │   │   ├── ShipmentController.java
    │   │   │   ├── TrackingHistoryController.java
    │   │   │   └── WarehouseController.java
    │   │   ├── entity/
    │   │   │   ├── BaseEntity.java
    │   │   │   ├── Customer.java
    │   │   │   ├── DeliveryAgent.java
    │   │   │   ├── Parcel.java / ParcelType.java
    │   │   │   ├── Payment.java / PaymentStatus.java / PaymentType.java
    │   │   │   ├── Shipment.java / ShipmentStatus.java
    │   │   │   ├── TrackingHistory.java / TrackingStatus.java
    │   │   │   └── Warehouse.java
    │   │   ├── exception/
    │   │   │   ├── GlobalExceptionHandler.java
    │   │   │   ├── AgentUnavailableException.java
    │   │   │   ├── DuplicateResourceException.java
    │   │   │   ├── InvalidInputException.java
    │   │   │   ├── InvalidStatusException.java
    │   │   │   ├── ResourceInUseException.java
    │   │   │   └── ResourceNotFoundException.java
    │   │   ├── repository/
    │   │   │   ├── CustomerRepository.java
    │   │   │   ├── DeliveryAgentRepository.java
    │   │   │   ├── ParcelRepository.java
    │   │   │   ├── PaymentRepository.java
    │   │   │   ├── ShipmentRepository.java
    │   │   │   ├── TrackingHistoryRepository.java
    │   │   │   └── WarehouseRepository.java
    │   │   ├── service/
    │   │   │   ├── CustomerService.java
    │   │   │   ├── DeliveryAgentService.java
    │   │   │   ├── ParcelService.java
    │   │   │   ├── PaymentService.java
    │   │   │   ├── PricingService.java
    │   │   │   ├── ShipmentService.java
    │   │   │   ├── TrackingHistoryService.java
    │   │   │   └── WarehouseService.java
    │   │   └── util/
    │   │       └── ResponseStructure.java
    │   └── resources/
    │       ├── application.yml
    │       ├── application-dev.yml
    │       └── application-prod.yml
    └── test/
        ├── java/com/logistic/courier/
        │   ├── CourierLogisticTrackingSystemApplicationTests.java
        │   ├── controller/
        │   │   ├── CustomerApiIntegrationTest.java
        │   │   └── ShipmentApiIntegrationTest.java
        │   ├── entity/ShipmentStatusTest.java
        │   └── service/PricingServiceTest.java
        └── resources/
            └── application-test.yml
```

---

## 🚀 Getting Started

### Prerequisites

- **Java 21** (JDK)
- **MySQL 8.x** running on `localhost:3306` (the `test` profile uses H2, so MySQL is not required for tests)
- **Maven** — optional, because the Maven Wrapper (`mvnw` / `mvnw.cmd`) is included

### 1. Clone the repository

```bash
git clone https://github.com/AKXY006/Courier-Logistic-Tracking-Management.git
cd Courier-Logistic-Tracking-Management
```

### 2. Create the database (optional)

The default JDBC URL includes `createDatabaseIfNotExist=true`, so MySQL creates the database automatically if the user has permission. Otherwise, create it manually:

```sql
CREATE DATABASE courier_logistics CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 3. Configure the database (optional)

Local development defaults live in `src/main/resources/application-dev.yml` (`root` / `root` on `localhost:3306`). Production requires `DB_URL`, `DB_USERNAME`, and `DB_PASSWORD` environment variables to be set. Override them instead of editing the files:

**Windows PowerShell**

```powershell
$env:DB_URL="jdbc:mysql://localhost:3306/courier_logistics?createDatabaseIfNotExist=true&useSSL=false&allowPublicKeyRetrieval=true&serverTimezone=UTC"
$env:DB_USERNAME="root"
$env:DB_PASSWORD="root"
```

**Linux / macOS**

```bash
export DB_URL="jdbc:mysql://localhost:3306/courier_logistics?createDatabaseIfNotExist=true&useSSL=false&allowPublicKeyRetrieval=true&serverTimezone=UTC"
export DB_USERNAME=root
export DB_PASSWORD=root
```

### 4. Run the application

**Windows**

```powershell
.\mvnw.cmd spring-boot:run
```

**Linux / macOS**

```bash
./mvnw spring-boot:run
```

The API will be available at 👉 **http://localhost:8080**

### 5. Build and run the JAR (optional)

```powershell
.\mvnw.cmd clean package
java -jar target\courier-logistic-tracking-system-0.0.1-SNAPSHOT.jar
```

### Useful URLs

| Purpose | URL |
|---|---|
| Swagger UI | `http://localhost:8080/swagger-ui.html` |
| OpenAPI JSON | `http://localhost:8080/v3/api-docs` |
| Health check | `http://localhost:8080/actuator/health` |
| Metrics | `http://localhost:8080/actuator/metrics` |
| Info | `http://localhost:8080/actuator/info` |

---

## ⚙️ Configuration

### Profiles

The default active profile is **`dev`** (`spring.profiles.default: dev`).

| Profile | Purpose | Behavior |
|---|---|---|
| `dev` (default) | Local development | Local MySQL defaults, `ddl-auto=update`, SQL logging enabled |
| `prod` | Production | DB env vars required, `ddl-auto=validate`, Swagger disabled, only `/actuator/health` exposed |
| `test` | Automated tests | In-memory H2 (MySQL compatibility mode), `ddl-auto=create-drop` |

Activate a profile with an environment variable or a command-line argument:

```powershell
$env:SPRING_PROFILES_ACTIVE="prod"
java -jar target\courier-logistic-tracking-system-0.0.1-SNAPSHOT.jar
```

### Environment variables

| Variable | Description | Default |
|---|---|---|
| `DB_URL` | JDBC connection URL | Required in prod; local MySQL URL in dev |
| `DB_USERNAME` | Database username | Required in prod; `root` in dev |
| `DB_PASSWORD` | Database password | Required in prod; `root` in dev |
| `DB_POOL_MAX_SIZE` | HikariCP maximum pool size | `10` |
| `DB_POOL_MIN_IDLE` | HikariCP minimum idle connections | `2` |
| `PORT` | HTTP server port (Render/Railway style) | `8080` |
| `SERVER_PORT` | HTTP server port (fallback when `PORT` is unset) | `8080` |
| `JPA_DDL_AUTO` | Hibernate schema generation mode | `update` (dev), `validate` (prod) |
| `SPRING_PROFILES_ACTIVE` | Active Spring profile | `dev` |
| `FRONTEND_URL` | Comma-separated allowed CORS origins | `http://localhost:3000` |

---

## 🚢 Deployment

### Docker Compose (API + MySQL)

```bash
cp .env.example .env   # optional: customize values
docker compose up --build
```

- API: `http://localhost:8080`
- MySQL: `localhost:3306` (persisted in the `mysql_data` volume)
- Compose uses `SPRING_PROFILES_ACTIVE=prod`; on first startup `JPA_DDL_AUTO` defaults to `update` so tables are created automatically. Switch `JPA_DDL_AUTO=validate` after the schema exists.

### Live deployment (Render + TiDB Cloud)

- **API base URL:** https://courier-logistic-api.onrender.com
- **Swagger UI:** https://courier-logistic-api.onrender.com/swagger-ui.html
- **Health check:** https://courier-logistic-api.onrender.com/actuator/health

Hosted on Render (Docker, Singapore, free instance) with a TiDB Cloud Starter MySQL-compatible database. Free Render instances sleep after 15 minutes of inactivity, so the first request may take ~50 seconds.

### Live Demo — Verify the Deployed API

Follow these steps in order to confirm the deployed project is running. No login or API key is required.

#### Step 1: Open the project link

Open **https://courier-logistic-api.onrender.com** in any browser.

- The root URL automatically redirects to the **Swagger UI** page, so you see the full list of API endpoints instead of a 404 page.
- If the free Render instance was asleep, the first request can take 50–90 seconds or briefly show `502`. Wait a moment and refresh the page.

#### Step 2: Check the health endpoint

Open **https://courier-logistic-api.onrender.com/actuator/health**

```json
{"status":"UP"}
```

`UP` means the Spring Boot application is live and connected to its database.

#### Step 3: Test APIs from Swagger UI

On **https://courier-logistic-api.onrender.com/swagger-ui.html**:

1. Find any `GET` endpoint (for example `GET /api/customers`).
2. Click **Try it out**.
3. Click **Execute**.
4. Check the **Response body** — it returns live data from the cloud TiDB database.

The database is pre-seeded with demo data: **60 customers, 15 warehouses, 45 delivery agents, 80 shipments, 80 parcels, 80 payments, and 360 tracking events**. Sample tracking numbers: `CRT-2026-0001` to `CRT-2026-0080`.

#### Step 4: Open live API URLs directly

You can also open these links in a browser to see real JSON responses:

| What it proves | Live URL |
|---|---|
| Application is healthy | https://courier-logistic-api.onrender.com/actuator/health |
| Interactive API documentation | https://courier-logistic-api.onrender.com/swagger-ui.html |
| Raw OpenAPI specification | https://courier-logistic-api.onrender.com/v3/api-docs |
| Sample shipment by tracking number | https://courier-logistic-api.onrender.com/api/shipments/tracking/CRT-2026-0001 |
| Sample tracking timeline | https://courier-logistic-api.onrender.com/api/tracking-history/tracking/CRT-2026-0001 |
| All customers (60) | https://courier-logistic-api.onrender.com/api/customers |
| All shipments (80) | https://courier-logistic-api.onrender.com/api/shipments |
| All warehouses (15) | https://courier-logistic-api.onrender.com/api/warehouses |
| All delivery agents (45) | https://courier-logistic-api.onrender.com/api/delivery-agents |
| All payments (80) | https://courier-logistic-api.onrender.com/api/payments |
| All parcels (80) | https://courier-logistic-api.onrender.com/api/parcels |
| All tracking events (360) | https://courier-logistic-api.onrender.com/api/tracking-history |

#### Step 5: What each API does

| API group | Base path | What it does | Live link |
|---|---|---|---|
| Health | `/actuator/health` | Reports whether the app and database connection are `UP` | https://courier-logistic-api.onrender.com/actuator/health |
| Customers | `/api/customers` | Create, list, fetch, search (by email/phone), update, and delete customers | https://courier-logistic-api.onrender.com/api/customers |
| Warehouses | `/api/warehouses` | Manage warehouses; filter by location or minimum capacity | https://courier-logistic-api.onrender.com/api/warehouses |
| Delivery Agents | `/api/delivery-agents` | Manage delivery agents; search by phone, vehicle number, or rating | https://courier-logistic-api.onrender.com/api/delivery-agents |
| Shipments | `/api/shipments` | Create shipments (auto-creates parcel, payment, first tracking event); search by tracking number, customer, warehouse, agent, status, route, or delivery date; update status; reassign agent/warehouse | https://courier-logistic-api.onrender.com/api/shipments |
| Tracking | `/api/shipments/tracking/{trackingNumber}` | Returns the shipment for a given tracking number | https://courier-logistic-api.onrender.com/api/shipments/tracking/CRT-2026-0001 |
| Tracking History | `/api/tracking-history` | List tracking events; filter by status or tracking number | https://courier-logistic-api.onrender.com/api/tracking-history |
| Payments | `/api/payments` | List payments, get payment by ID, update payment status, delete unpaid payments | https://courier-logistic-api.onrender.com/api/payments |
| Parcels | `/api/parcels` | List parcels, get parcel by ID, filter by parcel type, delete unlinked parcels | https://courier-logistic-api.onrender.com/api/parcels |

> **Note:** `GET` requests are safe for anyone to try. `POST`, `PATCH`, and `DELETE` requests change or remove data in the live demo database, so avoid using them while sharing the link with others.

### Deploying the JAR to a cloud platform

```bash
./mvnw clean package
SPRING_PROFILES_ACTIVE=prod java -jar target/courier-logistic-tracking-system-0.0.1-SNAPSHOT.jar
```

Required environment variables in production:

- `SPRING_PROFILES_ACTIVE=prod`
- `DB_URL` (use `sslMode=REQUIRED` for managed MySQL), `DB_USERNAME`, `DB_PASSWORD`
- `PORT` if the platform provides one (Render/Railway set it automatically)
- `FRONTEND_URL` when the frontend is hosted on a different origin
- `JPA_DDL_AUTO=validate` once the schema has been created (use `update` once for the first boot or apply migrations)

Notes:

- Reverse-proxy headers are enabled (`server.forward-headers-strategy=framework`).
- Health endpoint: `/actuator/health` (readiness: `/actuator/health/readiness`, liveness: `/actuator/health/liveness`).
- Swagger/OpenAPI and non-health actuator endpoints are disabled in `prod`.
- Use `.env.example` as the reference for all supported variables.

---

## 📡 API Reference

**Base path:** `/api` · **Content type:** `application/json`

### Response Format

**Success**

```json
{
  "statusCode": 200,
  "message": "Customer retrieved successfully.",
  "data": { }
}
```

**Error** (`data` is `null`)

```json
{
  "statusCode": 404,
  "message": "Customer not found with id: 999999",
  "data": null
}
```

- `POST` endpoints return `201 Created` and a `Location` header pointing to the new resource.
- Request and response bodies use the JPA entities directly (no DTO layer) with validation annotations on the entities.
- List endpoints return a JSON array in `data` (no pagination).
- Unknown JSON fields are ignored; invalid enum values and malformed JSON are rejected with `400 Bad Request`.
- All write operations run inside `@Transactional` service methods; money and ratings use `BigDecimal`.

### 👤 Customers — `/api/customers`

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/customers` | Create a customer |
| `GET` | `/api/customers` | List all customers |
| `GET` | `/api/customers/{customerId}` | Get a customer by ID |
| `GET` | `/api/customers/by-email/{email}` | Find a customer by email |
| `GET` | `/api/customers/by-phone/{phoneNumber}` | Find a customer by phone number |
| `PATCH` | `/api/customers/{customerId}` | Partially update a customer |
| `DELETE` | `/api/customers/{customerId}` | Delete a customer (blocked if shipments exist) |

### 🏬 Warehouses — `/api/warehouses`

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/warehouses` | Create a warehouse |
| `GET` | `/api/warehouses` | List all warehouses |
| `GET` | `/api/warehouses?location={location}` | Filter by location (case-insensitive) |
| `GET` | `/api/warehouses?capacity={capacity}` | Filter warehouses with capacity **greater than** the given value |
| `GET` | `/api/warehouses/{warehouseId}` | Get a warehouse by ID |
| `PATCH` | `/api/warehouses/{warehouseId}` | Partially update a warehouse |
| `DELETE` | `/api/warehouses/{warehouseId}` | Delete a warehouse (blocked if shipments exist) |

> `location` and `capacity` cannot be combined in the same request — providing both returns `400 Bad Request`.

### 🚚 Delivery Agents — `/api/delivery-agents`

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/delivery-agents` | Create a delivery agent |
| `GET` | `/api/delivery-agents` | List all delivery agents |
| `GET` | `/api/delivery-agents/{deliveryId}` | Get an agent by ID |
| `GET` | `/api/delivery-agents/by-phone/{phoneNumber}` | Find an agent by phone number |
| `GET` | `/api/delivery-agents/by-vehicle/{vehicleNumber}` | Find an agent by vehicle number |
| `GET` | `/api/delivery-agents/by-rating/{rating}` | Find agents with rating **greater than** the given value |
| `PATCH` | `/api/delivery-agents/{deliveryId}` | Partially update an agent |
| `DELETE` | `/api/delivery-agents/{deliveryId}` | Delete an agent (blocked if shipments exist) |

### 📦 Shipments — `/api/shipments`

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/shipments` | Create a shipment (also creates its parcel, payment, and first tracking event) |
| `GET` | `/api/shipments` | List all shipments |
| `GET` | `/api/shipments/{shipmentId}` | Get a shipment by ID |
| `GET` | `/api/shipments/tracking/{trackingNumber}` | Find a shipment by tracking number |
| `GET` | `/api/shipments/customer/{customerId}` | Shipments for a customer |
| `GET` | `/api/shipments/warehouse/{warehouseId}` | Shipments handled by a warehouse |
| `GET` | `/api/shipments/delivery-agent/{deliveryAgentId}` | Shipments assigned to a delivery agent |
| `GET` | `/api/shipments/status/{status}` | Filter shipments by status |
| `GET` | `/api/shipments/route?source={source}&destination={destination}` | Filter by route (case-insensitive) |
| `GET` | `/api/shipments/delivery-date/{yyyy-MM-dd}` | Filter by delivery date |
| `PATCH` | `/api/shipments/{shipmentId}/status` | Update shipment status (validated transitions) |
| `PATCH` | `/api/shipments/{shipmentId}/delivery-agent` | Reassign the delivery agent |
| `PATCH` | `/api/shipments/{shipmentId}/warehouse` | Reassign the warehouse |
| `GET` | `/api/shipments/{shipmentId}/tracking-history` | List tracking events of a shipment |
| `POST` | `/api/shipments/{shipmentId}/tracking-history` | Add a tracking event to a shipment |
| `DELETE` | `/api/shipments/{shipmentId}` | Delete a shipment with its parcel, payment, and tracking history |

**Server-controlled fields on creation**

- `shipmentId`, `status` (`PENDING`), and `shipmentDateTime` are set by the server.
- `payment.amount` is calculated by `PricingService`, `payment.paymentStatus` is set to `PENDING`, and `payment.paymentDateTime` is stamped by the server.
- An initial tracking event (`SHIPMENT_CREATED`) is added automatically at the shipment's source location.

### 💳 Payments — `/api/payments`

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/payments` | List all payments |
| `GET` | `/api/payments/{paymentId}` | Get a payment by ID |
| `PATCH` | `/api/payments/{paymentId}/status` | Update payment status |
| `DELETE` | `/api/payments/{paymentId}` | Delete a payment (blocked if linked to a shipment) |

### 🧩 Parcels — `/api/parcels`

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/parcels` | List all parcels |
| `GET` | `/api/parcels/{parcelId}` | Get a parcel by ID |
| `GET` | `/api/parcels/type/{parcelType}` | Filter parcels by type |
| `DELETE` | `/api/parcels/{parcelId}` | Delete a parcel (blocked if it belongs to a shipment) |

### 🧾 Tracking History — `/api/tracking-history`

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/tracking-history` | List all tracking events |
| `GET` | `/api/tracking-history/{trackingHistoryId}` | Get a tracking event by ID |
| `GET` | `/api/tracking-history/status/{status}` | Filter events by tracking status |
| `GET` | `/api/tracking-history/tracking/{trackingNumber}` | All events for a tracking number |

> Tracking history is append-only — individual tracking events cannot be deleted.

### Enumerations

| Enum | Values |
|---|---|
| `ParcelType` | `DOCUMENT`, `PARCEL`, `ELECTRONICS`, `FOOD`, `MEDICINE` |
| `PaymentType` | `CASH`, `CREDIT_CARD`, `DEBIT_CARD`, `UPI`, `NET_BANKING` |
| `PaymentStatus` | `PENDING`, `SUCCESS`, `FAILED`, `REFUNDED` |
| `ShipmentStatus` | `PENDING`, `PICKED_UP`, `IN_TRANSIT`, `OUT_FOR_DELIVERY`, `DELIVERED`, `CANCELLED` |
| `TrackingStatus` | `SHIPMENT_CREATED`, `PICKED_UP`, `IN_TRANSIT`, `ARRIVED_AT_WAREHOUSE`, `OUT_FOR_DELIVERY`, `DELIVERED`, `DELIVERY_FAILED`, `RETURNED`, `CANCELLED` |

---

## 🧪 Sample Requests

> On Windows PowerShell, use `curl.exe` instead of `curl`. All examples assume the app is running on `http://localhost:8080`.

### 1. Create a customer

```bash
curl -X POST http://localhost:8080/api/customers \
  -H "Content-Type: application/json" \
  -d '{
    "customerName": "Asha Rao",
    "customerEmail": "asha@example.com",
    "customerPhoneNumber": "9876543210",
    "customerAddress": "12 MG Road, Bengaluru"
  }'
```

**Response `201 Created`** (`Location: /api/customers/1`)

```json
{
  "statusCode": 201,
  "message": "Customer created successfully.",
  "data": {
    "customerId": 1,
    "customerName": "Asha Rao",
    "customerEmail": "asha@example.com",
    "customerPhoneNumber": "9876543210",
    "customerAddress": "12 MG Road, Bengaluru",
    "createdAt": "2026-12-20T03:15:00",
    "updatedAt": "2026-12-20T03:15:00",
    "version": 0
  }
}
```

### 2. Create a warehouse

```bash
curl -X POST http://localhost:8080/api/warehouses \
  -H "Content-Type: application/json" \
  -d '{
    "warehouseName": "Bengaluru Central",
    "warehouseLocation": "Bengaluru",
    "capacity": 500,
    "warehousePhoneNumber": "0801234567"
  }'
```

### 3. Create a delivery agent

```bash
curl -X POST http://localhost:8080/api/delivery-agents \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Ravi Kumar",
    "phoneNumber": "9123456780",
    "vehicleNumber": "KA01AB1234",
    "available": true,
    "rating": 4.5
  }'
```

### 4. Create a shipment

The shipping amount is calculated by the server from `parcel.weight` and `parcel.fragile` — do **not** send `amount`. Customer, warehouse, and delivery agent are referenced by their IDs inside nested objects.

```bash
curl -X POST http://localhost:8080/api/shipments \
  -H "Content-Type: application/json" \
  -d '{
    "trackingNumber": "TRK-100001",
    "source": "Bengaluru",
    "destination": "Mumbai",
    "deliveryDate": "2026-12-25",
    "customer": { "customerId": 1 },
    "warehouse": { "warehouseId": 1 },
    "deliveryAgent": { "deliveryId": 1 },
    "payment": { "paymentType": "UPI" },
    "parcel": {
      "parcelType": "ELECTRONICS",
      "fragile": false,
      "weight": 3
    }
  }'
```

**Response `201 Created`** (abbreviated)

```json
{
  "statusCode": 201,
  "message": "Shipment created successfully.",
  "data": {
    "shipmentId": 1,
    "trackingNumber": "TRK-100001",
    "source": "Bengaluru",
    "destination": "Mumbai",
    "shipmentDateTime": "2026-12-20T03:16:00",
    "deliveryDate": "2026-12-25",
    "status": "PENDING",
    "customer": { "customerId": 1, "customerName": "Asha Rao" },
    "warehouse": { "warehouseId": 1, "warehouseName": "Bengaluru Central" },
    "deliveryAgent": { "deliveryId": 1, "name": "Ravi Kumar" },
    "payment": {
      "paymentId": 1,
      "amount": 200.00,
      "paymentType": "UPI",
      "paymentStatus": "PENDING",
      "paymentDateTime": "2026-12-20T03:16:00",
      "shipmentId": 1
    },
    "parcel": {
      "parcelId": 1,
      "parcelType": "ELECTRONICS",
      "fragile": false,
      "weight": 3,
      "shipmentId": 1
    }
  }
}
```

### 5. Update shipment status

```bash
curl -X PATCH http://localhost:8080/api/shipments/1/status \
  -H "Content-Type: application/json" \
  -d '{ "status": "PICKED_UP" }'
```

### 6. Reassign the delivery agent or warehouse

```bash
curl -X PATCH http://localhost:8080/api/shipments/1/delivery-agent \
  -H "Content-Type: application/json" \
  -d '{ "deliveryId": 2 }'

curl -X PATCH http://localhost:8080/api/shipments/1/warehouse \
  -H "Content-Type: application/json" \
  -d '{ "warehouseId": 2 }'
```

### 7. Add a tracking event

```bash
curl -X POST http://localhost:8080/api/shipments/1/tracking-history \
  -H "Content-Type: application/json" \
  -d '{
    "location": "Bengaluru hub",
    "remarks": "Parcel picked up by courier",
    "trackingStatus": "PICKED_UP"
  }'
```

### 8. Update payment status

```bash
curl -X PATCH http://localhost:8080/api/payments/1/status \
  -H "Content-Type: application/json" \
  -d '{ "paymentStatus": "SUCCESS" }'
```

### 9. Search & filters

```bash
# Find a shipment by tracking number
curl http://localhost:8080/api/shipments/tracking/TRK-100001

# Tracking timeline for a tracking number
curl http://localhost:8080/api/tracking-history/tracking/TRK-100001

# Shipments from Bengaluru to Mumbai
curl "http://localhost:8080/api/shipments/route?source=Bengaluru&destination=Mumbai"

# Shipments by status
curl http://localhost:8080/api/shipments/status/IN_TRANSIT

# Warehouses in a city (case-insensitive)
curl "http://localhost:8080/api/warehouses?location=Bengaluru"

# Warehouses with capacity greater than 100
curl "http://localhost:8080/api/warehouses?capacity=100"

# Delivery agents with rating greater than 4.0
curl http://localhost:8080/api/delivery-agents/by-rating/4.0
```

### 10. Partial update (PATCH)

Only the fields present in the request body are updated.

```bash
curl -X PATCH http://localhost:8080/api/customers/1 \
  -H "Content-Type: application/json" \
  -d '{ "customerAddress": "45 Church Street, Bengaluru" }'

curl -X PATCH http://localhost:8080/api/warehouses/1 \
  -H "Content-Type: application/json" \
  -d '{ "capacity": 750 }'

curl -X PATCH http://localhost:8080/api/delivery-agents/1 \
  -H "Content-Type: application/json" \
  -d '{ "available": false, "rating": 4.8 }'
```

---

## 💰 Shipping Price Calculation

The shipping amount is always calculated on the server by `PricingService` using `BigDecimal` (rounded `HALF_UP` to 2 decimal places):

| Parcel weight | Base price |
|---|---|
| Up to 5 kg | ₹200 |
| More than 5 kg and up to 10 kg | ₹400 |
| More than 10 kg and up to 20 kg | ₹700 |
| More than 20 kg | ₹50 × weight (e.g., 25 kg → ₹1,250) |
| Fragile parcel | **+ ₹100** surcharge |

> The new shipment's payment is created with status `PENDING` and the calculated amount.

---

## 🔄 Shipment Status Lifecycle

```text
PENDING ──► PICKED_UP ──► IN_TRANSIT ──► OUT_FOR_DELIVERY ──► DELIVERED
   │            │             │                 │
   └────────────┴─────────────┴─────────────────┴──────────────► CANCELLED
```

- Forward transitions follow the chain exactly: `PENDING → PICKED_UP → IN_TRANSIT → OUT_FOR_DELIVERY → DELIVERED`.
- `CANCELLED` is allowed from any non-terminal status (`PENDING`, `PICKED_UP`, `IN_TRANSIT`, `OUT_FOR_DELIVERY`).
- `DELIVERED` and `CANCELLED` are **terminal** — no further status changes are allowed.
- Every valid status change records a matching tracking event automatically.
- A shipment can only be marked `DELIVERED` when its payment status is `SUCCESS`.
- Cancelling a shipment whose payment is `SUCCESS` automatically moves the payment to `REFUNDED`.
- A delivery agent is marked unavailable when assigned to an active shipment and becomes available again when the shipment is delivered, cancelled, reassigned, or deleted.
- Setting the same status again, or making a transition that is not allowed, returns `409 Conflict`.
- Reassigning the delivery agent or warehouse is also blocked once a shipment is `DELIVERED` or `CANCELLED`.
- Assigning the same delivery agent or warehouse again, or assigning an unavailable agent, returns `409 Conflict`.
- Assigning a shipment to a warehouse that has no remaining capacity returns `409 Conflict`.
- Tracking events cannot be added to `DELIVERED` or `CANCELLED` shipments (`409 Conflict`).

**Payment statuses:** `PENDING → SUCCESS | FAILED`, `FAILED → PENDING | SUCCESS`, `SUCCESS → REFUNDED` (`REFUNDED` is terminal). Invalid transitions return `409 Conflict`.

---

## 📏 Validation & Business Rules

| Area | Rule |
|---|---|
| **Customer** | Name required (max 100 chars); email must be valid (max 255) and unique; phone must be exactly 10 digits and unique; address required (max 255). |
| **Warehouse** | Name required (max 100); location required (max 255); capacity must be positive; phone must be exactly 10 digits and unique. |
| **Warehouse search** | Provide either `location` or `capacity` — not both. |
| **Delivery agent** | Name required (max 100); phone exactly 10 digits and unique; vehicle number 4–20 letters/digits/hyphens and unique; `available` required; rating between `0.0` and `5.0`. Availability is managed automatically when shipments are assigned/completed. |
| **Shipment** | Tracking number required, 6–30 letters/digits/hyphens, unique; source and destination required (max 255); delivery date required and must be **today or later**; customer, warehouse, and delivery agent must exist; agent must be available; warehouse must have free capacity. `DELIVERED` requires payment `SUCCESS`. |
| **Payment** | Payment type required; amount and payment date are server-controlled; status starts as `PENDING`; only valid status transitions are allowed. |
| **Parcel** | Parcel type required; `fragile` required; weight required and greater than zero. |
| **Tracking history** | Location required (max 255); remarks required (max 1000); tracking status required; cannot be added to terminal shipments. |
| **Deletion rules** | A customer, warehouse, or delivery agent with shipments cannot be deleted (`409`). A parcel or payment linked to a shipment cannot be deleted (`409`). A `DELIVERED` shipment cannot be deleted (`409`, kept for audit). Deleting any other shipment cascades to its parcel, payment, and tracking history. Tracking history entries are append-only. |
| **PATCH updates** | Only non-null fields are copied, uniqueness is re-checked, and entity validation runs after merging (`400` on violation). |

---

## ⚠️ Error Handling

All errors are returned in the `ResponseStructure` envelope with `data: null` by `GlobalExceptionHandler`.

| Exception | HTTP Status | Example message |
|---|---|---|
| `ResourceNotFoundException` | `404 Not Found` | `Customer not found with id: 999999` |
| `DuplicateResourceException` | `409 Conflict` | `Customer email is already in use.` |
| `InvalidStatusException` | `409 Conflict` | `Cannot change shipment status from PICKED_UP to DELIVERED.` |
| `ResourceInUseException` | `409 Conflict` | `Customer cannot be deleted because shipments are assigned to it.` |
| `AgentUnavailableException` | `409 Conflict` | `Delivery agent is not available.` |
| `WarehouseCapacityExceededException` | `409 Conflict` | `Warehouse capacity is full for warehouse id: 1` |
| `ObjectOptimisticLockingFailureException` | `409 Conflict` | `The resource was modified by another request. Please retry.` |
| `InvalidInputException` | `400 Bad Request` | `Delivery date must be today or later.` |
| `MethodArgumentNotValidException` | `400 Bad Request` | `Customer email must be valid` |
| `HttpMessageNotReadableException` | `400 Bad Request` | `Request body is missing or not valid JSON.` |
| `MethodArgumentTypeMismatchException` | `400 Bad Request` | `Invalid value for rating.` |
| `MissingServletRequestParameterException` | `400 Bad Request` | `Missing required request parameter: source.` |
| `NoResourceFoundException` | `404 Not Found` | `Resource not found.` |
| `HttpRequestMethodNotSupportedException` | `405 Method Not Allowed` | `HTTP method DELETE is not supported for this endpoint.` |
| `HttpMediaTypeNotSupportedException` | `415 Unsupported Media Type` | `Content type is not supported.` |
| `DataIntegrityViolationException` | `409 Conflict` | `Request conflicts with existing data.` |
| `Exception` (fallback) | `500 Internal Server Error` | `Something went wrong. Please try again.` |

**Error example (`404`)**

```json
{
  "statusCode": 404,
  "message": "Customer not found with id: 999999",
  "data": null
}
```

**Conflict example (`409`)**

```json
{
  "statusCode": 409,
  "message": "Cannot change shipment status from PICKED_UP to DELIVERED.",
  "data": null
}
```

---

## 🧪 Tests

```powershell
.\mvnw.cmd test
```

The project ships with **31 tests** that run against an in-memory **H2** database in MySQL compatibility mode (profile `test`), so MySQL is not required to run them:

| Test class | Tests | What it covers |
|---|---|---|
| `PricingServiceTest` | 6 | Weight slabs, fragile surcharge, per-kg pricing above 20 kg, invalid weight |
| `ShipmentStatusTest` | 3 | Valid transitions, cancellation before delivery, rejection of invalid/terminal transitions |
| `PaymentStatusTest` | 3 | Valid payment transitions, retry/refund rules, rejection of invalid/terminal transitions |
| `CustomerApiIntegrationTest` | 7 | Create customer (`201` + `Location`), validation errors (`400`), duplicate email (`409`), not found (`404`), blank email on PATCH, listing, actuator health |
| `ApiErrorHandlingIntegrationTest` | 5 | Unknown endpoint (`404`), unsupported method (`405`), missing parameter (`400`), wrong content type (`415`), not-found relation queries (`404`) |
| `ShipmentApiIntegrationTest` | 6 | Full shipment creation with server-side pricing & timestamps, status transitions + invalid transition (`409`), automatic tracking events, agent availability, payment-before-delivery rule, warehouse capacity (`409`), terminal tracking rules, delete protection (`409`), cascade delete, unavailable agent (`409`) |
| `CourierLogisticTrackingSystemApplicationTests` | 1 | Spring context loads |

> Last run: **31 tests, 0 failures, 0 errors** — `BUILD SUCCESS`.

---

## 🗺️ Roadmap

- [ ] Add **pagination and sorting** to list endpoints
- [ ] Introduce **DTOs and mappers** to decouple API models from JPA entities
- [ ] Add **Flyway / Liquibase** migrations for production schema management
- [ ] Add **Dockerfile** and **docker-compose** (API + MySQL) for one-command setup
- [ ] Add richer **OpenAPI annotations** (`@Tag`, `@Operation`, `@ApiResponse`) and example payloads
- [ ] Add **Testcontainers**-based integration tests against real MySQL
- [ ] Automatically record a tracking event when shipment status changes
- [ ] Add caching (Redis) and rate limiting for high-traffic endpoints

---

## 👨‍💻 Author

**Akshay Kumar**

- GitHub: [@AKXY006](https://github.com/AKXY006)
- LinkedIn: [Akshay Kumar](https://www.linkedin.com/in/akshay-kumar-4396a8361/)
- Email: [ak144336@gmail.com](mailto:ak144336@gmail.com)

---

⭐ If you find this project useful, consider giving it a star!
