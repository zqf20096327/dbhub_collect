<div align="center">
  <img width="140" height="140" alt="StudyGrind — Coach Miku" src="web/assets/coach-miku.png" />
  <h1>StudyGrind</h1>
  <p><strong>Native Rust &amp; SQLite Local Web Studio + Complete AI Agent Skill — Topological Guided Mastery DAG, OpenMAIC Multi-Agent Classroom, Confidence-Calibrated Active Recall, FSRS Exam Crunch &amp; Forgetting Curves, 100-Mark Mock Runner, Mix-and-Match Fonts, Custom Shortcuts, and 19 Switchable Themes with Coach Miku.</strong></p>
  <p>
    <a href="https://github.com/NotFalcouwu/studygrind/releases/latest">
      <img src="https://img.shields.io/badge/RELEASE-v0.6.9-008075?style=for-the-badge&logo=github&logoColor=white" alt="Release v0.6.9">
    </a>
    <img src="https://img.shields.io/badge/RUST-100%25%20NATIVE-DEA584?style=for-the-badge&logo=rust&logoColor=111111" alt="Rust">
    <img src="https://img.shields.io/badge/SQLITE-100%25%20LOCAL-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite Local-First">
    <a href="SKILL.md">
      <img src="https://img.shields.io/badge/AGENT%20SKILL-ANTIGRAVITY%20%7C%20CLAUDE-F5C648?style=for-the-badge" alt="Agent Skill">
    </a>
    <img src="https://img.shields.io/badge/TESTS-12%20PASSING-2EA043?style=for-the-badge&logo=checkmarx&logoColor=white" alt="Passing Tests">
    <a href="CHANGELOG.md">
      <img src="https://img.shields.io/badge/CHANGELOG-VIEW-39C5BB?style=for-the-badge" alt="Changelog">
    </a>
    <a href="LICENSE">
      <img src="https://img.shields.io/badge/LICENSE-MIT-blue?style=for-the-badge" alt="MIT License">
    </a>
  </p>
  <p>
    <sub>Supports <strong>Linux (Fedora / Ubuntu / Arch)</strong> · <strong>macOS</strong> · <strong>Local Web Studio (<code>http://127.0.0.1:8765</code>)</strong> · <strong>Antigravity &amp; Claude Code Agent Skill CLI</strong> · <strong>Anki <code>.apkg</code> Export</strong></sub>
  </p>
</div>

---

## Why StudyGrind v0.6.9?

**StudyGrind** is a fast, lightweight, 100% local-first **Rust + SQLite** learning-curve and exam-prep engine that replaces cluttered terminal grids and passive flashcard apps with an adaptive **Local Web Studio** (`http://127.0.0.1:8765`) and a structured **Headless Agent Skill CLI** (`SKILL.md`). Turn any messy folder of lecture `.pdf`, `.pptx`, `.docx`, `.txt`, `.md`, or `.csv` files into an interactive mastery course with **zero external cloud dependencies**.

### Key v0.6.9 Highlights

- **Guided Mastery Engine (Modeled after `amosblomqvist/learn`)** — Diagnoses what you already know, maps a prerequisite dependency graph (**DAG**) toward your target topic (`FOUND101:U1:T1 → U1:T2 → U2:T1…`), teaches concepts step-by-step across 4 progressive stages (*First Principles*, *Mental Model & Architecture*, *Edge Cases & Failure Modes*, *Active Recall*), and persists missed concepts inside local SQLite (`missed_concepts` table) with FSRS spaced-review intervals.
- **Multi-Agent Interactive Classroom (Adapted from `THU-MAIC/OpenMAIC`)** — Turns uploaded chapters and dense topics into a structured multi-persona seminar loop pairing **Prof. Ink (Lead Instructor)** who breaks down first principles, **Kai (Skeptical Classmate)** who challenges assumptions to expose blind spots, **Coach Miku / Commander Crimson (Exam Strategist)** who distills high-yield 2-Mark and 16-Mark exam traps, and **Quizmaster** who gates comprehension — plus an interactive student seminar question prompt saved in SQLite (`classroom_turns`).
- **Interactive Active Recall & Dedicated Visual Canvas** — Intercepts quiz blocks to render clickable multiple-choice cards with instant grading, SQLite mastery updates, and explanations, while generating **interactive SVG architectural diagrams and Mermaid.js flow specs** in a dedicated side-by-side Visual Canvas / Classroom Blackboard whenever a concept is clearer as a picture.
- **Local Academic Calendar (SQLite-Backed, Zero Cloud)** — Tracks university exam timetables, project milestones, and assignment deadlines inside `~/.local/share/studygrind/studygrind.sqlite3` (`academic_calendar` table) with priority badges (`critical`, `high`, `normal`), category filters, and automatic FSRS Exam Crunch integration.
- **19 Switchable Visual Themes & Mix-and-Match Typography** — Engineered with 4-tier elevation depth, spring motion, theme-reactive duotone SVG icons, and custom heading/body font pairing across 19 themes (including *Cybercore*, *Cyberpunk*, *Apple Liquid Glass Dark*, *Gen X Soft Club*, *Frutiger Aero*, *Dark Academia*, *Vaporwave*, and *Amber CRT*) inspired by the [Aesthetics Wiki](https://aesthetics.fandom.com/wiki/Aesthetics_Wiki), dynamically pairing your study coach portrait to the active theme:
  - **Teacher Coach Miku** (`web/assets/coach-miku.png`) — *Editorial Miku Studio*, *Claymorphism*, *Cybercore*, *Cyberpunk*, *Apple Liquid Glass (Dark)*, *Gen X Soft Club*, *Frutiger Aero*, *Vaporwave*, *Pixel Art*, *Glassmorphism*, and *Y2K Cyber*.
  - **Commander Crimson** (`web/assets/coach-red.jpg`) — *Crimson Red (Victorian)*, *Swiss Red Design*, and *Synthwave Outrun*.
  - **Professor Ink** (`web/assets/coach-ink.jpg`) — *Conceptual Sketch*, *Neo-Brutalism*, *Scrapbook*, *Dark Academia*, *Amber CRT Terminal*, and *Minimalism* (plus optional `@littlebitspace` stippled ASCII art toggle).
- **Interactive First-Time Tutorials & Adjustable Workspace** — Shared spotlight + interactive + safe-demo onboarding tours auto-launch on first visit to every main tab (excluding Settings) with versioned persistence and a **Tour** replay button, alongside configurable Left / Compact / Top navigation layouts, sub-tab alignment, and a drag-resizable Guided Mastery drawer.
- **Optional Bloom's Revised Taxonomy Framework** — **Settings → Exam & Assessment Structure** toggle enforcing hard cognitive-depth constraints (`2-Mark: L1–L2`, `16-Mark: L1–L4`) using structural reasoning-demand validation, bounded regeneration, and Practice Arena / Exam Bank filtering.
- **Duolingo × Chess.com Practice Arena & Zero-API-Key Agent Skill** — Includes Rated Tactical Puzzles (`400–2800` Study ELO, `!!` / `!` / `!?` / `??` move grading), 3-Minute / 3-Strikes Puzzle Rush, 100-Mark University Mock Paper Simulator (`Part A 10×2M` + `Part B 5×16M Choice A OR B`), 24-Hour Panic Mode Cram Sheet generator, native Anki `.apkg` SQLite exporter, and a starter course (**`FOUND101 — Computer Science & Systems Foundations`** + **`Rust Systems Mastery`**) ready out of the box.

---

## Quick Start

1. **Launch Web Studio** — Run `studygrind` (or `studygrind web`) to start the local Web Studio at **`http://127.0.0.1:8765`**.
2. **Explore Guided Mastery or Import Lectures** — Start immediately with the built-in **`CS & Systems 101 (FOUND101)`** or **`Rust Systems Mastery`** courses, or drop any folder path of `.pdf` / `.pptx` / `.docx` lecture slides into **Themes & Packs › Import Lecture Folder**.
3. **Learn, Debate & Drill** — Follow the **Guided Mastery DAG** step-by-step with the side-by-side **SVG/Mermaid Visual Canvas**, debate tricky concepts in the **Multi-Agent AI Classroom**, track deadlines in the **Local Academic Calendar**, and sharpen speed in **3-Minute Puzzle Rush** or **100-Mark Mock Exams**.

---

## Installation

### One-Click Local Install (Linux & macOS — Builds Binary + Registers Agent Skill)

```bash
git clone https://github.com/NotFalcouwu/studygrind.git
cd studygrind
./install.sh
```

This compiles the optimized native Rust release binary (`./bin/studygrind`), symlinks `~/.local/bin/studygrind`, and installs the Antigravity / Claude Code Agent Skill at `~/.agents/skills/studygrind/SKILL.md`.

### Run Directly with Cargo

```bash
cargo run --release -- web --port 8765
```

### CLI & Headless Agent Skill Commands

```bash
# Launch the local Web Studio (default http://127.0.0.1:8765)
studygrind

# Compact 1-line shell / tmux status bar (ELO, XP, streak, due cards, next exam)
studygrind --status

# 60-second 3-question terminal drill
studygrind --quick-quiz

# Structured Agent Skill CLI (100% synced with Web Studio & SQLite)
studygrind extract ~/Lectures --json --out /tmp/extracted.json
studygrind pack validate /tmp/my_pack --json
studygrind pack install /tmp/my_pack --activate
studygrind puzzles pull FOUND101 --mode rated --count 5
studygrind coach
studygrind analysis
studygrind panic --export
studygrind anki export
```

---

## Screens at a Glance

- **Overview (`#start`)** — Hero mission briefing, 3-stage Guided Mastery workflow cards, **Coach Miku** daily XP & Crunch Protocol status, `@littlebitspace` stippled ASCII art toggle, non-boxy vertical-hairline telemetry ribbon, and full course syllabus roadmap.
- **Guided Mastery (`#learn`)** — Interactive **Prerequisite Dependency Graph (DAG)** stored in SQLite, diagnostic fast-track pre-tests, 4-stage progressive concept walkthroughs, side-by-side **SVG & Mermaid.js Visual Canvas**, clickable **Active-Recall Checkpoint Cards**, SQLite Missed Concepts spaced-review queue, structured Unit Notes with Jump-to-Source citations, and FSRS Exam Crunch flashcards.
- **AI Classroom (`#classroom`)** — **OpenMAIC Multi-Agent Seminar Loop** featuring **Prof. Ink** (First Principles), **Kai** (Skeptical Classmate blind-spot challenge), **Coach Miku / Commander Crimson** (2M/16M Exam Synthesis), and **Quizmaster** (Active-Recall Interceptor), paired with a live **Classroom Blackboard** and student question prompt.
- **Practice Arena (`#practice`)** — Chess.com-style **Rated Tactical Puzzles**, **3-Minute / 3-Strikes Puzzle Rush**, Weak-Spot Blunder Repair, MCQ Quiz Arena with combo multipliers, and an interactive **100-Mark University Mock Exam Simulator** (`Part A 10×2M` + `Part B 5×16M Choice A OR B`) with live rubric grading.
- **Calendar & Coach (`#coach`)** — **Local SQLite Academic Calendar** tracking exam timetables, project milestones, and assignment deadlines without cloud dependencies, plus Coach Miku's 3-step adaptive training plan, Blunder Dissection, and Bloom L1–L4 Taxonomy Mastery Bars.
- **Themes & Packs (`#settings`)** — Live visual gallery of all **12 Aesthetics Wiki themes** (each showing its own typography, surface texture, color swatches, and paired Coach persona), Multi-Profile Pack Switcher, 1-click Anki `.apkg` & Markdown export, and local `.pdf`/`.pptx`/`.docx` lecture folder ingestion.

---

## Screenshots

### 1. Overview & Course Roadmap (`Cybercore` Theme)
Clean layered `100vh` workspace with Coach Miku, Heat Grid + Next Step telemetry bar, ELO curve, and syllabus roadmap.
![Overview — Cybercore HUD](docs/images/01_overview_v069.png)

### 2. Guided Mastery Engine, Topological SVG DAG & Visual Canvas
Maps prerequisite dependencies (`U1.T1 → U1.T2 → U2.T1…`) in SQLite using Kahn's topological sort + barycenter crossing reduction, opening a `480px` slide-over drawer with Walkthrough, Visual Canvas, Resizable Notes, and Checkpoint tabs.
![Guided Mastery Engine & Visual Canvas](docs/images/02_guided_mastery_v069.png)

### 3. OpenMAIC Multi-Agent Interactive Classroom & Blackboard
Structured multi-persona loop pairing **Prof. Ink (Lead Instructor)**, **Kai (Skeptical Classmate)**, **Coach Miku (Exam Strategist)**, and **Quizmaster (Active-Recall Interceptor)** alongside the stepped Blackboard.
![Multi-Agent Interactive Classroom](docs/images/03_classroom_v069.png)

### 4. Tactical Practice Arena (Rated ELO Puzzles, 3-Minute Rush, Exam Bank & 100-Mark Mocks)
Synthesizes adaptive tactical puzzles, 3-minute puzzle rush drills, MCQ quizzes, and full 100-mark university mock papers (`Part A: 10×2M` + `Part B: 5×16M Choice A OR B`) with Confidence Calibration and AI Examiner grading.
![Tactical Practice Arena](docs/images/04_practice_arena_v069.png)

### 5. Local SQLite Academic Calendar & Coach Analytics
Tracks exam dates synced with `exams.json`, forgetting curve retention projections, missed concepts, and 1-click Markdown session exports.
![Local SQLite Academic Calendar](docs/images/05_calendar_coach_v069.png)

### 6. Settings: 19 Themes, Mix-and-Match Fonts, Materials & Custom Shortcuts
Tabbed **Settings** workspace (**Appearance & Fonts**, **Materials & Packs**, **Profiles & Shortcuts**) with 19 themes, mix-and-match heading/body fonts, and customizable global keyboard shortcuts.
![19 Themes, Mix-and-Match Fonts & Settings](docs/images/06_settings_v069.png)

---

## Local Storage & Privacy

All study packs, SQLite mastery graphs, missed-concept queues, multi-agent classroom transcripts, academic calendars, FSRS schedules, and Anki exports live 100% locally on your machine:

| Resource | Local Path |
| :--- | :--- |
| SQLite Mastery, Classroom & Calendar DB | `~/.local/share/studygrind/studygrind.sqlite3` |
| Course Packs, Notes, Quizzes & Saves | `~/.local/share/studygrind/content/` |
| Theme & Preferences Config | `~/.config/studygrind/config.json` |
| Exported Anki `.apkg` & Panic Sheets | `~/.local/share/studygrind/exports/` |

---

## License

Licensed under the **MIT License** — see [LICENSE](LICENSE) for full terms.

## Credits & Acknowledgments

StudyGrind builds upon and adapts ideas from the following open-source projects and communities:

- **[@NotFalcouwu](https://github.com/NotFalcouwu)** — Creator & Maintainer of StudyGrind (Core Rust engine, University 2M/16M Exam Bank, 100-Mark Mock Simulator, AI Examiner & `POST /api/exam/grade`, Jump-to-Source Citations, FSRS Exam Crunch, 24h Panic Mode, Anki `.apkg` Exporter, v0.6.1 Layered `100vh` Desktop Web Studio with `480px` Slide-Over Drawer, SQLite `profile_id` Isolation & WAL Concurrency, Calendar ↔ `exams.json` Sync, Offline BM25 Search, v0.6.2 Confidence Calibration & Full Recall Gating, Live FSRS Forgetting Curve Overlay, Procedural Numerical Problems, `+ Add Files` Dropzone & Shared-Link Importer, Mix-and-Match Typography, Customizable Global Keyboard Shortcuts, v0.6.3 4-Tier Elevation Depth, Spring Motion & Duotone SVG Icon Library, v0.6.7 Adaptive Experience Overhaul with Unified Design/Motion System & Dedicated `100-Mark Mock` Runner, and v0.6.8 Interactive First-Time Tutorials, AI Classroom Overhaul & Everyday Usability, Adjustable Navigation & Resizable Drawer, and Optional Bloom's Revised Taxonomy Assessment Framework)
- **Tejas R ([@subsurfmod](https://github.com/subsurfmod))** — Contributor (v0.6.0 Local Web Studio, SQLite Guided Mastery DAG Engine, OpenMAIC Multi-Agent Classroom, Interactive Active-Recall & SVG/Mermaid Visual Canvas, Local Academic Calendar, 12 Aesthetics Wiki Themes with Coach Miku / Commander Crimson / Professor Ink, Duolingo × Chess.com Tactical Puzzles & ELO, and Complete Antigravity/Claude Agent Skill CLI)
- **amosblomqvist/learn** — https://github.com/amosblomqvist/learn *(Inspiration for the Guided Mastery diagnostic prerequisite dependency graph and SQLite missed-concept spaced review engine)*
- **THU-MAIC / OpenMAIC** — https://github.com/THU-MAIC/OpenMAIC *(Inspiration for the Multi-Agent Interactive Classroom pairing Lead Instructor, Skeptical Classmate, Exam Strategist, and Quizmaster)*
- **Felichz/KnowGraph** — https://github.com/Felichz/KnowGraph *(Topological SVG DAG layout with Kahn's sort + barycenter crossing reduction & unit concept heat grid)*
- **stefanjenss/recall** — https://github.com/stefanjenss/recall *(Recognition vs. full recall gating & confidence calibration)*
- **open-spaced-repetition/awesome-fsrs** — https://github.com/open-spaced-repetition/awesome-fsrs *(Live FSRS forgetting curve previews via `anki_fsrs_visualizer` & procedural problem generation via `Etude`)*
- **Imbad0202/academic-research-skills** — https://github.com/Imbad0202/academic-research-skills *(Strict `[file : page/slide]` source-locator citation validation)*
- **Aesthetics Wiki** — https://aesthetics.fandom.com/wiki/Aesthetics_Wiki *(Visual system references for the 19 switchable themes including Cybercore, Cyberpunk, Apple Liquid Glass Dark, Gen X Soft Club, Frutiger Aero, Dark Academia, Vaporwave, and Amber CRT)*
- **@littlebitspace** — Stippled monochrome ASCII art banner (`06-21`)
