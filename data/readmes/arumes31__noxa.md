<div align="center">

<img src="assets/readme/hero.svg" width="100%" alt="noXa: self-hosted voice, video, screen sharing and chat on a server you run yourself. Go server, Windows desktop client, installable web app, PostgreSQL." />

[![CI](https://github.com/arumes31/noxa/actions/workflows/ci.yml/badge.svg)](https://github.com/arumes31/noxa/actions/workflows/ci.yml)
[![Security Analysis](https://github.com/arumes31/noxa/actions/workflows/security.yml/badge.svg)](https://github.com/arumes31/noxa/actions/workflows/security.yml)
[![Go Version](https://img.shields.io/github/go-mod/go-version/arumes31/noxa)](https://go.dev/)
[![Container Image](https://img.shields.io/badge/container-ghcr.io-blue?logo=docker)](https://github.com/arumes31/noxa/pkgs/container/noxa)
[![License](https://img.shields.io/github/license/arumes31/noxa)](LICENSE)

[Try it](#public-test-server) • [Features](#features) • [Quick Start](#quick-start) • [Server Setup](#new-server-setup) • [Architecture](#architecture) • [Configuration](#configuration) • [Mobile / PWA](#mobile) • [Permissions](#permissions) • [ServerQuery API](#serverquery) • [Operations](#operations) • [Security](#security) • [Encryption](#encryption) • [Development](#development-and-checks)

---

<img width="1280" height="800" alt="Current noXa desktop client in OLED Midnight with fictional demo conversations" src="website/public/assets/screenshots/app-chat.png" />

*Actual client UI with fictional demo data; [capture details](website/README.md#product-screenshot-provenance).*


</div>

## 🌟 Overview

**noXa** combines voice channels, camera and screen sharing, direct and group
conversations, and channel forums in a desktop client and an installable web app. Its Go server uses a
framed control protocol, a **Pion WebRTC SFU**, PostgreSQL for persistent state,
and an optional Redis readiness dependency (one server process; Redis carries no fan-out). Named roles control access and moderation.

The published desktop binary targets **Windows x64**. The Wails source also has
Linux/macOS platform code; CI exercises Windows and Linux, but does not publish
Linux/macOS desktop releases. The Vite frontend uses the native Go bridge: it is
not a standalone browser client. [`website/`](website/README.md) is a separate
static product/download website hosted at [noxa.wowcraft.pw](https://noxa.wowcraft.pw/).

<a id="public-test-server"></a>

### Try the public test server

| Open | Address |
| :--- | :--- |
| Website and downloads | [noxa.wowcraft.pw](https://noxa.wowcraft.pw/) |
| Mobile / browser client | [Launch the PWA](https://noxa.wowcraft.pw/app/) |
| Desktop server address (Server IP / hostname) | `wowcraft.pw` (default control port `12333`) |
| Windows x64 client | [Download for Windows](https://github.com/arumes31/noxa/releases/latest/download/noxa-client-windows-amd64.exe) |

This is a public **test server** for trying noXa. The Windows download redirects
to the current GitHub Release. GitHub Pages is no longer used.

Link your account through **Connections → PWA / Mobile login** in the desktop
client, or continue as a guest when the server permits it. The dialog includes a
QR code, a PWA link, and installation guidance. On Android, install from Chrome;
on iPhone/iPad, open in Safari and add to the Home Screen; on macOS, use Safari's
Add to Dock where available or Chrome's install option. Browser features and
system permissions determine the available voice, camera and notification tools.

<details>
<summary>More current interface screenshots</summary>

![Role management with fictional demo roles](website/public/assets/screenshots/app-roles.png)

<img src="website/public/assets/screenshots/pwa-chat.png" width="390" alt="Mobile PWA chat with fictional demo messages" />

</details>

<p align="center">
  <img src="assets/readme/encryption.svg" width="100%" alt="End-to-end encrypted: direct messages and private groups with their attachments, edits and deletes, channel voice, video and screen sharing, and p

[...截断...]

rivate calls. Readable by the server: channel and global chat, forum posts, and metadata such as who talks to whom and when.">
</p>

> [!NOTE]
> **Encryption boundaries** (details in [Encryption](#encryption)): direct
> messages and private groups are end-to-end encrypted with Olm (vodozemac),
> and channel voice, video and screen sharing are end-to-end encrypted with a
> key shared by the channel's members. Private calls (direct and group) are
> end-to-end encrypted with per-call keys sent over Olm. Channel/global chat
> and forum bodies are **not** end-to-end encrypted yet. Upgrading? Deploy the
> server before or together with the clients: see
> [Upgrading to end-to-end encryption](#e2ee-upgrade).

<a id="features"></a>

<p align="center">
  <img src="assets/readme/section-features.svg" width="100%" alt="Features: what you get">
</p>

## ✨ Key Features

### 🎙️ Voice, video, and screen sharing

* **Pion WebRTC SFU**: Routes individual publisher tracks to authorized subscribers, with separate camera, screen, microphone, and shared-audio streams. A new video receiver briefly probes the measured source rate and keeps an increase only when receiver feedback confirms it; congestion and missing feedback end that startup probe.
* **Video packet repair**: The server waits only when a packet sequence has a gap, for up to 2.5 seconds. Ordered packets pass through immediately; a completed repair is released immediately too. Each incoming video track has hard limits of 16 MiB of encoded RTP and 16,384 queued packets (metadata adds overhead); storage pressure can end the wait earlier. The outgoing video queue retains a bounded repair backlog while congestion pacing drains it; audio keeps its separate low-latency queue. Configured relay bitrate ceilings still apply, including their burst limits. This is an on-demand repair window, not a fixed playback delay or a guarantee against freezes and bandwidth adaptation.
* **Opus controls**: Per-channel bitrate, Forward Error Correction (FEC), Discontinuous Transmission (DTX), and stereo settings. The default bitrate is 32 kbps; latency and capacity depend on the network and host.
* **One quality per stream**: Each camera or screen share uploads one encoding using the sender's selected settings. Screen sharing keeps the selected resolution unless the uplink is congested (see Screen-share resolution) while actual FPS can adapt to the sender's resources. All viewers receive the same source; a slower viewer needs the sender to lower the source settings manually. Different shares retain independent sender settings. On updated servers, video and screen-share audio upload pause without viewers or an active server recording; capture and previews remain available. Legacy publishers with multiple layers retain their compatible receive controls.
* **Screen-share audio choices**: In channel shares and private calls, choose **No audio**, **Shared application**, or **System audio**. Application audio requires a window (on the desktop: Windows 11, WASAPI process loopback). It can include other windows of the same application. If application-only capture is unavailable or cannot be confirmed, video still starts without audio and a short notification explains the fallback. System audio is only shared when explicitly selected.
* **Screen-share resolution**: The share dialog offers 720p, 1080p, 1440p, 4K, **Original source resolution**, and **Custom** dimensions (160–8192 pixels, 15/30/60 fps). The desktop app shares natively (see the [client README](client/README.md)): its output is at most 1080p, and a bandwidth ladder lowers bitrate, frame rate and then size under congestion and climbs back when the uplink recovers. Server limits still apply. The PWA shares through its browser, which applies the selected preset itself.
* **Live share controls**: **Change source** and **Change quality** reopen the share picker with the running share's settings; starting from it replaces the share. Watched-stream details show mea