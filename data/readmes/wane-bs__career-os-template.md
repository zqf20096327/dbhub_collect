<div align="center">

# 🚀 CareerOS: Personal Career Operating System
### *Harvard Single-Page CV Engine & Multi-Mode Career Infrastructure (v2.1)*

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![TeX Live](https://img.shields.io/badge/TeX_Live-2024-green.svg?logo=latex&logoColor=white)](https://www.tug.org/texlive/)
[![Build & Sentinels](https://img.shields.io/badge/sentinels-passing-brightgreen.svg?logo=github-actions&logoColor=white)](.github/workflows/ci.yml)
[![Architecture](https://img.shields.io/badge/architecture-v2.1--Multi--Mode-orange.svg)](docs/README.md)
[![Tests](https://img.shields.io/badge/tests-59%20passed-brightgreen.svg)](tests/)
[![Integrity](https://img.shields.io/badge/SSOT-Zero--Hallucination-purple.svg)](metadata/core/GROUND_TRUTH.template.md)
[![Page Strictness](https://img.shields.io/badge/Harvard_Layout-Strictly_1--Page-red.svg)](cv/Harvard_Master_Resume.template.tex)
[![License](https://img.shields.io/badge/license-MIT-informational.svg)](LICENSE)

<p align="center">
  <b>CareerOS</b> is an open-source, production-grade career infrastructure for ambitious software engineers, quantitative analysts, and finance professionals.<br/>
  It decouples empirical career proofs from presentation channels, enforces automated mathematical sentinels, and transforms unstructured career achievements into Harvard-standard resumes.
</p>

[Quick Start](#-quick-start) • [Interactive UI](#-streamlit-interactive-ui-daily-driver) • [Standalone Releases](#-standalone-desktop-app--cross-platform-releases-v21) • [System Architecture](#-system-architecture) • [DSPy ReAct Engine](#-dspy-react-interactive-engine) • [Key Features](#-key-features) • [Directory Tree](#-canonical-directory-tree) • [Publish Guide](PUBLISH_GUIDE.md)

---

</div>

## 🌟 Architectural Paradigm: Prompt-Centric vs. DSPy Program-Centric

CareerOS v2.0 eliminates prompt drift and LaTeX syntax corruption by implementing a **4-Layer Decoupled Architecture**:

$$\text{SSOT Storage (YAML/MD)} \xrightarrow{\text{Declarative Signatures}} \text{Reasoning Engine (JSON Payload)} \xrightarrow{\text{Assertions and Sentinels}} \text{Deterministic Adapter (LaTeX/PDF)}$$

| Tầng Kiến Trúc | Hiện Trạng Prompt-Centric (v1.0) | Đột Phá DSPy Program-Centric (v2.0) | Lợi Ích Cốt Lõi |
| :--- | :--- | :--- | :--- |
| **Data Contract** | Văn bản Markdown tự do, thiếu trường dữ liệu | **YAML Frontmatter** với `id`, `verified_numbers`, `bullet_pool` | Dữ liệu có cấu trúc, chống ảo giác 100% |
| **Serialization** | AI chỉnh sửa trực tiếp mã nguồn `.tex` | **`LaTeXSafeAdapter`** & `tailored_payload.json` | 0% lỗi biên dịch ký tự đặc biệt (`%`, `&`, `_`) |
| **Verification** | Chạy kiểm tra tĩnh ở bước cuối | **Closed-Loop Assertions** ($\text{Nums}(y) \subseteq \text{Nums}(\mathcal{G})$) | Tự động báo mã lỗi có cấu trúc để AI refine |
| **Interactive UX** | Trả lời tự do không đồng nhất | **Khung ReAct** + 5 Bộ **Canned Response Protocols** | Phản hồi chuyên nghiệp, luôn trích dẫn số liệu |

---

## 🏛️ System Architecture (v2.1 5-Tier Architecture)

```mermaid
flowchart TD
    subgraph Tier0["Tầng 0: Multi-Entrypoint Launcher (launcher.py)"]
        CLI_IN["./CareerOS or python launcher.py"] --> DISPATCHER{"LauncherModeDispatcher"}
        DISPATCHER -->|"Default (No args)"| UI_MODE["1. Streamlit UI (Port 8501 Auto-Detect)"]
        DISPATCHER -->|"--mcp"| MCP_MODE["2. FastMCP Server (stdio, Zero-Stdout Log)"]
        DISPATCHER -->|"--cli &lt;script&gt;"| CLI_MODE["3. In-Process CLI Runner (SafeProcessAdapter)"]
        DISPATCHER -->|"--smoke-test"| SMOKE_MODE["4. SmokeTestSentinel (Isolated TempDir)"]
    end

    subgraph Tier1["Tầng 1: SSOT Data Layer (YAML Frontmatter & Markdown)"]
        GT["GROUND_TRUTH.template.md<br/><i>Canonical Identity Anchor</i>"]
        PROF["profile.template.md<br/><i>Verified GPA, Contact, Education</i>"]
        PORT["metadata/portfolio/<br/><i>STAR Experiences, Projects, Credentials</i>"]
        ROADMAP["metadata/career_roadmap/<br/><i>5-Stage Blueprint & LIA Matrices</i>"]
        APPS["metadata/applications/<br/><i>active/ dossiers & context.md</i>"]
    end

    subgraph Tier2["Tầng 2: Agent Orchestration, AI Gateways & Secret Vault"]
        VAULT["CompliantSecretVault (scripts/core/secret_vault.py)<br/>• OS Keyring Backend (career-os-vault)<br/>• Headless RAM Fallback (_ephemeral_store)<br/>• Right to Erasure (wipe_all_secrets)<br/>• Reversible PII Masking/Restoration"]
        
        GATEWAY["AIProviderGateway (scripts/core/adk_orchestrator.py)"]
        
        GATEWAY --> MODE_BYOK["1. Direct API (BYOK)<br/>Google ADK LlmAgent & Lifecycle Callbacks"]
        GATEWAY --> MODE_MCP["2. Local FastMCP Server (scripts/core/mcp_server.py)<br/>4 Tools: get_ssot_context, submit_tailored_payload,<br/>run_sentinel_audit, compile_cv_pdf"]
        GATEWAY --> MODE_BRIDGE["3. Zero-API Prompt Bridge<br/>S0 Signed JWT + PII-Masked Clipboard Prompt"]
        GATEWAY --> MODE_GEMINI_IMPORT["4. Gemini Web Import Code<br/>Read-Only Repo Snapshot + S0 JWT + 4 Task Contracts"]
        
        REACT["ReAct Engine (scripts/react_update_engine.py)<br/>Thought &rarr; Action &rarr; Observation"]
        VAULT <--> GATEWAY
        PORT -.-> REACT
        GT -.-> REACT
        PROF -.-> REACT
    end

    subgraph Tier3["Tầng 3: Cryptographic State Engine (RFC 7519 JWT)"]
        TOKEN_MGR["StageTokenManager (scripts/core/stage_token.py)<br/>HS256 JWT Signed via STAGE_SIGNING_KEY"]
        S0["Stage S0: SSOT Grounding"] -->|prev_jti chain| S1["Stage S1: Tailoring Ingestion"]
        S1 -->|prev_jti chain| S2["Stage S2: Sentinel Verification"]
        S2 -->|prev_jti chain| S3["Stage S3: LaTeX Compilation"]
        S3 -->|prev_jti chain| S4["Stage S4: Complete Delivery"]
        TOKEN_MGR -.-> S0
    end

    subgraph Tier4["Tầng 4: Deterministic Sentinels & Test Suite (59 Tests)"]
        SSOT_AUDIT["validate_ssot.py<br/><i>363+ Assertions & Nums(y) &sube; Nums(SSOT)</i>"]
        RULE_AUDIT["validate_cv_rules.py<br/><i>YAML Schemas & Repo URL Verification</i>"]
        ATS_AUDIT["Poppler pdftotext<br/><i>ATS Lexical Overlap Matcher</i>"]
        TEST_SUITE["59 Unit Tests (tests/)<br/><i>Dynamics, Core, Integration, UI Smoke, AppTest, Zero-Leakage</i>"]
    end

    subgraph Tier5["Tầng 5: Presentation, UI Tabs & Multi-Platform Packaging"]
        UI_APP["Streamlit UI (ui_app.py)<br/>• Tab 1: SSOT Manager (tab_ssot.py)<br/>• Tab 2: Auto CV Compiler (tab_cv_compiler.py)<br/>• Tab 3: Interview Prep (tab_interview.py)"]
        
        ADAPTER["LaTeXSafeAdapter (scripts/core/latex_adapter.py)<br/><i>Auto-Escape LaTeX Special Characters</i>"]
        TEX["cv/Harvard_Master_Resume.template.tex<br/><i>Block Markers Harvard Layout</i>"]
        COMPILER["scripts/compile_cv.py<br/><i>Multi-pass pdflatex + pdfinfo (1 Page Strict)</i>"]
        PDF["dist/pdf/*.pdf<br/><i>Certified Harvard 1-Page Resume</i>"]
        
        PACKAGING["Standalone Packaging (packaging/)<br/>• PyInstaller --onedir (career_os.spec)<br/>• Inno Setup Windows Installer (windows_installer.iss)<br/>• CI/CD Cross-Platform Releases (.github/workflows/release.yml)"]
    end

    UI_MODE --> UI_APP
    MCP_MODE --> MODE_MCP
    CLI_MODE --> GATEWAY
    
    GATEWAY <==> TOKEN_MGR
    TOKEN_MGR <==> Tier4
    Tier4 --> ADAPTER
    ADAPTER --> TEX
    TEX --> COMPILER
    COMPILER --> PDF
    PDF --> ATS_AUDIT
    PDF --> SSOT_AUDIT
    PDF --> RULE_AUDIT
```

---

## 🤖 DSPy ReAct Interactive Engine

Khi người dùng cập nhật kinh nghiệm, dự án, chứng chỉ hoặc điểm GPA mới, CareerOS kích hoạt chu trình **ReAct (Reasoning + Action)** 4 bước khép kín:

```mermaid
sequenceDiagram
    autonumber
    actor Candidate as "Candidate"
    participant Engine as "ReAct Engine (DSPy)"
    participant Sentinel as "Automated Sentinels"
    participant Protocol as "Canned Response Protocol"

    Candidate->>Engine: "Yêu cầu cập nhật dự án: tối ưu hóa danh mục bằng Python, giảm 35% độ trễ, xử lý 200,000 dòng"
    Note over Engine: Step 1 (THOUGHT): Phân loại INTENT_UPDATE_PROJECT<br/>Trích xuất verified_numbers: 35%, 200,000
    Engine->>Sentinel: Step 2 (ACTION): Kiểm tra tính hợp lệ liên kết và schema YAML
    Sentinel-->>Engine: Step 3 (OBSERVATION): Exit code 0 (0 vi phạm SSOT)
    Note over Engine: Step 4 (REFINE/VERIFY): Xác nhận Nums(Input) tập con Nums(SSOT)
    Engine->>Protocol: Áp dụng CANNED_PROJ_CONFIRMATION
    Protocol-->>Candidate: Phản hồi chuẩn hóa với số liệu đã neo, kiến trúc STAR và link tệp
```

### 5 Bộ Mẫu Trả Lời Tự Động Chuẩn Hóa (`canned_responses`):
1. **`CANNED_EXP_CONFIRMATION`**: Xác nhận kinh nghiệm làm việc, số liệu định lượng, gạch đầu dòng Harvard XYZ.
2. **`CANNED_PROJ_CONFIRMATION`**: Xác nhận dự án kỹ thuật, repo URL, tech stack, và sơ đồ luồng dữ liệu.
3. **`CANNED_CRED_CONFIRMATION`**: Xác nhận chứng chỉ, URL kiểm định, cam kết không vi phạm danh mục chứng chỉ cấm.
4. **`CANNED_CORE_CONFIRMATION`**: Bảng đối soát đồng bộ 2 chiều giữa `profile.md` và `GROUND_TRUTH.md`.
5. **`CANNED_ROADMAP_LIA_CONFIRMATION`**: Báo cáo phân tích 5 trục năng lực LIA, OKRs quý và gắn thẻ Git bất biến `applied/...`.

---

## ⚡ Quick Start

### 1. Cài đặt Môi trường
- **Python**: Version 3.10 trở lên.
- **TeX Live & Poppler**:
  ```bash
  # Ubuntu / Debian
  sudo apt-get update && sudo apt-get install -y texlive-latex-base texlive-latex-extra poppler-utils
  
  # macOS
  brew install --cask mactex-no-gui && brew install poppler
  ```

### 2. Khởi Tạo Repository Trong 1 Câu Lệnh (`bootstrap.py`)
Khởi tạo và cá nhân hóa toàn bộ kho lưu trữ từ các tệp template:
```bash
python3 scripts/bootstrap.py \
  --name "Jane Doe" \
  --email "jane.doe@example.com" \
  --phone "+1 (555) 019-2834" \
  --role "Quantitative Analyst" \
  --university "Columbia University" \
  --gpa "3.85 / 4.0"
```

### 3. Kiểm Định Hệ Thống & Biên Dịch Master CV
```bash
# 1. Chạy bộ kiểm định SSOT và rà soát số liệu
python3 scripts/validate_ssot.py

# 2. Kiểm định liên kết dự án và đo độ phủ từ khóa ATS
python3 scripts/validate_cv_rules.py

# 3. Biên dịch CV Harvard nghiêm ngặt 1 trang (bản mẫu template hoặc sau bootstrap)
python3 scripts/compile_cv.py Harvard_Master_Resume.template.tex
# (Hoặc sau khi bootstrap: python3 scripts/compile_cv.py Harvard_Master_Resume.tex)
```

### 4. Tùy Biến CV Cho Từng Vị Trí Tuyển Dụng (One-Pass Payload Compilation)
```bash
python3 scripts/compile_cv.py \
  --payload metadata/applications/active/sample_role/tailored_payload.json \
  --output-name Jane_Doe_TargetRole
```

### 5. Tự Động Hóa Toàn Bộ Luồng Từ URL Tuyển Dụng ➔ CV 1 Trang (`one_click_tailor.py`)
Lấy cảm hứng từ cơ chế bóc tách DOM sạch của [`markdownload`](https://github.com/deathau/markdownload), CareerOS hỗ trợ trích xuất JD trực tiếp từ liên kết web hoặc tệp HTML, tự động lập Ma trận 4 phần, tối ưu bullet points từ kho SSOT và xuất bản PDF đạt chuẩn Harvard trong **1 câu lệnh duy nhất**:
```bash
# Trích xuất trực tiếp từ URL tuyển dụng (LinkedIn, Greenhouse, Lever, VietnamWorks...)
python3 scripts/one_click_tailor.py \
  --url "https://careers.company.com/job/12345" \
  --company "Citadel" \
  --role "Quantitative_Analyst"

# Hoặc từ tệp HTML / văn bản JD đã lưu sẵn
python3 scripts/one_click_tailor.py \
  --file "dist/raw_jd.html" \
  --company "Point72" \
  --role "Senior_Quantitative_Analyst"
```

---

## 🖥️ Streamlit Interactive UI (Daily Driver)

CareerOS cung cấp giao diện web trực quan, chuyên nghiệp xây dựng bằng Streamlit (`ui_app.py`) phục vụ vận hành hàng ngày (Production / Daily Driver). Giao diện tích hợp toàn bộ quy trình từ quản trị SSOT, biên dịch CV tùy biến đến chuẩn bị phỏng vấn trong 3 không gian làm việc chuyên biệt:

### 1. Khởi chạy Giao diện
```bash
# Cài đặt thư viện phụ thuộc
pip install -r requirements.txt

# Khởi chạy giao diện điều khiển trung tâm
streamlit run ui_app.py
```

### 2. Tổng quan 3 Tab Nghiệp vụ & Luồng Vận Hành (Workflow):

#### 💼 Tab 1: SSOT Manager (`scripts/ui/tab_ssot.py`)
- **Trình soạn thảo Markdown trực tiếp**: Duyệt và chỉnh sửa an toàn các tệp hồ sơ gốc trong `metadata/core/` (Ground Truth, Profile, Skills, Career Philosophy) và `metadata/portfolio/` (Experiences, Projects, Credentials) với cơ chế bảo vệ chống path-traversal (`safe_read_text`, `safe_write_text`).
- **Kiểm định SSOT tức thì**: Nút bấm "Validate SSOT" kích hoạt `scripts/validate_ssot.py` qua tiến trình an toàn, hiển thị thẻ chỉ số và nhật ký kiểm tra mở rộng (363+ assertions).
- **Cập nhật thông minh (ReAct Update Engine)**: Tiếp nhận thành tựu/dự án/kinh nghiệm mới bằng ngôn ngữ tự nhiên, phân loại intent và tự động neo số liệu vào SSOT qua `scripts/react_update_engine.py` (hoạt động ngoại tuyến tất định hoặc kết nối Gemini AI khi có API key).

#### 📄 Tab 2: Auto CV Compiler (`scripts/ui/tab_cv_compiler.py`)
- **Quản lý Hồ sơ Ứng tuyển**: Lựa chọn đợt ứng tuyển đang hoạt động từ `metadata/applications/active/` hoặc tạo mới với chuẩn hóa slug tự động (`company_role`).
- **Nhập liệu Job Description (JD)**: Trình soạn thảo dán và lưu JD trực tiếp vào ngữ cảnh đợt tuyển dụng.
- **Pipeline Biên dịch 3 Bước (1-Click Pipeline hoặc từng bước)**:
  - *Bước 1 (Tailor)*: Gọi `scripts/one_click_tailor.py` phân tích ma trận 4 phần, trích xuất từ khóa ATS và chọn lọc bullet points tối ưu.
  - *Bước 2 (Validate)*: Gọi `scripts/validate_cv_rules.py` kiểm định liên kết repo và schema YAML frontmatter.
  - *Bước 3 (Compile PDF)*: Tự động kiểm tra trình biên dịch LaTeX (`pdflatex` / `xelatex`), biên dịch qua `scripts/compile_cv.py` với rào chắn trang đơn nghiêm ngặt (Harvard 1-Page Certified).
- **Tải tệp PDF Xuất phẩm**: Nút tải trực tiếp file PDF hoàn thiện ngay khi biên dịch thành công.

#### 🎯 Tab 3: Interview Prep (`scripts/ui/tab_interview.py`)
- **Phân tích Ngữ cảnh Vị trí**: Tự động đọc và hiển thị tóm tắt `context.md` cùng các điểm nhấn kỹ năng, dự án và số liệu định lượng trích xuất từ `tailored_payload.json`.
- **Bộ Sinh Khung Câu hỏi Phỏng vấn Chiến lược**:
  - *STAR Behavioral Questions*: Câu hỏi hành vi chuyên sâu dựa trên số liệu thực tế trong CV và tình huống giải quyết xung đột/đánh đổi.
  - *Technical Drills*: Thử thách kiến trúc kỹ thuật chuyên sâu theo tech stack (Python GIL/Memory, SQL Window Functions & Composite Indexing, Quant/Finance Monte Carlo & Variance Analysis, System Architecture DLQ & Idempotency).
  - *Role Deliverables*: Kế hoạch hành động 60 ngày đầu tiên và quản trị nợ kỹ thuật.
  - *Tùy chọn mở rộng Gemini AI*: Tự động mở rộng câu hỏi khi có cấu hình `GEMINI_API_KEY`.
- **Không gian Luyện tập & Ghi chú Bền vững**: Hỗ trợ mẫu trả lời STAR chuẩn hóa với nút chèn nhanh, lưu trữ tự động vào `interview_notes.md` trong chính thư mục đợt ứng tuyển.

### 3. Bảng Điều khiển Môi trường Sidebar (Runtime Telemetry)
- Giám sát phiên bản Python hiện hành.
- Trạng thái trình biên dịch LaTeX: `pdflatex`, `xelatex`, `pdfinfo` (Đã nạp / Chưa phát hiện).
- Trạng thái cấu hình API Key: `GEMINI_API_KEY`, `OPENAI_API_KEY`, `STITCH_API_KEY` (Đã nạp / Chưa cấu hình).
- **STRICT ZERO-LEAKAGE**: Tuyệt đối không hiển thị giá trị khóa bí mật hay đường dẫn cục bộ trên hệ thống.

---

## 📦 Standalone Desktop App & Cross-Platform Releases (v2.1)

CareerOS v2.1 hỗ trợ đóng gói ứng dụng độc lập không cần cài đặt môi trường Python phức tạp, phân phối tự động đa nền tảng (Windows, Linux, macOS) qua PyInstaller (`--onedir`) và GitHub Actions Release Pipeline.

### 1. Tải Bộ Cài Đặt Theo Hệ Điều Hành (GitHub Releases)

| Hệ Điều Hành | Gói Phát Hành | Định Dạng & Cách Sử Dụng |
| :--- | :--- | :--- |
| **Windows** | `CareerOS-Setup.exe` | Bộ cài Inno Setup (tự tạo Shortcut Start Menu / Desktop) |
| **Windows** | `CareerOS-Windows-Portable.zip` | Bản portable chạy ngay không cần cài đặt |
| **Linux (x64)** | `CareerOS-Linux-x64.tar.gz` | Giải nén và thực thi trực tiếp `./CareerOS/CareerOS` |
| **macOS** | `CareerOS-macOS.zip` | Giải nén và thực thi trực tiếp `./CareerOS/CareerOS` |
| **Mọi nền tảng** | `SHA256SUMS.txt` | Bảng mã băm đối soát tính toàn vẹn gói phát hành |

### 2. Xử Lý Cảnh Báo Bảo Mật Hệ Điều Hành (Unsigned Binary)

Do CareerOS là dự án mã nguồn mở và các tệp thực thi độc lập chưa đăng ký chứng chỉ số thương mại (Code Signing Certificate), hệ điều hành có thể hiển thị cảnh báo bảo vệ người dùng khi mở ứng dụng lần đầu. Bạn hoàn toàn an tâm thực hiện theo hướng dẫn sau:

- **Windows (Microsoft Defender SmartScreen):** Khi xuất hiện hộp thoại *"Windows protected your PC"*, nhấn **More info (Thông tin thêm)** $\rightarrow$ bấm **Run anyway (Vẫn chạy)**.
- **macOS (Apple Gatekeeper):** Nếu bị chặn do ứng dụng từ nhà phát triển chưa định danh (Unidentified Developer), mở **System Settings $\rightarrow$ Privacy & Security $\rightarrow$ Open Anyway**, hoặc mở Terminal và chạy lệnh:
  ```bash
  xattr -cr /path/to/CareerOS
  ```
- **Linux:** Cấp quyền thực thi trước khi khởi chạy:
  ```bash
  chmod +x CareerOS
  ```
- **Kiểm chứng toàn vẹn bằng `SHA256SUMS.txt`:** Để xác minh gói tải về nguyên vẹn 100% từ quy trình GitHub Actions và không bị chỉnh sửa:
  ```bash
  # Linux
  sha256sum -c SHA256SUMS.txt

  # macOS
  shasum -a 256 -c SHA256SUMS.txt

  # Windows (PowerShell)
  Get-FileHash CareerOS-Setup.exe -Algorithm SHA256
  ```

### 3. Multi-Entrypoint Launcher (`launcher.py` / `CareerOS`)
Cùng một tệp thực thi duy nhất hỗ trợ 4 chế độ vận hành:
```bash
# 1. Chế độ Mặc định: Giao diện Web Streamlit End-User
./CareerOS

# 2. Chế độ MCP Server: FastMCP stdio cho Claude Desktop / Cursor (Không log stdout)
./CareerOS --mcp

# 3. Chế độ CLI: Chạy in-process các script cốt lõi
./CareerOS --cli validate_ssot
./CareerOS --cli tailor_pipeline --self-test
./CareerOS --cli bootstrap --name "Jane Doe" --email "jane.doe@example.com"

# 4. Chế độ Smoke Test: Kiểm định toàn diện trong thư mục tạm
./CareerOS --smoke-test
```

### 4. Cấu Trúc Không Gian Dữ Liệu Cá Nhân (`CareerOS_Workspace`)
Để bảo vệ toàn vẹn dữ liệu cá nhân của người dùng, ứng dụng cô lập hoàn toàn giữa mã thực thi và dữ liệu người dùng:
- **Đường dẫn mặc định**: `~/CareerOS_Workspace` (Linux/macOS) hoặc `%USERPROFILE%\CareerOS_Workspace` (Windows).
- **Đường dẫn tùy biến**: Chỉ định qua biến môi trường `CAREER_OS_HOME`.
- **An toàn khi nâng cấp & gỡ cài đặt**: Khi cài đặt bản mới hoặc gỡ cài đặt app qua Control Panel, thư mục `CareerOS_Workspace` chứa toàn bộ hồ sơ SSOT (`metadata/`) và CV cá nhân **tuyệt đối không bị xóa**.

### 5. Cấu Hình 4 AI Mode Trong Ứng Dụng
1. **Zero-API Prompt Bridge (Stage Token)**: Hoàn toàn miễn phí, không cần API key. Ứng dụng phát hành mã Stage JWT (S0) kèm prompt có cấu trúc để dán vào bất kỳ Web AI nào (ChatGPT, Claude, Gemini, DeepSeek). Dán JSON trả về để xác thực và chuyển tiếp sang S3.
2. **Gemini Web `Import code` (Codebase-Aware Zero-API)**: Dành cho người dùng đính kèm trực tiếp repo/thư mục mã nguồn vào Gemini Web qua **`+` $\to$ `More uploads` $\to$ `<> Import code`** (xem [`.agents/protocols/gemini_web_import_code_protocol.md`](.agents/protocols/gemini_web_import_code_protocol.md)). Hỗ trợ handshake `BOOT_GEMINI_WEB_IMPORT`, 4 hợp đồng tác vụ chuẩn hóa (`GW_TASK_*`), `DELTA_SYNC` và xác thực mật mã `S0` $\to$ `S3` cục bộ.
3. **Direct Gemini / OpenAI API (BYOK)**: Sử dụng API key cá nhân, lưu trữ an toàn trong OS Credential Manager (keyring) với RAM fallback. Tuyệt đối không ghi key ra file hay `.env`.
4. **Local FastMCP Server**: Kết nối 1-click với Claude Desktop hoặc Cursor qua giao thức FastMCP `stdio`.

### 6. Kết Nối MCP Server 1-Click (Claude Desktop / Cursor)
Thêm cấu hình sau vào `claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "career-os": {
      "command": "CareerOS",
      "args": ["--mcp"],
      "env": {
        "CAREER_OS_HOME": "${CAREER_OS_HOME}"
      }
    }
  }
}
```

### 6. Cài Đặt Trình Biên Dịch LaTeX Khi Xuất PDF
- **Windows**: Cài đặt [MiKTeX](https://miktex.org/) hoặc TeX Live cho Windows.
- **Linux (Ubuntu/Debian)**: `sudo apt-get install -y texlive-latex-base texlive-latex-extra texlive-fonts-recommended poppler-utils`.
- **macOS**: `brew install --cask mactex-no-gui && brew install poppler`.
- **Chiến Lược B (Overleaf Fallback)**: Nếu máy trạm chưa cài LaTeX, người dùng chỉ cần nhấn nút "Copy LaTeX Code" tại Tab 2 (Auto CV Compiler) và dán trực tiếp vào [Overleaf](https://www.overleaf.com/) để xuất PDF.

---

## 📂 Canonical Directory Tree

```
career-os/
├── .agentignore                       # Context Boundary Rules for AI Agents
├── .env.example                       # Biến môi trường mẫu cho MCP/API keys
├── .gitignore                         # Danh mục loại trừ git (venv, cache, secrets, dist aux)
├── .pre-commit-config.yaml            # Pre-commit hook ngăn ngừa commit lỗi
├── launcher.py                        # Bộ khởi chạy đa chế độ hợp nhất (UI, MCP, CLI, Smoke)
├── PROJECT.md                         # Đặc tả kiến trúc dự án & phạm vi phát hành v2.1
├── PUBLISH_GUIDE.md                   # Hướng dẫn fork, phát hành & end-user setup guide
├── README.md                          # Trưng bày kiến trúc & tài liệu tổng quan
├── requirements.txt                   # Danh mục thư viện phụ thuộc (Streamlit, FastMCP, ADK, Keyring)
├── RULE.template.md                   # Quy chuẩn kiến trúc & rào chắn SSOT
├── template.config.json               # Cấu hình tham số động & rào chắn bảo mật
├── ui_app.py                          # Giao diện Streamlit trung tâm (Daily Driver)
├── .agents/                           # Giao thức dành cho AI Agent
│   ├── hooks/
│   │   └── applications_filter.json   # Bộ lọc O(1) bỏ qua hồ sơ không active
│   ├── protocols/                     # Thư viện giao thức chuẩn hóa
│   │   ├── canned_responses.json      # Schema nạp động cho script Python
│   │   ├── canned_responses.md        # Các mẫu trả lời tự động chuẩn hóa & FastMCP/Gemini Web confirmations
│   │   ├── gemini_web_import_code_protocol.md # Giao thức giao tiếp Gemini Web 'Import code' (Codebase-Aware)
│   │   └── tool_routing_matrix.md     # Ma trận điều phối kỹ năng, FastMCP & 4 AI Modes
│   └── workflows/
│       ├── career_tracking_workflow.md        # Lộ trình LIA & Git Tagging
│       ├── cv_tailor_workflow.md              # Quy trình tùy biến CV qua payload & Stage Tokens
│       └── information_update_react_workflow.md # Chu trình ReAct DSPy 4 bước
├── .github/workflows/
│   ├── ci.yml                         # GitHub Actions CI kiểm thử tự động (59 tests)
│   └── release.yml                    # Cross-Platform Release Pipeline (Win/Linux/macOS)
├── cv/                                # Tầng Xuất Bản LaTeX
│   ├── AGENTS.md                      # Rào chắn cấm AI sửa trực tiếp .tex
│   ├── Harvard_Master_Resume.template.tex # Harvard 1-page template kèm Block Markers
│   └── Harvard_Master_Resume.tex      # Master Harvard resume (khởi tạo sau khi chạy bootstrap.py)
├── dist/                              # Isolated Build & Artifact Outputs
│   ├── aux/                           # Isolated LaTeX intermediate auxiliary files
│   └── pdf/                           # Certified Harvard 1-page compiled PDF resumes
├── docs/                              # Trung Tâm Tài Liệu
│   ├── README.md                      # Sổ tay kiến trúc & luồng vận hành (v2.1)
│   ├── RELEASE_NOTES_v2.0.md          # Bản ghi chú phát hành phiên bản 2.0 (Historical)
│   ├── RELEASE_NOTES_v2.1.md          # Bản ghi chú phát hành phiên bản 2.1 (Multi-Mode & Packaging)
│   └── SYSTEM_GUIDE.md                # Cẩm nang xử lý tràn trang, mã lỗi & operational guides
├── metadata/                          # Tầng Lưu Trữ SSOT
│   ├── applications/                  # Tầng 3: Hồ sơ ứng tuyển theo nhà tuyển dụng
│   │   ├── active/                    # Đợt ứng tuyển đang xử lý
│   │   │   └── sample_role/           # Sample role (context.template.md, tailored_payload.json; jd.md tạo khi ứng tuyển)
│   │   ├── archived/                  # Kho lưu trữ hồ sơ đã đóng (cold storage)
│   │   │   └── README.md
│   │   ├── AGENTS.md                  # Quy tắc tác nhân cho applications tier
│   │   └── README.md                  # Index trạng thái ứng tuyển
│   ├── career_roadmap/                # Tầng 1.5: 5-Stage Blueprint & OKRs
│   │   ├── AGENTS.md                  # Quy tắc tác nhân cho roadmap tier
│   │   ├── five_stages_blueprint.template.md # Mốc lộ trình 5 giai đoạn sự nghiệp
│   │   ├── gap_analysis_and_action_plan.template.md # Kế hoạch hành động & OKRs quý
│   │   ├── README.template.md         # Tổng quan roadmap
│   │   └── skills_development_matrix.template.md # Ma trận 5 trục năng lực LIA
│   ├── core/                          # Tầng 1: Supreme SSOT Anchors
│   │   ├── AGENTS.md                  # Quy tắc quyền lực tối cao của core SSOT
│   │   ├── career_philosophy.template.md # Triết lý sự nghiệp & khung làm việc
│   │   ├── GROUND_TRUTH.template.md   # Neo danh tính bất biến (Canonical Constants)
│   │   ├── profile.template.md        # Thông tin liên hệ, học vị, GPA đã chứng thực
│   │   └── skills.template.md         # Bảng phân loại kỹ năng chuẩn hóa
│   └── portfolio/                     # Tầng 2: Empirical Proof Records
│       ├── credentials/               # Chứng chỉ & văn bằng đã sát hạch
│       │   └── cred_sample.template.md
│       ├── experiences/               # Kinh nghiệm làm việc theo STAR / Harvard XYZ
│       │   └── exp_sample.template.md
│       ├── projects/                  # Hồ sơ dự án kỹ thuật chuyên sâu & architecture
│       │   └── proj_sample.template.md
│       └── AGENTS.md                  # Khế ước chữ ký khai báo (Declarative Signatures)
├── packaging/                         # Hệ thống đóng gói ứng dụng độc lập
│   ├── build_local.py                 # Script build cục bộ & audit bảo mật artifact
│   ├── career_os.spec                 # Cấu hình PyInstaller (--onedir standalone)
│   └── windows_installer.iss          # Inno Setup 6.x script cho Windows Installer
├── scripts/                           # Bộ Công Cụ Tất Định (Zero-Dependency)
│   ├── core/                          # Thư viện OOP trung tâm
│   │   ├── __init__.py                # Package exports
│   │   ├── adk_orchestrator.py        # Google ADK hybrid orchestrator & 3 AI Gateways
│   │   ├── config.py                  # TemplateConfig, ensure_workspace & token substitution
│   │   ├── guardrails.py              # DeterministicGuardrailEvaluator (CompleteAndGrounded)
│   │   ├── latex_adapter.py           # LaTeXSafeAdapter (special character & URL escaping)
│   │   ├── mcp_server.py              # FastMCP stdio server (4 cryptographic tools)
│   │   ├── secret_vault.py            # CompliantSecretVault (OS Keyring, Right to Erasure, PII)
│   │   ├── sentinels.py               # AbstractSentinel, SSOTSentinel, CVRulesSentinel
│   │   └── stage_token.py             # RFC 7519 StageTokenManager (HS256 S0->S1->S2->S3)
│   ├── ui/                            # Gói giao diện người dùng Streamlit
│   │   ├── __init__.py                # Package exports
│   │   ├── shared.py                  # Scaffolding dùng chung, chống path-traversal, telemetry
│   │   ├── tab_cv_compiler.py         # Không gian biên dịch CV 3 bước tự động
│   │   ├── tab_interview.py           # Không gian chuẩn bị & luyện tập phỏng vấn
│   │   └── tab_ssot.py                # Không gian quản trị & biên tập SSOT
│   ├── AGENTS.md                      # Quy tắc tác nhân cho scripts, sentinels, core & ui
│   ├── bootstrap.py                   # One-Click repository initializer
│   ├── compile_cv.py                  # Compiler với Page Count Sentinel
│   ├── one_click_tailor.py            # Quy trình trích xuất JD & biên dịch tự động
│   ├── react_update_engine.py         # DSPy ReAct interaction engine
│   ├── tailor_pipeline.py             # LaTeXSafeAdapter & Guardrail Evaluator
│   ├── validate_cv_rules.py           # Resume Rules & ATS Keyword Matcher
│   └── validate_ssot.py               # SSOT & Numerical Veracity Auditor
└── tests/                             # Bộ Kiểm Thử An Toàn & Không Rò Rỉ (59 Tests)
    ├── __init__.py
    ├── test_bootstrap_dynamics.py     # Thay thế tham số động & escaping tests (3 tests)
    ├── test_core_architecture.py      # Core JWT, SecretVault, ADK & FastMCP tests (24 tests)
    ├── test_integration_pipeline.py   # Complete cryptographic pipeline chain tests (8 tests)
    ├── test_security_leakage.py       # Zero-leakage, PII, path, secret guardrail tests (5 tests)
    ├── test_ui_apptest.py             # Streamlit AppTest simulation & resilience tests (7 tests)
    └── test_ui_smoke.py               # UI import, mock lifecycle & widget key isolation (12 tests)
```

---

## 🧪 Comprehensive Test Suite (59 Tests)

CareerOS v2.1 tích hợp bộ kiểm thử tự động toàn diện gồm **59 tests** phân bổ trên 6 modules trong thư mục `tests/`:

| Module Kiểm Thử | Số Lượng | Trọng Tâm Xác Minh |
| :--- | :---: | :--- |
| **`tests/test_bootstrap_dynamics.py`** | 3 tests | Thay thế token động trong template, LaTeX URL escaping (`#`, `%`), trích xuất số liệu sạch (bỏ qua năm lịch và số thứ tự danh sách). |
| **`tests/test_core_architecture.py`** | 24 tests | RFC 7519 Stage JWT lifecycle (S0-S4), token tampering rejection, CompliantSecretVault OS Keyring & RAM fallback, Right to Erasure (`wipe_all_secrets`), reversible PII masking (`mask_pii_payload` / `restore_pii_payload`), Google ADK 3-mode orchestration, và FastMCP stdio server tools với anti-path traversal. |
| **`tests/test_integration_pipeline.py`** | 8 tests | Chu trình pipeline mật mã hoàn chỉnh S0 $\to$ S1 $\to$ S2 $\to$ S3 $\to$ S4 liên kết qua `prev_jti`, Zero-API Prompt Bridge flow, SafeProcessAdapter frozen mode, và SafeStorageAdapter. |
| **`tests/test_security_leakage.py`** | 5 tests | Rào chắn Zero-Leakage: kiểm tra 0 đường dẫn máy cục bộ (`/home/...`, `/media/...`, `C:\...`), 0 PII cá nhân, 0 khóa bí mật trong mã nguồn/tài liệu, tính toàn vẹn của `template.config.json` và cấu trúc OOP. |
| **`tests/test_ui_apptest.py`** | 7 tests | Streamlit AppTest mô phỏng mounting, chuyển đổi 3 AI modes, tương tác 3 tabs, khả năng phục hồi khi thiếu API key hoặc LaTeX toolchain, và nút Right to Erasure. |
| **`tests/test_ui_smoke.py`** | 12 tests | Kiểm thử khói UI, export module `scripts/ui/`, an toàn chống path-traversal (`safe_read_text`, `safe_write_text`), kiểm tra ngoại lệ khi thiếu Streamlit, và rào chắn cô lập prefix widget key (`ssot_`, `cv_`, `iv_`). |

### Chạy Kiểm Thử Toàn Diện:
```bash
# Chạy toàn bộ 59 tests
python3 -m unittest discover tests/ -v

# Chạy riêng kiểm định bảo mật Zero-Leakage
python3 -m unittest tests/test_security_leakage.py -v

# Chạy Smoke Test khởi chạy độc lập
python3 launcher.py --smoke-test
```

---

## 📊 Multi-JD Campaign Analytics (Theme Xóm Engine)

CareerOS v2.2 hỗ trợ kịch bản **1 người dùng, 1 hồ sơ chuẩn được nâng cấp nhiều lần** song song với việc **quản lý nhiều JD** trong cùng một chiến dịch ứng tuyển. Mô hình phân tích được chuyển thể từ theme Google Sheets **"theme cho xóm"** do cộng đồng Xóm Data chia sẻ, và chạy trên SQLite cục bộ thay vì công thức bảng tính.

| Năng lực | Mô tả | Tệp triển khai |
| :--- | :--- | :--- |
| **Profile Revisions** | Chụp snapshot SHA-256 cho mỗi lần nâng cấp SSOT, tự loại bỏ snapshot trùng, tự nén `FTS5` + `WAL` mỗi 25 revision | [`campaign_tracker.py`](scripts/core/campaign_tracker.py) |
| **Stale CV Detection** | Liệt kê các JD đang mở có CV được biên dịch từ revision cũ hơn hồ sơ hiện tại | `detect_stale_applications()` |
| **Weekly SLA Cockpit** | Điểm ưu tiên `0..100` (tier `p0..p3`), cảnh báo quá hạn, HR follow-up `≥ 7` ngày, ghosted `≥ 14` ngày | `get_weekly_tracking_cockpit()` |
| **4-Round Funnel** | Tỷ lệ qua vòng, drop-off, số ngày chuyển vòng trung bình, tự chỉ ra nút thắt chính | `get_funnel_and_bottleneck_diagnostics()` |
| **Keyword & Demand ROI** | Tần suất từ khóa, tỷ lệ phỏng vấn/offer theo từ khóa, nhu cầu theo vai trò, cấp bậc, hình thức, ngành | `get_keyword_and_demand_analytics()` |
| **CSV Round-Trip** | Xuất/nhập tương thích cấu trúc theme, trung hòa formula injection | `export_tracker_csv()` / `import_tracker_csv()` |

Công thức điểm ưu tiên giữ nguyên theo theme gốc:

```math
\text{priority score} = \min\left(100,\; s_{\mathrm{stage}}(\le 35) + s_{\mathrm{urgency}}(\le 25) + 4 \cdot \text{interest} + 4 \cdot \text{jd match}\right)
```

Theme gốc khóa phạm vi công thức ở 99 dòng; bản SQLite không có giới hạn này. Kết quả đo ở quy mô `R = 300` revision và `J = 500` JD: 3 dashboard chạy trong khoảng `55 ms`, DB `1.6 MB`, WAL `0 KB` sau khi nén. Cấu hình từ vựng, trọng số và ngưỡng SLA nằm trong [`campaign_tracker_xom_schema.json`](.agents/protocols/campaign_tracker_xom_schema.json).

```bash
# Xem nhanh thống kê chiến dịch (chỉ đọc, không tự tạo database)
python3 launcher.py --pdk campaign-stats
python3 launcher.py --pdk campaign-stats --json

# Benchmark riêng kịch bản 1 hồ sơ x nhiều JD
python3 scripts/benchmark_suite.py --longitudinal
```

---

## 🙏 Acknowledgments (Tri ân)

Chân thành cảm ơn **CLO-Sơn** cùng cộng đồng **Xóm Data** đã thiết kế và chia sẻ miễn phí theme **"theme cho xóm"** (CV & Interview Tracker) cho cộng đồng. Cấu trúc theo dõi ứng tuyển, công thức chấm điểm ưu tiên, radar SLA phản hồi HR, phễu phỏng vấn 4 vòng và phân tích nhu cầu từ khóa của theme là nền tảng trực tiếp cho module **Multi-JD Campaign Analytics** trong CareerOS.

> [!NOTE]
> CareerOS chỉ kế thừa cấu trúc phân tích và bộ từ vựng của theme. Repository không chứa dữ liệu cá nhân, CV mẫu hay đường dẫn tài liệu gốc của tác giả.

---

## 📄 License & Contributing

Phát hành dưới giấy phép [MIT License](LICENSE). Đóng góp mã nguồn và báo lỗi vui lòng mở Issue hoặc Pull Request trên GitHub repository của bạn.
