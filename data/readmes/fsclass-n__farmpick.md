# farmpick

### 👉 [포트폴리오 바로가기 — https://fsclass-n.github.io/farmpick/](https://fsclass-n.github.io/farmpick/)

**AI 이미지 진단 × K-AI 데이터 분석 기반 농작물 병해충 진단 관리 플랫폼**

농작물 생육 사진을 AI(Gemini Vision)가 분석해 병해충 · 신뢰도 · 중증도 · 방제법을 추천(Pick)하고,
지역 · 작물별 발생 동향과 기업 수요를 함께 제공하는 B2B/B2C 스마트팜 플랫폼입니다.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React_19-61DAFB?style=flat-square&logo=react&logoColor=black)
![Vite](https://img.shields.io/badge/Vite-646CFF?style=flat-square&logo=vite&logoColor=white)
![Tailwind_CSS_v4](https://img.shields.io/badge/Tailwind_v4-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white)
![Gemini_Vision](https://img.shields.io/badge/Gemini_Vision-8E75B2?style=flat-square&logo=googlegemini&logoColor=white)
![TiDB](https://img.shields.io/badge/TiDB-EE0000?style=flat-square&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
[![CI](https://github.com/fsclass-n/farmpick/actions/workflows/deploy.yml/badge.svg)](https://github.com/fsclass-n/farmpick/actions/workflows/deploy.yml)
[![Deployed](https://img.shields.io/badge/Deployed_on-Render-46E3B7?style=flat-square)](https://farmpick.onrender.com)

---

## 01. 프로젝트 소개

> **"병해충 초기 증상은 눈에 보이지만, 비전문가가 병명과 방제법을 정확히 구분하기는 어렵습니다."**

- **개발 목적** — AI 모델과 K-AI(공공 농업 데이터) 분석으로, 사진 한 장으로 병해충 진단 → 증상 비교 → 방제 가이드까지 이어지는 농업 현장 도구 구축
- **해결하려는 문제**
  1. 병해충 초기 증상을 비전문가가 유사 병해와 구분하기 어려워 방제 시기를 놓침
  2. 발생 정보가 기관 · 지역별로 흩어져 있어 동향 파악이 어려움
  3. 진단 이후 어떤 방제를 해야 할지 안내가 끊김
- **핵심 가치** — *생육 이미지 업로드 → AI 진단 → 증상 비교 → 방제 가이드 → 농장 이력 관리* 를 한 서비스로 제공
- **개발 배경** — AI Hub 작물 병해충 이미지 데이터와 농촌진흥청 · 공공데이터포털 발생 정보를 활용한 데이터 입력 · 분석 자동화 플랫폼 과제

## 02. 핵심 기능

| 기능 | 설명 |
|---|---|
| **AI 이미지 진단** | 생육 이미지 업로드 → Gemini Vision 해석(키 미설정 시 Mock 폴백) → 병명 · 신뢰도 · 중증도 · 증상 · 원인 · 방제 · 유사 병해충 |
| **병해충 도감** | 유형(병/해충) · 작물 · 키워드 필터, 상세 모달에 **방제 4단계(예방→예찰→방제→사후) 스테퍼** 와 **유사 병해충 증상 비교** |
| **발생 동향 분석** | 월별 추이 · 지역별 발생 · 기상 연관 · 경보 · 기업 수요 차트(Recharts) |
| **마이팜 & AI 상담** | 농장 CRUD · 진단 이력 타임라인, 병해충 · 방제 질의 채팅(마크다운 응답) |
| **관리자 콘솔** | 통계 KPI · 회원 관리 · 병해충 콘텐츠 CRUD — 운영 관리자(보안키) / 테스트 관리자(읽기 전용) 권한 분리 |
| **활용 가이드** | 3분 빠른 시작(화면 캡처 4단계) · 주요 기능 · 작동 원리 파이프라인 · 기술 하이라이트 · FAQ — `/guide` |

## 03. 프로젝트 결과물

| 구분 | 자료 | 링크 |
|---|---|---|
| 🌐 서비스 | 실제 서비스(Render) | https://farmpick.onrender.com |
| 🌐 서비스(보조) | Netlify 데모 | https://farmpick.netlify.app |
| 📡 API | 백엔드 · API 문서 | https://farmpick-api.onrender.com/docs |
| 📖 소개 | 프로젝트 포트폴리오 | https://fsclass-n.github.io/farmpick/ |
| 📊 발표 | 발표 자료 | [확인 필요 — 미제작] |
| 🎬 시연 | 발표 · 시연 영상 | [확인 필요 — 미제작] |
| 💻 소스 | 소스코드 | https://github.com/fsclass-n/farmpick |
| 📄 문서 | 진행일지 · 산출물(HWPX · PDF) | [docs/](docs/) · [docs/산출물/](docs/산출물/) · [docs/pdf/](docs/pdf/) |

## 04. 서비스 시연

| 메인 | 진단 |
|---|---|
| ![메인](docs/images/main-screen.png) | ![진단](docs/images/diagnosis.png) |

| 도감 | 동향 | 관리자 |
|---|---|---|
| ![도감](docs/images/pests.png) | ![동향](docs/images/trends.png) | ![관리자](docs/images/admin.png) |

> 스크린샷은 `docs/tools/capture_screens.py`(Playwright)로 로컬 서버에서 직접 캡처한 실제 화면입니다.
> 체험: `farmer@farmpick.kr / Farm1234!` (농가) · 로그인 › 관리자 탭 › **테스트 관리자** 버튼(읽기 전용 관리 콘솔)

## 05. 기술 스택

| 영역 | 기술 | 역할 · 선택 이유 |
|---|---|---|
| Frontend | React 19 · Vite 8 · Tailwind CSS v4 · React Router 7 · Recharts · react-markdown | SPA + 차트 + AI 상담 마크다운 렌더링. Tailwind v4 `@utility` 디자인 토큰으로 Almanac × Leaf 컨셉 표준화 |
| Backend | Python · FastAPI · Pydantic · PyJWT | 요청/응답 스키마 검증, `/docs` 자동 문서, JWT(HS256) 역할 클레임 |
| Database | SQLAlchemy 2.0 · PyMySQL(TiDB) / Mock 계층 | `DATABASE_URL` 유무로 TiDB ↔ Mock 전환 — 키 없이도 전 기능 동작 |
| AI / Data | Google Gemini Vision(google-generativeai) · pandas · NumPy · scikit-learn · requests · BeautifulSoup · Playwright | 이미지 진단(스키마 강제 JSON) · 공공데이터 수집 · 발생 통계 파이프라인 |
| Infra | Docker · Render(Web Service · Static Site) · Netlify · GitHub Actions | Git 연동 자동 배포, paths-filter 변경 영역만 검증 · 배포 |

**선택 근거** — FastAPI: Pydantic으로 API 검증과 LLM 응답 스키마를 같은 모델로 관리 / React+Tailwind: 4인 팀의 컴포넌트 · 토큰 표준화 / Gemini: 멀티모달 이미지 이해 + 구조화 출력 / Mock 계층: 외부 키 없이 심사 · 데모 가능한 복원력

## 06. 시스템 아키텍처

```mermaid
flowchart LR
    U[사용자 브라우저] -->|HTTPS / JWT| FE[Frontend\nReact SPA\nRender Static · Netlify]
    FE -->|REST / CORS| BE[Backend\nFastAPI · Docker\nRender Web Service]
    BE -->|SQLAlchemy| DB[(TiDB Cloud\n또는 Mock 데이터)]
    BE -->|Vision 진단| AI[Google Gemini API]
    subgraph pipeline
        C[collectors\n농진청 · 기상] --> A[analysis\ntrend_analyzer]
        P[ai\nprompts · model]
    end
    BE -.수집·분석.- pipeline
```

**요청 흐름** — `POST /api/diagnosis`(multipart 이미지) → `services/gemini_service.diagnose()` → Gemini Vision 스키마 응답(키 없으면 도감 기반 Mock) → 진단 JSON + 이력 저장 → 결과 카드

## 07. 데이터베이스 설계

```mermaid
erDiagram
    users ||--o{ farms : owns
    users ||--o{ diagnosis_records : "diagnosed"
    farms ||--o{ diagnosis_records : has
    pests ||--o{ diagnosis_records : "matched"
    pests ||--o{ occurrence_stats : occurs
```

| 테이블 | 주요 컬럼 | 설명 |
|---|---|---|
| `users` | email · name · role(farmer/company/admin/admin_readonly) · password_hash | 회원 · 4단계 역할 |
| `pests` | name · type(병/해충/정상) · crop · symptoms · cause · control · severity | 병해충 도감 |
| `farms` | user_id · name · region · crop · area | 농장 관리 |
| `diagnosis_records` | user_id · farm_id · image · pest · confidence · severity · result(JSON) | 진단 이력 |
| `occurrence_stats` | crop · pest · region · month · count · weather | 발생 통계(동향) |
| `company_demands` | crop · pest · region · demand | 기업 수요 분석 |

## 08. 프로젝트 구조

```text
farmpick/
├── backend/app/
│   ├── main.py               # FastAPI 앱 · CORS · readonly_guard 미들웨어
│   ├── config.py             # .env 상위 순회 로드(Docker/로컬 공용)
│   ├── security.py           # JWT · PBKDF 해시 · require_roles · 보안키 compare_digest
│   ├── database.py/models.py # TiDB ↔ Mock 전환 · 테이블 모델
│   ├── mock_data.py          # 도감 · 통계 데모 데이터
│   ├── routers/              # auth · diagnosis · trends · pests · farms · chat · admin
│   └── services/gemini_service.py  # Gemini Vision 진단 + Mock 폴백
├── frontend/src/
│   ├── layouts/              # MainLayout(헤더·티커·드로어·푸터·Top 버튼) · AuthLayout
│   ├── pages/                # Home · Diagnosis · Trends · MyFarm · Chat · PestLibrary · Admin · Login · Signup · NotFound
│   ├── components/           # ProtectedRoute · Skeleton · Logo · SpecimenArt · SocialLogin
│   └── context/ · lib/       # AuthContext · api(JWT 첨부 · 읽기 전용 1차 차단)
├── pipeline/                 # collectors(base·rda) · analysis · ai(데이터 수집·분석·AI 골격)
├── docs/                     # 진행일지 · 산출물(HWPX·PDF) · images · tools(문서 생성·캡처)
├── render.yaml / netlify.toml / Dockerfile / docker-compose.yml
└── .github/workflows/deploy.yml
```

## 09. 핵심 기능 구현

- **AI 진단 폴백** — `gemini_service.diagnose()`는 Gemini Vision 응답을 스키마로 강제하고, 키 부재 · 호출 실패 시 도감 DB 기반 Mock이 **동일한 응답 구조**를 반환 → 프런트는 폴백 여부와 무관하게 렌더링, 응답의 `mock` 플래그로 표기
- **권한 체계(2중)** — 프런트 `api()` 레이어(1차, 편의) + 백엔드 `readonly_guard` 미들웨어(2차, 실제 경계)가 `admin_readonly` 의 모든 POST/PUT/PATCH/DELETE 를 403 차단 → 새 API 에도 자동 적용. 운영 관리자는 `/api/auth/admin-login` + `ADMIN_SECRET_KEY`(`hmac.compare_digest` 상수 시간 비교)로만 진입, 비밀번호 로그인 불가
- **도감 → 진단 연결** — 도감 `?q=`/`?highlight=` 파라미터로 홈 카드에서 상세 모달 직행, 같은 작물 · 유형의 유사 병해충 증상을 나란히 비교하는 "혼동 주의" 카드
- **배포 자동화** — `render.yaml` Blueprint(API + Static Site, Build Filter) + GitHub Actions(paths-filter 로 변경 영역만 임포트 · 빌드 검증) → main 푸시만으로 자동 배포 확인

## 10. 기술적 문제 해결

| Problem → Cause | Solution → Result |
|---|---|
| **관리자 권한이 실제로 검사되지 않음** — `user: dict = _admin_user` 가 FastAPI 의존성이 아닌 **기본값**으로 처리 | `Depends(_admin_user)` 로 교체 → 일반 사용자 403 · 읽기 전용 쓰기 차단 확인. *Learning: FastAPI 의존성은 반드시 `Depends()`로 주입* |
| **Render Docker 빌드 실패** — `failed to read dockerfile`: 서비스가 **리포지토리 루트**의 Dockerfile 을 요구 | 백엔드용 루트 `Dockerfile` 추가(python:3.11-slim → uvicorn) → 컨테이너 빌드 · 배포 성공 |
| **컨테이너 기동 IndexError** — `config.py` 가 `.env` 를 `parents[3]` 고정 인덱싱 → Docker 의 얕은 경로(`/app`)에서 범위 초과 | 상위 디렉터리를 순회하며 `.env` 존재 시에만 로드 → 로컬 · Docker 모두 안전, 기동 로그 확인 |
| **테스트 관리자 조작 위험** — 프런트 버튼 비활성만으론 API 직접 호출을 막을 수 없음 | `readonly_guard` 미들웨어에서 역할 + 메서드로 일괄 차단 → UI 우회 시에도 403 |

## 11. 성능 개선

| 항목 | 상태 |
|---|---|
| Vite 번들 크기 | build 시 500KB 초과 경고 발생 → 페이지 단위 코드 스플리팅 **측정 · 개선 예정** |
| API 응답 | 별도 벤치마크 미실시 — [확인 필요] |

(측정되지 않은 수치는 임의로 기재하지 않습니다.)

## 12. 팀원 역할 및 기여도

| 팀원 | 역할 | 담당 |
|---|---|---|
| 이오리(조장) | PM · 데이터 수집/분석 · 문서 | pipeline/collectors · analysis, 진행일지 · 산출물, 총괄 |
| 박미금 | Frontend · UI/UX | 화면 설계 · Almanac × Leaf 디자인 시스템 |
| 김모란 | Backend · 인증/권한 | FastAPI 라우터 · JWT · 권한 미들웨어 |
| 홍기흥 | AI · 인프라 | Gemini 연동 · pipeline/ai · Docker/CI |

협업: main 브랜치 직접 커밋 + GitHub Actions 검증 · Render 자동 배포. (Branch 전략 · PR 리뷰 프로세스는 향후 과제)

## 13. 프로젝트 실행 방법

```bash
# 백엔드  (Python)
pip install -r requirements.txt
cd backend && uvicorn app.main:app --reload --port 8000   # http://localhost:8000/docs

# 프런트엔드 (Node)
cd frontend && npm install && npm run dev                  # http://localhost:5173
```

- `.env.example` 을 `.env` 로 복사해 설정. **`GEMINI_API_KEY` · `DATABASE_URL` 미설정 시 Mock 모드로 전 기능 동작**
- `ADMIN_SECRET_KEY` — 관리자 보안키(로그인 › 관리자 탭에서 입력), 미설정 시 로컬 기본값
- Docker: `docker compose up --build` (backend :8000 · frontend :5173)

### 테스트 계정

| 역할 | 이메일 | 비밀번호 |
|---|---|---|
| 농가 | farmer@farmpick.kr | Farm1234! |
| 기업 담당자 | company@farmpick.kr | Corp1234! |
| 관리자 | 로그인 › 관리자 탭 › `.env` 의 `ADMIN_SECRET_KEY` 입력 | — |
| 테스트 관리자 | 로그인 › 관리자 탭 › **테스트 관리자 로그인** 버튼 | 읽기 전용 |

## 14. 향후 개선 사항

- 실제 AI Hub 병해충 이미지 · 농진청 발생 데이터 파이프라인 가동(현재 골격)
- 진단 비동기 작업 큐 · 이미지 오브젝트 스토리지(S3 등)
- 작물 · 병해별 정답셋 기반 정량 정확도 평가
- OAuth 실연동, HttpOnly 쿠키 인증(JWT는 현재 localStorage — XSS 대비 개선 과제)
- 번들 코드 스플리팅, Alembic 마이그레이션, 관리자 CRUD 확장(농가 · 매뉴얼 · 진단 이력)

## 이미지 출처

`frontend/public/images/*.webp` 는 [Unsplash License](https://unsplash.com/license) 무료 이미지를 WebP로 최적화한 것입니다.
작가 정보는 `frontend/src/lib/photos.js` 와 서비스 푸터 *Photos from Unsplash* 에서 확인할 수 있습니다.
