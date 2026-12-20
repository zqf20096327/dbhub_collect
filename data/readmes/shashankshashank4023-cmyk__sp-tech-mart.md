# ⚡ SP Tech Mart — Full-Stack PC Hardware & Custom Build Commerce

[![CI](https://github.com/shashankshashank4023-cmyk/sp-tech-mart/actions/workflows/ci.yml/badge.svg)](https://github.com/shashankshashank4023-cmyk/sp-tech-mart/actions/workflows/ci.yml)
[![Live Storefront](https://img.shields.io/badge/Live%20Storefront-Render-46E3B7?style=flat&logo=render&logoColor=0B1020)](https://sp-tech-mart-store.onrender.com/)
[![Spring Boot](https://img.shields.io/badge/Spring%20Boot-3.4.5-6DB33F?style=flat&logo=springboot&logoColor=white)](https://spring.io/projects/spring-boot)
[![Java](https://img.shields.io/badge/Java-17-ED8B00?style=flat&logo=openjdk&logoColor=white)](https://openjdk.org/)
[![React](https://img.shields.io/badge/React-19.3-61DAFB?style=flat&logo=react&logoColor=black)](https://react.dev/)
[![Vite](https://img.shields.io/badge/Vite-8.3-646CFF?style=flat&logo=vite&logoColor=white)](https://vitejs.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)

An Indian PC hardware and custom rig e-commerce platform pairing a **React 19 + Vite 8** interactive storefront with a **Spring Boot 3 (Java 17)** REST API, stateless **JWT authentication**, pessimistic-locked inventory checkout, **Razorpay** signature/capture verification, and one-command **H2 demo mode** or **MySQL 8** production persistence.

> **Live Storefront:** **[https://sp-tech-mart-store.onrender.com/](https://sp-tech-mart-store.onrender.com/)**

---

## System Architecture

```mermaid
flowchart LR
    Browser["React 19 + Vite 8 Storefront<br/>(Catalog, 7-Step PC Builder, Admin UI)"] -->|"Axios + Bearer JWT"| Security["Spring Security<br/>(Stateless Filter + RBAC)"]
    Security -->|"/api/auth/*, /api/products/*"| Public["Auth & Catalog Controllers"]
    Security -->|"/api/cart/*, /api/orders/*, /api/payments/*"| Customer["Cart, Checkout & Payment Controllers"]
    Security -->|"/api/admin/* (ROLE_ADMIN)"| Admin["Admin Catalog, Orders & Revenue API"]
    Customer -->|"Server-side Price Calc + Pessimistic Locks"| Services["Checkout & Order Services<br/>(Spring Data JPA)"]
    Admin --> Services
    Public --> Services
    Customer <-->|"Order Create + HMAC & Capture Verify"| Razorpay["Razorpay Gateway SDK"]
    Services <-->|"Production Profile"| MySQL[("MySQL 8")]
    Services <-->|"SPRING_PROFILES_ACTIVE=demo"| H2[("H2 In-Memory DB<br/>(MySQL Mode + 29 Seeded SKUs)")]
```

---

## Engineering Highlights

- **Transactional Checkout & Gateway Integrity (`CheckoutService.java`)**:
  - Calculates order totals exclusively from persisted database product prices (converted cleanly to integer **paise**), rejecting stale client totals, inactive SKUs, or insufficient stock.
  - Verifies Razorpay HMAC signatures (`Utils.verifySignature`), fetches live gateway payment state, automatically captures `authorized` charges if needed, and validates captured amount equality before settling an order.
  - Acquires database pessimistic locks (`findByIdForUpdate`) on both `CustomerOrder` and ordered `Product` rows during settlement to prevent concurrent overselling.
- **State-Machine Order Lifecycle & Inventory Restoration (`OrderService.java`)**:
  - Enforces valid admin status transitions (`PAID` -> `PROCESSING` -> `SHIPPED` -> `DELIVERED` or pre-shipment `CANCELLED`).
  - Atomically restores SKU stock quantities on cancellation of captured pre-shipment orders; product deletion uses soft deletion so historical order line items remain intact.
- **Stateless JWT Security & Hardened Admin Bootstrap (`SecurityConfig.java`, `AdminBootstrapConfig.java`)**:
  - Stateless Spring Security filter chain (`JJWT 0.12.6`, BCrypt password hashing), JSON 401/403 handlers, method-level `@PreAuthorize("hasRole('ADMIN')")` isolation, and fail-fast bootstrap validation enforcing a minimum 12-character `ADMIN_PASSWORD`.
- **Interactive Hardware Storefront & 7-Step PC Builder (`src/App.jsx`)**:
  - Category, brand, laptop segment (`Gaming`, `Creator`, `Workstation`, `Ultrabook`, `Business`, `2-in-1`, `Student`, `Chromebook`, `MacBook`), price-ceiling, stock, and search filters backed by server pagination, plus a guided 7-part custom PC configurator (`CPUs` -> `Motherboards` -> `RAM` -> `GPUs` -> `Storage` -> `PSUs` -> `Cabinets`) and offline sample-catalog fallback.
- **Zero-Config H2 Demo Profile (`DemoCatalogSeedConfig.java`)**:
  - Running with `SPRING_PROFILES_ACTIVE=demo` spins up an H2 MySQL-dialect database and seeds **29 SKUs** (22 laptops + 7 core PC components) with zero external MySQL setup.

---

## REST API Surface

| Access | Method & Endpoint | Description |
| :--- | :--- | :--- |
| Public | `GET /actuator/health` | Service liveness probe (`{"status":"UP"}`) |
| Public | `POST /api/auth/register`, `POST /api/auth/login` | Account creation and JWT issuance |
| Public | `GET /api/products`, `GET /api/products/{id}` | Paginated filtering by `category`, `brand`, `laptopType`, `minPrice`, `maxPrice`, `inStock`, `q` |
| Customer | `GET /api/cart`, `POST /api/cart/add`, `DELETE /api/cart/remove/{itemId}` | Authenticated persistent cart operations |
| Customer | `POST /api/orders/checkout`, `GET /api/orders/my-orders` | Razorpay order creation & customer order history |
| Customer | `POST /api/payments/verify` | Razorpay signature verification, capture confirmation & stock deduction |
| Admin (`ROLE_ADMIN`) | `GET / POST / PUT / DELETE /api/admin/products` & `PUT .../stock` | Full catalog CRUD, stock updates & soft delete |
| Admin (`ROLE_ADMIN`) | `GET /api/admin/orders`, `PUT /api/admin/orders/{id}/status` | Order fulfillment state progression |
| Admin (`ROLE_ADMIN`) | `GET /api/admin/analytics/revenue` | Captured order count and revenue aggregation |

---

## Project Structure

```text
sp-tech-mart/
├── .github/workflows/ci.yml              # Multi-job CI: Maven JAR + H2 API smoke + pnpm lint & Vite build
├── backend/
│   ├── Dockerfile                        # Multi-stage Maven (JDK 17) -> JRE 17 container image
│   ├── pom.xml                           # Spring Boot 3.4.5, Security, JPA, JJWT, Razorpay, MySQL, H2
│   └── src/main/
│       ├── java/com/spcomputers/
│       │   ├── config/                   # SecurityConfig, CorsConfig, RazorpayConfig, AdminBootstrap, DemoSeed
│       │   ├── controller/               # Auth, Product, Cart, Order, Payment, Admin, Health controllers
│       │   ├── dto/ & entity/            # Validation DTOs & JPA domain entities
│       │   ├── exception/                # ApiException & GlobalExceptionHandler
│       │   ├── repository/               # Spring Data JPA repositories + pessimistic lock queries
│       │   ├── security/                 # JJWT service & stateless authentication filter
│       │   └── service/                  # Auth, Product, Cart, Checkout (Razorpay), Order lifecycle
│       └── resources/                    # application.properties (MySQL) & application-demo.properties (H2)
├── src/
│   ├── api/                              # Axios client, product mapper, typed services & fallback catalog
│   ├── context/AuthContext.jsx           # JWT auth session provider
│   ├── pages/                            # AccountPage.jsx & AdminDashboard.jsx
│   └── App.jsx                           # Storefront, filters, 7-step PC builder, cart & checkout UI
└── render.yaml                           # Render Blueprint (static frontend, Docker API, managed MySQL)
```

---

## Quick Start

### 1. Run Frontend (`React 19 + Vite 8`)

Requires **Node.js 20+** and **pnpm**:

```bash
pnpm install --frozen-lockfile
pnpm dev
```

Frontend serves at `http://localhost:5173` (defaults `VITE_API_URL` to `http://localhost:8080/api`; see `.env.example`).

### 2. Run Backend (`Spring Boot 3 + Java 17`)

#### Option A — Instant Demo Mode (H2 In-Memory, No MySQL Required)

```bash
cd backend
SPRING_PROFILES_ACTIVE=demo mvn spring-boot:run
```

On Windows PowerShell:

```powershell
cd backend
$env:SPRING_PROFILES_ACTIVE = "demo"
mvn spring-boot:run
```

API listens on `http://localhost:8080/api` with 29 seeded SKUs. (Payment checkout verification requires `RAZORPAY_KEY_ID` and `RAZORPAY_KEY_SECRET`.)

#### Option B — MySQL 8 Profile

Configure `DB_URL`, `DB_USERNAME`, `DB_PASSWORD`, and a `>= 32`-char `JWT_SECRET` (see `backend/.env.example`). Optional `ADMIN_EMAIL` and `ADMIN_PASSWORD` (`>= 12` chars) bootstrap the admin account cleanly on startup.

---

## License

Released under the [MIT License](./LICENSE).
