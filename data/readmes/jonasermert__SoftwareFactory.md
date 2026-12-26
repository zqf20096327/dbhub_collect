# Software Factory

<!-- ALL-CONTRIBUTORS-BADGE:START - Do not remove or modify this section -->
[![All Contributors](https://img.shields.io/badge/all_contributors-2-orange.svg?style=flat-square)](#contributors-)
<!-- ALL-CONTRIBUTORS-BADGE:END -->

![Software Factory · Word cloud / Wortwolke · Dart, Flutter, n8n, Docker Compose, GitHub, SQLite, Windows, Raspberry Pi](docs/visuals/word-cloud.svg)

## English

**Software Factory** brings a Flutter project’s tasks, test results and reviews into one local dashboard. Use it to answer three questions before handing over a change. What was requested? Which revision was checked? What still needs a person’s decision?

### Table of contents

<details open>
<summary><strong>English · Chapter overview</strong></summary>

1. **Get started**
   - [Quick start](#quick-start)
   - [Ready-made Docker package](#ready-made-docker-package)
   - [Sign in with GitHub](#github-sign-in)
   - [Language and theme](#language-and-theme)
   - [Review walkthrough](#review-walkthrough)
   - [Board permissions](#board-permissions)

2. **Work with the dashboard**
   - [Dashboard guide](#dashboard-guide)
   - [Wireframes and UI mockups](#wireframes-and-ui-mockups)
   - [Project tools](#project-tools)
   - [Board, reports and campaigns](#board-reports-and-campaigns)
     - [Task transitions](#task-transitions)

3. **Install and run Software Factory**
   - [Web and Windows overview](#web-and-windows)
   - [Windows x64](#windows-x64)
   - [Docker Compose](#docker-compose)
     - [Compose networking and ports](#compose-networking-and-ports)
     - [Volumes and backups](#volumes-and-backups)
   - [Operations and data](#operations-and-data)
     - [Session lifetime](#session-lifetime)

4. **Automate checks with n8n**
   - [Set up n8n](#n8n-automation)
     - [n8n Cloud account](#n8n-cloud)
     - [Self-hosted n8n](#self-hosted-n8n)
   - [n8n examples](#n8n-examples)
     - [Chat message](#chat-message)
     - [Morning mail](#morning-mail)
     - [GitHub event](#github-event)
     - [Watchdog](#watchdog)
   - [All eight workflows](#workflow-catalogue)
     - [Automation stereotypes](#automation-stereotypes)
   - [Test a request and inspect the response](#test-an-automation-request)
     - [Who answers n8n](#who-answers-n8n)
   - [Automated Flutter checks](#automated-flutter-checks)
   - [Local inbox](#local-inbox)
   - [Raspberry Pi access](#raspberry-pi-access)
     - [Deployment diagram](#software-on-the-pi)

5. **Understand the architecture**
   - [Architecture overview](#architecture)
   - [All 14 UML diagrams](#uml-diagram-index)
     - [Components and interfaces](#client-interfaces)
     - [Dashboard internals](#dashboard-internals)
     - [Classes and relationships](#board-classes)
     - [Object instances at runtime](#one-running-dashboard)
   - [Concurrent edits](#concurrent-edits)

6. **Use the Dart CLI**
   - [Dart operator CLI](#dart-operator-cli)
   - [Project profiles](#project-profiles)
   - [Build a plan in Dart](#build-a-plan-in-dart)
   - [Implementation notes](#implementation-notes)
     - [Dart package dependencies](#dart-package-dependencies)

7. **Connect tools and review changes**
   - [Knowledge and integrations](#knowledge-and-integrations)
   - [T3 Code](#t3-code)
   - [Connecting Warp](#connecting-warp)
   - [Issue to review](#issue-to-review)
     - [Review decisions](#review-decisions)

8. **Test and troubleshoot**
   - [Checkout quality checks](#checkout-quality-checks)
     - [Parallel SDK checks](#parallel-sdk-checks)
     - [Quality and repair](#quality-and-repair)
     - [Check test coverage with LCOV](#check-coverage-in-dart)
   - [Check the Dart workspace](#check-the-dart-workspace)
   - [Test evidence](#test-evidence)
   - [Frequently asked questions](#faq)
   - [Troubleshooting](#troubleshooting)
     - [Installation](#installation-problems)
     - [Startup](#startup-problems)
     - [Operation](#operating-problems)

9. **Follow the project**
   - [Roadmap](ROADMAP.md)
   - [Cha

[...截断...]

ngelog](CHANGELOG.md)
   - [Change log](CHANGELOG.md)
   - [Contributors](#contributors-)
   - [License](#license--lizenz)
   - [Project history and attribution](#project-history-and-attribution--herkunft-und-beiträge)

</details>

![English light dashboard with project filters, test history and language switch](docs/screenshots/dashboard-en-light.png)

*Flutter dashboard with sample data. [See the same projects in German and dark mode](#deutsch).*

**From a change to a decision**

```mermaid
flowchart LR
  Dev["Change in your<br/>Flutter project"] --> Task["Task with goal<br/>and checks"]
  Task --> Check["Analysis and tests<br/>for one commit"]
  Check --> Review["Review with<br/>evidence"]
  Review --> Person{"Your decision"}
  Person -->|"approve"| Release["Merge or release"]
  Person -->|"needs work"| Task
  N["n8n · optional"] -.->|"reports open items"| Review
```

> **Runtime status** · The default launcher, CLI, dashboard and Compose deployment use Dart. The Python engine and React client remain available for comparison and rollback. See [migration scope](docs/pure-dart-migration.md), [current evidence](docs/pure-dart-progress.md) and [open platform checks](docs/platform-acceptance.md) before upgrading an existing installation.

## Quick start

Do you have Docker and only want to try it? Use the [ready-made package](#ready-made-docker-package). To build from source, follow these steps.

Use a trusted checkout on Linux or macOS with Git, Flutter 3.50.4 and Dart 3.14.4 on your path. Run commands from the repository root after cloning. The first dependency resolution and SDK setup may need network access. Signing in needs no preparation. To use your own [GitHub App](#github-sign-in), set `FACTORY_GITHUB_CLIENT_ID` before the last command.

```sh
git clone https://github.com/jonasermert/SoftwareFactory.git
cd SoftwareFactory
flutter pub get --enforce-lockfile
dart run packages/factory_cli/bin/factory.dart doctor
sh start.sh --offline --state "$HOME/.softwarefactory-dart-trial"
```

1. Allow the launcher to compile the native server and Flutter web app.
2. Open [the dashboard](http://127.0.0.1:8765) and choose [**Sign in with GitHub**](#github-sign-in). Enter the displayed code on GitHub. The separate [status page](http://127.0.0.1:8765/status) shows service history over 90 days. Use ← and → to move between days, Home and End to jump to the boundaries, and Tab to reach the date selector. [Read the status guide](docs/status.md) for missing samples and incident filters.
3. Choose **DE** or **EN** next to the sun or moon. The choice takes effect immediately, including on the sign-in and status screens. You can change the theme independently.
4. Follow [**Set up Software Factory**](docs/setup-check.md#setup-guide) on the start page. It leads from your first project to the first check. Select **Connect project** and choose a folder on this computer. The factory recognizes your Flutter projects by their Git origin. If a project is only on GitHub, use [**Clone project**](docs/project-overview.md#clone-a-project). To run checks from the dashboard, [restart with `FACTORY_WEB_TOOLS=1`](docs/project-overview.md#allow-flutter-checks).

The launcher reuses a build for the same commit. Add `--rebuild` after editing sources. Here `--offline` skips the pilot refresh. The explicit state directory isolates trial data. Without `--state`, check `FACTORY_STATE` before starting.

### Ready-made Docker package

You need Docker with Compose v2 and a GitHub account, but no Flutter or Dart. Port 8765 must be free.

1. Open the [releases](https://github.com/jonasermert/SoftwareFactory/releases) and download the ZIP of the newest version. Choose **arm64** for Apple silicon and ARM64 Linux or **amd64** for Intel and AMD computers. Compare its checksum with `SHA256SUMS.txt`.
2. Extract it and open a terminal in the `softwarefactory` folder.
3. Build and start:

   ```sh
   docker compose build dashboard
   docker compose up -d --wait
   ```

4. Open [th