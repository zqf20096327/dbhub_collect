<p align="center">
  <img src="docs/assets/brand/banner.svg" alt="Augur 观兆问事：传统文化研究与问事会诊平台" width="100%">
</p>

<p align="center">
  <strong>先算事实，再谈选择。</strong><br>
  以确定性排盘为事实底座的传统文化研究与问事会诊平台。
</p>

<p align="center">
  <a href="https://github.com/badhope/augur/actions/workflows/ci.yml"><img src="https://github.com/badhope/augur/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/badhope/augur/releases/tag/v1.2.0"><img src="https://img.shields.io/badge/version-1.2.0-c0392b" alt="version"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2c6e49" alt="license"></a>
  <img src="https://img.shields.io/badge/Nuxt-4.x-00DC82" alt="Nuxt 4">
  <img src="https://img.shields.io/badge/Agent-Mastra-111827" alt="Mastra">
  <a href="https://augur.badhope.top"><img src="https://img.shields.io/badge/online-augur.badhope.top-d8b36b" alt="online"></a>
</p>

**当前版本：** `v1.2.0` · **运行环境：** Node.js ≥ 22.5 · **在线入口：** <https://augur.badhope.top>

Augur 名字取自古罗马的「观兆者」。它把传统术数放回可核对、可讨论、可被证伪的位置：**盘面由确定性程序计算，观点由不同门派分别给出，引文逐字回到古籍原文，判断交给时间和应验簿检验。**

- **确定性排盘**：子平八字、紫微斗数、梅花易数三套本地内核；真太阳时、节气月令、四柱十神、十二宫四化、本互变三卦与大运/大限时间轴都不经过模型。
- **两师独立会诊**：每次问事由两位不同门派的先生各自按本门盘面与方法论作答，并排呈现分歧；未填生辰时只排可排之盘，缺盘席明确说明，不编造盘面。
- **12 部古籍全文可核**：约 187 万字公版古籍，支持繁简归一检索、章节阅读、逐条引文回原文定位；速查面板 `⌘K` 可直接检索全文并高亮摘录。
- **知识库与方法论文章**：13 条可回查术语词条与 7 篇方法论文章，全部经过内容门禁。
- **应验簿与三师榜**：报告中的可验证断言自动进入应验簿，到期由本人回填；榜单使用 ELO + 威尔逊下界，小样本明确标注。
- **个人数据与隐私**：出生档案、报告、追问、盘面、云端书架、章节划线笔记均以 AES-256-GCM 加密存储；个人中心可导出完整 JSON 数据包，或用确认口令注销账号并事务清理数据。
- **云端书架与笔记**：匿名书架仅存本机，登录后自动合并上云；章节页支持三色划线、写笔记、编辑与二次确认删除；`/library/notes` 跨书总览支持搜索、筛选、排序、导出 Markdown 与 1080px 摘录长图。
- **报告分享**：只读分享链接不含出生信息，支持离屏 HTML 模板 + `modern-screenshot` 生成脱敏长图；同一盘追问最多 3 次，加密保存且不进公开分享。
- **玄穹观星台 3D**：首页实时 Three.js 场景（古铜铭文浑天仪、太极日食、观星台、云海星河、PBR 贴图与环境反射、悬灯单摆/引力微粒/拖拽/星盘共鸣），按设备能力分档，低端自动进入轻量 WebGL，无 WebGL / 减少动态偏好回退实拍图。
- **AI 会诊可选**：Mastra Agent 只做第三位整理者，支持主备模型回退、超时/空返回降级、工具步数与进程内观测；不配置模型、超时或报错时全站照常本地运行。

---

## 实拍预览

| 首页 · 玄穹观星台 | 排盘 · 合盘对比 |
| --- | --- |
| ![首页](docs/assets/screenshots/home-desktop.jpg) | ![合盘对比](docs/assets/screenshots/chart-compare.jpg) |
| **典籍阅览室 · 原文阅读** | **我的笔记 · 跨书总览** |
| ![典籍阅读](docs/assets/screenshots/library-reader.jpg) | ![我的笔记](docs/assets/screenshots/notes-desktop.jpg) |

<p align="center">
  <img src="docs/assets/screenshots/home-mobile.jpg" width="300" alt="移动端首页">
  <br><sub>移动端首页 · 轻量 WebGL / 减少动态偏好回退实拍图</sub>
</p>

---

## 产品地图

| 路由 | 能力 |
| --- | --- |
| `/` | 首页：玄穹观星台 3D、今日节气/四柱/日主历法 HUD、问事入口、流程演示、三师与典籍文章入口 |
| `/divine`、`/reading/:id`、`/s/:token` | 问事、会诊报告（盘面速览 / 两师 / 引文 / 断言 / 追问 / 投票 / AI 会诊补充 / 分享长图）、脱敏只读分享 |
| `/chart` | 排盘工作台：八字、紫微、梅花、合盘对比四页签，含大运流年与紫微大限时间轴 |
| `/oracle` | 摇签小玩：16 支原创签文 + 梅花报数起卦，娱乐向、不存记录 |
| `/library`、`/library/:book/:chapter` | 典籍阅览室、分章阅读、全文检索、书架同步、三色划线与章节笔记 |
| `/library/notes` | 我的笔记：跨书总览、搜索筛选排序、编辑删除、回原文定位、Markdown 与摘录长图导出（私密 noindex） |
| `/knowledge`、`/knowledge/:slug` | 知识库：术语白话、要点、常见误读与古籍原文 |
| `/masters`、`/articles`、`/ledger` | 三师榜、方法论文章、应验簿 |
| `/me`、`/login`、`/admin` | 个人中心（档案/记录/导出/注销）、邮箱登录注册、运营后台 |
| `/about`、`/robots.txt`、`/sitemap.xml` | 平台定位与边界、抓取规则、动态站点地图 |

---

## 技术架构

```text
apps/web          Nuxt 4（Vue 3 + Nitro）+ TypeScript：SSR 页面、/api、Better Auth、语料阅读
apps/agent        Mastra + Hono 独立 AI 会诊服务（可选）：主备模型回退、Workflow、观测、离线评测
packages/core     确定性内核：八字 / 紫微 / 梅花 / 历法 / 安全网关 / 古籍检索 / 两师读象
packages/shared   Zod 共享契约、领域常量与 13 条知识库词条
packages/db       Drizzle ORM + better-sqlite3：schema、幂等 DDL 与管理员脚本
scripts           check-boundaries.mjs / check-content.mjs / smoke.mjs
docs              PLATFORM.md / PRODUCT-AUDIT.md / QUALITY-AUDIT.md / ECOSYSTEM-AUDIT.md / assets
```

**关键边界**：排盘、卦象、历法、安全判断与古籍检索都在 `@augur/core`，模型不能改盘或编引文；问事创建、Agent HTTP 入口与 Mastra 工作流三处都先过 `checkSafety` / `isBlocking`；敏感数据在服务端以 AES-256-GCM 加密后入库；前端不直接引用数据库、文件系统、服务端 utils 或 Agent 包。

---

## 快速开始

环境要求：**Node.js ≥ 22.5**、npm ≥ 10。

```bash
# 1. 安装依赖
npm install --legacy-peer-deps

# 2. 配置环境变量（至少修改 BETTER_AUTH_SECRET、AUGUR_ENCRYPTION_KEY）
cp .env.example .env

# 3. 启动 Web（默认 http://127.0.0.1:3000）
npm run dev

# 4. 可选：启动 AI 会诊模块（默认 http://127.0.0.1:3100；不配模型也能启动）
npm run dev:agent
```

生产构建与启动：

```bash
npm run build          # 构建 apps/web 与 apps/agent
npm run start          # 启动 Web（apps/web/.output）
node apps/agent/dist/server.mjs   # 可选：启动 Agent
```

首次启动自动创建 SQLite（WAL 模式、外键开启）并写入 7 篇原创文章。环境变量完整说明见 [`.env.example`](./.env.example)；数据库、部署、SEO 与隐私设计见 [`docs/PLATFORM.md`](./docs/PLATFORM.md)。

---

## 质量与验证

```bash
npm run check        # typecheck + 边界门禁 + 353 条单测 + 内容门禁 + Web/Agent 构建
npm run eval -w @augur/agent   # Agent harness 离线评测 7 例
npm run smoke        # 部署后冒烟（默认 http://127.0.0.1:3000）
```

- 单测：**353 条**（core 221 / web 106 / agent 26），CI 必需检查 `Type check & build`。
- 边界门禁：客户端越权、机器人/IM 渠道回流、硬编码密钥、安全网关位置、版本号与文档版本一致性。
- 内容门禁：每篇文章汉字数、二级标题、引用、边界表达与禁用词检查。
- 体验层：全字库霞鹜文楷（34,715 字形）、`motion-v` 弹簧动效、`vue-sonner` 轻提示队列、`@number-flow/vue` 数字滚动、原生 View Transitions 页面过渡；`@vueuse/core` 接管组件事件与防抖。
- 生态审计：图标、站点地图、缓存、API 校验、组件交互、长图导出已改用成熟开源实现，逐模块替换/保留矩阵见 [`docs/ECOSYSTEM-AUDIT.md`](./docs/ECOSYSTEM-AUDIT.md)。
- 发布验收：桌面 26 页 + 移动 12 页巡检、13 页可访问性扫描、17 项真实点击交互、线上冒烟与实拍复验；详细记录见 [`docs/QUALITY-AUDIT.md`](./docs/QUALITY-AUDIT.md)。

---

## 文档与边界

- [docs/PLATFORM.md](./docs/PLATFORM.md) — 架构、页面、数据、安全、缓存、SEO 与部署
- [docs/PRODUCT-AUDIT.md](./docs/PRODUCT-AUDIT.md) — 最终产品能力矩阵、边界与收尾结论
- [docs/QUALITY-AUDIT.md](./docs/QUALITY-AUDIT.md) — v0.16.0 全仓审计、v1.0.0 收尾复验与 v1.1.0 生态替换复验
- [docs/ECOSYSTEM-AUDIT.md](./docs/ECOSYSTEM-AUDIT.md) — v1.1.0 全模块生态替换审计、v1.2.0 体验层升级与保留矩阵
- [CHANGELOG.md](./CHANGELOG.md) — 完整版本沿革

Augur 不承诺「必应验」「100% 准确」，不提供医疗诊断、法律意见或投资建议；涉及自伤 / 他伤的问题直接阻断并给出求助渠道。所有术数内容仅供传统文化研究、阅读与个人反思，不能预测未来，也不能替代你基于现实信息的判断。

MIT License © 2026 Augur