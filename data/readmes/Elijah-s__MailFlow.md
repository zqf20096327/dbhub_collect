<div align="center">

# MailFlow

**为团队协作而生的开源 AI 邮件工作台**

将多邮箱实时收发、主动写信、全链路 AI 辅助、扁平化数据大屏、质检复核与 35 项细粒度权限整合为一套可私有化部署的一体化协作系统。

[![Release](https://img.shields.io/badge/Release-v2.0.0-2563EB?style=flat-square)](https://github.com/Elijah-s/MailFlow/releases/tag/v2.0.0)
[![License: MIT](https://img.shields.io/badge/License-MIT-10B981?style=flat-square)](./LICENSE)
[![React 19](https://img.shields.io/badge/React-19-61DAFB?style=flat-square&logo=react&logoColor=111827)](https://react.dev)
[![TypeScript 5](https://img.shields.io/badge/TypeScript-5-3178C6?style=flat-square&logo=typescript&logoColor=white)](https://www.typescriptlang.org)
[![Node.js 22](https://img.shields.io/badge/Node.js-22_LTS-339933?style=flat-square&logo=node.js&logoColor=white)](https://nodejs.org)
[![PostgreSQL 15+](https://img.shields.io/badge/PostgreSQL-15%2B-4169E1?style=flat-square&logo=postgresql&logoColor=white)](https://www.postgresql.org)
[![Docker Compose](https://img.shields.io/badge/Docker-Compose-2496ED?style=flat-square&logo=docker&logoColor=white)](https://www.docker.com)

**简体中文** · [English](./README.en.md) · [更新日志](./CHANGELOG.md)

[核心亮点](#highlights) · [界面预览](#screenshots) · [5 分钟快速部署](#quick-start) · [可选扩展与拆分](#extensions) · [系统架构](#architecture) · [v1 → v2 升级](#upgrade) · [常见问题](#faq)

<br />

<img src="docs/screenshots/mail-detail.png" alt="MailFlow v2.0.0 邮件与工单协作工作台" width="100%" />

<sub>MailFlow v2.0.0 邮件工作台：多邮箱统一收件、中英逐段对照翻译、AI 线程摘要与工单流转同屏协作（纯模拟数据示例）</sub>

</div>

---

<a id="highlights"></a>

## 为什么选择 MailFlow？

当客服、技术支持或运营团队共同维护多个公开邮箱时，传统邮件客户端很快会陷入混乱：**谁接了哪封信不清楚、跨语种回复费时易错、反复重复发送、服务质量与响应时效无从量化，账号权限也只能“全给或全不给”**。

**MailFlow v2.0.0** 从团队真实协作流出发，把「收发邮件、AI 提效、工单流转、数据分析、回复质检、权限治理」收纳进一个轻量、自托管的现代工作台——单容器开箱即用，也能按需接入外置知识库、群机器人通知与进程拆分部署。

### 核心能力一览

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>📬 多邮箱统一收发 &amp; 主动写信</h3>
      <p>把分散在各业务线的共享邮箱收进同一工作台，实时同步、不漏单、不重发。</p>
      <ul>
        <li><strong>实时收件与增量回填</strong>：支持多账户 IMAP / SMTP、IMAP IDLE 实时推送与邮箱软移除 / 恢复，历史工单与审计不断链。</li>
        <li><strong>完整发信链路</strong>：支持主动写信、富文本回复、无损内联图转发与附件发送，内置<strong>发信幂等账本</strong>杜绝重复投递。</li>
        <li><strong>持久化媒体与工单流转</strong>：邮件内联图片外置存储并经鉴权代理访问，重启容器不丢失；来信自动建单，内置 13 项通用默认分类、发件人备注、同发件人历史会话与 <code>pg_trgm</code> 跨账户全文检索。</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>✨ 全链路 AI 辅助引擎</h3>
      <p>不是简单套一个聊天框，而是把 AI 嵌入看信、翻译、写信、降噪与查数据的每一步。</p>
      <ul>
        <li><strong>无阻塞翻译与摘要</strong>：异步翻译队列按邮件缓存（默认 45 天 TTL），长对话自动预生成历史线程摘要。</li>
        <li><strong>双语流式智能润色</strong>：在回复与主动写信中直接流式润色并给出中英对照审阅（后端同时提供标准接口 <code>/api/polish</code>），编辑器侧边可一键引用回复 FAQ。</li>
        <li><strong>降噪、对话与多模型容灾</strong>：AI 垃圾过滤（含规则兜底与失败退避）、内置工单与统计工具调用的 AI 对话助手；按功能独立配置模型与自动故障转移（Fallback），全程记录 Token 用量与成本。</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>📊 扁平化数据大屏 &amp; 质检闭环</h3>
      <p>从“收了多少信”到“回复质量怎么样”，让团队运营指标一眼可见、有据可查。</p>
      <ul>
        <li><strong>全新扁平化数据看板</strong>：支持周期对比趋势、问题分类排行、24 小时来信高峰、会话覆盖率与完成率漏斗、工单处理时效及成员工作量统计。</li>
        <li><strong>周报分析与脱敏分享</strong>：支持自定义 Prompt 生成 AI 周报、生成日志自动脱敏的分享链接、历史快照对比与 CSV / Excel 导出。</li>
        <li><strong>回复审计与质检中心</strong>：支持随机抽样、按分类或手工批量入队，质检员在质检池接单、双语对照复核原信与客服回复，并沉淀质检统计与复核导出。</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>🔐 35 项细粒度权限 &amp; 生产级安全</h3>
      <p>面向团队分工设计的权限模型与默认收敛的安全基线，开箱即可安心自托管。</p>
      <ul>
        <li><strong>35 项原子权限模型</strong>：内置「客服 / 支持 / 运营」3 个系统组，支持自定义子组、附加组与个人权限覆写，并提供有效权限反查与审计日志。</li>
        <li><strong>纯本地认证与安全基线</strong>：本地账号密码 + JWT 登录，首次空库启动按 <code>BOOTSTRAP_ADMIN_*</code> 自动引导初始超管；邮箱凭据 AES-256-GCM 加密落盘，内置出站 SSRF 防护、头像沙箱 CSP 与生产 Fail-Closed 校验。</li>
        <li><strong>弹性部署形态</strong>：默认单容器（<code>PROCESS_ROLE=all</code>）开箱运行，业务增长后可按 <code>web</code> / <code>worker</code> 进程角色水平拆分。</li>
      </ul>
    </td>
  </tr>
</table>

> [!TIP]
> **零负担可选扩展体系（默认全部关闭）**：MailFlow 核心部署不绑定任何外部扩展服务。需要时可在 `server/.env` 按需开启 **外置知识库问答 / 文档管理 & AI 回复建议**（兼容自托管 WeKnora）、**通用群机器人 HTTPS Webhook 通知**（支持可选 HMAC-SHA256 签名与域名白名单）或 **第三方争议查询**，同时内置外部 API Key 管理与系统公告调度。

---

<a id="screenshots"></a>

## 界面预览

> 以下全部截图均基于 MailFlow v2.0.0 真实界面与纯公开模拟数据生成，不含任何真实邮箱、用户或企业信息。

### 1. 扁平化数据总览与质检中心

全新设计的编辑部风格数据大屏让来信波动、分类占比、会话完成漏斗一目了然；质检工作台将任务筛选、线程摘要、原信与译文双栏对照和质检结论整合在同一视野。

<table>
  <tr>
    <td width="50%" align="center" valign="top">
      <img src="docs/screenshots/dashboard-overview.png" alt="扁平化数据总览大屏" width="100%" />
      <br />
      <strong>扁平化数据总览</strong>
      <br />
      <sub>支持周期对比曲线、问题分类 Top 排行、会话完成率漏斗与处理时效分布</sub>
    </td>
    <td width="50%" align="center" valign="top">
      <img src="docs/screenshots/quality-review.png" alt="质检中心工作台" width="100%" />
      <br />
      <strong>质检中心工作台</strong>
      <br />
      <sub>顶部核心质检指标、任务池筛选、AI 线程摘要与双语对照复核一站完成</sub>
    </td>
  </tr>
</table>

### 2. 主动写信与双语流式智能润色

支持从任意已启用业务邮箱主动发起外发邮件，写好中文草稿即可一键触发多语种 AI 润色，并在右侧同步生成中文对照，方便发出前快速核对语气与细节。

<table>
  <tr>
    <td width="50%" align="center" valign="top">
      <img src="docs/screenshots/compose-workspace.png" alt="主动写信工作台" width="100%" />
      <br />
      <strong>主动写信工作台</strong>
      <br />
      <sub>多发件邮箱切换、收件人 / 抄送 / 密送标签、富文本插图附件与润色语种选择</sub>
    </td>
    <td width="50%" align="center" valign="top">
      <img src="docs/screenshots/smart-polish.png" alt="AI 双语流式智能润色" width="100%" />
      <br />
      <strong>双语流式智能润色</strong>
      <br />
      <sub>左侧草稿、中间目标语种润色结果、右侧中文审核对照，一键应用即可发送</sub>
    </td>
  </tr>
</table>

### 3. 35 项细粒度权限中心与 AI 控制中心

围绕真实团队岗位拆分权限组与组长额外权限，并可为翻译、润色、摘要、垃圾过滤等每一项 AI 能力独立分配主用与备用服务商实现故障自动切换。

<table>
  <tr>
    <td width="50%" align="center" valign="top">
      <img src="docs/screenshots/permission-center.png" alt="细粒度权限中心" width="100%" />
      <br />
      <strong>细粒度权限中心</strong>
      <br />
      <sub>35 项原子权限可视化配置、自动补齐依赖权限，支持组员 / 组长分级与变更审计</sub>
    </td>
    <td width="50%" align="center" valign="top">
      <img src="docs/screenshots/ai-config.png" alt="AI 控制中心" width="100%" />
      <br />
      <strong>AI 控制中心</strong>
      <br />
      <sub>按功能路由主用 / 备用模型实现自动 Fallback（此示例已开启知识库与 AI 建议回复扩展，默认部署下对应行自动隐藏）</sub>
    </td>
  </tr>
</table>

---

<a id="quick-start"></a>

## 5 分钟快速部署（Docker Compose）

**前置要求**：已安装 Docker 与 Docker Compose。

### 第 1 步：准备配置文件

```bash
git clone https://github.com/Elijah-s/MailFlow.git
cd MailFlow
cp server/.env.example server/.env
```

编辑 `server/.env`，至少填写以下 **5 项必填配置**：

| 变量名 | 说明与要求 | 示例 |
|---|---|---|
| `DB_PASSWORD` | PostgreSQL 数据库强密码 | `your_strong_db_password` |
| `JWT_SECRET` | JWT 签名密钥，至少 32 位随机字符 | `replace_with_32+_random_chars` |
| `MAIL_ENCRYPTION_KEY` | 邮箱凭据加密密钥（AES-256-GCM，**64 位十六进制**） | 可用下方命令生成 |
| `BOOTSTRAP_ADMIN_USERNAME` | 空库首次启动时自动创建的初始超管用户名 | `admin` |
| `BOOTSTRAP_ADMIN_PASSWORD` | 初始超管密码（至少 6 位） | `your_admin_password` |

```bash
# 一键生成 64 位十六进制 MAIL_ENCRYPTION_KEY
node -e "console.log(require('crypto').randomBytes(32).toString('hex'))"
```

### 第 2 步：构建并启动服务

```bash
docker compose --env-file server/.env up -d --build
```

启动完成后即可访问：

- **Web 控制台**：[http://localhost:8080](http://localhost:8080)（可通过 `APP_PORT` 自定义端口）
- **健康检查**：[http://localhost:8080/api/health](http://localhost:8080/api/health)
- **就绪探针**：[http://localhost:8080/api/ready](http://localhost:8080/api/ready)

> [!NOTE]
> 容器默认开启 `AUTO_MIGRATE=true`：连接**空的 PostgreSQL 15+ 数据库**启动时，会自动幂等执行 v2 基准建表迁移、初始化默认分类与内置权限组，并按 `BOOTSTRAP_ADMIN_*` 创建拥有全部 35 项权限的初始超级管理员。若数据库连接或关键配置异常，启动脚本会直接 Fail-Fast 报错退出，方便通过 `docker compose logs app` 立即定位。

### 日常运维常用命令

```bash
# 备份 PostgreSQL 数据库（输出至 ./backups/ 并自动 gzip 压缩）
./scripts/backup-db.sh

# 修改 server/.env 后重新创建应用容器使新环境变量生效
docker compose --env-file server/.env up -d --force-recreate app

# 停止服务（保留数据库卷与本地持久化目录）
docker compose --env-file server/.env down

# 停止服务并清空数据库卷（谨慎操作）
docker compose --env-file server/.env down -v
```

---

<a id="extensions"></a>

## 可选扩展与进程拆分部署

### 可选扩展开关表（默认全部关闭）

未开启时，对应后端接口直接返回 `404`、前端菜单与配置项自动隐藏；当 `AI_REPLY_SUGGESTIONS_ENABLED=false` 时，即使开启知识库也不会挂载建议回复路由。修改 `server/.env` 后，请执行 `docker compose --env-file server/.env up -d --force-recreate app` 使新配置生效。

| 扩展能力 | 关键环境变量 | 说明与行为边界 |
|---|---|---|
| **外置知识库问答 & 文档管理** | `KNOWLEDGE_ENABLED=true`<br/>`KNOWLEDGE_WEKNORA_BASE_URL=http://weknora:8080`<br/>`KNOWLEDGE_WEKNORA_API_KEY=...`（或 `KNOWLEDGE_WEKNORA_API_KEY_FILE`）<br/>`KNOWLEDGE_WEKNORA_WRITE_API_KEY=...`（或 `*_FILE`） | 对接自托管 WeKnora 等知识库服务，支持按邮箱范围授权问答与文档入库。支持直接环境变量或只读密钥文件挂载（`*_FILE` 优先）。**仅使用知识库问答时可省略 `KNOWLEDGE_WEKNORA_WRITE_API_KEY`；启用文档写入 / 发布功能时必填。** |
| **AI 回复建议** | `AI_REPLY_SUGGESTIONS_ENABLED=true` | 依赖 `KNOWLEDGE_ENABLED=true`，在邮件详情中结合外置知识库自动生成有依据的回复建议。 |
| **通用群机器人 Webhook 通知** | `BOT_NOTIFICATION_ENABLED=true`<br/>`BOT_WEBHOOK_ALLOWED_HOSTS=hooks.example.com,*.example.org` | 支持标准 HTTPS Webhook、域名白名单与内置 SSRF 防护，并支持**可选 HMAC-SHA256 签名**：新建机器人时留空签名密钥即以无签名模式发送；编辑已保存密钥的机器人时留空会沿用原密钥，勾选「清除签名密钥」可切回无签名模式。 |
| **第三方争议退款查询** | `DISPUTE_API_URL=https://...`<br/>`DISPUTE_API_KEY=...` | 未配置时自动静默跳过；支持在 `server/.env` 中按邮箱账户 `externalCode` 覆盖为 `DISPUTE_API_URL_<CODE>` / `DISPUTE_API_KEY_<CODE>`（由 `docker-compose.yml` 自动加载 `server/.env` 传入容器）。 |

### 进程角色拆分部署（`PROCESS_ROLE`）

MailFlow 默认在单容器内以 `PROCESS_ROLE=all` 运行 HTTP 服务、IMAP 同步与后台 AI 队列；在多实例或高负载场景下，可将 `PROCESS_ROLE` 拆分为 `web`（仅处理 HTTP/WebSocket 请求）与 `worker`（负责数据库迁移、IMAP IDLE 实时同步与异步任务队列）。

> [!IMPORTANT]
> **拆分部署首次初始化空库顺序**：请先启动已配置好 `BOOTSTRAP_ADMIN_*` 的 `worker`（或 `all`）完成 v2 基准迁移、初始超级管理员与默认问题分类初始化后，再启动 `web` 实例。单独运行 `npm run migrate --prefix server -- --apply` 仅执行建表迁移，不会自动创建初始超管与默认分类。

---

<a id="architecture"></a>

## 系统架构与技术栈

| 层级 | 技术选型 |
|---|---|
| **前端** | React 19 + TypeScript 5 + Vite 7 + TipTap + Recharts |
| **后端** | Node.js 22 LTS + Express + Sequelize |
| **数据库** | PostgreSQL 15+（启用 `pg_trgm` 扩展） |
| **反向代理** | Nginx（静态资源托管、API / WebSocket 代理与内联媒体鉴权透传） |
| **容器与持久化** | Docker Compose（Node 22 Alpine 多阶段构建）+ `postgres_data` / `./server/uploads` / `./server/runtime-config` |

```mermaid
flowchart LR
    subgraph Entry["接入层"]
        User["用户浏览器"]
        Nginx["Nginx 反向代理<br/>静态资源 · API/WS · 媒体鉴权"]
        Frontend["前端应用<br/>React 19 + Vite 7"]
    end

    subgraph Core["后端核心服务 · Node.js 22 (all / web + worker)"]
        Auth["本地认证与<br/>35 项细粒度权限"]
        MailSync["IMAP IDLE / SMTP 同步<br/>主动写信与幂等发信账本"]
        Tickets["工单流转与<br/>内联媒体外置存储"]
        AI["AI 能力层<br/>翻译 · 润色 · 摘要 · 过滤 · 对话"]
        Analytics["扁平化数据大屏<br/>AI 周报与质检中心"]
    end

    subgraph Ext["可选扩展 · 默认关闭"]
        OptExt["外置知识库 / AI 回复建议<br/>群机器人 Webhook / 争议查询"]
    end

    subgraph Infra["数据与外部依赖"]
        DB[("PostgreSQL 15+<br/>pg_trgm")]
        Uploads[("持久化目录<br/>uploads & runtime-config")]
        MailSrv["IMAP / SMTP 服务器"]
    end

    User --> Nginx
    Nginx --> Frontend
    Nginx --> Core
    Core --> Ext
    Core --> DB
    Ext --> DB
    Tickets --> Uploads
    MailSync <--> MailSrv
```

<details>
<summary>展开查看核心业务流转图（收信 → AI 辅助 → 幂等发信 → 质检统计）</summary>

```mermaid
flowchart TD
    A["用户登录（本地账号 + JWT）"] --> B["解析 35 项有效权限与可见邮箱"]
    B --> C["进入工作台 / 邮件列表 / 主动写信"]
    K["IMAP IDLE 实时推送 / 定时同步"] --> L["拉取邮件、外置内联图片并自动建单"] --> C
    C --> D["查看邮件详情与同发件人历史会话"]
    D --> E["更新分类、状态、发件人备注与指派"]
    D --> F["触发异步翻译 / 线程摘要 / FAQ 参考"] --> G["缓存 AI 结果并统计 Token 成本"]
    D --> H["编辑富文本回复 / 双语流式润色 / 无损转发"]
    H --> I["经发信幂等账本通过 SMTP 投递"]
    I --> J["更新工单状态并写入回复审计"]
    J --> M["进入质检候选池（抽样 / 分类 / 手工入队）"]
    M --> N["质检员接单复核并记录结论"]
    N --> O["输出质检统计、工作量周报与脱敏分享快照"]
```

</details>

---

<a id="upgrade"></a>

## 从 v1.x 升级至 v2.0.0

> [!IMPORTANT]
> - **全新部署（推荐）**：v2.0.0 将历史碎片迁移收敛为两份干净、幂等的 PostgreSQL 基准迁移（`20261228000000-v2-core-schema.js` 与 `20261228000100-v2-optional-extensions-schema.js`）。直接连接**空的 PostgreSQL 15+ 数据库**启动，即可由 `AUTO_MIGRATE=true` 全自动完成初始化。
> - **已有 v1.x 实例**：v2.0.0 **不提供 v1.x → v2.0.0 的自动原地数据库结构升级迁移**（旧库表结构与旧 3 角色体系无法直接套用 v2 基准建表脚本）。请先使用 `./scripts/backup-db.sh` 或 `pg_dump` 完整备份旧库，使用全新 PostgreSQL 数据库部署 v2.0.0，再重新配置或按需手工迁移业务数据后切换流量。

**v2.0.0 关键变更速览**（完整清单见 [CHANGELOG.md](./CHANGELOG.md)）：
- **运行栈升级**：后端与镜像升级至 **Node.js 22 LTS**，前端构建升级至 **Vite 7**。
- **权限体系重构**：由旧版 3 角色升级为 **35 项原子权限 + 3 个内置组 + 附加组与个人覆写**。
- **旧版自动回复 v3 下线**：移除旧版自动回复 v3 规则引擎与控制台，改由「双语智能润色 + 回复 FAQ」或可选扩展「外置知识库 + AI 回复建议」承接。
- **持久化挂载补齐**：`docker-compose.yml` 新增 `./server/runtime-config:/app/server/runtime-config`，与 `./server/uploads` 及 `postgres_data` 共同保障重启无数据丢失。

---

## 本地开发

需本机安装 **Node.js 22+** 与可访问的 **PostgreSQL 15+**。

```bash
# 1. 安装根目录、后端与前端依赖
npm ci
npm ci --prefix server
npm ci --prefix client

# 2. 准备本地环境变量（DB_HOST 默认保持 localhost）
cp server/.env.example server/.env

# 3. 启动临时开发用 PostgreSQL 15 容器
docker run -d --name mailflow-dev-postgres \
  -e POSTGRES_DB=mailflow \
  -e POSTGRES_USER=mailflow \
  -e POSTGRES_PASSWORD=change_me_use_a_strong_database_password \
  -p 5432:5432 postgres:15-alpine

# 4. 执行 v2 基准数据库迁移
npm run migrate --prefix server -- --apply

# 5. 同时启动前端与后端开发服务
npm run dev
```

| 服务 | 本地地址 | 常用校验命令 |
|---|---|---|
| 前端（Vite 7） | `http://localhost:5173` | `npm run build` / `npm run lint` |
| 后端（Express） | `http://localhost:3001` | `npm test` |

---

<a id="faq"></a>

## 常见问题

<details>
<summary><strong>1. 执行 docker compose 启动后，应用容器立即退出怎么办？</strong></summary>

v2 默认开启 `AUTO_MIGRATE=true` 且采用 Fail-Fast 策略。请执行 `docker compose logs app` 查看具体报错，重点检查 `server/.env` 中的 `DB_PASSWORD`、`JWT_SECRET`（至少 32 位字符）和 `MAIL_ENCRYPTION_KEY`（64 位十六进制字符串）是否按模板要求正确填写。

</details>

<details>
<summary><strong>2. 首次全新部署后，用什么账号登录管理员？</strong></summary>

应用代码不内置硬编码默认密码。当 `Users` 表为空且同时配置了 `BOOTSTRAP_ADMIN_USERNAME`（模板默认示例值为 `admin`）与 `BOOTSTRAP_ADMIN_PASSWORD`（至少 6 位）时，在 `PROCESS_ROLE=all` 或 `worker` 模式下启动会自动创建拥有全部 35 项权限的初始超级管理员。若表中已有用户，bootstrap 不会重复覆盖。

</details>

<details>
<summary><strong>3. 为什么界面上看不到「知识库」或「机器人通知」菜单？</strong></summary>

这两个模块属于 v2 可选扩展，默认关闭。请在 `server/.env` 中将 `KNOWLEDGE_ENABLED=true` 或 `BOT_NOTIFICATION_ENABLED=true` 开启，并执行：

```bash
docker compose --env-file server/.env up -d --force-recreate app
```

重建应用容器后，新环境变量才会生效并显示对应菜单。

</details>

<details>
<summary><strong>4. 容器重启或升级镜像后，邮件内联图片和运行时配置会丢失吗？</strong></summary>

不会。默认 `docker-compose.yml` 已持久化 `postgres_data` 数据库卷、`./server/uploads`（含头像与邮件内联图片 `mail-inline`）以及 `./server/runtime-config` 运行时配置目录。

</details>

---

## License

基于 [MIT License](./LICENSE) 开源。

---

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=Elijah-s/MailFlow&type=Date)](https://www.star-history.com/#Elijah-s/MailFlow&Date)
