# NoteForge · 知枢

> **Local-first cross-device study workbench for deep learners.**  
> 面向深度学习者的本地优先跨端学习工作台：多课程笔记与双链 + PDF 阅读与手写 + FSRS 间隔重复闪卡 + AI 学习助教 + MCP 外部 AI Harness 协作闭环。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Tauri v2](https://img.shields.io/badge/Tauri-v2-24C8DB.svg)](https://v2.tauri.app/)
[![React 19](https://img.shields.io/badge/React-19-61DAFB.svg)](https://react.dev/)

---

## 核心特性

### 1. 本地优先、数据完全归自己
- 单库 **SQLite + FTS5** 全文检索（支持中文/英文全库检索笔记、闪卡、摘录、文档与批注），无厂商锁定。
- 内置完整版本历史（每次编辑/勘误自动快照，支持回滚）、回收站、加密密钥存储（Windows Keyring / 密钥封装）与带校验的备份/恢复。
- 支持 **局域网点对点同步**（6 位配对码 + 输错限流）与 **WebDAV 同步**（支持仅文字模式 + PDF/图片按需下载）。

### 2. PDF 阅读、截图摘录与平板原生手写
- **桌面端（Windows / macOS / Linux）**：连续滚动 PDF 阅读器（支持横/竖版混排 PDF 逐页比例适配）、划词高亮、文字/区域截图摘录、分屏边读边记、Windows 本机离线 OCR（扫描版 PDF 自动叠加可划词文字层）、手写批注。
- **Android 平板端（原生 Kotlin 画布）**：`NativeInkActivity` + `InkCanvasView` 硬件加速无限画布，支持触控笔压感曲线、悬停光标、防误触、笔杆侧键/双击校准、手指双击固定铺满屏幕、长按框选截图（可存为摘录笔记或直接发给 Harness 解题）。

### 3. AI 学习助教（全平台纯 Rust HTTP，零 `curl` 依赖）
- 桌面端与 Android APK 共用纯 Rust `attohttpc` + `rustls` 传输层，支持 SSE 流式输出与推理模型思考过程（`reasoning_content`）折叠展示，切换标签页后台继续生成不丢回答。
- 内置一键预设（**DeepSeek** / **OpenRouter** / **阿里百炼** / **硅基流动** / **本地或局域网 Ollama** / **任意 OpenAI 兼容网关**），支持在线拉取 `/models` 列表与编辑配置；平板端可从局域网同步配置自动推断电脑 IP。
- 支持 **FTS5 本地零 Token 笔记召回（RAG）**、5 种教学讲解模式（分步解题 / 苏格拉底追问 / 闪卡总结 / 专题讲课 / 直接解答），回答可一键存为笔记或整理为闪卡。
- 支持直接在 AI 助教内切换至 **外部 Harness 队列模式**（免配 API Key 也可发题）。

### 4. MCP 学习 Harness 闭环（`noteforge-mcp`）
- 提供独立 `noteforge-mcp` 可执行程序（**stdio JSON-RPC**）及应用内 **Streamable HTTP** 服务（Bearer 鉴权）。
- 可接入 **WorkBuddy、Claude Code、Gemini CLI、Codex、Cursor** 等任意支持 MCP 的外部 AI 代理：
  1. 在电脑或平板把题目截图（含手写批注）、题目文字或闪卡放进待整理队列（支持指定 `targetWorker`）。
  2. 外部 Harness 通过 `get_pending_study_tasks` → `claim_study_task`（原子租约防冲突）→ `get_course_context` / `render_pdf_page` 看原图与本页已有笔记。
  3. 通过 `save_markdown_note`（支持 `create` / `append` 追加到原笔记 / `replace` 原地勘误并保留历史快照，自动附 `[[doc:<id>#<page>|…]]` 回跳链接）与 `create_flashcards` 写回学习库。
  4. `complete_study_task` 完成后同步回所有设备。

### 5. 笔记、公式与 FSRS 间隔重复闪卡
- Markdown 块级渲染 + KaTeX 数学公式（`$...$`、`$$...$$`、`\(...\)`、`\[...\]`）+ `==挖空==` 背诵模式 + 错题错因标签 + 双向链接 `[[...]]`。
- 内置 **FSRS** 记忆算法、沉浸复习队列、每日复习目标与近 4 周热力图、按当前课程自动过滤的「今日」看板与截止事项提醒。

---

## 技术栈与目录结构

```text
.
├── src/                        # React 19 + TypeScript + Tailwind 前端
│   ├── components/             # 笔记、PDF 阅读/手写、闪卡、AI 助教、Harness、同步中心
│   └── lib/                    # Tauri IPC 封装、FSRS/学习统计、WebDAV 同步、封面与预览
├── src-tauri/                  # Rust + Tauri v2 后端
│   ├── migrations/             # SQLite Schema 迁移（0001 ~ 0011）
│   ├── src/
│   │   ├── bin/noteforge-mcp.rs # 独立 MCP stdio 服务入口
│   │   ├── mcp_server.rs       # MCP 核心协议（stdio + Streamable HTTP）
│   │   ├── lan_sync.rs         # 局域网同步服务（配对码 + 流式附件中转）
│   │   ├── commands/           # Tauri Commands（AI、同步、文档、笔记、闪卡、Harness）
│   │   └── db/                 # SQLite 仓库、FSRS、FTS5、版本历史、回收站、同步引擎
│   └── gen/android/            # Android Kotlin 原生壳（NativeInkActivity / InkCanvasView）
├── qa/                         # 纯函数测试（pure.mjs）+ 无头浏览器端到端冒烟（smoke.mjs）
├── scripts/                    # 许可证审计（check-licenses.mjs）、版本同步（sync-version.mjs）
└── docs/                       # 路线图、已知问题、发布检查单
```

---

## 本地开发与构建

### 环境要求
- **Node.js** `>= 22`
- **Rust** `>= 1.89`（含 `cargo`）
- **Windows**：Visual Studio C++ Build Tools + WebView2（Windows 10/11 默认内置）
- **Android（可选）**：Android Studio / JDK 17+、Android SDK + NDK、Rust 目标 `aarch64-linux-android`

### 安装与运行
```bash
# 1. 安装前端依赖
npm ci

# 2. 启动桌面开发模式
npm run tauri dev
```

### 测试与质量检查
```bash
# 前端类型检查 + 构建 + 纯函数单测 + 无头浏览器冒烟测试
npm run qa

# Rust 单元测试 + 数据库集成测试
cargo test --manifest-path src-tauri/Cargo.toml

# 依赖许可证合规检查（npm + Cargo）
npm run check:licenses
```

### 打包发布
```bash
# 桌面端安装包（Windows MSI / NSIS 等）
npx tauri build

# 独立编译 MCP Server 可执行文件
cargo build --manifest-path src-tauri/Cargo.toml --bin noteforge-mcp --release
```

#### Android APK 构建提示
交叉编译 `libnoteforge_lib.so` 时请务必启用 `tauri/custom-protocol`（否则 APK 会尝试连接开发服务器 `127.0.0.1:1420`）：
```bash
# 1. 先构建前端静态资源 dist/
npm run build

# 2. 交叉编译 arm64-v8a 原生库（需配置对应 NDK linker 环境变量）
cargo build --manifest-path src-tauri/Cargo.toml \
  --target aarch64-linux-android --lib --release --features tauri/custom-protocol

# 3. 拷贝到 jniLibs 并用 Gradle 打包
cp src-tauri/target/aarch64-linux-android/release/libnoteforge_lib.so \
   src-tauri/gen/android/app/src/main/jniLibs/arm64-v8a/libnoteforge_lib.so
cd src-tauri/gen/android && ./gradlew assembleArm64Debug -x rustBuildArm64Debug
```

---

## 接入外部 MCP Harness

MCP 代码已随仓库开源（`src-tauri/src/mcp_server.rs` + `src-tauri/src/bin/noteforge-mcp.rs`）；[GitHub Releases](../../releases) 的发布附件里同时提供：

- `noteforge-mcp.exe`（Windows 独立 stdio MCP 服务，可直接下载使用）；
- `NoteForge_*_x64-setup.exe` / `.msi` 安装包（安装目录与 `noteforge.exe` 同目录自带 `noteforge-mcp.exe`）。

### 方式一：stdio（本地 Harness 直接启动）

默认数据目录：Windows 为 `%APPDATA%\com.noteforge.zhishu`（`NOTEFORGE_DATA_DIR` 可覆盖）。在客户端 `mcp.json` 中加入 `noteforge`：

```json
{
  "mcpServers": {
    "noteforge": {
      "type": "stdio",
      "command": "C:\\Users\\<你>\\AppData\\Local\\NoteForge\\noteforge-mcp.exe",
      "args": [],
      "env": {
        "NOTEFORGE_DATA_DIR": "C:\\Users\\<你>\\AppData\\Roaming\\com.noteforge.zhishu"
      }
    }
  }
}
```

其他客户端等价写法（路径换成实际位置）：

```bash
# Claude Code
claude mcp add noteforge --env NOTEFORGE_DATA_DIR="%APPDATA%\\com.noteforge.zhishu" -- "C:\\Path\\To\\noteforge-mcp.exe"

# Codex CLI（~/.codex/config.toml）
[mcp_servers.noteforge]
command = "C:\\Path\\To\\noteforge-mcp.exe"
env = { NOTEFORGE_DATA_DIR = "C:\\Users\\<你>\\AppData\\Roaming\\com.noteforge.zhishu" }
```

### 方式二：Streamable HTTP（跨设备 / 远程 Harness）

在知枢桌面端「Harness → 接入 Harness」开启 Streamable HTTP 服务（默认 `127.0.0.1:8766`，可设端口/局域网开放/访问 Token），客户端填 `http://<电脑IP>:8766/mcp` + `Authorization: Bearer <token>`：

- **Gemini CLI** `~/.gemini/settings.json`：`mcpServers.noteforge.httpUrl = "http://127.0.0.1:8766/mcp"` + `headers.Authorization`
- **Claude Code**：`claude mcp add --transport http noteforge http://127.0.0.1:8766/mcp --header "Authorization: Bearer <token>"`
- **Cursor / 通用 MCP 客户端**：`{"mcpServers":{"noteforge":{"url":"http://127.0.0.1:8766/mcp","headers":{"Authorization":"Bearer <token>"}}}}`
- **Codex CLI** `~/.codex/config.toml`：`[mcp_servers.noteforge]` `url = "http://127.0.0.1:8766/mcp"` + `http_headers = { Authorization = "Bearer <token>" }`

> 在知枢「Harness → 接入 Harness」页可以直接一键复制本机实际路径/端口/Token 的完整配置，并点「一键自检 MCP」实测 `initialize` / `tools/list` / `list_bookshelf`。

### 提供的 MCP 工具（11 个）

`list_bookshelf`、`get_course_context`、`search_notes`、`read_note`、`get_pending_study_tasks`、`claim_study_task`（15 分钟原子租约，防多端重复抢单）、`render_pdf_page`（含原图与本页已有笔记）、`save_markdown_note`（`create` / `append` / `replace`）、`create_flashcards`、`complete_study_task`、`fail_study_task`。

---

## 当前已知限制（初版坦诚说明）

- **手写层跨端互通**：Android 原生画布笔迹（`noteforge_ink/*.json`）与桌面 WebView 手写批注（SQLite `annotations`）目前分开存储，双向同步已支持各自同步，并可在桌面端阅读 PDF 时叠加显示；平板侧查看桌面手写层仍以同步回传的渲染图为准。
- **离线 OCR 平台范围**：离线本地 OCR 依赖 Windows WinRT OCR（`Windows.Media.Ocr`），Android 端请使用视觉模型或 Harness 看图解题。
- **Android 正式版签名**：仓库内默认仅配置 Debug 签名用于本地真机安装；发布正式版请自行配置 `keystore` 与签名参数。
- **安全策略**：桌面端 `tauri.conf.json` 当前 `csp` 为 `null`（便于兼容本地 KaTeX/PDF Worker/WebDAV），后续版本将逐步收紧。

更多计划见 [docs/roadmap.md](docs/roadmap.md) 与 [docs/known-issues.md](docs/known-issues.md)。

---

## 开源协议

本项目基于 **[MIT License](LICENSE)** 开源。

> 第三方依赖说明：全部前端依赖均为宽松协议（MIT / Apache-2.0 / BSD / ISC）；Rust 后端依赖中包含少量未经修改的 **MPL-2.0** 弱著佐权上游库（Tauri 框架间接依赖及纯 Rust HTTP/TLS 依赖 `attohttpc`、`webpki-roots`），均由 `npm run check:licenses` 显式追踪审计，不影响 MIT 项目分发与商业使用。
