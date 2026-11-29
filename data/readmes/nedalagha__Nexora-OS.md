<div align="center">

<img src="assets/brand/mark.svg" alt="Nexora OS Logo" width="84" height="84" />

# Nexora OS

**Open-Source, Local-First Personal Life, Academic, Finance & Business Operating System for Windows**

**نظام تشغيل شخصي وأكاديمي ومالي وتجاري مفتوح المصدر — يعمل محلياً أولاً (Local-First) على ويندوز**

[![Release v0.1.0](https://img.shields.io/badge/Release-v0.1.0-B90F32?style=for-the-badge)](https://github.com/nedalagha/Nexora-OS/releases/latest)
[![Platform](https://img.shields.io/badge/Platform-Windows%2010%2F11%20x64-251D21?style=for-the-badge&logo=windows)](https://github.com/nedalagha/Nexora-OS/releases/latest)
[![License](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-820B24?style=for-the-badge)](LICENSE-MIT)
[![CI](https://img.shields.io/github/actions/workflow/status/nedalagha/Nexora-OS/ci.yml?branch=main&style=for-the-badge&label=CI)](https://github.com/nedalagha/Nexora-OS/actions/workflows/ci.yml)

[🇬🇧 English Guide](#-english-overview) • [🇯🇴 الدليل العربي](#-نظرة-عامة-بالعربية) • [⬇️ Download for Windows](#-download--install-on-windows) • [🔄 2nd-PC Sync](#-syncing-between-two-pcs-no-cloud-required)

</div>

---

## 📸 Interface Preview | معاينة الواجهة

| Dashboard (RTL Arabic) | Tasks & Kanban |
| :---: | :---: |
| ![Dashboard](docs/screenshots/01-dashboard.png) | ![Tasks](docs/screenshots/02-tasks-kanban.png) |

| Financial Ledger (JOD Exact Math) | Rich Document Editor (DOCX / RTL) |
| :---: | :---: |
| ![Finance](docs/screenshots/03-finance-jod.png) | ![Documents](docs/screenshots/04-documents-rtl.png) |

| Interactive 3D Universe (+ 2D Fallback) | Private Two-Device Sync |
| :---: | :---: |
| ![Universe 3D](docs/screenshots/05-universe-3d.png) | ![Sync](docs/screenshots/06-sync-devices.png) |

---

<a id="-download--install-on-windows"></a>

## ⬇️ Download & Install on Windows (1-Click Setup)

You do **not** need Rust, Node.js, or any developer tools to run Nexora OS. Download the pre-built Windows installer directly from **GitHub Releases**:

| Package | Best For | Direct Download |
| :--- | :--- | :--- |
| **Windows Installer (`.exe`) — Recommended** | Everyday users (Arabic & English setup wizard, desktop shortcut, WebView2 bootstrapper) | [**Download `Nexora-OS_0.1.0_x64-setup.exe`**](https://github.com/nedalagha/Nexora-OS/releases/latest/download/Nexora-OS_0.1.0_x64-setup.exe) |
| **Enterprise / MSI Package (`.msi`)** | Clean Windows Installer package | [**Download `Nexora-OS_0.1.0_x64_en-US.msi`**](https://github.com/nedalagha/Nexora-OS/releases/latest/download/Nexora-OS_0.1.0_x64_en-US.msi) |
| **Private Sync Server (`.exe`)** | Optional self-hosted LAN sync server for syncing 2 PCs | [**Download `nexora-sync-server_0.1.0_x64.exe`**](https://github.com/nedalagha/Nexora-OS/releases/latest/download/nexora-sync-server_0.1.0_x64.exe) |
| **Checksums (`SHA256SUMS.txt`)** | Verify installer integrity | [**View `SHA256SUMS.txt`**](https://github.com/nedalagha/Nexora-OS/releases/latest/download/SHA256SUMS.txt) |

👉 Or browse all releases at: **https://github.com/nedalagha/Nexora-OS/releases**

### Step-by-Step Windows Installation
1. Download **`Nexora-OS_0.1.0_x64-setup.exe`** from the link above.
2. Double-click the installer.
   > **Note on Windows SmartScreen:** Because Nexora OS is an independent open-source project without a paid commercial EV code-signing certificate, Windows Defender SmartScreen may show *"Windows protected your PC"*. Click **More info** (مزيد من المعلومات) → **Run anyway** (تشغيل على أي حال). You can verify the exact file hash against `SHA256SUMS.txt` at any time.
3. Choose **Arabic (العربية)** or **English** in the installer and complete the quick per-user setup.
4. Launch **Nexora OS**, complete the 30-second Onboarding Wizard (language, theme, timezone, currency, workspaces), and start working **100% offline**.

---

<a id="-english-overview"></a>

## 🇬🇧 English Overview

Nexora OS is a native desktop operating system built with **Rust + Tauri 2 + React + TypeScript + SQLite (`rusqlite`) + Axum (`rustls`) + Three.js (`R3F`)**. Instead of scattering your life across Notion, Todoist, Excel, Word, PDF readers, and cloud trackers, Nexora OS keeps everything in **one local SQLite database** on your own machine with zero telemetry and zero mandatory cloud subscriptions.

### 15 Integrated Modules (20/20 Desktop Screens)
1. **Dashboard & My Day** — Unified daily command center, timeline, quick-add, and goal progress.
2. **Tasks & Kanban** — Priorities, subtasks, Pomodoro/time tracking, and deterministic recurring tasks (`daily` / `weekly` / `monthly`).
3. **Unified Calendar & Reminders** — Powered by FullCalendar, projecting tasks, events, academic lectures, and content schedules in one view + `.ics` export + Windows tray reminders.
4. **Academic Management** — Terms, courses, lecture schedules, and study tracking.
5. **Business & Projects** — Initiatives, OKR/horizon goals, risk register, milestones, and DAG task dependencies (cycle-checked in Rust).
6. **Financial Management** — Exact integer minor-unit arithmetic (`JOD` 3-decimal fils precision + multi-currency), atomic account transfers, idempotent subscriptions, budgets, obligations, and Recharts analytics.
7. **Social Media Content Studio** — Content ideas, scripts, independent per-platform variants, calendar projection, and 1-click ZIP asset package export.
8. **Learning Management** — Courses, modules, lessons with exact completion %, spaced review dates, study sessions, and certificate blob storage.
9. **Digital Notebooks** — Notebooks → sections → pages with `[[WikiLink]]` backlinks and 1-click convert-to-task.
10. **Rich Document Editor** — Tiptap Core editor with RTL/LTR toggle, A4 print preview, version history, Mammoth + DOMPurify `.docx` import (preserving the original `.docx` binary in SHA-256 `BlobStore`), and RTL-aware `.docx` export.
11. **Offline PDF Reader** — Bundled `pdfjs-dist` worker, full-text search, zoom, password-protected & corrupt PDF handling, and persistent highlights/notes/bookmarks.
12. **Digital Whiteboard** — Embedded Excalidraw canvas linked to tasks, projects, and documents, with PNG/SVG/JSON export.
13. **Interactive 3D Planning Universe** — Three.js + React Three Fiber live spatial graph of your projects, goals, milestones, tasks, and documents, with an automatic accessible **2D Matrix Fallback** when WebGL is unavailable or disabled.
14. **Dynamic Tables & Databases** — TanStack Table with 11 field types (`text`, `number`, `currency_jod`, `select`, `multi_select`, `date`, `checkbox`, `url`, `relation`, `rollup`, `formula`), safe formula evaluator (no `eval`), OWASP-escaped CSV export, and XLSX import/export.
15. **File Manager, Encrypted Backups & Private Sync** — SHA-256 content-addressed `BlobStore` (blocking executable uploads & path traversal), `ChaCha20-Poly1305 + Argon2id` `.nexora-backup` archives, Arabic/English FTS5 global search (`Ctrl+K`), and self-hosted LAN sync.

---

<a id="-syncing-between-two-pcs-no-cloud-required"></a>

## 🔄 Installing on Your 2nd PC & Private LAN Sync

1. On your **2nd Windows PC**, open `https://github.com/nedalagha/Nexora-OS/releases/latest` and install **`Nexora-OS_0.1.0_x64-setup.exe`**.
2. To sync your data privately between your home PC and laptop **without any cloud storage**:
   - Download **`nexora-sync-server_0.1.0_x64.exe`** on your primary PC.
   - Start it on your local network:
     ```powershell
     .\nexora-sync-server_0.1.0_x64.exe --bind 0.0.0.0:8443 --data-dir C:\NexoraSyncData
     ```
   - Follow [docs/guides/TWO-DEVICE-SYNC-SETUP.md](docs/guides/TWO-DEVICE-SYNC-SETUP.md) to pair both devices using the generated TLS certificate fingerprint and expiring pairing code.
   - All changes queue offline in SQLite (`outbox`) and sync incrementally when connected, with conflict detection and workspace ACLs.

---

<a id="-نظرة-عامة-بالعربية"></a>

## 🇯🇴 نظرة عامة بالعربية

**Nexora OS** هو نظام تشغيل شخصي ومالي وأكاديمي وتجاري مفتوح المصدر لسطح المكتب على نظام **Windows 10/11 (64-bit)**، مبني بمحرك **Rust** وواجهة **Tauri 2 + React + TypeScript** وقاعدة بيانات محلية **SQLite**، ويعمل **100% دون اتصال بالإنترنت** مع دعم كامل للغة العربية (**RTL**) والإنجليزية (**LTR**) والوضعين الفاتح والداكن.

### كيف تحمّل وتثبّت البرنامج على ويندوز (لأي مستخدم أو على جهازك الثاني)؟
1. حمّل ملف التثبيت المباشر: [**`Nexora-OS_0.1.0_x64-setup.exe`**](https://github.com/nedalagha/Nexora-OS/releases/latest/download/Nexora-OS_0.1.0_x64-setup.exe) (أو حزمة `.msi` من [صفحة الإصدارات](https://github.com/nedalagha/Nexora-OS/releases)).
2. شغّل الملف.
   > **تنبيه Windows SmartScreen:** لأن البرنامج مفتوح المصدر ومجاني بدون شهادة توقيع تجارية مدفوعة، قد تظهر رسالة *"Windows protected your PC"*. اضغط على **More info (مزيد من المعلومات)** ثم **Run anyway (تشغيل على أي حال)**.
3. اختر اللغة (**العربية** أو **English**) وأكمل التثبيت خلال ثوانٍ.
4. عند التشغيل الأول، أكمل معالج الإعداد السريع (اللغة، المظهر، المنطقة الزمنية، العملة الافتراضية مثل `JOD` أو غيرها، ومساحات العمل).

### أبرز المزايا في الإصدار `v0.1.0`
- **إدارة شاملة في مكان واحد (15 وحدة / 20 شاشة):** لوحة القيادة، يومي، المهام وكانبان والتكرار، التقويم الموحد، العمل الأكاديمي، الأعمال والمشاريع (مع فحص دورات DAG)، الإدارة المالية الدقيقة بعملة `JOD`، استوديو المحتوى، التعلم، دفاتر الملاحظات والروابط الخلفية `[[WikiLink]]`، محرر المستندات `DOCX`، قارئ `PDF`، السبورة الرقمية `Excalidraw`، فضاء التخطيط ثلاثي الأبعاد `3D Universe` مع بديل `2D` تلقائي، والجداول الديناميكية بصيغ آمنة وتصدير `CSV / XLSX`.
- **خصوصية وأمان حقيقيان:** قاعدة بيانات SQLite محلية بوضع WAL، بحث عربي وإنجليزي ذكي FTS5 يتجاهل التشكيل وتنوعات الهمزة، نسخ احتياطي مشفّر بـ `ChaCha20-Poly1305 + Argon2id`، ومخزن مرفقات SHA-256 يمنع الملفات التنفيذية.
- **مزامنة خاصة بين جهازيك بدون سحابة:** يمكنك تشغيل `nexora-sync-server_0.1.0_x64.exe` على جهازك الرئيسي وربط اللابتوب عبر شبكة المنزل المحلية بشهادة TLS وبصمة تحقق.

---

## 🛠️ Building from Source (For Developers)

### Prerequisites (Windows 10/11 x64)
- **Rust** `1.80+` (verified with `1.100.1`) + **VS 2022 Build Tools (C++ workload)** + **Windows SDK**
- **Node.js** `20+` & **WebView2 Runtime**

```powershell
# 1. Clone the repository
git clone https://github.com/nedalagha/Nexora-OS.git
cd Nexora-OS

# 2. Install frontend dependencies
npm --prefix apps/desktop ci

# 3. Run all Rust checks (fmt, clippy, 21 tests + 10k benchmark)
cargo fmt --all -- --check
cargo clippy --workspace --all-targets -- -D warnings
cargo test --workspace

# 4. Run frontend checks (lint, typecheck, vitest, build)
npm --prefix apps/desktop run lint
npm --prefix apps/desktop run typecheck
npm --prefix apps/desktop run test:run
npm --prefix apps/desktop run build

# 5. Build Windows installers (.exe & .msi)
npm --prefix apps/desktop run tauri build
```

> **Font Licensing Note:** The public open-source build (`NEXORA_PRIVATE_FONTS=0`, default) uses system UI fonts (`"Segoe UI", Tahoma, sans-serif`) and excludes all proprietary font files. See [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

---

## 📚 Documentation & Governance
- [Installation Guide](docs/guides/INSTALLATION.md) • [User Guide](docs/guides/USER-GUIDE.md) • [Developer Guide](docs/guides/DEVELOPER-GUIDE.md)
- [Two-Device LAN Sync Setup](docs/guides/TWO-DEVICE-SYNC-SETUP.md) • [Known Limitations](docs/guides/KNOWN-LIMITATIONS.md)
- [SBOM (`docs/guides/SBOM.json`)](docs/guides/SBOM.json) • [Third-Party Notices](THIRD-PARTY-NOTICES.md)
- [Contributing](CONTRIBUTING.md) • [Security Policy](SECURITY.md) • [Code of Conduct](CODE_OF_CONDUCT.md)

## 📄 License
Dual-licensed under **MIT OR Apache-2.0** ([LICENSE-MIT](LICENSE-MIT) | [LICENSE-APACHE](LICENSE-APACHE)).
