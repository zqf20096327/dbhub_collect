<div align="center">

<img src="apps/web-frontend/public/sharedots-icon.png" alt="Sharedots Logo" width="96" height="96"/>

# SHAREDOTS

### *Unified Distributed Compute Fabric, Distributed ML Execution Mesh & 60fps P2P Remote Control Plane*

> **Pool idle CPU, RAM, and GPU across laptops, workstations, and cloud nodes into one fault-tolerant execution cluster — paired with hardware-encoded Remote-Dots desktop streaming and autonomous RemoteDots AI control.**

---

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-7C3AED?style=for-the-badge&logo=apache&logoColor=white)](LICENSE)
[![CI / CD](https://img.shields.io/github/actions/workflow/status/Mausam5055/sharedots/ci.yml?branch=main&label=CI%20%2F%20CD&style=for-the-badge&logo=github-actions&logoColor=white&color=059669)](https://github.com/Mausam5055/sharedots/actions)
[![Release v0.1.0](https://img.shields.io/badge/Release-v0.1.0-0EA5E9?style=for-the-badge&logo=semver&logoColor=white)](https://github.com/Mausam5055/sharedots/releases/tag/v0.1.0)
[![Live Web](https://img.shields.io/badge/Control_Plane-sharedots.vercel.app-000000?style=for-the-badge&logo=vercel&logoColor=white)](https://sharedots.vercel.app/)
[![GitHub Stars](https://img.shields.io/github/stars/Mausam5055/sharedots?style=for-the-badge&color=F59E0B&logo=github&logoColor=white)](https://github.com/Mausam5055/sharedots/stargazers)

[![Rust](https://img.shields.io/badge/Rust-1.75%2B_Tokio-CE422B?style=for-the-badge&logo=rust&logoColor=white)](crates/sharedots-daemon)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.7_Strict-3178C6?style=for-the-badge&logo=typescript&logoColor=white)](tsconfig.base.json)
[![Python](https://img.shields.io/badge/Python-3.11%2B_@remote-3776AB?style=for-the-badge&logo=python&logoColor=white)](packages/sdk-python)
[![Next.js](https://img.shields.io/badge/Next.js-14_App_Router-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)](apps/web-frontend)
[![Express](https://img.shields.io/badge/Express-MongoDB_2FA-339933?style=for-the-badge&logo=express&logoColor=white)](apps/web-backend)
[![Wasmtime](https://img.shields.io/badge/Wasmtime-WASI_Sandbox-6935D3?style=for-the-badge&logo=webassembly&logoColor=white)](engines/wasm)
[![SQLite](https://img.shields.io/badge/SQLite-WAL_State-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](apps/coordinator/src/storage/sqlite.ts)
[![MessagePack](https://img.shields.io/badge/MsgPack-256KB_Frames-10B981?style=for-the-badge&logo=protocol&logoColor=white)](packages/protocol)
[![Tauri](https://img.shields.io/badge/Tauri-2.0_NSIS-24C8DB?style=for-the-badge&logo=tauri&logoColor=white)](services/remotedots-ai/remotedots-ai-desktop)
[![Expo](https://img.shields.io/badge/Expo-SDK_55_Android-000020?style=for-the-badge&logo=expo&logoColor=white)](services/remotedots-ai/remotedots-ai-mobile)
[![Tailscale](https://img.shields.io/badge/Tailscale-WireGuard_Mesh-243C4F?style=for-the-badge&logo=tailscale&logoColor=white)](docs/04_MULTI_DEVICE.md)
[![Git LFS](https://img.shields.io/badge/Git_LFS-Compiled_Binaries-F64935?style=for-the-badge&logo=gitlfs&logoColor=white)](compiled_apps/README.md)

</div>

---

## 👀 Platform Previews

> Live captures from [`https://sharedots.vercel.app/`](https://sharedots.vercel.app/), the Ink v5 Terminal UI (`apps/tui`), and compiled RemoteDots AI Android builds.

<table>
  <tr>
    <td align="center" width="50%">
      <b>Compute Mesh Landing (<code>/</code>)</b><br/><br/>
      <img src="docs/assets/preview-hero.jpg" alt="Sharedots Compute Mesh Hero Landing" width="100%" />
      <br/><sub>Global mesh landing page with live task counter, cluster entrypoints, and GitHub integration</sub>
    </td>
    <td align="center" width="50%">
      <b>Control Plane Platform Showcase (<code>/#platform</code>)</b><br/><br/>
      <img src="docs/assets/preview-platform.jpg" alt="Sharedots Control Plane Showcase" width="100%" />
      <br/><sub>Unified CLI, Ink TUI, Python @remote SDK, and live node telemetry 

[...截断...]

orchestration</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <b>Live Mesh Dashboard (<code>/dashboard</code>)</b><br/><br/>
      <img src="docs/assets/preview-dashboard.jpg" alt="Sharedots Live Dashboard Overview" width="100%" />
      <br/><sub>CPU/RAM/iGPU/dGPU/Wi-Fi telemetry, cluster capacity, job shards, and Judge Bypass isolation</sub>
    </td>
    <td align="center" width="50%">
      <b>Orbital 3D Mesh Topology Explorer</b><br/><br/>
      <img src="docs/assets/preview-mesh.jpg" alt="Sharedots Orbital Mesh Topology" width="100%" />
      <br/><sub>Interactive multi-cluster task partition topology and aggregate GFLOPS throughput explorer</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <b>Dual-Edition Download Matrix (<code>/#download</code>)</b><br/><br/>
      <img src="docs/assets/preview-downloads.jpg" alt="Sharedots Download Matrix" width="100%" />
      <br/><sub>Staged Windows (.exe) & Android (.apk) builds for Standard Remote-Dots and Pro RemoteDots AI</sub>
    </td>
    <td align="center" width="50%">
      <b>RemoteDots AI Interactive Walkthrough (<code>/how-it-works</code>)</b><br/><br/>
      <img src="docs/assets/preview-how-it-works.jpg" alt="RemoteDots AI Interactive Architecture" width="100%" />
      <br/><sub>Step-by-step interactive explainer covering 33 agent tools, CLI proxy, vision, and security</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <b>Ink v5 Terminal UI &amp; Multi-Stream Log Bridge</b><br/><br/>
      <img src="docs/assets/preview-tui.jpg" alt="Sharedots Ink TUI Multi-Stream Logs" width="100%" />
      <br/><sub>5-tab terminal console with local daemon supervisor, Tailscale diagnostics, and unified logs</sub>
    </td>
    <td align="center" width="50%">
      <b>RemoteDots AI Android Virtual Joystick</b><br/><br/>
      <img src="services/remotedots-ai/media/images/manual_control.jpg" alt="RemoteDots AI Android Manual Control" width="100%" />
      <br/><sub>Landscape WebRTC + Tailscale mobile overlay with 30fps cursor joystick, L/R drag, and hotkeys</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <b>Auth, OAuth &amp; Judge Bypass (<code>/login</code>)</b><br/><br/>
      <img src="docs/assets/preview-login.jpg" alt="Sharedots Login and Judge Bypass" width="100%" />
      <br/><sub>JWT + TOTP 2FA sign-in with Google/Apple OAuth and instant single-click Judge Bypass sandbox</sub>
    </td>
    <td align="center" width="50%">
      <b>RemoteDots AI Split-View (Desktop + Agent)</b><br/><br/>
      <img src="services/remotedots-ai/media/images/landscape_split_view.jpg" alt="RemoteDots AI Landscape Split View" width="100%" />
      <br/><sub>Simultaneous live Windows desktop stream over LAN/Tailscale paired with multi-model AI chat</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <b>Dynamic Per-Section Social OG Cards (<code>/api/og</code>)</b><br/><br/>
      <img src="docs/assets/preview-og-card.png" alt="Sharedots Dynamic Per-Section OG Social Preview" width="100%" />
      <br/><sub>Auto-generated 1200x630 OpenGraph preview cards tailored to each shared Help &amp; ML Guide section</sub>
    </td>
    <td align="center" width="50%">
      <b>Autonomous AI Session History &amp; Tool Audit</b><br/><br/>
      <img src="services/remotedots-ai/media/images/session_history_1.jpg" alt="RemoteDots AI Session History and Tool Breakdown" height="270" />
      <br/><sub>Per-session timeline with tool-call breakdown (GUI, CLI, screen, file edits) and search filters</sub>
    </td>
  </tr>
</table>

---

## 📋 Table of Contents

| # | Section | Scope |
|:---:|:---|:---|
| 1 | [👀 Platform Previews](#-platform-previews) | Live captures across web, 3D mesh, TUI, downloads, and Android |
| 2 | [🌍 Why Sharedots — Open-Source Vision &amp; Thesis](#-why-sharedots--open-source-vision--thesis) | Problem statement, open-source principles, and unified compute+control goal |
| 3 | [📊 Fea