<div align="center">
  <img src="crates/dak/assets/icon.svg" width="88" alt="">
  <h1>whats-rs</h1>
  <p><strong>An unofficial, independent desktop client that works with WhatsApp.</strong><br>
  Built in Rust for Windows. Not affiliated with WhatsApp or Meta.<br>
  One executable. Searchable local history. Light and dark themes.</p>

  [![Windows](https://github.com/parthkhxndelwal/whats-rs/actions/workflows/windows.yml/badge.svg)](https://github.com/parthkhxndelwal/whats-rs/actions/workflows/windows.yml)
  [![Windows x64](https://img.shields.io/badge/Windows-x64-1674d1)](#get-started)
  [![Release candidate](https://img.shields.io/badge/1.0.0-RC2-ecac31)](docs/DESKTOP-V1.md)
  [![License: MIT](https://img.shields.io/badge/license-MIT-21c063)](LICENSE)

  **[Windows releases](https://github.com/parthkhxndelwal/whats-rs/releases) · [Get started](#get-started) · [Build from source](#build-from-source) · [Contribute](#contribute)**
</div>

![Sunday Hikes in dark mode, with a pinned meeting point, quoted reply, profile photos and a heart reaction](docs/screenshots/hikes.png)

Plan a hike in a group chat, send a voice note, or find the address someone shared last month. **whats-rs** runs as a native Windows app. It keeps synced conversations on your PC so you can search them offline.

> [!WARNING]
> **Unofficial, unsigned release candidate.** This is not an official WhatsApp app. WhatsApp's terms restrict unofficial clients, and it may limit or ban accounts that use them. Use a spare account and decide for yourself whether to accept that risk. Read the [disclaimer](#disclaimer) first. [See what still needs verification](docs/DESKTOP-V1.md).

## What this project is for

whats-rs is a free, open source, non-commercial project to learn how far a small native interface can go, and to let people use **their own** account and read **their own** messages on their own PC.

- **You link it yourself.** It connects as a linked device that you approve on your phone and can remove there at any time.
- **It is for personal conversations.** It has no features for bulk or scheduled messages, scraping, or watching other people, and changes that add them will not be accepted.
- **It respects what senders chose.** View-once messages stay on the phone.
- **It goes by its own name.** Please do not present this project, or a fork of it, as an official WhatsApp or Meta product.

## Get started

1. **Download** `whats-rs.exe` from a [GitHub release](https://github.com/parthkhxndelwal/whats-rs/releases) for Windows 10 or 11 x64. If the build you want has no published asset yet, [build it locally](#build-from-source).
2. **Open the executable.** The app unpacks its own runtime on first launch. You can start chatting without installing Node.js.
3. **Link your phone.** In WhatsApp, open **Linked devices → Link a device** and scan the QR code. You can also choose phone-number pairing in the desktop app.

Voice messages, videos and calls work without installing anything else: [FFmpeg](https://ffmpeg.org) is included in the download.

## Everyday conversations

| | What you can do |
| :--- | :--- |
| **Text** | Write `*bold*`, `_italic_`, `~struck~`, code, lists and quotes, or select words for the format bar. Type `:laugh` to pick an emoji. |
| **Read receipts** | Open **Message info** to see who received, read or played what you sent, and when. |
| **Messages** | Quote a reply, edit your own text, react, forward, or mark a chat unread for later. |
| **Groups** | Mention someone with `@`, pin the meeting point and see who wrote each message. |
| **Media** | Share photos, videos and documents. Record a voice note and preview it before sending. |
| **Presence** | See typing, recording, online and last seen when a contact shares them. |
| **Notifications** | See the sender’s picture when available. Group alerts fall back to the group picture. App lock hides message previews and faces. |

![A light theme conversation about a film camera, with a quoted reply and live typing dots](docs/screenshots/camera.png)

*Both screenshots use the app’s Rust renderer, fictional chats and [Pexels stock photos](docs/screenshots/README.md). The people pictured are models.*

### Where your data lives

Messages and session credentials live under `%LOCALAPPDATA%\Dak`. Local history covers what has synced to this device. Use your phone for older messages outside that history, poll voting and view-once content.

**App lock protects the window.** The local SQLite files are unencrypted. Protect your Windows account and disk, and keep the profile folder out of shared backups, bug reports and source control.

<details>
<summary><strong>Optional: let an MCP client read one chat</strong></summary>

Configure a trusted stdio client to launch `whats-rs.exe` with the argument `--mcp`. Open a chat and choose **Allow MCP to read chat**. The client can call `read_recent` and `search_messages` while the app is unlocked and connected.

Choose **Revoke MCP access** or switch chats to stop sharing. The app records access decisions in `mcp-audit.log` without message content. A connected client may send returned text to its provider. There are no send or edit tools.
</details>

## Inside whats-rs

The desktop draws its own interface with [iced](https://iced.rs) and a CPU renderer. A bundled Node.js child process handles WhatsApp through [Baileys](https://github.com/WhiskeySockets/Baileys). The two processes exchange newline-delimited JSON over stdio.

```mermaid
flowchart LR
    UI["Rust · iced"] <--> Engine["Rust engine"]
    Engine <--> DB[("SQLite")]
    Engine <-->|stdio| Bridge["Node · Baileys"]
    Bridge <--> WA["WhatsApp"]
```

| Start here | For |
| --- | --- |
| [Desktop UI](crates/dak/src/ui) | Chat layout, animation, composer and app lock |
| [Engine](crates/dak/src/engine.rs) · [Store](crates/dak/src/store.rs) | Send queue, reconnects and local history |
| [Bridge](bridge/src/wa.ts) · [Protocol](bridge/src/protocol.ts) | WhatsApp events and the TypeScript ↔ Rust contract |
| [Performance notes](docs/PERFORMANCE.md) | Memory measurements and rendering benchmarks |
| [Release notes](docs/releases/) · [Release checklist](docs/DESKTOP-V1.md) · [Baileys notes](docs/BAILEYS.md) | Release metadata, compatibility and remaining device tests |

## Build from source

On Windows x64, install **Rust 1.96 with MSVC**, **Node.js 26** and **PowerShell 7**. From the repository root:

```powershell
cd bridge
npm ci
npm run check
npm run build
npm test
cd ..
cargo test --locked
.\packaging\package.ps1
.\packaging\smoke.ps1
```

The standalone build lands at **`dist\whats-rs.exe`**. Packaging embeds the `node.exe` on your `PATH` and the compiled bridge. A plain Cargo release build uses the development runtime instead.

<details>
<summary><strong>Extra checks and environment variables</strong></summary>

```powershell
.\packaging\ui-regression.ps1
.\packaging\smoke.ps1 -Mcp
cd bridge
npm run test:live
npm run check:release
```

The live check requests a QR code without pairing. The release check compares the manifest and lockfile with npm’s latest Baileys version. Both require internet access.

| Variable | Purpose |
| --- | --- |
| `DAK_DATA` | Use a separate local profile for testing |
| `DAK_BRIDGE` | Point development builds at a different `bridge.mjs` |
| `FFMPEG_PATH` / `FFPLAY_PATH` | Use your own FFmpeg and FFplay instead of the included ones |

The [Windows workflow](.github/workflows/windows.yml) builds and tests version tags. Stable `v*` tags trigger publication after those checks pass. Release candidates (`-rc.*`) are published as prereleases with reviewed notes.
</details>

## Contribute

New here? Pick a [good first issue](https://github.com/parthkhxndelwal/whats-rs/labels/good%20first%20issue) or browse the [feature backlog](https://github.com/parthkhxndelwal/whats-rs/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22whatsapp-web-parity%22). The [contributor guide](CONTRIBUTING.md) maps the code and test commands. For vulnerabilities, use [private security reporting](SECURITY.md).

[Report a bug](https://github.com/parthkhxndelwal/whats-rs/issues) with your Windows version, steps to reproduce and a fictional example. Keep personal logs, phone numbers, QR codes and session files private.

For a pull request, run the checks above. Mirror bridge contract changes in [Rust](crates/dak/src/protocol.rs) and add a regression test. For visual changes, include [demo screenshots](docs/screenshots/README.md).

## Disclaimer

> This project is not affiliated, associated, authorized, endorsed by, or in any way officially connected with WhatsApp, Meta Platforms, Inc., or any of their subsidiaries or affiliates. The official WhatsApp website is [whatsapp.com](https://www.whatsapp.com). "WhatsApp" as well as related names, marks, emblems and images are registered trademarks of their respective owners. They are used here only to say what this software works with.
>
> The maintainers of whats-rs do not in any way condone the use of this application in practices that violate the [Terms of Service of WhatsApp](https://www.whatsapp.com/legal/terms-of-service). You are responsible for how you use it, for following those terms and the laws that apply to you, and for anything that happens to your account.
>
> Use at your own discretion. Do not spam people with this. We discourage any stalkerware, bulk or automated messaging usage.

The software is provided "as is", without warranty of any kind, and its authors are not liable for claims or damages arising from it, as set out in the [MIT License](LICENSE).

The connection to WhatsApp is made by [Baileys](https://github.com/WhiskeySockets/Baileys), a separate open source project. This disclaimer is based on theirs. Its maintainers are not responsible for whats-rs.

**Rights holders:** if something here concerns you, please [open an issue](https://github.com/parthkhxndelwal/whats-rs/issues) or use [private reporting](https://github.com/parthkhxndelwal/whats-rs/security/advisories/new) for anything confidential. Reports are taken seriously and will be looked at promptly.

## License and credits

[MIT](LICENSE) © 2026 Parth Khandelwal · [Third-party notices](THIRD_PARTY_NOTICES.md) · [Roboto](crates/dak/assets/fonts/OFL.txt)

The MIT License covers this project's code. It grants no rights to the names, trademarks or artwork of others.
