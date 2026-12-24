# 🛍️ Sistem E-Commerce

Sistem *e-commerce* berbasis **microservices** yang dibangun menggunakan **Go native** dan **MySQL 8.0** dengan pendekatan **Clean Architecture** di setiap layanan. Komunikasi sinkron antar-layanan menggunakan **gRPC**, sementara **Transactional Outbox Pattern** dipakai untuk sinkronisasi ke *downstream* (seperti pengurangan stok via gRPC). **Kafka** saat ini difokuskan murni untuk alur notifikasi asinkron. Untuk meredam lonjakan trafik (*flash sale*) dan mencegah *overselling*, sistem menerapkan *row-level locking* di level database serta meminimalkan *overhead* alokasi memori lewat *value semantics* dan *explicit resource cleanup*.

---

## 🛠️ Tech Stack

- **Bahasa Utama**: **Go v1.26.2**
- **HTTP & Routing**: **`net/http`** (Standard Library) & **`go-chi/chi/v5`**
- **RPC Internal**: **`gRPC`** (`google.golang.org/grpc`)
- **Message Broker**: **Kafka** via **`twmb/franz-go`** (khusus alur notifikasi asinkron)
- **Payment Gateway**: **`midtrans/midtrans-go`**
- **Database**: **MySQL 8.0** (ACID)
- **Akses Data**: **`database/sql`** (`PrepareCtx`, `BeginTx`, `QueryRowContext`, `QueryContext`, `ExecContext`) & **`go-sql-driver/mysql`**
- **Validasi Payload**: **`go-playground/validator/v10`**
- **Pemrosesan Gambar**: **`disintegration/imaging`**
- **Unit Testing**: **`stretchr/testify`** (`assert`, `mock`)

---

## 🏗️ Arsitektur Sistem

Setiap layanan berdiri sebagai unit *deployment* terpisah dengan batas domain yang jelas, namun menerapkan pola **Clean Architecture** secara konsisten di dalamnya agar logika bisnis terisolasi dari transport, ORM, maupun detail penyimpanan.

### 1. Ekosistem Microservices

- **Auth Service**: Autentikasi, verifikasi kredensial, penerbitan JWT, dan otorisasi.
- **User Service**: Manajemen profil, alamat pengiriman, dan data identitas pengguna.
- **Product Service**: Katalog produk, inventori reguler, serta kontrol *lock* stok *flash sale*.
- **Order Service**: Orkestrasi *checkout*, *idempotency key*, transaksi lokal, dan pencatatan *outbox*.
- **Payment Service**: Integrasi *payment gateway*, manajemen *invoice*, dan status pembayaran.
- **Notification Service**: *Consumer* Kafka untuk pengiriman notifikasi asinkron (satu-satunya penggunaan Kafka aktif saat ini).
- **Komunikasi Antar-Layanan**: **gRPC** untuk panggilan sinkron internal, **Transactional Outbox** untuk reliabilitas *event* lokal, dan **Kafka** khusus jalur notifikasi (belum dipakai sebagai *buffer* utama *flash sale*).

### 2. Struktur Layer Internal (Clean Architecture)

- **Domain / Entity**: Model bisnis inti (`Order`, `Product`, `FlashSale`) dan invariannya. Bebas dependensi eksternal dan mengutamakan *value types* untuk menekan *heap escape*.
- **Use Case / Service**: Orkestrasi alur bisnis (`CreateCheckout`, `DeductFlashSaleStock`) dengan kontrak *interface* (*ports*) ke lapisan luar.
- **Repository / Adapter**: Implementasi *persistence* berbasis **`database/sql`** dan **`go-sql-driver/mysql`**, mengelola transaksi ACID (`BeginTx`), *prepared statement* (`PrepareCtx`), dan pemetaan baris (`rows.Scan`).
- **Delivery / Infrastructure**: *Handler* **`net/http`** di *edge gateway* dan *server* **`gRPC`** untuk komunikasi internal, menangani *decoding*, validasi awal, dan pemetaan respons.

### 3. Alur Data & Aturan Dependensi

Dependensi selalu mengarah ke dalam (**Dependency Rule**): lapisan inti tidak bergantung pada protokol atau infrastruktur luar.

#### A. Alur Request Tingkat Tinggi

<img src="assets/architecture_flow.png" alt="System Architecture Flow" width="900">

#### B. Alur Orkestrasi & Outbox (Order → Product)

```mermaid
graph TD
    Client[📱 Client / Postman] -->|HTTP POST| GatewayHTTP[🌐 Api Gateway Handler <br> net/http]
    GatewayHTTP -->|Internal Call| OrderGrpcClient[📡 Order gRPC Client]
    
    OrderGrpcClient -->|gRPC Network Call| OrderGrpcServer[📡 Order gRPC Server]
    OrderGrpcServer --> OrderUC[⚙️ Order Use Case]
    OrderUC --> OrderRepo[🗄️ Order Repo <br> SQL]
    OrderRepo --> OrderDB[(🛢️ order_db <br> MySQL)]
    
    OrderRepo -->|Outbox Event| OutboxWorker[⏰ Outbox Worker]
    OutboxWorker -->|gRPC Network Call| ProductgRPC[📡 Product gRPC Server]
    
    ProductgRPC --> ProductUC[⚙️ Product Use Case]
    ProductUC --> ProductRepo[🗄️ Product Repo]
    ProductRepo --> ProductDB[(🛢️ product_db <br> MySQL)]

    subgraph API Gateway Service
        GatewayHTTP
        OrderGrpcClient
    end

    subgraph Order Service
        OrderGrpcServer
        OrderUC
        OrderRepo
        OrderDB
    end

    subgraph Product Service
        ProductgRPC
        ProductUC
        ProductRepo
        ProductDB
    end
```

1. **Ingress**: *API Gateway* mem-*parsing* *request* HTTP ke tipe nilai terstruktur lalu meneruskannya ke *client* gRPC.
2. **Transaksi Lokal**: *Order Use Case* menyimpan pesanan dan *event outbox* dalam satu transaksi MySQL lokal.
3. **Sinkronisasi Asinkron**: *Outbox Worker* memproses catatan *outbox* dan memanggil *Product Service* via gRPC untuk mengurangi stok secara konsisten.

#### C. Prinsip Memori & Keterujian

- **Value Semantics**: Mengurangi *pointer* lintas batas *layer* bila relevan agar alokasi lebih sering berada di *stack* dan menurunkan tekanan GC.
- **Mocking via Interface**: *Use Case* bergantung pada *interface* sehingga *unit test* dapat menggunakan *mock* `testify` tanpa DB atau jaringan.
- **Deterministic Cleanup**: Menutup *rows* dan *request body* secara eksplisit (`rows.Close()`, `r.Body.Close()`).

---

## 📂 Struktur Proyek

```text
e-commerce/
├── api/protobuf/         # Definisi kontrak gRPC (.proto)
├── api_gateway/          # Edge router (net/http), middleware JWT, gRPC client stubs
├── assets/               # Aset diagram dokumentasi
├── auth_service/         # Autentikasi & manajemen token
├── notification_service/ # Consumer Kafka & pengirim notifikasi
├── order_service/        # Checkout, idempotency, outbox worker, row-lock flow
├── payment_service/      # Integrasi pembayaran & invoice
├── pb/                   # Hasil generate kode Go gRPC
├── pkg/utils/            # Error mapping (apperror, errgrpc), JSON helper, UUID v7, mocks
├── product_service/      # Katalog & kontrol stok flash sale
├── user_service/         # Profil & alamat pengguna
├── docker-compose.yaml   # Orkestrasi multi-container
└── go.mod
```

---

## 🔍 Menjalankan Pengujian

*Unit test* difokuskan pada lapisan *use case* untuk memvalidasi aturan bisnis secara terisolasi:

```bash
go test -v ./auth_service/internal/usecase/...
go test -v ./user_service/internal/usecase/...
go test -v ./product_service/internal/usecase/...
go test -v ./order_service/internal/usecase/...
go test -v ./payment_service/internal/usecase/...
go test -v ./notification_service/internal/usecase/...
```

---

## 🔌 Spesifikasi API & Contoh Payload

Seluruh *endpoint* publik melewati *API Gateway* di `http://localhost:8080/api/v1`.

### 1. Auth

- **Register** — `POST /auth/register` (`Content-Type: application/json`)
  ```json
  {
    "email": "jujunjunaedi@gmail.com",
    "username": "jujunjuanedi",
    "password": "jujun123"
  }
  ```

- **Login** — `POST /auth/login` (`Content-Type: application/json`)
  ```json
  {
    "email": "jujunjunaedi@gmail.com",
    "password": "jujun123"
  }
  ```

### 2. Product

- **Create Product** — `POST /products` (`multipart/form-data`: field `data` berisi JSON, field `product_images` berisi file gambar)
  ```json
  {
    "product_code": "PRODAPPLIPH17P",
    "product_name": "Apple iPhone 17 Pro Max 256GB Titanium Gray",
    "category_id": "01a105a2-a179-7443-a31c-6dc4d9f3f885",
    "price": 24500000,
    "stock": 20,
    "description": "Garansi Resmi Apple Indonesia (iBox/Digimap). Chip A19 Pro, Layar 6.9\" ProMotion 120Hz, Kamera Utama 48MP dengan lensa Periskop Baru."
  }
  ```

- **Product Detail** — `GET /products/01a17d38-d4cf-7bda-a3ed-54c829e37a17`
- **Flash Sale Detail** — `GET /products/flash-sale/01a17d79-e5d8-7224-b1e1-25ae504724bf`

### 3. Order

- **Checkout (Flash Sale)** — `POST /orders/checkout`
  ```json
  {
    "user_id": "01a1b9b5-8dec-7bda-ad71-16429791723e",
    "idempotency_key": "war-checkout-agin-1",
    "items": [
      {
        "product_id": "01a17d38-d4cf-7bda-a3ed-54c829e37a17",
        "flash_sale_id": "01a17d79-e5d8-7224-b1e1-25ae504724bf",
        "quantity": 1
      }
    ]
  }
  ```

- **Checkout (Reguler)** — `POST /orders/checkout`
  ```json
  {
    "user_id": "01a1b9b5-8dec-7bda-ad71-16429791723e",
    "idempotency_key": "checkout-regular-agin-1",
    "items": [
      {
        "product_id": "01a17d38-d4cf-7bda-a3ed-54c829e37a17",
        "flash_sale_id": "",
        "quantity": 1
      }
    ]
  }
  ```

### 4. Payment

- **Execute Payment** — `POST /transaction/payments`
  ```json
  {
    "order_id": "01a1ba6d-743c-7784-a966-45be1db41750",
    "payment_method": "bank_transfer",
    "payment_amount": 30000000000
  }
  ```

---

## 🚀 Roadmap & Trade-off

1. **Saga Pattern (Orchestration)**: Menggantikan batas *rollback* lokal dengan koordinator terpusat dan *compensating transaction* lintas layanan saat pembayaran gagal.
2. **Distributed Tracing**: Propagasi `trace_id` lewat metadata gRPC ke **OpenTelemetry** + **Jaeger/Grafana Tempo** untuk memetakan latensi antar-*hop*.
3. **Redis Cluster + Lua Script**: Memindahkan *atomic check-and-deduct* stok *flash sale* keluar dari disk I/O MySQL ke *in-memory store*, sementara MySQL fokus pada pencatatan hasil akhir.
4. **Ekspansi Kafka untuk High-Throughput Eventing**: Setelah pendalaman *partitioning*, *consumer group*, *offset commit*, dan *backpressure*, Kafka direncanakan untuk memikul *event* domain yang lebih luas di luar notifikasi.

---

### Ringkasan

Proyek sistem e-commerce ini menunjukkan bermodal **Go native** dengan batas transaksi yang jelas, *outbox pattern*, dan *row-level locking* sudah cukup untuk membangun alur *checkout* yang terukur menuju skala yang lebih tinggi.
