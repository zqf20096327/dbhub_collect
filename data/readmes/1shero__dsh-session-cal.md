<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/banner-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/banner-light.svg" />
  <img alt="dsh-session-cal — DeepSeek Harness 独立工作区会话日程表插件" src="docs/assets/banner-light.svg" width="100%" />
</picture>

<br />

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Version: 0.2.1](https://img.shields.io/badge/version-0.2.1-10b981.svg)](CHANGELOG.md)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.x-3178c6.svg)](tsconfig.json)
[![DeepSeek Harness 0.2.2 / 0.3.0](https://img.shields.io/badge/DeepSeek%20Harness-0.2.2--rc.5%20%7C%200.3.0--rc.2-0969da.svg)](https://github.com/deepseek-ai/deepseek-harness)
[![CI](https://github.com/1shero/dsh-session-cal/actions/workflows/ci.yml/badge.svg)](https://github.com/1shero/dsh-session-cal/actions/workflows/ci.yml)
[![Bilibili 演示视频](https://img.shields.io/badge/Bilibili-演示视频-fb7299.svg?logo=bilibili&logoColor=white)](https://www.bilibili.com/video/BV1ezULzrEnv)
[![LINUX DO](https://img.shields.io/badge/LINUX%20DO-社区-f59e0b.svg)](https://linux.do/)

<p>
  <a href="https://www.bilibili.com/video/BV1ezULzrEnv"><b>B 站演示视频</b></a> ·
  <a href="https://1shero.github.io/dsh-session-cal/demo/"><b>在线交互试玩页</b></a> ·
  <a href="#为什么独立提取">设计理念</a> ·
  <a href="#核心能力">核心能力</a> ·
  <a href="#1-分钟安装与使用">1 分钟安装</a> ·
  <a href="docs/wiki/Home.md">Wiki 手册</a> ·
  <a href="CONTRIBUTING.md">参与贡献</a>
</p>

</div>

> **DSH Session Calendar (`dsh-session-cal`)** is a standalone, zero-token, TypeScript-built workspace session calendar plugin for [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness). Extracted and refined from [dsh-pinocchio](https://github.com/1shero/dsh-pinocchio)'s Workspace Schedule module, it turns all your local AI sessions across every workspace into a Fantastical-inspired Day / 3-Day / Week timeline with user-message sub-blocks, dual-granularity agenda sidebar, incremental WASM SQLite indexing, permanent exclusion rules, and native DSH right-sidebar file preview. Developed and live-tested on **Windows 10/11** against **DeepSeek Harness `0.2.2-rc.5` & `0.3.0-rc.2`** (with POSIX data-directory and path handling implemented in code, pending community testing on macOS/Linux). Licensed under the MIT License.

---

### 为什么独立提取

日常同时在多个工作区里与 AI 协作时，你常常会遇到几个高频问题：
- 「昨天下午在哪个工作区改了那段逻辑？」
- 「这一周到底在几个项目上各投入了多少净时间（扣掉并行对话重叠之后）？」
- 「不想装整套桌面壳，也不想为回溯时间线额外消耗哪怕 1 个 LLM Token，只想把所有工作区的会话按真实时间铺成一张干净的日程表。」

**`dsh-session-cal`** 从姊妹项目 **[dsh-pinocchio](https://github.com/1shero/dsh-pinocchio)** 的「工作区会话日程表」独立提取，并以 **纯 TypeScript + 严格零 Token（Pure Stage 0）** 重构为一个轻量单组件插件：

- **全程零 Token**：不发起任何 LLM 调用，不依赖模型配置或章节摘要，直接从 DSH 原生会话事件流确定性提取每一轮真实用户消息与触及文件，并将派生索引缓存在纯 WASM SQLite 中。
- **单插件极简依赖**：唯一运行时依赖只有 `sql.js`（纯 WebAssembly SQLite，无原生 `.node` 编译门槛），可与 `dsh-pinocchio` **完全并行共存、零冲突**（独立 HTTP 路由 `/api/session-cal/rpc`、独立数据目录、独立 `.sc-*` 样式作用域与独立本地存储键）。

> **宣传演示视频 & 零后端交互式试玩页（无需安装即可了解与体验）**
> - B 站实机演示视频（3 分钟完整功能展示）：**[https://www.bilibili.com/video/BV1ezULzrEnv](https://www.bilibili.com/video/BV1ezULzrEnv)**
> - 在线体验（开启 GitHub Pages 后直接访问）：**[https://1shero.github.io/dsh-session-cal/demo/](https://1shero.github.io/dsh-session-cal/demo/)**（支持 `?theme=light` / `?lang=en` / `?layout=transposed&span=week&hideDays=0,6` / `?shot=1`）
> - 本地离线体验：克隆仓库后直接用浏览器打开 [`docs/demo/index.html`](docs/demo/index.html)（单文件零外链静态 HTML）。

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/demo-schedule-dark.jpg" />
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/demo-schedule-light.jpg" />
  <img alt="dsh-session-cal 1080p 标准纵列视图（自动适配亮暗主题）：左侧迷你月历与双粒度清单、右侧三天分钟级时间网格、块内用户消息分块与并行重叠卡片" src="docs/assets/demo-schedule-light.jpg" width="100%" />
</picture>

<sub>标准纵列视图（自动随 GitHub 亮暗主题切换）· 1080p 原图：<a href="docs/assets/demo-schedule-dark.jpg">暗色主题</a> · <a href="docs/assets/demo-schedule-light.jpg">亮色主题</a></sub>

<br /><br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/demo-transposed-dark.jpg" />
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/demo-transposed-light.jpg" />
  <img alt="dsh-session-cal 1080p 转置横向瀑布流视图（自动适配亮暗主题）：周视图隐藏周六周日 5 天工作日、日期按行时间按列、日期汇总/会话块/子消息三级折叠展开" src="docs/assets/demo-transposed-light.jpg" width="100%" />
</picture>

<sub>转置横向瀑布流视图 + 5 天工作日筛选 · 1080p 原图：<a href="docs/assets/demo-transposed-dark.jpg">暗色主题</a> · <a href="docs/assets/demo-transposed-light.jpg">亮色主题</a></sub>

</div>

---

## 核心能力

### 1. 日 / 三天 / 周时间网格、转置瀑布流与工作日筛选

- **固定居中三栏顶栏 + 一键转置视图（`⇄`）**：顶栏采用 3 列网格固定结构，中央「**日 / 三天 / 周**」胶囊切换器始终锚定在视觉正中；右侧一键切换**标准纵列网格**（日期为列、时间为行）与**转置横向瀑布流**（日期为行、时间为列），避免周视图下长标题被窄列过度压缩。
- **转置视图三级渐进展开与纯 GPU 动效**：左栏表格（可拖拽调宽）与右栏横向时间轴联动，支持「**日期汇总行 → 会话块行 → 逐条子消息行**」三级折叠展开；日期汇总条与会话块条均支持消息级悬浮扫读（点击直达高亮对应消息），展开后自动隐藏重复汇总条并将空白轨道转为折叠热区，配合纯 CSS 网格、WAAPI FLIP 与幕布平滑收起保持零卡顿。
- **周视图任意隐藏星期（5 天工作日）与临时唤出**：在选项下拉中可按需隐藏任意 1–6 天（内置一键隐藏周六/周日的 5 天工作日预设），顶栏实时显示 `N天` 胶囊、迷你月历同步淡化隐藏列；点击隐藏日或滚动清单至有记录的隐藏日时自动临时展开该天。
- **静默间隔自动拆段 + 块内用户消息分块**：按可调静默阈值（15 / 30 / 60 分钟）把长会话拆分为连续时间块，并在卡片内部按真实时间顺序直接展示用户消息（支持周视图默认隐藏逐条前缀时间与显示 `N条` 消息计数徽章）；自动将 `subagent-settled` / `tool-jobs` / `goal` / `agent-message` 等系统续跑折叠进前一条人工消息，同时独立标注 `cron` / `schedule` / `webhook` 外部触发与进行中（Live）脉动状态。
- **默认会话标题标签 + 悬浮平滑互切**：由于工作区已通过 16 色色板直观区分，时间块、左侧清单与转置视图默认在彩色标签位展示**会话标题**（可在选项中一键切回「工作区名」），鼠标悬浮时以纯 GPU 垂直微位移淡入淡出自动切换为另一种（未命名会话自动去重回退工作区名）。
- **块内滚动、单/多消息全覆盖悬浮提示与净投入统计**：多消息长卡片支持点击解锁块内滚动查看全部用户消息，单消息与多消息时间块均支持鼠标悬停零重渲染悬浮摘要（以工作区主题色展示会话标题、时长/序号、回复预览与折叠唤醒计数）；顶栏实时展示当前窗口扣除并行重叠后的**并集净投入时长**，默认聚焦 `08:00–20:00` 并在有清晨/深夜记录时一键展开 24 小时全天网格。

### 2. 三端双向联动、双粒度清单与 16 色自定义色板

- **迷你月历 ↔ 清单 ↔ 时间网格三端联动**：点击迷你月历任意日期、滚动清单列表或切换时间网格，三端实时保持焦点对齐，支持自由滚动翻阅历史/未来任意年份，且迷你月历工作区圆点严格对齐当前筛选状态（隐藏工作区不再残留圆点）。
- **清单双粒度一键切换**：底部 Dock 旁的粒度切换按钮支持在「**按时间块**」与「**逐条用户消息**」两种清单视图间即时切换，在转置视图下点击清单项会自动展开对应日期与会话块并精准高亮目标消息行。
- **16 色双主题矿物色板 + 自定义颜色**：内置 16 种亮/暗双主题校色矿物色，按无碰撞顺序自动分配默认颜色（16 个以内工作区零重复，隐藏或新增不跳色）；支持 4×4 预设色块、原生取色器与 `#RRGGBB` 十六进制自定义改色（自动做 WCAG 文本对比度适配），并支持排序、勾选隐藏与一键「仅看」单工作区。

### 3. 定向详情浮窗与原生 DSH 右侧栏联动

- **不遮挡时间块的定向浮窗**：点击任意时间块或清单项，在卡片邻侧弹出带方向指针的详情浮窗（支持拖拽移动与 ESC 关闭），完整呈现该块内全部用户消息、回复摘要、分支共享徽章与改动文件列表。
- **一键跳转原会话与原生右侧栏文件预览**：
  - 点击「**在对话页打开**」调用原生 `uiWorkspace.openSession` 直达对应会话。
  - 点击改动文件胶囊，先切至所属会话再调用原生 `sidebarRight.openResource` 在 DSH 右侧栏原地预览文件；右键菜单支持「在系统中打开（Host `desktopFiles.open`）」与复制路径。
  - 支持原地归档 / 取消归档会话（调用原生 `workspaceController.archiveSession / unarchiveSession`）。

### 4. Host 级永久排除规则与高性能增量索引

- **四重噪音净化策略**：
  1. **原生工作区成员真值过滤**：严格对齐 DSH 左侧边栏的 `workspace.sessionIds[]` 成员集合，自动排除不属于任何工作区的孤立/游离后台会话（同时在开启开关时完整保留合法的原生 Sidechat 与子智能体后代）。
  2. **按工作区永久隐藏**：在原生 DSH 设置页（`设置 → 会话日程`）或选项弹窗中永久隐藏指定工作区，Host 扫描阶段直接跳过，不建缓存、不计入时长统计。
  3. **按路径前缀批量排除**：屏蔽临时目录及其全部子目录（例如 `D:\scratch\`）。
  4. **按标题关键词排除**：不区分大小写匹配会话标题或首条用户消息，屏蔽自动化巡检或固定模板提示词会话。
- **毫秒级响应性能管线**：
  - **增量尾扫（`stopAtSeq`）**：活跃会话追加新消息时仅拉取增量尾部页，避免对数万事件长会话重复全量扫描。
  - **事务合并 + 500ms 防抖落盘**：批量扫描在单个 SQLite 事务内提交并合并为一次原子写入，消除频繁落盘写放大。
  - **分级并发与可见窗优先**：轻会话 4 路并发、超长重会话单独限流避免队头阻塞，且优先调度当前日期窗口内会话并后台预热其余历史会话。
  - **窗口内切换零 RPC**：前端缓存已加载窗口的规范化数据，在已覆盖范围内切换「日 / 三天 / 周」视图与翻页零后端请求、瞬时切换。

---

## 1 分钟安装与使用

> **平台与版本兼容性声明**
> - **实机验证平台**：目前在 **Windows 10 / Windows 11** 上完成了完整开发与实机测试；代码已兼容 `$XDG_DATA_HOME` / `~/.local/share/dsh-session-cal/` 与 POSIX 路径，但尚未在 macOS / Linux 上实机验证，欢迎社区反馈或提 PR 共同完善。
> - **DeepSeek Harness 版本要求**：已双版本兼容并实机验证于 **DeepSeek Harness `0.2.2-rc.5` 与 `0.3.0-rc.2`**，未对更早版本进行测试；如在旧版 DSH 遇到加载异常，请先升级 DSH 至 `0.2.2-rc.5` 及以上版本。
> - **与 `dsh-pinocchio` 共存**：两者路由、数据目录、样式前缀与存储键完全隔离，**可同时启用且互不干扰**。

仓库根目录已包含预构建的 `dist/host/index.js` 与 `dist/client.js`，普通安装无需本地编译。

### 方式一：在线直接安装（推荐）

#### A. DSH 桌面版（Electron）强烈推荐：交给 DSH 内的 AI 助手安装

在 DeepSeek Harness 对话中发送：

> 请用 `plugin_manager` 为我安装插件 `github:1shero/dsh-session-cal`（或本地克隆后的仓库绝对路径），装好后提醒我重启。

助手完成安装后，**完整退出应用再重新启动**。

#### B. DSH Web 用户：使用 `dsh` 命令行安装

```bash
# 安装到 web profile（独立 @deepseek-ai/dsh CLI 支持的 Web 模式）
dsh plugin --profile web add github:1shero/dsh-session-cal
```

安装完成后，**重启 DSH Web 实例**。

> **桌面版命令行提示**：独立安装的 `@deepseek-ai/dsh` CLI 会拒绝 `--profile desktop`（提示 `profile "desktop" is managed exclusively by the Electron application`）。桌面版用户请优先使用上方 **方式 A**；若确需使用桌面版内置 CLI，请先完整退出 DSH Desktop 后再执行。

### 方式二：GitHub Releases 离线压缩包安装（无网络 / 兜底方式）

1. 前往 [GitHub Releases](https://github.com/1shero/dsh-session-cal/releases) 下载最新离线包（例如 `dsh-session-cal-v0.2.1.zip`），解压到本地父目录（例如 `D:\Plugins\`）——压缩包内已自带顶层目录 `dsh-session-cal-0.2.1\`（内置 `dist/` 与最小化 `node_modules/sql.js/`，解压即用，请勿先建同名文件夹以免双层嵌套）。
2. 将直接包含 `package.json` 的目录路径交给 DSH 中的 AI 助手，请它调用 `plugin_manager` 的 `install_bundle` 安装该目录；或参照解压目录内附带的 `INSTALL.md` 手动安装。
3. **完整退出并重新启动 DSH**。

### 打开日程、升级与卸载

- **打开日程**：重启 DSH 后，点击左侧边栏的 **会话日程（日历）** 图标即可打开；永久隐藏工作区与标题关键词规则可在 **DSH 设置 → 会话日程** 或日程右上角 **选项 → 管理完全隐藏工作区** 中配置。
- **升级（切勿先装后禁）**：同一插件的多个副本会竞争注册 `/api/session-cal/rpc`，不能同时启用。请按顺序：① 插件管理器中**禁用**旧版 → ② 安装新版 → ③ **完整退出并重启 DSH** → ④ 确认正常后再移除旧版。
- **卸载**：在插件管理器中禁用并移除 `dsh-session-cal` 后完整重启；如需彻底清理本地索引缓存、设置与日志，删除数据目录即可：
  - Windows：`%LOCALAPPDATA%\dsh-session-cal\`
  - macOS / Linux：`$XDG_DATA_HOME/dsh-session-cal/`（默认 `~/.local/share/dsh-session-cal/`）

---

## 技术参考与排查（展开查看）

<details>
<summary><b>仓库结构概览（TypeScript 三层架构 + 预构建产物）</b></summary>

```text
dsh-session-cal/
├── cordis.patch.yml           # Cordis 单组件注册清单（id: session-cal）
├── package.json               # 包元信息、exports（dist/host/index.js & dist/client.js）与脚本
├── dist/                      # 预构建产物（随仓库提交以支持免编译直装，CI 校验新鲜度）
│   ├── host/index.js          # Host ESM 打包入口（external: sql.js）
│   └── client.js              # Client React/TSX 打包入口（external: react / cordis）
├── src/
│   ├── shared/                # 同构纯逻辑层（类型、事件解析、轮次提取、时间块引擎、中英文文案）
│   ├── host/                  # DSH Host 层（RPC 路由鉴权、增量扫描调度、WASM SQLite 缓存、设置存储）
│   └── client/                # React 客户端（时间网格、双粒度清单侧栏、定向浮窗、设置页与样式）
├── locale/                    # 插件元信息中英文词典（zh.json / en.json，严格无 UTF-8 BOM）
├── scripts/                   # esbuild 构建、本地安装、Manifest 无 BOM 守卫与 Release 离线打包脚本
├── test/                      # Vitest 单元测试与契约/生命周期集成测试（9 个套件 / 79 项测试）
├── docs/wiki/                 # 正式技术文档（架构、Host 传输与鉴权、用户使用指南）
├── docs/demo/                 # 零后端单文件交互式试玩页（支持 GitHub Pages，不打入发行包）
├── docs/assets/               # README 双主题矢量 Banner 与 1080p 界面截图（不打入发行包）
├── THIRD_PARTY_NOTICES.md     # 上游代码来源登记与完整开源许可文本
├── CONTRIBUTING.md            # 开发者指南、联调步骤与 PR 检查清单
├── SECURITY.md                # 安全边界、鉴权模型与负责任漏洞披露说明
└── CHANGELOG.md               # 公开版本变更记录
```

> **开发提示**：修改 `src/` 后运行 `npm run build` 更新 `dist/`；修改 `src/host/` 后受 Node.js ESM 缓存限制，必须**完整重启 DSH 进程**才能生效。详见 [CONTRIBUTING.md](CONTRIBUTING.md) 与 [Wiki 文档首页](docs/wiki/Home.md)。

</details>

<details>
<summary><b>与 dsh-pinocchio 的完全隔离清单</b></summary>

| 隔离维度 | `dsh-pinocchio` | `dsh-session-cal` |
| :--- | :--- | :--- |
| Cordis 组件 ID | `pinocchio` / `pinocchio-workspace-manager` | `session-cal` |
| HTTP RPC 路由 | `/api/pinocchio/*` | `POST /api/session-cal/rpc` |
| CSS 作用域前缀 | `.pm-*` / `.ws-*` | `.sc-*`（所有动画限定于 `.sc-root`） |
| Client 本地存储键 | `dsh.pinocchio.*` | `dsh.session-cal.ui.v1` |
| Host 数据目录 | `%LOCALAPPDATA%\dsh-pinocchio\` | `%LOCALAPPDATA%\dsh-session-cal\` |
| UI 槽位注册 | 桌面入口 & 工作区总管 | `sidebar.panellist` (`order: 25`)、`main` (`session-cal`)、`settings.section` (`order: 62`) |

</details>

<details>
<summary><b>本地数据文件与诊断日志排查</b></summary>

所有本地状态均存放在独立数据目录中（可通过环境变量 `DSH_SESSION_CAL_DATA_DIR` 覆盖）：

- `schedule-index.db` — 纯 WASM SQLite（schema v3）派生索引缓存，仅保存单轮时间、截断预览与触及文件列表，可随时在设置页一键「重建索引缓存」或直接删除。
- `settings.json` — Host 级永久隐藏工作区 ID、路径前缀与标题关键词规则（原子临时文件替换写入）。
- `host-log.jsonl` — 结构化诊断日志（超过 200 KB 自动轮转为 `host-log.jsonl.1`）。

> **排查提示**：首次打开时若工作区会话较多，后端会优先返回当前可见窗口，并在后台逐步完成其余历史会话建索引；如发现某个损坏的会话事件日志被暂时跳过（10 分钟指纹退避），可通过设置页「重建索引缓存」手动重置。提交 Issue 前请务必参照 [SECURITY.md](SECURITY.md) 对日志中的本地目录与会话标题做脱敏处理。

</details>

---

## 深入阅读与参与贡献

- [Wiki 文档首页](docs/wiki/Home.md) — 隔离矩阵、技术文档索引与快速导航
- [架构与增量索引设计](docs/wiki/architecture.md) — 三层 TypeScript 结构、Stage 0 轮次提取、Fork 主干优先级与 SQLite v2 性能管线
- [Host 传输与安全边界](docs/wiki/host-and-transport.md) — 9 个 RPC 接口契约、Fail-Closed Owner-Only 鉴权与工作区成员真值判定
- [使用指南与常见问题](docs/wiki/user-guide.md) — 三端联动、双粒度清单、永久排除策略与故障排查
- [参与贡献指南（CONTRIBUTING）](CONTRIBUTING.md) — 本地开发联调、测试套件、编码纪律与提交流程
- [安全声明（SECURITY）](SECURITY.md) — 权限边界说明与私密漏洞报告渠道
- [更新日志（CHANGELOG）](CHANGELOG.md) — 公开版本变更记录

---

## 上游致谢与开源许可

本项目的实现与以下开源项目密不可分（完整版权声明与许可全文见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)）：

- [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness)（MIT）— 宿主插件架构、Cordis 扩展槽位与原生 UI 设计体系
- [dsh-pinocchio](https://github.com/1shero/dsh-pinocchio)（MIT）— 本插件的原始原型来源（工作区日程核心算法、SQLite 派生缓存模式、Fantastical 风格三端联动交互与 DSH 双版本兼容层）
- [sql.js](https://github.com/sql-js/sql.js)（MIT）— 纯 WebAssembly SQLite 引擎，提供零原生编译的本地持久化索引能力

本项目基于 [MIT License](LICENSE) 开源发布，Copyright (c) 2026 [1shero](https://github.com/1shero)。
