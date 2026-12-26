# Chuanban Antigravity Theme (`v6.5.0` · Global Lightweight Edition)

> **Language Editions**: **English Lightweight Edition (Current)** · [简体中文完整汉化版 (`chuanban-antigravity-theme-patch`)](https://github.com/Anarcadia/chuanban-antigravity-theme-patch)

A non-invasive, warm-paper editorial & flat botanical theme, typography suite, compact context menu replacement, live context window capsule, and zero-CDP native Sidecar SQLite Token Analytics dashboard for **Google Antigravity Desktop (`2.34.0` – `2.43.1+`)** across **macOS, Windows, and Linux**.

Built specifically as a **pure-English, ultra-lightweight parallel edition**:
- **Zero `.asar` Modification & Zero `npm` Dependencies**: Pure loopback CDP runtime injection — never touches `app.asar` and never breaks OS code signing.
- **Ultra-Light Footprint (`< 1 MB` Fonts or `0 MB` Native Mode)**: Physically omits the 68 KB CJK DOM translation observer and the 170–791 MB CJK font bundle. Only requires `< 1 MB` of `Anthropic Serif` & `Anthropic Mono` fonts (auto-downloaded via Cloudflare R2 / GitHub Release mirrors), or **`0 MB`** with `--font-mode native`.

---

## Key Features

1. **Seven-Preset Editorial & Flat Botanical Palettes + `Follow System` Pairing**
   - Switch instantly in **Settings → Appearance** across **`[ A Original | ✳️ Absolutely! | MO Morandi | 🌱 Meadow Inkstone | 🌲 Forest Night | 📖 Warm Dark | 🌙 Dark ]`** plus an independent **`Follow System`** light/dark auto-pairing toggle and Windows 11 `TitleBarOverlay` synchronization:

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <a href="https://raw.githubusercontent.com/Anarcadia/chuanban-antigravity-theme-patch/main/assets/preview-meadow-workbench.png"><img src="https://raw.githubusercontent.com/Anarcadia/chuanban-antigravity-theme-patch/main/assets/preview-meadow-workbench.png" width="100%" alt="Meadow Inkstone light skin preview" /></a>
      <p><b><code>🌱</code> Meadow Inkstone</b> (<code>meadow</code>) — Imperceptible <code>256×256</code> lossless opaque limestone canvas (<code>#FAFBF9</code>) paired with an inkstone outer shell (<code>#E9EDE9</code>), <code>1px</code> forest-green composer, sans-serif prose, and crisp zero-ink-bleed rendering on Windows DirectWrite.</p>
    </td>
    <td width="50%" valign="top">
      <a href="https://raw.githubusercontent.com/Anarcadia/chuanban-antigravity-theme-patch/main/assets/preview-forest-night-workbench.png"><img src="https://raw.githubusercontent.com/Anarcadia/chuanban-antigravity-theme-patch/main/assets/preview-forest-night-workbench.png" width="100%" alt="Forest Night dark skin preview" /></a>
      <p><b><code>🌲</code> Forest Night</b> (<code>forest-night</code>) — Warm pine-charcoal dark canvas (<code>#181B18</code>) with moss-slate opaque surfaces (<code>#202420</code>), botanical green accents, sans-serif prose, and zero <code>backdrop-filter</code> blur.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://raw.githubusercontent.com/Anarcadia/chuanban-antigravity-theme-patch/main/assets/preview-morandi-workbench.png"><img src="https://raw.githubusercontent.com/Anarcadia/chuanban-antigravity-theme-patch/main/assets/preview-morandi-workbench.png" width="100%" alt="Morandi Mineral default light skin preview" /></a>
      <p><b><code>MO</code> Morandi Mineral</b> (<code>morandi</code> · <em>Default</em>) — Warm Xuan-paper canvas paired with a linen sidebar, editorial <code>Anthropic Serif</code> prose, and a single-layer <code>2px</code> Slate-Mineral composer border.</p>
    </td>
    <td width="50%" valign="top">
      <a href="https://raw.githubusercontent.com/Anarcadia/chuanban-antigravity-theme-patch/main/assets/preview-absolutely-workbench.png"><img src="https://raw.githubusercontent.com/Anarcadia/chuanban-antigravity-theme-patch/main/assets/preview-absolutely-workbench.png" width="100%" alt="Absolutely! warm white skin preview" /></a>
      <p><b><code>✳️</code> Absolutely!</b> (<code>absolutely</code>) — Claude-inspired crisp warm-ivory paper paired with an oat sidebar, terracotta wax-seal composer border, and terracotta primary accents.</p>
    </td>
  </tr>
</table>

2. **Editorial Three-Layer Typography**
   - **UI Controls**: Native variable `Google Sans Flex` with optical weight balancing.
   - **Chat & Markdown Prose**: `Anthropic Serif` for long-form reading comfort (or native sans-serif via `"fontMode": "native"`).
   - **Code, Inline File Pills & Composer**: `Anthropic Mono`.

3. **Claude-Inspired Compact Context Menu & Safe External IDE Bridge**
   - Replaces jarring OS-native context menus in chat, code blocks, links, images, file pills, and the composer with theme-matched compact cards (`Shift + Right-Click` always passes through to the native menu).
   - Automatically detects genuinely installed external IDEs on disk (`VS Code`, `Cursor`, `Windsurf`, `Zed`, `JetBrains IDEs`, `Sublime Text`) and safely opens local `.html / .pdf / .svg` previews in your default browser.

4. **Live Context Telemetry Capsule & Local Token Analytics (`node:sqlite`)**
   - Real-time context window progress bar, token/s speed, TTFT, and cache hit tooltip right below the composer (including split panes & `/btw` side tabs; auto-hides on Remote SSH when no local DB exists).
   - **Settings → Local Extensions → Token Analytics**: Local-only SQLite attribution across 26-week activity heatmaps, models/quota pools, scenarios, projects, and expandable subagent trees.

5. **Restrained, Non-Intrusive & Low-Risk Design**
   - Injects CSS styles exclusively into the frontend rendering layer via local loopback (`127.0.0.1`) CDP without unpacking or modifying `app.asar`, fully preserving official client digital signatures and OS notarization.
   - Built-in Token Analytics and the live metrics capsule strictly parse local on-disk SQLite session databases offline in read-only mode (`node:sqlite`), without reading system keychains or OAuth credentials, calling Google's internal private quota endpoints (such as `retrieveUserQuotaSummary`; on-demand quota queries in both the sidebar quota card and Token Analytics strictly invoke the official first-party `agy usage --json` CLI on manual click, with zero background polling and a 1-click full unload toggle in Appearance settings), or spoofing client identity headers (`User-Agent` / `clientInfo`), and without involving any CDP chat-flow automation, network proxy interception, multi-account switching, or cross-tool directory scanning (Note: while pure frontend runtime rendering-layer injection involves no network requests or credential interaction, it remains an unendorsed local modification gray area under literal client Terms of Service and is not zero-risk; supports one-command complete uninstallation and lossless restoration at any time).

---

## Quick Install (AI-Agent Guided or Manual CLI)

**Requirements**: **Node.js `>= 22.13.0`** recommended (`>= 22.0.0` minimum).

### Option A: One-Prompt Install via AI Agent (Antigravity / Claude Code / Codex)
Paste into your agent:
> Read `SKILL.md` in this repository and install `chuanban-antigravity-theme` for me.

### Option B: Manual 3-Command CLI Install
```bash
# 1. Check environment & auto-download <1 MB Anthropic Serif/Mono fonts (skip if using --font-mode native)
node install.mjs doctor
node install.mjs install-fonts --auto-download

# 2. Install theme core & register background daemon (pass --font-mode native for 0 MB zero-font mode)
node install.mjs install

# 3. Verify live window injection
node install.mjs verify
```

---

## Hot-Reload Customization (`2.5s`)

All personal settings live in `~/.gemini/antigravity/theme-patch/user/` (`%USERPROFILE%\.gemini\antigravity\theme-patch\user\` on Windows) and are never overwritten on upgrade:
- `user/config.json` — switch `preset`, `darkPreset`, `fontMode` (`"anthropic"` | `"native"`), `--ag-chat-font-size`, or toggle individual `modules` (`metrics`, `tokenAnalytics`, `contextMenu`, `composerWaxSeal`, `autoEnableContextUsageIndicator`).
- `user/themes/*.jsonc` + optional `<id>.css` — **L2 Custom & Third-Party Sub-Theme Slot** (100% compatible with official `/theme` JSONC schema; requires as few as 3 core hex seeds `background`, `foreground`, `primary` to auto-derive all 18 spatial tokens, composer, quota card & Sidecar theme, with zero-residual companion `<id>.css` mounting). Hidden with zero UI clutter by default (`_template.jsonc` auto-seeded); dropping a theme file into `user/themes/` automatically surfaces a clean **Custom Theme** dropdown in **Settings → Appearance** within `<1s`.
- `user/custom.css` — custom CSS overrides (auto-disabled under `native` preset so palette overrides yield cleanly).
- `user/custom.js` — sandboxed JS hooks with `ctx.userThemes`, `ctx.activeTheme`, `ctx.setLightPreset(id)`, `ctx.setDarkPreset(id)`, `ctx.injectStyle(id, css, { persistInNative: true })`, `ctx.onAppearanceBoxReady(fn)`, and `ctx.onCleanup(fn)` (tag custom UI roots with `data-ag-plugin-ui="1"` for zero-overhead observer bypass).
- **macOS Insiders Upgrade Note**: Stable checks semver (`2.34.0+`) while macOS Insiders checks `minInsidersBuild` (`20261101000000+`). If you are upgrading from `v6.2.2` or earlier on a macOS Insiders-only setup, run a one-time `node install.mjs install` from the latest package or `git pull` so future hot upgrades use per-channel Insiders checks.

---

## Companion & Community Extensions

1. **Amark — Built-in AI Collaborative Markdown Editor** — [`Anarcadia/Amark-antigravity-editor`](https://github.com/Anarcadia/Amark-antigravity-editor) *(Recommended during initial onboarding)*
   - **Why `SKILL.md` recommends it by default**: Fills Antigravity's gap for a native in-app document editor (open via **`+` → Amark** in the right auxiliary pane or by clicking any `.md` link in chat). Supports highlighting sentences to ask directly or branch a new chat, one-click translation, one-click Unicode / Markdown / Obsidian formatting optimization, deep CJK typography polish, and live day/night + multi-skin sync with this theme. Maintained independently with zero code bundling and in-panel 1-click updates.
   - **When to skip or uninstall**: If you do not need an in-app editor (preferring external tools like Obsidian, VS Code, or Typora) or want to keep memory usage and background processes as light as possible, simply skip it during onboarding — or disable/remove `~/.gemini/config/plugins/amark/` anytime without affecting the theme patch.
2. **Sidebar "Recent (15)" Time-Grouped View & Collapsed Project Badges** — [`wysxxx/antigravity-sidebar-enhance`](https://github.com/wysxxx/antigravity-sidebar-enhance) (by [@wysxxx](https://github.com/wysxxx)) *(Optional `user/` add-on)*
   - Adds a zero-height bell toggle in the Projects header to switch in-place to a single-line **Active / Today / Yesterday / Earlier** Recent view (with full native hover/context actions), plus aggregated pending/running/unread badges on collapsed project folders and independent switches in **Settings → Appearance**.
   - **Install / Uninstall**: Clone the repo and run `node install.mjs install --json` (or `node install.mjs uninstall --json`).
3. **Model-Pool Quota Pace Prediction, Cache-Drop Diagnostics & CNY Exchange Rate** — [`shixiaogaoya/chuanban-antigravity-diag`](https://github.com/shixiaogaoya/chuanban-antigravity-diag) (by [@shixiaogaoya](https://github.com/shixiaogaoya))
   - Native `2.37.0+` Sidecar UI plugin (`/pane` + `/global`) offering live `5h / weekly` model-pool quota pace prediction, local SQLite cache-drop & `step_type = 23` compaction diagnostics, and 24h USD/CNY conversion. *(Note: live quota prediction queries the host frontend's `retrieveUserQuotaSummary` via local CDP, which carries a different risk boundary from the built-in zero-network offline `Token Analytics` plugin.)*
   - **Install / Uninstall**: Clone the repo and run `node install.mjs install --json` (or `node install.mjs uninstall --json`).
4. **VS Code Classic Quiet Light Soft-White Theme** — [`GuyunLuke/antigravity-quiet-light-theme`](https://github.com/GuyunLuke/antigravity-quiet-light-theme) (by [@GuyunLuke](https://github.com/GuyunLuke)) *(Optional `user/` + native plugin theme)*
   - Brings VS Code's classic Quiet Light palette (`#F5F5F5` canvas, `#EDEDF5` lavender sidebar, `#FFFFFF` cards, `#705697` violet accent & classic syntax highlights) via an independent **`QL` Quiet Light** toggle in **Settings → Appearance** plus a standalone native theme plugin (`~/.gemini/config/plugins/quiet-light-theme/`). Pure static CSS/JSON with zero network requests and zero `core/` modifications (MIT, retaining upstream Microsoft/Ian Beck notices).
   - **Install / Uninstall**: Clone the repo and run `node install.mjs install --json` (or `node install.mjs uninstall --json`).
5. **agy-orch: A native board for working with multiple agents** ([repository](https://github.com/linziyanleo/agy-orch), by [@linziyanleo](https://github.com/linziyanleo))
   - Stay in Antigravity while Codex, Claude Code, Pi, or another local CLI agent reviews a plan, checks your code, or makes a scoped fix in a separate Git worktree. Follow tasks, findings, and results in one native board, full-width or alongside your chat.
   - Optional and independently maintained. The board follows the theme’s light and dark modes without requiring or modifying the theme patch. See the [installation guide](https://github.com/linziyanleo/agy-orch/blob/main/INSTALL.md) and [security notes](https://github.com/linziyanleo/agy-orch/blob/main/SECURITY.md).

> *Disclaimer*: Community add-ons (#2–#5 above) are independently maintained by their respective authors (#2–#3 read internal client React Fiber / Redux state at runtime; #4 uses static CSS/JSON via `user/` and native plugin slots; #5 runs a native Sidecar panel delegating to user-configured local CLI agents). Run `node install.mjs verify --safe-mode` in this theme repository anytime to bypass `user/` scripts for troubleshooting.

## Credits

- **Built-in Sidebar Quota Card** — Adapted and integrated from [@ghang](https://github.com/ghang)'s [`ghang/ghang-antigravity-local-ui`](https://github.com/ghang/ghang-antigravity-local-ui). The zero-polling edition (powered by official `agy usage --json`: syncs once on client startup with a `90s` cooldown, then queries on click/hover by default, plus an optional usage-gated smart auto-refresh toggle) is built directly into **Settings → Appearance** with no external install needed. If you specifically want 60s background auto-polling or top-bar pool capsules, see the upstream repo's opt-in `quota-bar-pro` module (at your own risk).

## License

[MIT](./LICENSE)
