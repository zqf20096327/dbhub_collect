<div align="center">
  <br />
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./doc/brand/komaslate-wordmark-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./doc/brand/komaslate-wordmark-light.svg" />
    <img src="./doc/brand/komaslate-wordmark-light.svg" width="320" alt="KomaSlate" />
  </picture>

  <p><strong>本地优先、可编辑、非破坏性的开源 AI 分镜与短片制作工作室</strong></p>
  <p><em>Local-first, editable, non-destructive AI storyboarding &amp; post-production studio</em></p>

  <p>
    <img src="https://img.shields.io/badge/DSH--Native-0.3.0--alpha.1-E07B39?style=flat-square" alt="DSH-Native 0.3.0-alpha.1" />
    <img src="https://img.shields.io/badge/Node.js-22+-339933?style=flat-square&logo=nodedotjs&logoColor=white" alt="Node.js 22+" />
    <img src="https://img.shields.io/badge/React-19-61DAFB?style=flat-square&logo=react&logoColor=111827" alt="React 19" />
    <img src="https://img.shields.io/badge/SQLite-WAL-003B57?style=flat-square&logo=sqlite&logoColor=white" alt="SQLite WAL" />
    <img src="https://img.shields.io/badge/MCP-12_Tools-14151A?style=flat-square" alt="MCP 12 Tools" />
    <img src="https://img.shields.io/badge/JianYing%20%2B%20FCPXML-v1.9-14151A?style=flat-square" alt="JianYing + FCPXML v1.9" />
    <img src="https://img.shields.io/badge/License-MIT-F59E0B?style=flat-square" alt="MIT License" />
  </p>

  <p>
    <a href="#为什么选择-komaslate">核心特性</a> ·
    <a href="#界面预览">界面预览</a> ·
    <a href="#架构">架构</a> ·
    <a href="#快速开始">快速开始</a> ·
    <a href="#路线图">路线图</a>
  </p>
</div>

## ☁️ 赞助商

<table>
  <tr>
    <td align="center" width="54%" valign="middle">
      <a href="https://metaso.cn/minimax-h3/?s=KomaSlate">
        <img src="./doc/metaso.png" alt="秘塔科技 — 视频生成 API" width="76%" />
      </a>
    </td>
    <td width="46%" valign="middle">
      <p><a href="https://metaso.cn/minimax-h3/?s=KomaSlate"><strong>视频生成 API｜秘塔科技</strong></a></p>
      <p>
        <strong>【MiniMax H3】</strong>视频生成 1 分钱一秒，我们准备了 8000 张 GPU 支撑服务，比本地部署还便宜：
      </p>
      <ul>
        <li>768P 低至 0.01 元/秒，1080P 低至 0.016 元/秒</li>
        <li>支持直出 30 秒视频、API 兼容 OpenAI 协议、ComfyUI</li>
      </ul>
      <p><strong>【HappyWan】</strong>限时折扣：5.8 折！</p>
      <p><strong>🎁 <a href="https://metaso.cn/minimax-h3/?s=KomaSlate">通过 KomaSlate 专属链接注册，即可领取赠送额度及专属优惠</a></strong></p>
    </td>
  </tr>
  <tr>
    <td align="center" width="54%" valign="middle">
      <a href="https://bloome.im/app?utm_medium=github&utm_source=Xeron2000-openOii-ivor-202607">
        <img src="./doc/Bloome.png" alt="Bloome — 加速世界向人机协作团队转型" width="100%" />
      </a>
    </td>
    <td width="46%" valign="middle">
      <p><a href="https://bloome.im/app?utm_medium=github&utm_source=Xeron2000-openOii-ivor-202607"><strong>Bloome · 多 AI 协作工作台</strong></a></p>
      <p>
        也在研究像 <strong>KomaSlate</strong> 这样的分阶段可控 AI 工作流？
        <a href="https://bloome.im/app?utm_medium=github&utm_source=Xeron2000-openOii-ivor-202607"><strong>Bloome</strong></a>
        让 Claude、ChatGPT、DeepSeek 等多个 AI 在同一对话里协作——互相质疑、交叉核对、一起把结果打磨到位
      </p>
      <ul>
        <li>零配置，云端即用</li>
        <li>网页与移动端均可使用</li>
        <li>配置好的 Agent 可分享给团队</li>
      </ul>
      <p><strong>👉 <a href="https://bloome.im/app?utm_medium=github&utm_source=Xeron2000-openOii-ivor-202607">免费试用 Bloome</a></strong></p>
    </td>
  </tr>
</table>

<sub>💼 面向 AI 视频/图像 API 网关与开发者工具开放包月合作展位（GitHub README 首屏 + 官网生态栏），欢迎通过 <a href="https://github.com/xeronsh/KomaSlate/issues">GitHub Issue</a> 洽谈</sub>

---

**KomaSlate**（取自日语分镜格 *Koma* 与影视场记板 *Slate*）是面向创作者与独立开发者的**本地优先、非破坏性开源 AI 短片制作工作室**

不同于消耗黑盒积分、改一处重跑全片的闭源云端工具，KomaSlate 将剧本拆解、角色锚点、分镜首帧、24fps 视频、单镜精修与多版本快照完全收敛在 **DeepSeek Harness (`DSH`) 单宿主 + 本地 SQLite WAL** 中：随时锁定已满意角色与镜头（`locked = true`），仅对局部镜头发起候选重拍并拉杆 A/B 对比或一键回退；支持纯 FFmpeg 转场调色与竖屏重构，最终直出 MP4 母版或导出**剪映专业版草稿 / 标准 FCPXML v1.9** 双非编工程包

## 为什么选择 KomaSlate

- **🎬 锁镜保护、A/B 候选对比与非破坏性版本回退**：任何已锁定的角色与镜头在重新规划、重排、拆镜或精修时受原地保护；每次定妆、生图、生成视频与单镜精修均按唯一 `jobId` 落盘，保留完整 `versions` 快照，支持审片台拉杆 A/B 对比与一键回退
- **🎛️ FFmpeg 后期母版精修与多平台竖屏重构**：支持单镜非破坏性 `postProcessShot`（`0.5x–2x` 变速、时间裁切、6 档纯 FFmpeg 调色 Look）与 `splitShot` 一键拆镜、`auditTimeline` 节奏体检及 `probeMedia` 媒体流探测；成片合成内置 `xfade` / `acrossfade` 转场、`-16 LUFS` 响度均衡（`loudnorm`）、`9:16` 模糊背景（`blur-pad`）/ 满屏裁切（`crop`）与字幕烧录
- **🎞️ 剪映专业版草稿 + FCPXML v1.9 双非编交付**：精确对齐 `24fps` 帧表与微秒时间线，一键导出剪映专业版多轨草稿包（`draft_content.json`、`draft_meta_info.json`、`subtitles.srt` + `media/*`）或标准 **FCPXML v1.9** 工程包（ZIP），无缝衔接剪映专业版、Final Cut Pro、DaVinci Resolve 与 Premiere Pro
- **🤖 12 工具进程内 MCP + 3 套捆绑 Skill 与人工审批边界**：`dsh/index.js` 自动加载 `komaslate`、`komaslate-pacing` 与 `komaslate-post` 工作流技能，挂载 12 个进程内 MCP 工具（5 只读诊断 + 7 待审批写操作）；所有修改分镜、触发批量生成、拆镜精修或成片导出的请求必须写入 `pending` 审批卡片，经创作者在工作台批准后执行
- **🔑 本地优先（Local-First）、独立 Profile 与模型职责分离**：独立运行于 `DATA_DIR/dsh-home`（`komaslate` profile，不污染用户 `~/.dsh/profiles/web`），已禁用云端账号与遥测；文本导演模型由 DSH 原生「模型设置」管理，工作台独立配置图像、视频、配音三项引擎，支持主流服务商 BYOK Preset 及四能力各自独立的 `dryRun` 本地模拟模式

## 界面预览

<table>
  <tr>
    <td align="center" colspan="2">
      <img src="./docs/dsh/session.png" alt="KomaSlate 审片剪辑与导演对话" />
      <br />
      <sub><strong>审片与导演工作台 · 24fps 播控、分镜时间线与右侧原生 DSH 导演对话流</strong></sub>
    </td>
  </tr>
  <tr>
    <td align="center" colspan="2">
      <img src="./docs/dsh/export.png" alt="KomaSlate 交付面板与双工程包导出" />
      <br />
      <sub><strong>交付中心 · FFmpeg 转场 / 调色 / 9:16 竖屏重构、一键补齐视频与剪映 / FCPXML 双导出</strong></sub>
    </td>
  </tr>
</table>

## 架构

**单宿主运行时（Single-Host DSH-Native）**：UI 工作台、SQLite WAL、异步任务队列、FFmpeg/NLE 引擎与进程内 MCP 同驻 DSH Node 22+ 进程，无需任何外部 Python sidecar 或独立网关：

```text
  dsh/ui (React 19 · Vite) ──RPC/Asset──▶ dsh/host (SQLite WAL + JobQueue + FFmpeg/NLE)
                                               ▲
                                               │ in-process MCP (12 tools) + 3 Skills
                                               ▼
                                      DSH Director Agent
```

- **12 工具 MCP 与 3 套捆绑 Skill**（`dsh/mcp.js` · `dsh/skills/*/SKILL.md`）：
  - **5 只读工具**：`komaslate_context`、`komaslate_list_shots`、`komaslate_list_characters`、`komaslate_audit_timeline`（节奏/缺失素材体检）、`komaslate_probe_media`（`ffprobe` 流探测）
  - **7 待审批写工具**：`komaslate_storyboard`、`komaslate_propose`、`komaslate_propose_character`、`komaslate_propose_batch`、`komaslate_propose_edit`（重排 `reorder` / 拆镜 `split` / 单镜精修 `postfx`）、`komaslate_propose_render`、`komaslate_propose_export`（`jianying` / `fcpxml`）
  - **3 套工作流技能**：`komaslate`（导演总控 SOP）、`komaslate-pacing`（短剧/漫剧节奏体检与拆镜重排）、`komaslate-post`（FFmpeg 母版精修与双非编交付）

工程目录结构：

```text
packages/shared/   # @komaslate/shared：类型契约、24fps 帧表、服务商 Preset
dsh/               # DSH 插件入口（index.js / mcp.js / launch.mjs / cordis.patch.yml）
├── host/          # SQLite WAL、JobQueue、ApprovalService、Commands 与 FFmpeg/JianYing/FCPXML 引擎
├── ui/            # React 工作台（项目库 / 审片台 / 制作面板 / 交付中心）
├── skills/        # 3 套自动注册捆绑 Skill（komaslate / komaslate-pacing / komaslate-post）
└── assets/        # 内置演示帧与本地模拟素材
```

详细架构边界与界面规范见 [AGENTS.md](AGENTS.md)、[DESIGN.md](DESIGN.md) 与 [工作台使用说明](docs/dsh/README.md)

## 快速开始

环境要求：Node.js `>= 22`、`pnpm`、DSH `0.3.0-alpha.1`、系统已安装 `ffmpeg` 与 `ffprobe`

```bash
pnpm install --frozen-lockfile
pnpm build
pnpm studio
```

- `pnpm start` / `pnpm studio`：构建就绪后启动独立工作台（默认 `http://127.0.0.1:14318`，支持 `--no-open`）
- `pnpm dev`：全仓重新构建 `@komaslate/shared`、Host 与 UI 后启动工作台
- **零成本本地体验**：四项能力默认开启各自独立的 `dryRun` 模拟模式（无需 API Key 即可跑通剧本规划、本地模拟生成、24fps 审片、PostFX 精修、9:16 合成与剪映/FCPXML 导出）
- **常用环境变量**：`DATA_DIR`（默认 `data`）、`KOMASLATE_PORT`（默认 `14318`）、`KOMASLATE_DSH_HOME`（默认 `DATA_DIR/dsh-home`）
- **常用快捷键**：`Cmd/Ctrl+K` 命令面板、`Space` / `J` / `K` / `L` 播控、`←` / `→` 逐帧步进（焦点处于输入框或对话框时自动让步）

开发与回归校验：

```bash
pnpm typecheck     # 构建 @komaslate/shared 并执行全仓 TypeScript 校验
pnpm test          # 运行 3 套回归测试（host / media / ui 共 20 项用例）
```

## 路线图

- [x] DeepSeek Harness (`DSH`) 单宿主原生融合与独立 Profile（`DATA_DIR/dsh-home`）隔离
- [x] 24fps `台本 / 分镜 / 剪辑` 三视图审片台与深浅双色工作台主题
- [x] 锁镜保护、A/B 候选首帧拉杆对比与非破坏性 `versions` 版本回退
- [x] FFmpeg 后期精修与母版合成（单镜变速调色 / 拆镜 / `xfade` 转场 / `-16 LUFS` 响度均衡 / `9:16` 模糊背景重构）
- [x] 剪映专业版多轨草稿（`draft_content.json`）与标准 **FCPXML v1.9** 双非编 ZIP 导出
- [x] 12 工具进程内 MCP + 3 套捆绑 Skill（`komaslate` / `komaslate-pacing` / `komaslate-post`）与人工审批卡片
- [x] 主流模型 BYOK 预设及四能力 `dryRun` 严格隔离
- [ ] OpenTimelineIO（`.otio`）交换格式与多机位并行候选矩阵试片

## 🙏 致谢

- [Linux.do](https://linux.do/) — 高质量技术社区，感谢佬友们的公益站与热心支持 ❤️

## License

MIT
