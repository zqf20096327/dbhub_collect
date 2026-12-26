<p align="center">
  <img src="assets/studyflow-logo.png" alt="StudyFlow logo" width="120" />
</p>

<h1 align="center">StudyFlow</h1>

<p align="center">
  <strong>Calm focus, smart planning — offline-first study companion for Windows &amp; Android</strong>
</p>

<p align="center">
  <a href="https://github.com/Msrfr4/StudyFlow/actions/workflows/windows-release.yml"><img src="https://github.com/Msrfr4/StudyFlow/actions/workflows/windows-release.yml/badge.svg" alt="Windows CI" /></a>
  <a href="https://github.com/Msrfr4/StudyFlow/actions/workflows/android-build.yml"><img src="https://github.com/Msrfr4/StudyFlow/actions/workflows/android-build.yml/badge.svg" alt="Android CI" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT License" /></a>
  <img src="https://img.shields.io/badge/Tauri-2-24C8DB?logo=tauri&logoColor=white" alt="Tauri 2" />
  <img src="https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=black" alt="React 19" />
  <img src="https://img.shields.io/badge/Rust-stable-DEA584?logo=rust&logoColor=black" alt="Rust" />
  <img src="https://img.shields.io/badge/SQLite-local--first-003B57?logo=sqlite&logoColor=white" alt="SQLite" />
  <img src="https://img.shields.io/badge/platform-Windows%20%7C%20Android-lightgrey" alt="Windows and Android" />
</p>

<p align="center">
  <a href="#screenshots">Screenshots</a> ·
  <a href="#features">Features</a> ·
  <a href="#download">Download</a> ·
  <a href="#build-from-source">Build from source</a> ·
  <a href="#architecture">Architecture</a> ·
  <a href="#privacy">Privacy</a> ·
  <a href="#contributing">Contributing</a> ·
  <a href="#license">License</a>
</p>

---

StudyFlow helps you decide what to study, start without friction, and see your
progress add up. It combines a deterministic study planner, a calm focus room,
and honest statistics in one app — with your data stored locally in SQLite, so
the core experience works fully offline and needs no account.

One codebase (Tauri 2 + React + TypeScript + Rust) ships as a Windows desktop
app and an Android app. Data is **not** synced between devices; each device
keeps its own local database, and you can move a workspace manually with the
built-in JSON backup/restore.

## Screenshots

| Dashboard | Focus Room |
| --- | --- |
| ![StudyFlow dashboard](docs/assets/dashboard.png) | ![StudyFlow focus room](docs/assets/focus-room.png) |

| Statistics | AI Chat |
| --- | --- |
| ![StudyFlow statistics](docs/assets/statistics.png) | ![StudyFlow AI chat](docs/assets/ai-chat.png) |

| Android — Focus | Android — AI Chat |
| --- | --- |
| ![StudyFlow focus on Android](docs/assets/mobile-focus.png) | ![StudyFlow AI chat on Android](docs/assets/mobile-ai-chat.png) |

## Features

| Area | What you get |
| --- | --- |
| **Focus** | 25-minute and 60-minute presets plus a custom duration; open-ended Flowtime sessions; pause/resume with timestamp-based recovery after a restart; a minimal focus mode; resume points and a brain-dump capture so interruptions don't lose your place. On Windows, floating mini windows keep the timer and controls visible while you work in other apps. On Android, a persistent notification shows the running session and lets you control it from the background. A guided spotlight tour introduces the main screens on first run. |
| **Ambience** | Locally synthesized soundscapes (rain, ocean, forest, piano, fireplace, and more) with crossfades — no streaming required — plus **My music**: play your own audio files from inside the focus room, stored on-device only. |
| **Plan** | Subjects, tasks with subtasks, and exams with chapter/topic preparation tracking. A deterministic, explainable scheduler proposes a daily and seven-day plan inside your availability windows, respecting busy blocks, breaks, and a daily capacity cap. It proposes and waits for your approval — it never silently overwrites locked or manually placed blocks, and missed work is replanned without shaming. |
| **Insights** | Statistics built from your recorded focus sessions: daily and weekly totals, streaks and planned-rest/exception days that preserve continuity, per-subject breakdowns, an activity heatmap, and plain-language insights into your study rhythm. |
| **AI (optional)** | An optional Gemini-powered study chat and translator, **bring your own API key**. Your key is held in memory for the app session only — never written to disk, SQLite, or backups — so you re-enter it after restarting. You can also import a persona (a JSON file with a name and system prompt) to shape how the assistant talks to you. AI is online-only and entirely opt-in; everything else works offline. |
| **Privacy & data** | Offline-first local SQLite storage; no account and no sign-in required. Export a versioned JSON workspace backup and restore it transactionally from Settings. Dark and light themes. |

## Download

Grab the latest build from the
[**Releases**](https://github.com/Msrfr4/StudyFlow/releases) page.

### Windows (x64)

Download the NSIS installer (`StudyFlow_0.5.0_x64-setup.exe`) and run it.

> **SmartScreen note:** the installer is currently **unsigned**, so Windows
> SmartScreen may show a "Windows protected your PC" prompt. If you downloaded
> the installer from this repository's Releases page, choose **More info →
> Run anyway**. Only do this for builds you trust and obtained from the
> official Releases page.

Requires Windows 10/11 (x64) with Microsoft Edge WebView2 (preinstalled on
current Windows versions).

### Android (ARM64)

Download `app-universal-debug.apk` from Releases (or from the **Build StudyFlow for Android**
workflow artifact) and install it on a 64-bit ARM phone running Android 7.0
(API 24) or newer. Android will ask you to allow installing unknown apps for
your browser/file manager — allow it for this install, then confirm
**Install**.

> **Signing note:** the APK is **debug-signed** for personal/sideload use and
> is not distributed through the Play Store. Because CI debug signing keys may
> differ between builds, updating over an older APK can require uninstalling
> first — export a workspace backup before uninstalling so you can restore
> your data afterwards.

## Build from source

### Prerequisites

- Node.js 20 or newer (Node 22 recommended) and npm
- Current stable Rust toolchain
- **Windows:** Microsoft C++ Build Tools with *Desktop development with C++*,
  plus Microsoft Edge WebView2
- **Android:** JDK 17, Android SDK + NDK (`ANDROID_HOME` / `NDK_HOME` set),
  and the Rust Android target: `rustup target add aarch64-linux-android`

### Run in development

```bash
npm install
npm run tauri:dev
```

### Build

```bash
# Frontend only
npm run build

# Windows installer (NSIS)
npm run tauri:build

# Android APK (debug-signed, ARM64)
npm run tauri:android:init   # first time only — generates the Gradle project
npm run tauri:android:build
```

The generated Android Gradle project (`src-tauri/gen/android`) is not
committed; CI initializes it on each clean runner. You can also build both
platforms in GitHub Actions without a local toolchain — see
[docs/BUILD_WITH_GITHUB.md](docs/BUILD_WITH_GITHUB.md).

### Tests

```bash
npm test
```

## Architecture

StudyFlow is a single Tauri 2 application:

- **Frontend** — React + TypeScript (`src/`). Presentation and interaction
  state, plus pure, independently testable engine modules (`src/engine/`) for
  scheduling, focus timing, replanning, insights, soundscapes, and AI request
  handling. Engine logic is covered by Node's built-in test runner (`tests/`).
- **Native layer** — Rust (`src-tauri/`). Registers the SQL plugin and its
  versioned schema migrations, and provides native commands such as
  transactional backup restore (with hardcoded table/column allowlists) and
  platform notification support. A small Tauri plugin crate
  (`crates/tauri-plugin-studyflow-service`) backs the Android background focus
  notification.
- **Storage** — SQLite via the official Tauri SQL plugin, stored in Tauri's
  app-config directory for `com.studyflow.desktop` (roaming app data on
  Windows, private internal storage on Android). All queries are
  parameterized.
- **Scheduler** — deterministic and local: it ranks unfinished tasks and exam
  topics by priority, urgency, and remaining work, places sessions only inside
  configured availability and outside busy blocks, respects the daily focus
  cap, and reports whatever could not fit instead of dropping it silently.

More detail lives in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Privacy

- **Local-first by design.** Subjects, tasks, plans, and focus history live in
  a SQLite database on your device. StudyFlow does not upload your academic
  records, and the core app needs no account and no internet connection.
- **AI is opt-in and bring-your-own-key.** If you use the Gemini chat or
  translator, your prompts are sent to Google's Gemini API with your own API
  key, which is kept in memory for the session only — never saved to disk,
  SQLite, or backups. Only the most recent part of a conversation is sent, to
  bound cost. API usage may incur charges on your Google account.
- **Your music stays yours.** Audio files you add under *My music* are stored
  on-device only and are not included in workspace backups.
- **Backups are files you control.** Export produces a JSON snapshot you can
  store or move however you like; restore validates it and replaces the local
  workspace in a single transaction.

See [SECURITY.md](SECURITY.md) for how to report a vulnerability.

## Contributing

Contributions are welcome — bug reports, feature ideas, and pull requests.
Please read [CONTRIBUTING.md](CONTRIBUTING.md) first: it covers setup, tests,
and the project's ground rules (data integrity first, offline core stays
offline, no secrets in commits).

## License

StudyFlow is released under the [MIT License](LICENSE). Third-party packages
retain their own licenses.
