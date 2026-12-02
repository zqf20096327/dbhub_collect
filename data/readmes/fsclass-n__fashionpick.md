<div align="center">

# fashionpick<sup>.</sup>

**From trend to order — RPA 기반 패션 트렌드 분석 · 도매 소싱 · 발주 자동화 커머스 플랫폼**

트렌드 키워드를 **수집 → 정제 → 저장**하고, 그 데이터로 **상품을 소싱·추천**하며,<br/>
주문이 들어오는 순간 **공급처별 발주서를 자동 생성해 실시간으로 알리는** 쇼핑몰 운영 자동화 시스템입니다.

<br/>

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.162-009688?style=flat-square&logo=fastapi&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-1.65-2EAD33?style=flat-square&logo=playwright&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-3.1-150458?style=flat-square&logo=pandas&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.1-D71F00?style=flat-square&logo=sqlalchemy&logoColor=white)
![WebSocket](https://img.shields.io/badge/WebSocket-realtime-010101?style=flat-square&logo=socketdotio&logoColor=white)
<br/>
![React](https://img.shields.io/badge/React-19-61DAFB?style=flat-square&logo=react&logoColor=black)
![Vite](https://img.shields.io/badge/Vite-build-646CFF?style=flat-square&logo=vite&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-v4-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly.js-charts-3F4F75?style=flat-square&logo=plotly&logoColor=white)
![TiDB](https://img.shields.io/badge/TiDB_Cloud-MySQL_compatible-E30C34?style=flat-square&logo=tidb&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Render-2496ED?style=flat-square&logo=docker&logoColor=white)
<br/>
[![CI](https://img.shields.io/github/actions/workflow/status/fsclass-n/fashionpick/ci.yml?branch=main&style=flat-square&logo=githubactions&logoColor=white&label=CI)](https://github.com/fsclass-n/fashionpick/actions/workflows/ci.yml)
[![Pages](https://img.shields.io/github/actions/workflow/status/fsclass-n/fashionpick/pages.yml?branch=main&style=flat-square&logo=github&label=Pages)](https://github.com/fsclass-n/fashionpick/actions/workflows/pages.yml)
![Tests](https://img.shields.io/badge/pytest-29_passed-0A9EDC?style=flat-square&logo=pytest&logoColor=white)
[![Issues](https://img.shields.io/github/issues/fsclass-n/fashionpick?style=flat-square&logo=github)](https://github.com/fsclass-n/fashionpick/issues)
![Repo size](https://img.shields.io/github/repo-size/fsclass-n/fashionpick?style=flat-square&logo=github)
![Last commit](https://img.shields.io/github/last-commit/fsclass-n/fashionpick?style=flat-square&logo=git&logoColor=white)
![License](https://img.shields.io/badge/License-All_rights_reserved-555555?style=flat-square)

<br/>

[![▶ 10분 발표·시연 영상 보기](https://img.shields.io/badge/%E2%96%B6%20%2010%EB%B6%84%20%EB%B0%9C%ED%91%9C%C2%B7%EC%8B%9C%EC%97%B0%20%EC%98%81%EC%83%81%20%EB%B3%B4%EA%B8%B0-b4532a?style=for-the-badge)](https://fsclass-n.github.io/fashionpick/#film)

| Live Service | API Docs (Swagger) | Staging |
|:---:|:---:|:---:|
| [fashionpick.onrender.com](https://fashionpick.onrender.com) | [fashionpick-api.onrender.com/docs](https://fashionpick-api.onrender.com/docs) | [fashionpick.netlify.app](https://fashionpick.netlify.app) |

</div>

---

## 목차

1. [Overview](#overview)
2. [Key Features](#key-features)
3. [Project Resources](#project-resources)
4. [Demo](#demo)
5. [Architecture & Data Pipeline](#architecture--data-pipeline)
6. [Database Design](#database-design)
7. [Key Technical Challenges & Solutions](#key-technical-challenges--solutions)
8. [Performance](#performance)
9. [Tech Stack](#tech-stack)
10. [API Architecture](#api-architecture)
11. [Directory Structure](#directory-structure)
12. [Getting Started](#getting-started)
13. [Quality & CI/CD](#quality--cicd)
14. [Roadmap](#roadmap)
15. [Team & Contributions](#team--contributions)

---

## Overview

| | |
|---|---|
| **Problem** | 소규모 패션 쇼핑몰 운영자는 매일 ① 여러 사이트를 돌며 트렌드를 확인하고, ② 도매 사이트에서 상품 이미지·가격·옵션을 옮겨 적고, ③ 주문이 오면 공급처마다 엑셀 발주서를 손으로 작성합니다. |
| **Solution** | 세 업무를 주기 실행 RPA 작업으로 바꾸고, 결과를 하나의 데이터 모델(트렌드 스냅샷 → 소싱 상품 → 주문 → 발주서)로 연결했습니다. |
| **Result** | 주문 1건이 들어오면 **사람의 개입 없이** 공급처별 `대기` 발주서가 만들어지고, 관리자 화면에는 새로고침 없이 팝업이 뜹니다. 관리자는 미리보기 후 발송만 합니다. |

## Key Features

| 영역 | 기능 | 설계 포인트 |
|---|---|---|
| **Trend** | 데이터랩 쇼핑인사이트 · 랭킹 페이지 수집, 순위 변동 · 증감률 · 급상승 탐지 | 요청 간 점수 기준을 맞추는 **앵커 정규화**, 스냅샷 단위 비교 |
| **Sourcing** | 상위 키워드로 도매 상품 수집, 판매가 · 마진율 계산, 트렌드 기반 상품명 추천, 원클릭 등록 | `source_url` 기준 **upsert**, 판매 등록 후에는 관리자 가격 보존 |
| **Order → PO** | 주문 즉시 공급처별 발주서 병합 · Excel/PDF 생성 · 메일/웹훅 발송 · 상태 추적 | 공급처당 `대기` 발주서 1건으로 **병합**, 자동 발송은 옵션 |
| **Realtime** | 신규 주문 팝업, 급상승 · RPA 결과 토스트, 라이브 피드 | 워커 스레드 → 이벤트 루프 **thread-safe publish**, 권한별 이벤트 필터 |
| **Storefront** | 룩북 메인, 트렌드순 정렬, 색상별 이미지 상세, 주문 · 마이페이지 | 공개 API는 도매가 · 공급처 비노출 |
| **Admin** | 대시보드, 소싱 갤러리, RPA 주기 · 즉시 실행 · 로그 · 성공률, 공급처 · 회원 권한 | 실제 관리자(`ADMIN_TOKEN`) / **읽기 전용 테스트 관리자** 분리 |

---

## Project Resources

| 구분 | 자료 | 링크 |
|---|---|---|
| 서비스 | 실제 배포 서비스 (Render) | [fashionpick.onrender.com](https://fashionpick.onrender.com) |
| API | Swagger 문서 | [fashionpick-api.onrender.com/docs](https://fashionpick-api.onrender.com/docs) |
| 포트폴리오 | 프로젝트 소개 페이지 (GitHub Pages) | [fsclass-n.github.io/fashionpick](https://fsclass-n.github.io/fashionpick/) |
| 시연 | 발표 · 시연 영상 (10분) | [영상 보기](https://fsclass-n.github.io/fashionpick/#film) |
| 시연 | 하이라이트 (3분) | [영상 보기](https://fsclass-n.github.io/fashionpick/#highlight) |
| 발표 | **온라인 발표** (브라우저에서 바로 발표 · 발표자 보기 · 노트 · 타이머) | [present.html](https://fsclass-n.github.io/fashionpick/present.html) |
| 발표 | 발표 자료 PPTX | [docs/presentation.pptx](docs/presentation.pptx) |
| 문서 | 설계서 · 배포 가이드 | [docs/architecture.md](docs/architecture.md) · [docs/deployment.md](docs/deployment.md) |
| 문서 | 진행일지 · 단계별 산출물 (PDF) | [docs/pdf/](docs/pdf/) |

## Demo

> 이미지를 누르면 포트폴리오 페이지에서 해당 장면의 시연 영상을 재생할 수 있습니다.

| 스토어프런트 | 트렌드 리포트 |
|:---:|:---:|
| [![스토어](docs/assets/img/ch-store.jpg)](https://fsclass-n.github.io/fashionpick/#film) | [![트렌드](docs/assets/img/ch-trend.jpg)](https://fsclass-n.github.io/fashionpick/#film) |
| **관리자 대시보드** | **발주서 · 결재** |
| [![관리자](docs/assets/img/ch-admin.jpg)](https://fsclass-n.github.io/fashionpick/#film) | [![발주](docs/assets/img/ch-po.jpg)](https://fsclass-n.github.io/fashionpick/#film) |
| **실시간 알림 (WebSocket)** | **읽기 전용 테스트 관리자** |
| [![실시간](docs/assets/img/ch-live.jpg)](https://fsclass-n.github.io/fashionpick/#film) | [![읽기전용](docs/assets/img/ch-readonly.jpg)](https://fsclass-n.github.io/fashionpick/#film) |

---

## Architecture & Data Pipeline

### System

```mermaid
flowchart LR
    subgraph Client["Frontend · React 19 + Vite + Tailwind v4"]
        SF[Storefront<br/>shop · product · mypage]
        AD[Admin Console<br/>dashboard · sourcing · orders · rpa]
    end

    subgraph API["Backend · FastAPI (Render Docker + Chromium)"]
        MW[read_only_guard<br/>middleware]
        R[Routers<br/>auth · shop · trends · catalog · orders · admin]
        WS["/ws · ConnectionManager"]
        S[Services<br/>trends · catalog · ordering · rpa_jobs]
        SCH[asyncio scheduler<br/>poll 30s]
    end

    subgraph RPA["rpa/* (worker thread)"]
        T[trend.collector]
        W[sourcing.wholesale]
        P[purchase_order<br/>generator · dispatcher]
    end

    DB[(TiDB Cloud<br/>SQLite in local/test)]
    EXT[[데이터랩 API · 랭킹 페이지 · 도매 사이트]]
    OUT[[SMTP · Webhook · Telegram · Discord]]

    SF & AD -- REST · JWT --> MW --> R --> S
    AD <-. WebSocket .-> WS
    SCH -- asyncio.to_thread --> RPA
    T & W -- Playwright · Requests --> EXT
    P --> OUT
    S <--> DB
    RPA --> S
    S -- publish --> WS
```

### Data Pipeline (Collect → Clean → Store → Recommend → Act)

```mermaid
flowchart TD
    A["⏱ Scheduler (30초마다 주기 도래 작업 확인)"] --> B1 & B2 & B3

    B1["trend_collect · 60분<br/>데이터랩(앵커 정규화) + 랭킹 페이지"] --> C1["정제 · pandas<br/>카테고리 필터 → (keyword, category) 병합<br/>score=max · source 합침 → rank 부여"]
    C1 --> D1[("trend_keywords<br/>batch_id 스냅샷")]
    D1 --> E1["분석 · 직전 스냅샷 merge<br/>rank_change · growth · is_new<br/>surge = growth ≥ 15% or rank ↑5"]

    E1 -- "상위 8개 키워드" --> B2["product_sourcing · 180분<br/>도매 검색 → 이름·가격·이미지·링크"]
    B2 --> C2["정제 · upsert<br/>(supplier, source_url) 기존 → 가격·재고·이미지 갱신<br/>신규 → 판매가 = ceil(도매가×2.2, 1000) − 100"]
    C2 --> D2[("products<br/>sourced / registered")]

    E1 --> F["추천 · 근거 산출<br/>트렌드순 진열 · 추천 상품명 · 마진율"]
    D2 --> F --> G["Storefront · Admin"]

    G -- "주문" --> H["orders / order_items"]
    H --> B3["po_dispatch · 30분 (+ 주문 즉시)<br/>미배정 품목 → 공급처별 '대기' 발주서 병합"]
    B3 --> D3[("purchase_orders<br/>pending → sent → received")]
    D3 --> I["Excel · PDF 생성 → 메일 · 웹훅 발송"]

    E1 & B3 & I -. "trend.surge · po.created · po.updated · rpa.job" .-> WS(("WebSocket"))
```

### Order → PO Realtime Sequence

```mermaid
sequenceDiagram
    autonumber
    participant U as 회원 (Storefront)
    participant API as FastAPI
    participant DB as TiDB
    participant M as ConnectionManager
    participant A as 관리자 (Admin)
    U->>API: POST /api/shop/orders
    API->>DB: order + items 저장
    API-->>M: publish("order.created", admin_only)
    API->>DB: generate_purchase_orders() — 공급처별 pending PO 병합
    API-->>M: publish("po.created", admin_only)
    M-->>A: WebSocket push → 신규 주문 팝업
    API-->>U: 201 주문번호
    A->>API: GET /api/purchase-orders/{id}/preview
    A->>API: POST /api/purchase-orders/{id}/send
    API-->>M: publish("po.updated") → 상태 '발송 완료'
```

---

## Database Design

TiDB Cloud(MySQL 호환)를 운영 DB로, SQLite를 로컬·테스트 DB로 사용합니다. 스키마는 `backend/app/models.py`의 SQLAlchemy 모델이 기준입니다.

```mermaid
erDiagram
    USERS ||--o{ ORDERS : "회원 주문 (user_id nullable)"
    SUPPLIERS ||--o{ PRODUCTS : "공급 상품"
    SUPPLIERS ||--o{ PURCHASE_ORDERS : "발주 대상"
    ORDERS ||--|{ ORDER_ITEMS : "주문 품목"
    PRODUCTS ||--o{ ORDER_ITEMS : "주문된 상품"
    PURCHASE_ORDERS |o--o{ ORDER_ITEMS : "발주서 병합 (purchase_order_id nullable)"

    USERS {
        int id PK
        string email UK
        string password_hash "PBKDF2-SHA256, 탈퇴 시 삭제"
        string role "user / admin / test_admin"
        string provider "local / google / naver / kakao"
        bool is_active
        datetime deleted_at "소프트 삭제"
    }
    SUPPLIERS {
        int id PK
        string name UK
        string order_method "email / webhook / manual"
        string webhook_url
        string template "standard / simple"
    }
    PRODUCTS {
        int id PK
        int supplier_id FK
        string keyword "소싱 근거 트렌드 키워드"
        int wholesale_price
        int sale_price "도매가 x 2.2 마크업 제안"
        string source_url "upsert 자연 키"
        string status "sourced / registered"
        json options
    }
    ORDERS {
        int id PK
        string order_no UK
        int user_id FK "nullable - 탈퇴 회원 주문 보존"
        string status "received/ordering/ordered/stocked"
        int total_amount
    }
    ORDER_ITEMS {
        int id PK
        int order_id FK
        int product_id FK
        int purchase_order_id FK "nullable - 미배정 품목"
        int quantity
        int unit_price
        int wholesale_price
    }
    PURCHASE_ORDERS {
        int id PK
        string po_no UK
        int supplier_id FK
        string status "pending / sent / received"
        string send_channel
        text send_log "발송 이력 감사 로그"
        datetime sent_at
        datetime received_at
    }
    TREND_KEYWORDS {
        int id PK
        string batch_id "스냅샷 묶음 (append-only)"
        string keyword
        string category
        int rank
        float score
        datetime collected_at
    }
    RPA_JOBS {
        int id PK
        string name UK
        int interval_minutes
        datetime last_run_at
        string last_status
    }
    RPA_LOGS {
        int id PK
        string job_name
        string status
        string triggered_by "scheduler / manual / order"
        int items_count
    }
```

| 설계 특징 | 내용 |
|---|---|
| **시계열 스냅샷** | `trend_keywords`는 갱신 없이 `batch_id` 단위로만 쌓아 직전 스냅샷과의 순위·점수 비교(급상승 탐지)가 가능 |
| **자연 키 upsert** | `products`는 `(supplier_id, source_url)` 조합으로 재수집 시 중복 없이 갱신. `registered` 상태가 되면 관리자 확정 값(상품명·판매가)을 소싱 파이프라인이 덮어쓰지 않음 |
| **발주 병합용 nullable FK** | `order_items.purchase_order_id`가 `NULL`이면 '발주 미배정' — 공급처별 `pending` 발주서에 계속 병합될 수 있게 설계 |
| **소프트 삭제** | 회원 탈퇴는 `deleted_at` + 개인정보 익명화로 처리하고 주문·발주 감사 기록은 보존 |
| **경량 마이그레이션** | `database.py`의 `ensure_schema()`가 기동 시 부족한 컬럼만 `ALTER TABLE`로 추가 (Alembic 없이 배포 단순화) |

---

## Key Technical Challenges & Solutions

### 1. 동적 페이지 수집 · 차단 회피가 아닌 "준수" · 컨테이너에서의 Playwright

| Problem | Solution | 코드 |
|---|---|---|
| 랭킹·도매 페이지는 JS 렌더링이라 정적 요청으로는 목록이 비어 있음 | Playwright Chromium으로 렌더링 후 `wait_until="domcontentloaded"` + 대상별 `wait_for_selector` — `networkidle` 대기를 피해 광고·트래커가 끝날 때까지 기다리지 않음 | `rpa/sourcing/wholesale.py` |
| 키워드 × 사이트 조합마다 브라우저를 띄우면 느리고 메모리 부족 | **작업당 브라우저 1회 기동**, 하나의 page를 모든 타깃·키워드에 재사용. 헤드리스는 `RPA_HEADLESS`로 제어 | `rpa/common.py · browser_page()` |
| 무리한 요청은 차단·법적 리스크로 이어짐 | 우회 대신 **준수**: 도메인별 `robots.txt` 확인(캐시), thread-safe **도메인별 Rate Limiter**(`RPA_REQUEST_DELAY_SEC`), 이용약관이 허용한 대상만 `*_TARGETS` 로 등록, 식별 가능한 User-Agent | `RateLimiter`, `robots_allowed()` |
| 사이트 하나의 실패가 전체 작업을 중단 | URL 단위 `try/except → continue`, 실패는 `rpa_logs` 와 텔레그램/디스코드 알림으로 남김 | `rpa_jobs.run_job()` |
| 같은 이미지를 매번 다시 다운로드 | URL **SHA-1 파일명 캐시** — 이미 있으면 요청 자체를 생략 | `_download_image()` |
| `python:3.11-slim` 에서 `playwright install` exit 127 | 드라이버가 쓰는 `libatomic1 · libstdc++6` 를 먼저 설치하도록 Dockerfile 수정, `--no-sandbox --disable-dev-shm-usage` 로 컨테이너 실행 | `Dockerfile` |

### 2. 주기 동기화 · 중복 실행 방지 · 이벤트 루프 보호

- **Non-blocking 스케줄러**: FastAPI `lifespan` 에서 시작한 asyncio 루프가 30초마다 `last_run_at + interval_minutes` 가 지난 작업을 찾아 `asyncio.to_thread()` 로 실행 → 동기 Playwright/pandas 작업이 API 응답을 막지 않습니다.
- **중복 실행 차단**: `threading.Lock` 으로 보호한 `_running` 집합. 스케줄러는 실행 중인 작업을 건너뛰고, 수동 실행은 `409 Conflict` 를 반환합니다.
- **관측 가능성**: 실행마다 `rpa_logs` 에 `triggered_by · status · items_count · message` 기록 → 관리자 화면의 성공률 차트와 로그 테이블로 노출.
- **스레드 → WebSocket**: 워커 스레드의 `manager.publish()` 는 `loop.call_soon_threadsafe()` 로 이벤트 루프에 위임되어 경쟁 상태 없이 전달되고, `admin_only` · `user_id` 로 수신 대상이 필터링됩니다.

### 3. 데이터 정제 · 중복 처리 전략

| 단계 | 전략 |
|---|---|
| **Trend** | 소스(데이터랩·랭킹)를 합친 뒤 허용 카테고리만 남기고 `(keyword, category)` 로 그룹핑 → `score=max`, 출처는 합집합 문자열 → 점수순 `rank`. 결과는 `batch_id` **스냅샷**으로 append-only 저장해 시계열 비교가 가능 |
| **Sourcing** | `(supplier_id, source_url)` 을 자연 키로 **upsert** — 기존 상품은 가격·재고·이미지만 갱신. `sourced` 상태일 때만 판매가를 재계산하고, 판매 등록(`registered`)된 상품은 관리자가 정한 가격·상품명을 덮어쓰지 않음 |
| **Purchase Order** | `purchase_order_id IS NULL` 인 주문 품목만 대상 → 공급처별로 묶어 **기존 `pending` 발주서에 병합**(없을 때만 생성). 같은 품목이 두 발주서에 들어가거나 공급처당 대기 발주서가 여러 장 생기지 않음. 합계는 매번 품목 기준으로 재계산 |

### 4. 비교 가능한 트렌드 점수 — 앵커 정규화

데이터랩은 **요청마다 최댓값 기준의 상대 점수**를 돌려주고, 한 요청에 키워드 5개까지만 넣을 수 있습니다. 서로 다른 요청의 점수를 그대로 비교하면 순위가 왜곡됩니다.

```text
요청 1: [기준 키워드, A, B, C, D]   →  score(A) = value(A) / value(기준) × 50
요청 2: [기준 키워드, E, F, G, H]   →  score(E) = value(E) / value(기준) × 50
```

카테고리 첫 키워드를 **앵커로 매 요청에 포함**해 모든 점수를 같은 척도로 환산했습니다. (`rpa/trend/collector.py · collect_naver_datalab()`)

### 5. 추천 로직과 "추천 이유" 산출

추천은 블랙박스 모델 대신 **설명 가능한 규칙**으로 설계해, 화면에 근거를 함께 보여 줍니다.

| 추천 | 산출 로직 | 화면에 노출되는 근거 |
|---|---|---|
| **급상승 키워드** | 직전 스냅샷과 merge → `growth = (score − prev) / prev`, `rank_change = prev_rank − rank`<br/>`surge = growth ≥ 0.15 or rank_change ≥ 5` | ▲ 급상승 표시, 증감률(%) · 순위 변동, 신규 진입 여부 |
| **소싱 대상** | 최신 스냅샷 상위 8개 키워드로만 도매 검색 | 상품 카드의 `#키워드` 배지 |
| **판매가 · 마진** | `ceil(도매가 × 2.2 / 1000) × 1000 − 100` (최소 도매가 + 1,000원), `margin = (판매가 − 도매가) / 판매가` | 예상 판매가 · 마진율 (50% 미만은 경고 색) |
| **추천 상품명** | `[시즌] + 원 상품명 + 원 키워드 + 같은 카테고리 상위 트렌드 키워드 + "무드"` | 예) `[FW] 프렌치 스트라이프 셔츠 카라 니트 무드` |
| **스토어 진열** | `sort=trend` → 상품 키워드의 현재 `trend_rank` 오름차순, 동순위는 등록일 | "트렌드 n위" 라벨, TREND PICKS 섹션 |

### 6. 권한 이중 차단 — 면접관이 마음껏 눌러 봐도 안전한 관리자 화면

- `test_admin` 토큰의 모든 non-GET `/api/*` 요청(`/api/auth/*` 제외)을 **`read_only_guard` 미들웨어가 라우터 진입 전 403** 으로 차단 (CORS 미들웨어 안쪽에 배치해 403에도 CORS 헤더 유지 — 테스트로 검증).
- 각 변경 엔드포인트는 다시 `Depends(require_admin)` 로 **실제 관리자만** 허용 → 미들웨어가 빠져도 안전한 2단계 방어.
- 실제 관리자는 `.env` 의 `ADMIN_TOKEN` 으로만 진입하며 **5회 실패 시 5분 잠금**. 프런트는 `WriteButton` 으로 잠금 아이콘을 보여 주는 보조 수단일 뿐입니다.

---

## Performance

측정 기반 수치는 아직 수집하지 않았습니다(계측 환경 마련이 로드맵). 다만 설계 단계에서 적용한 최적화와 그 근거는 코드에 남아 있습니다.

| 대상 | 문제 | 적용한 방법 | 효과 |
|---|---|---|---|
| Playwright 수집 | 키워드 × 사이트마다 브라우저 기동 시 시작 오버헤드 반복 | 작업당 브라우저 1회 기동 · page 재사용 (`browser_page()`) | 브라우저 기동 비용을 작업당 1회로 축소 |
| 페이지 로드 대기 | `networkidle` 대기 시 광고·트래커 요청까지 기다려 불필요하게 지연 | `domcontentloaded` + 대상 `wait_for_selector` 조합 | 필요 요소만큼만 대기 `[측정 필요]` |
| 상품 이미지 | 매 수집 주기마다 동일 이미지 재다운로드 | URL SHA-1 파일명 캐시 — 존재하면 요청 생략 (`_download_image()`) | 이미지 트래픽 · 응답 시간 절감 `[측정 필요]` |
| API 응답 | 수집 작업(동기·수십 초)이 요청 처리를 점유 | `asyncio.to_thread()` 워커 스레드 분리 | 수집 중에도 API 응답 유지 |
| 콜드 스타트 | Render 무료 플랜 슬립 후 첫 요청 지연 | `/health` 엔드포인트 + 기동 확인 절차 문서화 | 운영 점검 절차 확보 (슬립 자체는 플랫폼 한계) |

> 향후 계획: `page.route()` 리소스 차단, 사이트별 병렬 수집, API 응답 시간 계측(로드맵 참조)

---

## Tech Stack

| 구분 | 기술 | 선택 이유 |
|---|---|---|
| **Backend** | Python 3.11, FastAPI, Uvicorn, WebSockets, SQLAlchemy 2, PyJWT, Pydantic v2 | 비동기 WebSocket + 동기 작업 threadpool, 자동 OpenAPI 문서 |
| **Frontend** | React 19, Vite, Tailwind CSS v4, React Router, Plotly.js, FontAwesome | 컴포넌트 단위 관리자 · 스토어 화면, 인터랙티브 차트 |
| **RPA / Data** | Playwright (Chromium), BeautifulSoup4, Requests, pandas, NumPy | JS 렌더링 페이지 수집, 스냅샷 비교 · 집계 |
| **Document** | openpyxl (Excel), ReportLab (PDF), Jinja2 | 공급처가 바로 쓰는 발주서 양식 |
| **Database** | TiDB Cloud (MySQL 호환 · TLS), SQLite (로컬 · 테스트) | 무료 컨테이너 재시작에도 데이터 유지, 같은 ORM 코드로 로컬 실행 |
| **Infra / CI** | Docker, Render (Web Service + Static), Netlify, GitHub Actions, GitHub Pages | Git push 자동 배포, PR마다 테스트 · 빌드 |
| **External** | 네이버 데이터랩 API, Google · Naver · Kakao OAuth, SMTP, Telegram · Discord Webhook | 수집 · 로그인 · 발송 · 운영 알림 |

---

## API Architecture

| Router | 대표 엔드포인트 | 권한 |
|---|---|---|
| `auth` | `POST /api/auth/register · login · test-login · admin-login`, `GET /api/auth/oauth/{provider}/login` | Public |
| `shop` | `GET /api/shop/home · products · products/{id}`, `POST /api/shop/orders`, `GET /api/me/orders` | Public / User |
| `trends` | `GET /api/trends/public-top · latest · history · categories` | Public |
| `catalog` | `GET /api/products`, `POST /api/products/{id}/register`, `GET/POST/PUT/DELETE /api/suppliers` | Admin read / **Admin write** |
| `orders` | `POST /api/orders · orders/simulate · orders/webhook`, `GET /api/purchase-orders/{id}/preview · excel · pdf`, `POST …/send`, `PATCH …/status` | Admin read / **Admin write** / `X-Webhook-Secret` |
| `admin` | `GET/PATCH /api/admin/rpa/jobs`, `POST /api/admin/rpa/jobs/{name}/run`, `GET /api/admin/rpa/logs · stats`, `PATCH /api/admin/users/{id}/role` | Admin read / **Admin write** |
| `realtime` | `WS /ws?token=` → `order.created · po.created · po.updated · po.failed · trend.surge · rpa.job · user.role` | 토큰 권한별 필터 |

> 전체 명세: [Swagger UI](https://fashionpick-api.onrender.com/docs) · 데이터 모델과 보안 설계: [docs/architecture.md](docs/architecture.md)

---

## Directory Structure

```text
fashionpick/
├── backend/
│   ├── app/
│   │   ├── main.py             # lifespan(테이블·시드·스케줄러), read_only_guard, CORS
│   │   ├── config.py           # .env 기반 설정 (RPA 모드·대상·주기·발송 채널)
│   │   ├── database.py         # TiDB(TLS) / SQLite 엔진
│   │   ├── models.py · schemas.py · security.py
│   │   ├── routers/            # auth · shop · trends · catalog · orders · admin · realtime
│   │   └── services/           # trends(스냅샷·급상승) · catalog(upsert·가격·상품명)
│   │                           # ordering(발주 병합·발송) · rpa_jobs(스케줄러) · realtime(WS)
│   └── tests/                  # pytest 27 — 인증 · 권한 · 주문→발주 흐름 · WS 이벤트 범위
├── rpa/
│   ├── common.py               # RateLimiter · robots.txt · Playwright browser_page
│   ├── trend/collector.py      # 데이터랩(앵커 정규화) · 랭킹 페이지 · pandas 병합
│   ├── sourcing/wholesale.py   # 도매 검색 · 이미지 캐시
│   └── purchase_order/         # generator(Excel·PDF) · dispatcher(메일·웹훅·봇)
├── frontend/src/
│   ├── pages/                  # Main · Shop · ProductDetail · Trends · Login · MyPage · admin/*
│   ├── components/             # Layout · AdminLayout · ProductCard · Plot · Toasts · ui
│   ├── context/                # Auth · Realtime(WebSocket) · Theme
│   └── lib/                    # api · format · site
├── docs/                       # GitHub Pages 포트폴리오 · 설계서 · 배포 가이드 · 영상 제작 도구
├── .github/workflows/          # ci(pytest + build) · pages
├── Dockerfile                  # Python 3.11-slim + Playwright Chromium (Render)
└── docker-compose.yml · render.yaml · netlify.toml
```

---

## Getting Started

```bash
py -3.11 -m venv .venv && .venv\Scripts\activate
pip install -r requirements.txt && playwright install chromium
copy .env.example .env                                   # 기본값: RPA_MODE=demo, SQLite

uvicorn backend.app.main:app --reload --port 8000        # http://localhost:8000/docs
cd frontend && npm ci && npm run dev                     # http://localhost:5173
```

- **demo 모드**(기본)는 외부 사이트에 접속하지 않고 샘플 데이터로 전체 흐름을 재현합니다. 실제 수집은 `RPA_MODE=live` 와 `NAVER_DATALAB_*`, `TREND_SCRAPE_TARGETS`, `WHOLESALE_TARGETS` 를 설정합니다.
- 로그인 화면의 **[일반 회원 테스트 로그인]** · **[테스트 관리자 로그인]** 으로 바로 체험할 수 있습니다. 전체 권한은 `/admin/login` 에서 `ADMIN_TOKEN` 으로 진입합니다.
- Docker: `docker compose up --build` · 배포 절차: [docs/deployment.md](docs/deployment.md)

## Quality & CI/CD

```bash
python -m pytest backend/tests -q     # 29 passed — 임시 SQLite · demo 모드 · 스케줄러 off
```

| 테스트 영역 | 검증 내용 |
|---|---|
| Auth | 비밀번호 규칙(6가지 약한 패턴 거부), 가입 · 로그인 · 토큰 보호, OAuth 미설정 처리, 회원 탈퇴(익명화 · 재가입 · 관리자 차단) |
| Roles | 실제/테스트 관리자 발급, 잘못된 토큰 거부, 테스트 관리자 쓰기 403 + CORS 헤더, 일반 회원 관리자 API 차단 |
| Flow | 가격 규칙, 공개 API의 도매 정보 비노출, **등록 → 회원 주문 → 발주서 생성**, 웹훅 인증, RPA 동기 실행, **WS 이벤트 수신 범위** |

`main` 에 push 하면 GitHub Actions가 백엔드 테스트와 프런트엔드 빌드를 실행하고, Render · Netlify가 자동 배포합니다. `docs/` 변경은 GitHub Pages로 배포됩니다.

## Roadmap

- [ ] Playwright `page.route()` 로 이미지 · 폰트 · 트래커 요청 차단 → 수집 속도 · 트래픽 절감
- [ ] 사이트별 `async_playwright` 병렬 수집 (도메인별 Rate Limit 유지)
- [ ] 도매 플랫폼 공식 API · 제휴 연동, 재고 동기화
- [ ] 판매 · 조회 데이터를 반영한 회원별 추천

## Team & Contributions

3조 팀 프로젝트 — 4인 협업 (역할 분담은 조 내부 합의에 따라 조정될 수 있습니다)

| 팀원 | 역할 | 담당 영역 |
|---|---|---|
| **박미금** (조장) | PM · 기획 | 요구사항 정의, 일정 관리, 서비스 기획·화면 흐름, 산출물 총괄 |
| **김모란** | Backend · RPA | FastAPI 라우터 · 인증, DB 모델·마이그레이션, 스케줄러, 트렌드 수집·소싱·발주 파이프라인 |
| **이오리** (발표) | Frontend · 발표 | 스토어·관리자 화면, WebSocket 연동, 발표자료·시연 영상 제작 |
| **홍기흥** | Infra · QA | Docker·Render 배포, CI/CD, 테스트 코드, 운영 문서 |

### 본인(김모란) 기여 상세

| 구현 항목 | 파일 | 내용 |
|---|---|---|
| 인증 · 권한 | `routers/auth.py`, `security.py` | JWT 발급·검증, PBKDF2 해시, OAuth 3사 콜백, 관리자/테스트 관리자 분리, 회원 탈퇴(익명화) |
| 데이터 모델 | `models.py`, `database.py` | 9개 테이블 설계, `ensure_schema()` 경량 마이그레이션 |
| 트렌드 파이프라인 | `rpa/trend/collector.py`, `services/trends.py` | 데이터랩 앵커 정규화, 스냅샷 병합·랭킹, 급상승 탐지 |
| 소싱 파이프라인 | `rpa/sourcing/wholesale.py`, `services/catalog.py` | 도매 검색 수집, upsert, 판매가·마진·상품명 제안 |
| 발주 자동화 | `services/ordering.py`, `rpa/purchase_order/*` | 주문→공급처별 PO 병합, 엑셀·PDF 생성, 발송 채널 분기, 입고→주문 상태 전파 |
| 스케줄러 · 실시간 | `services/rpa_jobs.py`, `services/realtime.py` | 주기 실행·중복 차단·로그, thread-safe WebSocket 발행·권한 필터 |

<sub>© fashionpick team. All rights reserved.</sub>
