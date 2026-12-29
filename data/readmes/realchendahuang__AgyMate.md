<p align="left">
  <img src="frontend/logo.svg" width="56" height="56" alt="AgyMate Logo" />
</p>

# AgyMate

**专为 Antigravity 打造的本地驾驶舱、只读知识黑匣子与跨平台多 Agent 并发中枢**

[![Release](https://img.shields.io/github/v/release/realchendahuang/AgyMate?style=flat-square)](https://github.com/realchendahuang/AgyMate/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)
[![Pure Go](https://img.shields.io/badge/Go-Pure%20Go%20(CGO%3D0)-00ADD8?style=flat-square)](go.mod)
[![Platforms](https://img.shields.io/badge/Platform-macOS%20%7C%20Linux%20%7C%20Windows-555555?style=flat-square)](#平台支持矩阵)

[核心能力](#核心能力) · [界面预览](#界面预览) · [一条命令上手](#一条命令快速上手) · [Swarm 并发池](#geminiapp-并发池与-ready-queue-swarm) · [系统架构](#系统架构一览) · [文档中心](#文档中心导航) · [English](README_EN.md)

> **开源与合规声明**：AgyMate 是独立的非官方社区伴侣工具。100% 本地回环运行（`127.0.0.1`），全 `/api/*` 默认读鉴权（`X-AgyMate-Token`），零远端遥测上报；对 Antigravity 本地 SQLite 数据库严格只读（`mode=ro&_pragma=query_only(1)`），不修改官方客户端二进制，不做 OAuth 反代网关、令牌池化或假唤醒刷窗。

---

## 核心能力

经过奥卡姆架构精炼，AgyMate 收敛为 **核心 20 个高内聚 Go 包** 与 **4 个核心主视图（总览 / 账单 / 会话 / 子代理）+ 2 个运维工具（体检 / 缓存）+ 设置**，极致聚焦高频刚需场景：

| 模块 | 核心价值与已落地能力 |
| :--- | :--- |
| **一条命令开箱（`agymate init`）** | 自动识别操作系统（macOS / Linux / Windows 6 架构）与全机可用执行后端，支持 `--dry-run` / `--json`，一步串联 `setup`、`install-shim`、`install-shell-mcp` 与权限自检。 |
| **实时配额驾驶舱 & 一键 Handoff** | 通过本机 Connect-RPC 实时采集 5 小时 / 周度配额桶、重置倒计时与自适应燃尽预测（Runway / 安全速率）；支持 Telegram 与通用 Webhook（飞书、钉钉、企业微信、Slack、Discord、Bark、HMAC JSON，内置连接池复用与失败重试）推送任务完成、卡审批、**低配额预警**与**满血复活提醒**；`agymate handoff` 一键生成脱敏交接简报并推荐/聚焦或拉起最健康实例（含已跨过重置窗口的离线满血待命候选）。 |
| **按项目只读账单、上下文法医 & 复盘卡** | 严格只读解析 Antigravity SQLite WAL 与 Gemini CLI 日志（`~/.gemini/tmp/`），按项目（Workspace）自动沿 `parent_conversation_id` 归并子代理成本，核算 USD/CNY 等效 API 账单、缓存节省与 Pro（`$20`）/ Ultra（`$200`）回本倍率；逐轮诊断**上下文膨胀拐点**、**缓存断崖根因**（模型切换 / 闲置超时 / 压缩 / 前缀变动）与估算浪费，实时给出 `/compact` 止损建议，内置纯前端 **双语 SVG / PNG 复盘分享卡**与 `pricing.json` 热加载自定义单价。 |
| **跨实例会话库 & 双引擎脱敏导出** | 跨全部发现的实例提供 FTS5 全文检索与分页浏览（含主库修剪后由本地 FTS 还原的历史会话）；支持单条导出为 **精简决策版 (`digest`)** / **完整记录版 (`full`)** / **跨号交接简报 (`handoff`)** Markdown，以及 Web 端多选**批量打包脱敏 Markdown ZIP**，全链路可选掩码本机路径、邮箱、密钥与项目名。 |
| **隔离多开沙盒 & 自动更新收敛** | 单账号开箱即用，进阶多账号可安全创建、自愈、工作区绑定路由（`agymate profile bind`）、启停与删除隔离沙盒，官方 `main` 与 `ide` 严格受只读保护；解决 Antigravity 2.36+ Keychain 串号隐患，并在官方客户端自动更新后后台自动清理旧缓存、同步开发环境软链与一键恢复更新前窗口（`agymate profile sync` / `agymate update-agy`）。 |
| **Ready-Queue Swarm 与跨平台后端** | 支持 **macOS 原生 Swift AX（8 模块）**、**Windows 原生 UIA（真实批检与会话级守护）**、**无头 CLI（`gemini-cli`/`claude`/`codex`）** 与 **纯 Go API** 四类后端；内置 **Ready-Queue 动态就绪队列**（拆掉 Wave 同步栅栏，前置节点完成即刻拉起后继）、**15 路全局并发护栏**、15 分钟槽位自动回收、60s 早期失联快检自愈、跨平台两级公平锁、Git Worktree 隔离与验绿原子合码回滚，以及内置纯 Go `shell-mcp` 零弹窗通道。 |
| **Tone UI v1.3 亮/暗/移动三端与四端入口** | ① **独立 Web 控制台**（`127.0.0.1:3778`，Tone UI v1.3 亮/暗双主题、390px 移动端 `0px` 横向溢出、4 核心主视图 + 2 运维工具 + 设置、中英双语零残留、`⌘K` 快速跳转）；② **Antigravity 原生插件 & MCP App**（`agymate_hub`，统一复用 `hubclient`）；③ **macOS 原生菜单栏伴侣 `AgyMate.app`**（Wails v3，SSE 实时托盘）；④ **Shadow-DOM 悬浮窗 HUD**（CDP 无损挂载 + 20 条 LRU 缓存）。 |

---

## 界面预览

遵循 Tone UI v1.3 克制排版、亮/暗双主题与 390px 移动端零溢出规范，执行 `agymate open` 或访问 `http://127.0.0.1:3778` 即可直达控制台（支持 URL `#hash` 直达：`#overview`、`#telemetry`、`#sessions`、`#dock`、`#doctor`、`#storage`、`#settings`）。

| 驾驶舱总览（浅色） | 驾驶舱总览（深色） |
| :---: | :---: |
| ![驾驶舱总览·浅色](docs/assets/overview-light.png) | ![驾驶舱总览·深色](docs/assets/overview-dark.png) |
| **按项目账单与缓存法医（浅色）** | **Gemini.app 子代理中枢与舰队遥测（深色）** |
| ![账单与缓存法医](docs/assets/telemetry-sessions.png) | ![子代理中枢与舰队遥测](docs/assets/dock-swarm.png) |

---

## 系统架构一览

```mermaid
flowchart TB
    subgraph UI["四端交互面（全部直连本地回环 Hub）"]
        Web["独立 Web 控制台<br/>127.0.0.1:3778 · 4 主视图 + 2 运维 + 设置"]
        MacApp["macOS 菜单栏伴侣<br/>AgyMate.app (Wails v3)"]
        MCP["Antigravity MCP App<br/>agymate_hub (SEP-1865)"]
        HUD["窗口悬浮窗 HUD<br/>Shadow-DOM · 20 条 LRU 缓存"]
    end

    subgraph Hub["本地 Loopback Hub（Pure Go · CGO_ENABLED=0）"]
        Sec["securityGuard（默认拒绝读鉴权 + 统一校验）<br/>回环IP · Host/Origin · X-AgyMate-Token"]
        Core["轮询收敛 · SSE 有界上限 (/api/events) · REST API · Hooks/通知"]
    end

    subgraph Shared["高内聚公共底层包"]
        Proto["internal/mcpproto<br/>统一 JSON-RPC 2.0 4MB NDJSON 传输与取消引擎"]
        Client["internal/hubclient<br/>回环客户端 · Token 自动注入与 401 重载重试"]
    end

    subgraph Engines["核心领域引擎（核心 20 个高内聚 Go 包）"]
        E1["instances + rpc<br/>多开沙盒 · 版本收敛"]
        E2["telemetry<br/>只读 SQLite · FTS5 · 法医"]
        E3["dock + swarm<br/>Ready-Queue · 15路护栏 · Windows UIA 守护"]
        E4["doctor + notify + updater<br/>自愈体检 · 连接池重试通知 · Zip-Slip 防护"]
    end

    Web & MacApp & HUD --> Sec --> Core
    MCP --> Proto
    MCP --> Client --> Sec
    Core --> E1 & E2 & E3 & E4
    E3 --> Proto
```

> 深入阅读整仓分层架构、默认拒绝读鉴权安全链路、`mcpproto` 统一传输层、Ready-Queue Swarm 与纵深安全设计，请查看 **[系统架构白皮书](docs/architecture.md)**。

---

## 一条命令快速上手

AgyMate 采用 **单二进制自包含设计**（Web 前端、MCP App UI、Antigravity 插件、Skill 与 Swift AX 模块全部编译期 `//go:embed` 内嵌，主 CLI 全平台 `CGO_ENABLED=0`）。安装后运行 `agymate init` 即可完成全链路引导。

### 平台支持矩阵（6 平台全覆盖）

| 平台与架构 | Core CLI / Hub / 账单 / 会话库 / MCP App | `dock` 与 `gswarm` 编排后端 | 后台常驻服务 | 支持等级 |
| :--- | :---: | :--- | :---: | :--- |
| **macOS** (`darwin/arm64`, `darwin/amd64`) | 纯 Go 单二进制 + 可选原生桌面伴侣 `AgyMate.app` | 原生 Swift AX（`gemini-app`，8 模块）+ 无头 CLI / API | LaunchAgent (`io.agymate.hub`) | **Tier 1** |
| **Windows** (`windows/amd64`, `windows/arm64`) | 纯 Go 单二进制 + `LockFileEx` 跨进程锁 + `.cmd` Shim | 内置原生 UIA（`windows-uia`，真实批检与会话级守护）+ 无头 CLI / API | 前台运行（`agymate serve`） | **Tier 1** |
| **Linux** (`linux/amd64`, `linux/arm64`) | 纯 Go 单二进制 | 无头 CLI（`gemini-cli`/`claude`/`codex`）+ 纯 Go API 后端 | `systemd --user` (`agymate.service`) | **Tier 1** |

> Windows 10/11（含 macOS 上 UTM / Parallels 虚拟机）实机上手与 UIA 控件树热校准，请查阅 **[Windows 与全平台原生支持指南](docs/windows-guide.md)**。

### 方式一：一行脚本安装（macOS & Linux 推荐）

```sh
curl -fsSL https://raw.githubusercontent.com/realchendahuang/AgyMate/main/scripts/get.sh | sh
agymate init
```

自动识别平台与架构 → 下载对应 Release 并校验 SHA256 → 安装到 `~/.local/bin/agymate`；随后运行 `agymate init` 自动探测可用后端并完成插件、Shim 与本地 `shell-mcp` 初始化（支持 `agymate init --dry-run` 只读预览）。

### 方式二：Homebrew（macOS）

```bash
brew install realchendahuang/tap/agymate
agymate init
```

### 方式三：macOS 原生桌面伴侣包（`AgyMate.app`）

从 [GitHub Releases](https://github.com/realchendahuang/AgyMate/releases) 下载对应架构的 `AgyMate_<ver>_darwin_arm64.zip` 或 `AgyMate_<ver>_darwin_amd64.zip`，解压拖入 `/Applications`。

> 若该版本为 ad-hoc 签名并提示「无法验证开发者」，请右键 `AgyMate.app` → **打开**，或执行 `xattr -dr com.apple.quarantine /Applications/AgyMate.app`。CLI 安装不受此影响。

### 方式四：从源码编译安装

```bash
git clone https://github.com/realchendahuang/AgyMate.git
cd AgyMate
make install           # 编译安装纯 Go CLI 并执行 setup
# 可选（仅 macOS + CGO）：构建并安装 /Applications/AgyMate.app 桌面伴侣
make install-app
```

### 透明预览与一键无残留卸载

```bash
agymate init --dry-run       # 只读预览系统探测、后端能力与初始化计划
agymate setup --dry-run      # 只读预览将要写入的每个文件与服务路径，绝不改盘
agymate setup --minimal      # 极简模式：仅安装配置与后台 Hub，不改动 Antigravity 插件/Hooks
agymate uninstall            # 移除服务、Hooks/Sidecar/插件、/Applications/AgyMate.app 与日志（保留配置）
agymate uninstall --keep-app # 同上但保留桌面伴侣应用与启动器
agymate uninstall --purge    # 连同 ~/.config/agymate 与 ~/.local/share/agymate 彻底清除
```

### 三层渐进配置（默认零配置）

1. **可视化设置（推荐）**：运行 `agymate open settings` 或打开 `http://127.0.0.1:3778/#settings` 配置币种、回本基线、预警阈值、HUD 位置与 Telegram / 通用 Webhook。
2. **终端快捷配置**：
   ```bash
   agymate config path
   agymate config show
   agymate config set pricing.currency CNY
   agymate config set webhook.enabled true
   agymate config set webhook.url "https://open.feishu.cn/open-apis/bot/v2/hook/..."
   ```
3. **声明式文件与自定义模型单价（`0600`）**：
   - 主配置：`~/.config/agymate/config.json`（完整 Schema 见 [`config.schema.json`](config.schema.json)，支持 `AGYMATE_CONFIG` 覆盖）
   - 自定义模型单价（热加载，无需重启）：`~/.config/agymate/pricing.json`（支持 `AGYMATE_PRICING` 覆盖）
   - 状态与凭据：`~/.local/share/agymate/state.json`、`~/.config/agymate/hub.token`

---

## Gemini.app 并发池与 Ready-Queue Swarm

AgyMate 可将 macOS `/Applications/Gemini.app`、Windows 原生 UIA 客户端或无头 CLI / API 后端统一封装为 **零弹窗、后台静默、最高 15 路并发的子代理算力池**（日常推荐 `8–12` 路），适用于 Antigravity、Claude Code、Codex、Cursor 等任意宿主 Agent。

### 3 步开启

```bash
# 1. 一键初始化（或分步安装原生快捷命令 grun / geminidock / gswarm）
agymate init

# 2. 生成内置纯 Go 本地终端 MCP 入口并完成握手自检（零弹窗核心）
agymate dock install-shell-mcp
# 按输出路径在 Gemini.app -> 自定义 -> 关联应用（连接器）-> 自定义 -> 本地 MCP 绑定 gemini-shell-mcp

# 3. 环境与权限自检（macOS 首次自动编译 8 模块 Swift AX 助手；Windows 直接运行原生 UIA 探测）
agymate dock check
```

### 日常调度示例

```bash
# 单任务后台派发（切模型务必显式传 --model；支持 --backend auto|gemini-app|windows-uia|gemini-cli|claude|codex|api）
grun run --dir ~/code/my-app --brief /tmp/brief.md --model Neon --new-conv

# Ready-Queue DAG 多 Agent 并行编排（前置节点完成即刻拉起后继，自动 Git Worktree 隔离 + 验绿原子合码回滚）
gswarm init --out /tmp/plan.json --template code --project-root ~/code/my-app --goal "并行开发 A/B 模块"
gswarm validate /tmp/plan.json --json
gswarm run /tmp/plan.json --max-concurrent 12 --json
gswarm merge latest --verify-cmd "go test ./..." --cleanup --json

# 侧栏受管会话 GC 与 24 小时性能/锁争用诊断
agymate dock gc --max-age-hours 6 --keep 15 --sidebar --dry-run
agymate dock perf --hours 24
```

- 完整 5 分钟接入与排障指南：**[docs/gemini-app-bridge.md](docs/gemini-app-bridge.md)**
- 可直接粘贴到 `AGENTS.md` / `CLAUDE.md` 的算力路由模板：**[docs/agent-routing-template.md](docs/agent-routing-template.md)**
- 随插件内置的 3 套中文 Skill：[`agymate`](antigravity-plugin/skills/agymate/SKILL.md) · [`gemini-app`](antigravity-plugin/skills/gemini-app/SKILL.md) · [`gswarm`](antigravity-plugin/skills/gswarm/SKILL.md)

---

## 核心 CLI 命令速查

```bash
# 初始化、状态、配额、交接、账单、检索与导出
agymate init [--dry-run] [--json]
agymate open [overview|telemetry|sessions|dock|doctor|storage|settings] [--web]
agymate status [--watch] [--interval 5s] [--json]
agymate quota [--best] [--pool auto|gemini|claude] [--json]
agymate handoff [--pool auto|gemini|claude] [--copy] [--focus | --launch] [--no-redact] [--json]
agymate tokens --preset last_7d [--mode std|promo|nc_std|nc_promo] [--source all|antigravity|gemini-cli] [--workspace <路径> | --cwd] [--by-workspace] [--csv | --json]
agymate search "<关键词>" [--workspace <路径> | --cwd] [--limit 25]
agymate export [cascade-id|latest] [--mode digest|full|handoff] [--redact] [--copy] [--out recap.md]

# 隔离多开沙盒与版本收敛（main / ide 严格只读保护）
agymate profile list | sync [name...] [--restart]
agymate profile create <name> [--desc "工作账号"] [--links full|minimal|none] [--inherit host] [--no-mcp] [--launch]
agymate profile launch | stop | delete <name>
agymate profile heal [name|--all] [--sync-env] [--upgrade-links] [--policy full|minimal|none]
agymate profile bind <path> <instance> | unbind <path> | bindings [--json]
agymate update-agy [--apply]

# Gemini.app 桥接、并发批处理、Swarm 与运维控制面（底层调试命令见 agymate dock debug）
agymate dock install-shim | install-shell-mcp | shell-mcp | mcp | print-mcp-config
agymate dock check | status [--all] [--fleet] [--json] | pool-status | perf [--hours 24] [--json]
agymate dock run --dir <项目目录> --brief <任务书.md> --model Neon --new-conv [--timeout 15] [--quality-gate]
agymate dock batch --spec tasks.json [--watch] | watch --batch <batch-id> | peek <task-id> | cancel --task <task-id>
agymate dock followup | steer --conv-id <conv-id> --dir <目录> --text "补充单测"
agymate dock chat --prompt "..." [--out out.md] | media --kind image|video|music --prompt "..." --out-dir <目录>
agymate dock gc [--max-age-hours 72] [--keep 50] [--sidebar] [--dry-run]
agymate dock guardian status | install | uninstall | mode | policy | approve-all | loop
agymate swarm init | validate | run | status | board | merge | resume | clean
agymate fleet [status|guardian|gc]

# 悬浮窗增强启动、体检、缓存清理与后台服务
agymate launch [workspace] [--ide] [--no-cdp] [--restart] [--install-app]
agymate doctor [--fix] [--json] [--redact]
agymate cache scan | clean [--keep 20]
agymate service status | install | restart | uninstall
agymate serve [--addr 127.0.0.1:3778]
```

---

## 安全与隐私承诺

完整威胁模型与漏洞反馈通道见 **[SECURITY.md](SECURITY.md)**：

- **默认拒绝读鉴权与严格回环隔离**：拒绝绑定非回环监听地址；强制校验回环 IP、`Host` 白名单、`Origin` 策略与 SSE 并发订阅上限；全 `/api/*` 默认要求携带 `0600` 权限的 `X-AgyMate-Token` 或 `Authorization: Bearer`（仅豁免 `/api/health` 与 `/api/events`），未鉴权跨域 GET 拒绝回写 CORS 头并返回 `401`。
- **绝对只读遥测与零默认态触碰**：Antigravity SQLite 恒定以 `mode=ro&_pragma=query_only(1)` 打开，Gemini CLI 日志严格只读扫描；官方 `main` / `ide` 禁止销毁性变更；macOS 健康体检绝不传 `-w` 提取明文钥匙串。
- **密钥防落盘与防 Zip-Slip**：Gemini API 后端使用官方 `x-goog-api-key` 请求头并对错误脱敏；Updater 解压内置链式符号链接 Zip-Slip 防护与 `EvalSymlinks` 实时复检；隔离 `HomeDir` 下绝不误伤宿主机 `/Applications/AgyMate.app` 或 `systemd` 配置。
- **一键脱敏诊断**：提交 Issue 前运行 `agymate doctor --redact --json`，自动掩码本机路径与邮箱前缀。

---

## 文档中心导航

| 文档 | 说明 |
| :--- | :--- |
| **[docs/README.md](docs/README.md)** | 中文文档中心与内置 Skill 总索引 |
| **[docs/architecture.md](docs/architecture.md)** | 深度架构白皮书：分层拓扑、默认读鉴权链路、`mcpproto` 统一传输层、Ready-Queue Swarm 与安全设计 |
| **[docs/development.md](docs/development.md)** | 开发者与贡献指南：环境搭建、新增命令/API/前端模块、测试与 Tone UI 门禁、版本同步与发版流水线 |
| **[docs/gemini-app-bridge.md](docs/gemini-app-bridge.md)** | Gemini.app 桥接与 `gswarm` 并发池 5 分钟接入实战指南 |
| **[docs/windows-guide.md](docs/windows-guide.md)** | Windows 10/11 原生 UIA 驱动、`.cmd` Shim、选择器热校准与跨平台无头后端指南 |
| **[docs/faq.md](docs/faq.md)** | 常见问题与排障速查（`401` 鉴权、Windows UIA、Swarm 并发与槽位回收、`agymate init`、合规边界） |
| **[CODEBASE_MAP.md](CODEBASE_MAP.md)** | 全仓代码地图：核心 20 个高内聚 Go 包目录树、单二进制嵌入关系与快速改动定位 |
| **[docs/agent-routing-template.md](docs/agent-routing-template.md)** | 可直接复用的 `AGENTS.md` / `CLAUDE.md` 算力路由规则模板 |
| **[CHANGELOG.md](CHANGELOG.md)** | 完整版本变更记录 |
| **[SECURITY.md](SECURITY.md)** | 安全架构与私有漏洞披露规范 |
| **[CONTRIBUTING.md](CONTRIBUTING.md)** | 提交流程与 PR 规范 |

---

## 本地开发与验证

```bash
make check        # 依次执行 go vet ./...、go test -race ./...、js-check、version-check 与 build
make cross-check  # 验证 macOS / Linux / Windows 共 6 平台 Pure Go (CGO_ENABLED=0) 交叉编译与 vet
make build-app    # 构建 macOS 原生桌面伴侣 ./bin/AgyMate.app（需 macOS + CGO）
make install-app  # 构建并安装 CLI 与 /Applications/AgyMate.app，同时重启本地 Hub
```

详细开发契约与测试门禁见 **[docs/development.md](docs/development.md)** 与 **[CONTRIBUTING.md](CONTRIBUTING.md)**。

## 开源许可与致谢

本项目基于 **[MIT](LICENSE)** 协议开源。第三方开源组件归属与致谢（含 GeminiDock、Wails v3 等）详见 **[NOTICE](NOTICE)**。
