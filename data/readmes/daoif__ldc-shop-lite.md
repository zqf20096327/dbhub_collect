<div align="center">

# LDC Shop Lite

一个面向 Linux DO 生态的轻量级社区店铺，
专注“低资源占用 + 完整交易闭环”。

![Runtime](https://img.shields.io/badge/Runtime-Cloudflare%20Workers-f38020?logo=cloudflare&logoColor=white)
![Database](https://img.shields.io/badge/Database-D1-4f46e5)
![Backend](https://img.shields.io/badge/Backend-Hono-0ea5e9)
![Frontend](https://img.shields.io/badge/Frontend-Vue%203-42b883)
![License](https://img.shields.io/badge/License-MIT-10b981)

</div>

---
## 特别注意!

当前为早期测试版本,请在正式上线前,自行测试流程的连通性.

## ✨ 项目定位

`ldc-shop-lite` 是一个运行在 `Cloudflare Workers + D1` 的轻量化店铺系统，保留完整业务闭环：

> 浏览商品 → 创建订单 → 跳转支付 → notify 回调 → 自动发货 → 查询订单

目标不是做“大而全商城”，而是做**稳定、可部署、可维护**的小型闭环系统。

在保证基础店铺能力的前提下，优先确保项目在 Cloudflare 免费套餐下稳定运行。

---

## 📚 目录

- [核心能力](#-核心能力)
- [技术栈](#-技术栈)
- [版本与升级](#-版本与升级)
- [快速开始本地开发](#-快速开始本地开发)
- [部署到 Cloudflare](#-部署到-cloudflare)
- [关键配置项](#-关键配置项)
- [常用命令](#-常用命令)
- [项目结构](#-项目结构)
- [文档入口](#-文档入口)
- [Issue 与贡献规范](#-issue-与贡献规范)
- [术语对齐](#-术语对齐)
- [变更记录](#-变更记录)
- [致谢](#-致谢)
- [支持与贡献](#-支持与贡献)
- [开源协议](#-开源协议)

---

## ✅ 核心能力

- Linux DO 登录（`connect.linux.do`）
- Credit 支付（`credit.linux.do`）
- 下单锁库存 + 超时释放
- 支付回调验签 + 金额校验 + 幂等处理
- 自动发货 + 用户订单查询
- 单管理员后台（商品、卡密、订单、通知中心、站点设置）
- 管理员通知 outbox（Telegram / Webhook）

---

## 🧱 技术栈

- **Runtime**: Cloudflare Workers
- **Web Framework**: Hono
- **Database**: Cloudflare D1 (SQLite)
- **Frontend**: Vue 3 + Vue Router + Vite
- **Language**: TypeScript

---

## 🏷️ 版本与升级

- 当前版本：`v0.1.0`（来源：`package.json`）
- 版本规范：采用 `SemVer`（`MAJOR.MINOR.PATCH`）
- 管理员更新提醒：管理员访问首页或后台时，系统会每 24 小时检查一次 GitHub 最新版本并显示升级横幅

发布流程与版本升级标准见：

👉 **[发布流程（开发者）](docs/public/RELEASE_PROCESS.md)**

---

## 🚀 快速开始（本地开发）

### 1) 环境准备

- Node.js 20+
- npm 10+
- Wrangler（随项目依赖安装）

### 2) 安装依赖与本地变量

```bash
npm ci
copy .dev.vars.example .dev.vars
```

### 3) 初始化本地数据库并启动

```bash
npm run db:local
npm run dev
```

默认访问：`http://127.0.0.1:8787`

### 4) 本地联调（无 OAuth 条件时）

在 `.dev.vars` 开启：

```text
DEV_MOCK_AUTH=true
DEV_MOCK_PAY=true
```

然后访问：`/dev/login?next=/`，输入测试用户名即可登录。

---

## ☁️ 部署到 Cloudflare

建议直接按该部署文档执行：

👉 **[Cloudflare 部署指南](docs/public/DEPLOY_CLOUDFLARE.md)**

一次性部署成功的关键点：

1. Cloudflare Git 构建命令：
   - `Build command`: `npm ci`
   - `Deploy command`: `npm run deploy`
2. 绑定 D1 变量名必须是 `DB`
3. 首次必须按顺序执行迁移：`0001 -> 0002 -> 0003 -> 0004`
4. Connect/Credit 回调地址必须和 `APP_URL` 对齐

---

## 🔐 关键配置项

### 必填

- `APP_URL`
- `AUTH_SECRET`
- `OAUTH_CLIENT_ID`
- `OAUTH_CLIENT_SECRET`
- `MERCHANT_ID`
- `MERCHANT_KEY`
- `ADMIN_USERNAME`

### 常用可选

- `SITE_NAME`（站点名称，默认 `LDC-shop-lite`）
- `SITE_THEME`（站点主题，默认 `mist-blue`）
- `UPDATE_CHECK_REPO`（版本更新检查仓库，默认 `daoif/ldc-shop-lite`）
- `NAV_BROTHER_LINKS`（兄弟站点链接）
- `HOME_ANNOUNCEMENT`（首页公告）
- `ADMIN_NOTIFY_*`（通知开关、通道、阈值、重试）

完整变量说明见：`docs/public/DEPLOY_CLOUDFLARE.md`

---

## 🛠 常用命令

```bash
npm run check      # 类型检查（Worker + Vue）
npm run build      # 构建前端产物 dist-spa
npm run dev        # 本地运行（先 build，再 wrangler dev）
npm run deploy     # 部署前检查 + 构建 + wrangler deploy
npm run db:local   # 本地 D1 迁移
npm run db:remote  # 远程 D1 迁移
```

---

## 📁 项目结构

```text
.
├─ src/                   # Worker 后端
├─ frontend/              # Vue 前端
├─ migrations/            # D1 迁移脚本（0001~0004）
├─ docs/public/           # 正式文档（可对外）
├─ wrangler.toml          # Cloudflare 配置
└─ package.json           # 项目脚本与依赖
```

---

## 📖 文档入口

- 文档总览：[`docs/README.md`](docs/README.md)
- 部署指南：[`docs/public/DEPLOY_CLOUDFLARE.md`](docs/public/DEPLOY_CLOUDFLARE.md)
- 设计意图：[`docs/public/DESIGN_INTENT.md`](docs/public/DESIGN_INTENT.md)
- 登录/支付对接：[`docs/public/LINUXDO_AUTH_PAYMENT_TECH.md`](docs/public/LINUXDO_AUTH_PAYMENT_TECH.md)
- 发布流程：[`docs/public/RELEASE_PROCESS.md`](docs/public/RELEASE_PROCESS.md)
- 发布模板：[`.github/RELEASE_TEMPLATE.md`](.github/RELEASE_TEMPLATE.md)
- 变更记录：[`CHANGELOG.md`](CHANGELOG.md)
- 贡献指南：[`CONTRIBUTING.md`](CONTRIBUTING.md)
- 安全策略：[`SECURITY.md`](SECURITY.md)

---

## 🧩 Issue 与贡献规范

- Issue 模板：
  - Bug：`.github/ISSUE_TEMPLATE/bug_report.yml`
  - Feature：`.github/ISSUE_TEMPLATE/feature_request.yml`
  - Question：`.github/ISSUE_TEMPLATE/question.yml`
- PR 模板：`.github/PULL_REQUEST_TEMPLATE.md`
- 提交规范：见 `CONTRIBUTING.md`
- 安全漏洞：请按 `SECURITY.md` 私下报告

---

## 🧭 术语对齐

- **发布**：将代码提交并推送到 GitHub。
- **部署**：在 Cloudflare 完成绑定、配置、迁移并成功上线。

---

## 📝 变更记录

版本变更请查看：[`CHANGELOG.md`](CHANGELOG.md)



---
## 🔀 选型建议

LDC-shop 是功能更完整的同类开源项目。
若你主要使用 Cloudflare 免费套餐，建议优先选择本项目；
若你有更高资源配额并需要更完整能力，可优先考虑 LDC-shop。

---

## 🙏 致谢

项目在方案设计阶段参考了开源项目 [chatgptuk/ldc-shop](https://github.com/chatgptuk/ldc-shop) 的公开思路；
本仓库为独立实现与维护。

---

## 🌟 支持与贡献

如果本项目对你有帮助，欢迎给仓库点一个 **Star** ⭐。

也欢迎通过以下方式参与共建：

- 问题反馈与功能建议：提交 [Issue](https://github.com/daoif/ldc-shop-lite/issues)
- 代码改进与修复：提交 [Pull Request](https://github.com/daoif/ldc-shop-lite/pulls)

贡献前建议先阅读：[`CONTRIBUTING.md`](CONTRIBUTING.md)

安全问题披露策略见：[`SECURITY.md`](SECURITY.md)


---

## 📄 开源协议

本项目采用 [MIT License](LICENSE) 开源协议。

你可以在遵守协议的前提下自由使用、修改与分发本项目代码。

---
