# 健身教练工作台 · Fitness Coach Workbench

> **一句话简介**：一个开箱即用、数据私有、自带知识库的个人健身教练全栈工作台——帮教练管会员、排课、记训练、算饮食，还能把《解剖列车》这类专业书导入成可检索、可引用、可进化的知识库。

<p align="center">
  <img src="https://img.shields.io/badge/node-%3E%3D20-brightgreen" alt="Node >= 20">
  <img src="https://img.shields.io/badge/react-19-61dafb" alt="React 19">
  <img src="https://img.shields.io/badge/express-5-000000" alt="Express 5">
  <img src="https://img.shields.io/badge/sqlite-WAL-003b57" alt="SQLite WAL">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT License">
</p>

---

## 项目背景与解决的核心问题

私人健身教练的日常被大量「非训练」工作占据：会员档案散落在微信聊天和纸质登记表里、训练计划靠记忆、饮食建议凭感觉、专业的运动科学知识（解剖、康复、营养）翻书找不着。市面上的 SaaS 平台要么按月收费、要么把数据锁在云端。

**健身教练工作台**从一位教练的真实工作流出发，解决四个核心问题：

1. **数据散落、易丢失** —— 一切数据落本地 SQLite 单文件，换电脑拷一个文件就是完整备份，不依赖任何云服务，数据完全私有。
2. **建档枯燥、易出错** —— 微信截图、体测单、纸质登记表照片，直接拖进去或 `Ctrl+V` 粘贴，本机 OCR 自动识别成可核对的建议字段，教练勾选确认即可。
3. **专业知识用不起来** —— 把专业书籍导入后自动切章、归类、打标，会员档案与书里内容重合时，自动挑出可用段落并附出处，形成「越长越聪明」的个人知识库。
4. **重复登录、跨设备断层** —— 类 QQ 的多账号「免密登录」，一台设备记住多个账号，切换只点一下。

它不是「AI 教练」：内置的建议来自**确定性规则引擎**与**可审计的知识库检索**，不调用外部大模型，不编造，每条结论都能追溯到具体来源。

---

## 主要功能

### 会员管理
- 卡片式会员目录：头像、身高/体重/体脂、训练目标、健康限制一目了然
- 分步建档：基本信息 → 身体数据 → 评估 → 目标 → 背景限制
- 身体记录（体测）跟踪，头像单独通道上传（不影响并发编辑）
- 软删除 + 回收站，误删可一键恢复

### 训练与饮食
- 训练模板 / 训练计划 / 训练记录三级体系，支持周期模板自动展开
- 开箱自带 **10 套训练方案**（三分化、PPL、5×5、5/3/1、PHUL、GVT 等）与 **10 套饮食方案**（增肌、减脂、地中海、DASH、16:8 轻断食等）
- 记录草稿 → 确认的完整流程，估算值明确标注 `estimated` 并说明原因
- 规则引擎给出训练建议（明确标注为「规则引擎」，不夸大）

### 知识库（核心亮点）
- 导入 `.docx` / `.pdf` / `.txt` / `.md`，自动切章、归类（九类）、打标（肌肉/筋膜线/关节/体态/动作）
- **会员匹配**：从会员体态、目标、限制生成意图，用 BM25 + 权重检索出可用条目，每条附出处、摘录、为什么适用、怎么用、谨慎提示
- 可进化的权重：点「有用 / 未采用 / 不准确」即时调整，术语自动停用/恢复
- 从链接导入（`POST /knowledge/docs/import-url`），支持超长教材按卷分拆
- 中文书籍与论文**题录目录**（只给书目，不碰侵权全文）

### 图片识别（会员建档）
- `tesseract.js` 本机 OCR，图片不出机器
- 三入口：拖图 / 选文件 / `Ctrl+V` 粘贴截图
- 只给「建议值」不直接写库，教练勾选确认；已有值默认不覆盖
- 离谱值区间校验拒绝（体脂不会变成 249%）

### 认证与多账号
- scrypt 口令哈希 + JWT 访问令牌 + 刷新令牌轮换（90 秒并发宽限期）
- 「记住此账号」本机凭据，多账号免密切换（类 QQ），**永不存密码**
- 多租户隔离：所有查询强制拼接 `user_id`

### 界面
- **iOS 蓝双主题**（深色 `#0a84ff` / 浅色 `#007aff`），可跟随系统
- 首页仪表盘 + 4×4 正方形小组件网格，可拖拽换位、点击放大居中
- 响应式（手机 / 平板 / 桌面三档），键盘可达性 + 焦点陷阱

---

## 技术栈

| 层 | 技术 |
| --- | --- |
| 前端 | React 19 · Vite 8 · React Query · React Router 7 · Recharts 3 · TypeScript |
| 后端 | Node.js ≥ 20 · Express 5 · better-sqlite3 (WAL) · zod · JWT |
| 数据 | SQLite 单文件（多租户 + 乐观锁 + 软删除） |
| 识别 | tesseract.js（chi_sim，本机 OCR） |
| 文档解析 | mammoth（Word）· pdfjs-dist（PDF，浏览器端） |
| 工程 | npm workspaces · tsx · Playwright（校验脚本） |

---

## 项目结构

```
fitness-coach-fullstack/
├── server/                        # Express 后端
│   ├── migrations/                # SQL 迁移（按文件顺序执行）
│   ├── src/
│   │   ├── app.ts                 # 路由装配、CSP、CORS、SPA 托管
│   │   ├── config.ts              # env 校验（zod）
│   │   ├── db.ts / db/migrate.ts  # 连接与迁移
│   │   ├── auth/                  # scrypt 口令、JWT、刷新令牌轮换
│   │   ├── contract/              # 统一记录契约
│   │   ├── schemas/               # zod 请求体校验
│   │   ├── repositories/          # SQL 访问层（乐观锁）
│   │   ├── services/              # 业务逻辑
│   │   ├── knowledge/             # 知识库：切分/分类/打标/检索/匹配/进化
│   │   ├── ocr/                   # 图片识别字段抽取
│   │   ├── books/                 # 中文书籍/论文题录目录
│   │   ├── routes/                # 11 组 REST 路由
│   │   └── middleware/            # 请求上下文、校验、限流、错误处理
│   └── data/app.db                # 运行时生成（已 gitignore）
├── web/                           # React 前端
│   ├── src/api/                   # client（自动续期）+ hooks
│   ├── src/auth/                  # 账号列表、多账号免密登录
│   ├── src/pages/                 # 登录页 + 业务页面 + 知识库
│   ├── src/components/            # Layout、弹窗、Toast、Icon（内联 SVG）
│   ├── src/theme/                 # 双主题（dark/light/system）
│   └── src/styles/                # tokens.css + craft.css + dashboard.css
├── scripts/                       # 体检、截图、设计校验脚本
├── docs/                          # 技术说明（知识库、文献目录等）
├── DESIGN.md                      # 设计系统说明
├── INSTALL.md                     # 面向非技术教练的安装手册
├── CONTRIBUTING.md                # 参与贡献指南
└── LICENSE                        # MIT 许可证
```

---

## 本地安装与运行

### 前提

- Node.js ≥ 20（[官网下载 LTS 版](https://nodejs.org/)）

### 快速开始

```bash
# 1. 克隆仓库
git clone https://github.com/xicibaby/fitness-coach-fullstack.git
cd fitness-coach-fullstack

# 2. 安装依赖（npm workspaces，一次装两端）
npm install

# 3. 准备环境变量（首次）
cd server && cp .env.example .env && cd ..
#    编辑 server/.env，把 JWT_SECRET 换成随机串：
#    node -e "console.log(require('crypto').randomBytes(48).toString('base64url'))"

# 4. 建库 + 灌演示数据
npm run seed          # 迁移 + 演示账号 + 会员 + 模板 + 排期 + 记录

# 5. 开发模式（前端 5173 热更新，后端 3001）
npm run dev
```

打开 <http://localhost:5173> 即可。演示账号 `127269392@qq.com`，密码 `123456`。

### 生产模式（单端口、同源托管）

```bash
npm run build         # 前端 vite build → web/dist，后端 tsc → server/dist
npm start             # 只跑 3001，同时托管 dist 与 /api
```

打开 <http://localhost:3001>。

### 一键启动（桌面快捷方式）

双击 `启动健身教练工作台.bat`：自动体检环境 → 启动服务 → 真正就绪后才打开浏览器。**改过代码要先 `npm run build`**（快捷方式跑的是构建产物）。

> 面向**不懂代码的教练**，有专门的 [INSTALL.md](INSTALL.md) 手把手教程，全程约 15 分钟。

### 常用脚本

| 命令 | 作用 |
| --- | --- |
| `npm run dev` | 前后端并行开发 |
| `npm run build` | 前端构建 + 后端编译 |
| `npm start` | 生产启动（先 build） |
| `npm run seed` | 初始化演示数据 |
| `npm run typecheck` | 两端严格类型检查 |
| `npm --workspace server run smoke` | 30 项端到端冒烟测试 |
| `npm run verify:knowledge` | 35 项知识库断言 |
| `npm run verify:ocr` | 37 项图片识别断言 |
| `npm run verify:auth` | 26 项认证断言 |
| `npm run check:design` | 设计系统 ↔ CSS 一致性校验 |
| `node scripts/check-pages.mjs` | 逐页渲染体检 |

---

## 使用示例（截图）

### 首页仪表盘（深色 / 浅色双主题）

深色主题：统计卡 + 新增会员柱图 + 今日课程 + 最近加入 + 快速入口。

<p align="center">
  <img src="shots/theme-dark.png" width="48%" alt="深色主题首页">
  <img src="shots/theme-light.png" width="48%" alt="浅色主题首页">
</p>

### 4×4 正方形小组件网格

可拖拽换位、点击放大居中查看详情（信息分层：首页只显示「是什么」，点开看详细）。

<p align="center">
  <img src="shots/widget-grid-4x4.png" width="48%" alt="4×4 组件网格">
  <img src="shots/widget-zoom.png" width="48%" alt="组件放大">
</p>

### 会员建档图片识别

拖入体测单截图 → 识别成可核对字段 → 勾选确认填入。

<p align="center">
  <img src="shots/sc-1-entry.png" width="30%" alt="识别入口">
  <img src="shots/sc-3-result.png" width="30%" alt="识别结果">
  <img src="shots/sc-5-conflict.png" width="30%" alt="已有值冲突提示">
</p>

### 知识库书架与会员匹配

导入书籍形成书架，会员匹配给出带出处的可用条目。

<p align="center">
  <img src="shots/tr-1-knowledge.png" width="48%" alt="知识库书架">
  <img src="shots/gl-4-match.png" width="48%" alt="会员匹配结果">
</p>

### 多账号免密登录

<p align="center">
  <img src="shots/login-accounts-multi.png" width="48%" alt="多账号选择">
  <img src="shots/login-accounts-mobile.png" width="30%" alt="手机端登录">
</p>

> 更多截图见 `shots/` 目录（训练、饮食、设置、知识库各标签页等 50+ 张）。

---

## 测试

本项目有丰富的自动化校验，覆盖从单元断言到真浏览器端到端：

```bash
npm --workspace server run smoke    # 30 项冒烟：CRUD、乐观锁 409、越界拒绝、周期展开、冲突检测
npm run verify:knowledge            # 35 项：导入切分、分类、打标、检索、匹配、反馈进化、边界
npm run verify:ocr                  # 37 项：单位换算、全角数字、离谱值拒绝
npm run verify:auth                 # 26 项：凭据签发/免密/撤销/过期、刷新令牌并发宽限期
npm run check:design                # 设计文档 ↔ CSS 逐项比对 + 反模式回归
node scripts/check-pages.mjs        # 11 页：能进、有骨架、控制台零错误
node scripts/check-fit.mjs          # 七视口：无横向溢出、无越界裁切
```

后几个脚本依赖 `playwright-core`（复用系统已装的 Chrome，不额外下载浏览器）。

---

## 参与贡献

欢迎各种形式的参与！无论是报告 Bug、提建议、改文档还是写代码，请先读 [CONTRIBUTING.md](CONTRIBUTING.md)。

简要流程：

1. Fork 本仓库，创建特性分支
2. 遵循代码规范与 Conventional Commits 提交规范
3. 提交前跑过 `typecheck` + 相关测试
4. 发起 Pull Request，说明改动与验证方式

- 提交 Bug → 用 [Bug 报告模板](.github/ISSUE_TEMPLATE/bug_report.yml)
- 提功能建议 → 用 [功能建议模板](.github/ISSUE_TEMPLATE/feature_request.yml)

---

## 开源许可证

本项目采用 [MIT 许可证](LICENSE)，可自由使用、修改、分发与商用，只需保留版权声明。

> 注意：仓库内 `design-refs/` 目录是 [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)（MIT）的本地副本，其来源与版权边界见 `design-refs/PROVENANCE.md`。

---

## 面向不同读者

- **用户（教练）**：直接看 [INSTALL.md](INSTALL.md)，15 分钟装好，以后双击快捷方式即可，不需要懂代码。
- **开发者**：看上面的「本地安装与运行」+ [docs/knowledge-base.md](docs/knowledge-base.md)（知识库技术说明）+ [DESIGN.md](DESIGN.md)（设计系统）。
- **贡献者**：看 [CONTRIBUTING.md](CONTRIBUTING.md)。

---

## 已知边界

- 单进程、单文件数据库：适合个人教练或小工作室（几十位会员）。要多教练协作或跨机器部署，建议换 PostgreSQL 并把令牌存 Redis。
- 「AI 建议 / AI 总结」是确定性规则引擎，不是大模型生成，不编造但也不超出预设规则。
- 知识库支持 Word 与带文字层的 PDF，扫描件不做 OCR（会明确提示先转文字）。
- 书籍题录目录只覆盖中文出版物，不下载受版权保护的正文。
- 图片识别对**手写**识别率较低，适合打印体与聊天截图。
