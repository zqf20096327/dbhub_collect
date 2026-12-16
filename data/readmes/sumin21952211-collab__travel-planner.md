# ✈️ 트래블 플래너 (Travel Planner)

대학교 데이터베이스 수업 프로젝트 과제로 제작한 **여행 일정 관리 웹 애플리케이션**입니다.  
**Python + Streamlit**으로 웹 화면을 구성하고, MySQL과 호환되는 클라우드 데이터베이스인 **TiDB Cloud**에 **PyMySQL(TLS 보안 연결)**로 연결하여 여행·장소·일정 데이터를 관리합니다.

---

## 📌 주요 기능

1. **🏠 홈 화면**
   - 전체 여행 수, 등록된 장소 수, 전체 일정 수 요약 카드 표시
   - 등록된 여행 목록 및 오늘 이후 다가오는 여행 일정(`JOIN` + 날짜·시간순 정렬) 표시
2. **🧳 여행 관리 (`trips`)**
   - 여행 목록 조회 및 키워드 검색 (제목, 목적지, 설명)
   - 여행 추가, 수정, 삭제 (시작일 ≤ 종료일 검증 및 삭제 전 확인)
3. **📍 장소 관리 (`places`)**
   - 장소 목록 조회, 키워드 검색 및 장소 유형 필터링
   - 장소 추가, 수정, 삭제
   - 일정에 연결된 장소를 삭제하려 할 때 연결된 일정 정보를 알기 쉽게 안내
4. **🗓️ 일정 관리 (`itinerary_items`)**
   - 여행별 필터링 및 검색
   - 여행·장소 드롭다운 선택, `JOIN`으로 여행 이름·장소 이름 함께 표시
   - 방문 날짜와 방문 시간 순서대로 정렬
   - 일정 날짜가 선택한 여행의 기간(`start_date` ~ `end_date`)을 벗어나지 않도록 검증

---

## 🗄️ 데이터베이스 구조 (`travel_planner`)

- **`trips`**: `trip_id` (PK), `title`, `destination`, `start_date`, `end_date`, `description`
- **`places`**: `place_id` (PK), `place_name`, `address`, `place_type`
- **`itinerary_items`**: `item_id` (PK), `trip_id` (FK → `trips.trip_id`), `place_id` (FK → `places.place_id`), `visit_date`, `visit_time`, `memo`

---

## 📁 프로젝트 파일 구성

```text
travel-planner/
├── app.py                         # Streamlit 웹 화면 및 사용자 인터페이스
├── db.py                          # TiDB Cloud 보안 연결 및 SQL CRUD 처리
├── requirements.txt               # 필요한 Python 패키지 목록
├── .gitignore                     # GitHub 업로드 제외 목록 (secrets.toml 보호)
├── .streamlit/
│   └── secrets.toml.example       # DB 접속 정보 설정 예시 파일
└── README.md                      # 프로젝트 안내 및 실행 가이드
```

---

## 🚀 로컬 환경에서 실행하기

### 1. 패키지 설치
가상환경을 생성한 뒤 필요한 패키지를 설치합니다.

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. 데이터베이스 접속 정보 설정 (`secrets.toml`)
예시 파일을 복사하여 `.streamlit/secrets.toml` 파일을 만들고, 본인의 TiDB Cloud 정보를 입력합니다.

```bash
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

`.streamlit/secrets.toml` 내용 예시:

```toml
[tidb]
host = "본인의-TiDB-Cloud-Host-주소"
port = 4000
user = "본인의-TiDB-Cloud-사용자명"
password = "본인의-TiDB-Cloud-비밀번호"
database = "travel_planner"
```

> **🔒 보안 안내**
> - `.streamlit/secrets.toml` 파일은 `.gitignore`에 포함되어 있어 GitHub에 올라가지 않습니다.
> - `db.py`는 `ssl_verify_cert=True`, `ssl_verify_identity=True`, `ssl_ca` 옵션을 적용해 TLS 인증서와 호스트 이름을 모두 검증합니다.
> - `ssl_ca`를 따로 지정하지 않으면 `certifi` 패키지의 신뢰 인증서 번들을 자동으로 사용합니다.

### 3. 앱 실행

```bash
streamlit run app.py
```

---

## ☁️ Streamlit Community Cloud 배포 방법

1. 이 프로젝트를 본인의 GitHub 저장소에 Push합니다. (`.streamlit/secrets.toml`이 올라가지 않았는지 꼭 확인하세요!)
2. [Streamlit Community Cloud](https://share.streamlit.io/)에 로그인한 뒤 **New app**을 클릭합니다.
3. GitHub 저장소, 브랜치, 메인 파일 경로(`app.py`)를 선택합니다.
4. **Advanced settings → Secrets** 입력란에 `.streamlit/secrets.toml`에 작성했던 `[tidb]` 설정 내용을 그대로 붙여넣습니다.
5. **Deploy**를 누르면 배포가 완료됩니다.
