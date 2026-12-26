# MeowPress

[![CI](https://github.com/wushuang233/MeowPress/actions/workflows/ci.yml/badge.svg)](https://github.com/wushuang233/MeowPress/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/wushuang233/MeowPress?color=0D7C72)](https://github.com/wushuang233/MeowPress/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Node.js >= 24](https://img.shields.io/badge/Node.js-%3E%3D24-339933.svg)](https://nodejs.org/)
[![Docker Multi-Arch](https://img.shields.io/badge/Docker-amd64%20%7C%20arm64-2496ED.svg)](./docker-compose.yml)

**MeowPress** 是一款现代、轻量、可完整自托管的多主题全栈个人博客系统。基于 **React 19 + TypeScript + Vite + Three.js** 与 **Express + Node.js 24 原生内置 SQLite (`node:sqlite`)** 构建，无需编译任何原生数据库驱动，单进程常驻内存低于 100 MB，同时开箱支持 **Docker 容器部署** 与 **前后端非容器裸机部署**。

---

## 界面预览

<table>
  <tr>
    <td width="50%">
      <img src="./docs/screenshots/cosmos-orrery.png" alt="深空星轨 WebGL 3D 主题" />
      <p align="center"><b>深空星轨 (Cosmos Orrery)</b> · Three.js + GLSL 实时 3D 行星星图</p>
    </td>
    <td width="50%">
      <img src="./docs/screenshots/pixel-rpg.png" alt="像素物语 16-bit RPG 主题" />
      <p align="center"><b>像素物语 (Pixel RPG)</b> · 16-bit 昼夜像素存档室与键盘导航</p>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="./docs/screenshots/minecraft-world.png" alt="方块世界 Voxel UI 主题" />
      <p align="center"><b>方块世界 (Minecraft World)</b> · 像素方块 HUD、箱子归档与成就墙</p>
    </td>
    <td width="50%">
      <img src="./docs/screenshots/celadon-article.png" alt="晨雾青瓷文章页与 KaTeX 公式" />
      <p align="center"><b>晨雾青瓷 (Celadon Bento)</b> · 霞鹜文楷、KaTeX 公式与提示卡精排</p>
    </td>
  </tr>
</table>

---

## 核心特性

### 1. 六套全站独立视觉主题（支持后台锁定常驻单一主题）
每套主题都拥有独立的布局壳、首页、归档、正文、关于、友链与专属字体系统，并且按需代码拆包（访问某一主题时仅加载该主题资源）：

| 主题 ID | 名称 | 风格定位 |
| :--- | :--- | :--- |
| `cosmos-orrery` | **深空星轨** | 实时 Three.js + GLSL 着色器 3D 宇宙：交互式行星星图、文章伴随天体、开普勒粒子星环与星座星桥 |
| `minecraft-world` | **方块世界** | 像素方块 HUD、箱子归档、书与笔手卷、玩家物品栏、成就墙与昼夜壁纸切换 |
| `pixel-rpg` | **像素物语** | 16-bit 像素 RPG 存档室，内置一键「暖灯夜读 / 纸光白昼」切换、键盘光标导航与卷轴正文 |
| `editorial-light` | **现代画廊** | 独立印刷刊物与瑞式网格排版，全站衬线留白、年鉴归档与长文精排 |
| `celadon-mist` | **晨雾青瓷** | 霞鹜文楷配通透青瓷便当格，左侧悬浮导览与柔和手账阅读体验 |
| `retro-dmg` | **复古掌机** | 1989 点阵液晶掌机终端，卡带槽归档、说明书式正文与联机大厅 |

> **支持后台一键切换主题策略**：在管理后台 `站点与设置 -> 主题切换与外观` 中，你可以自由选择：
> - **允许前台自由切换主题**：自定义对访客开放的主题池，并指定默认主题；
> - **常驻单一主题（禁止前台切换）**：全站严格锁定为你选定的某一套主题，自动隐藏前台所有切换入口，服务端同步注入锁定标记，彻底屏蔽访客本地缓存、首屏零闪烁。

### 2. 完整创作与管理工作室 (`/admin`)
- **Markdown + LaTeX 分栏写作室**：实时双栏预览、KaTeX 行内/块级公式与 `aligned` 模板、Highlight.js 语法高亮、Callout 提示卡、拖拽/粘贴截图自动上传、本地草稿自动防丢、YAML Frontmatter `.md` 导入与导出。
- **内容与社区管理**：文章置顶/隐藏/草稿/批量操作、分类、连载系列进度、标签、媒体库、嵌套评论与博主徽章回复、评论审核与敏感词拦截、友情链接、打赏赞赏弹窗。
- **全站 SEO 与可定制项**：服务端动态注入页面 `<title>`、`meta description` 与 Open Graph (`og:title`/`og:image`)，自动生成 `/sitemap.xml` 与 `/robots.txt`，可选开启 `/rss.xml`（默认关闭）。
- **一键备份与迁移**：支持完整 JSON 数据包导出与事务级安全导入恢复（支持增量合并或完整覆盖，保留当前管理员会话）。

### 3. 隐私、安全与国内直连友好
- **100% 静态自托管，零外部 CDN 依赖**：所有 JS、CSS、图标与字库（Space Grotesk、JetBrains Mono、Noto Serif SC、霞鹜文楷、Silkscreen、Fusion Pixel）全部打包在同源目录，不依赖 Google Fonts、jsDelivr、unpkg、Gravatar 或任何境外第三方脚本；**中国大陆直连甚至纯离线内网环境均可完整流畅访问**，静态产物均配长期不可变缓存并按主题拆包懒加载。
- **强身份认证**：密码使用 `scrypt` 慢哈希 + 常量时间比较；登录会话通过 `HttpOnly`、`SameSite=Lax` Cookie 传递，数据库仅保存令牌 SHA-256 摘要；内置登录限流、CSRF 同源校验与可选 **RFC 6238 TOTP 两步验证**（兼容主流身份验证器）。
- **上传安全与隐私剥离**：严格按文件魔数校验真实位图（PNG/JPEG/WebP/GIF），上传 JPEG 时自动剥离 EXIF/XMP/IPTC（防止泄露拍摄定位与相机信息），`/uploads/` 目录强制禁止脚本执行与 MIME 嗅探。
- **自动实例密钥**：首次启动若未手动指定 `IP_HASH_SALT`，后端自动生成并持久化 256-bit 随机盐值到 `data/.instance-salt`（`0600` 权限），开箱即安全。

---

## 快速部署

MeowPress 同时支持 **Docker Compose 容器部署**（推荐生产环境）与 **非容器裸机部署**（Linux / macOS / Windows 通用）。

### 方式一：Docker Compose 部署（推荐）

前置要求：已安装 Docker 与 Docker Compose 插件。

```bash
# 1. 克隆仓库
git clone https://github.com/wushuang233/MeowPress.git
cd MeowPress

# 2. 复制环境变量模板并按需修改 SITE_URL 等配置
cp .env.example .env
# 推荐编辑 .env，将 SITE_URL 改为你的实际域名（如 https://blog.example.com）

# 3. 本地构建并后台启动（或取消 docker-compose.yml 中 ghcr.io 预构建镜像注释直接拉取）
docker compose up -d --build

# 4. 查看健康状态与首次启动生成的管理员初始凭据
docker compose ps
cat data/.initial-admin-credentials
```

> **低配服务器免编译启动**：每次发布 `v*` Release 后，GitHub Actions 会自动推送 `linux/amd64` + `linux/arm64` 双架构镜像至 `ghcr.io/wushuang233/meowpress:latest`，只需在 [docker-compose.yml](./docker-compose.yml) 中启用 `image:` 行即可免构建直接运行。

浏览器访问 `http://127.0.0.1:8100`（或你的域名），管理后台入口为 `/admin`。

> **安全提醒**：首次登录后台后，请立即在 `站点与设置 -> 账号安全与备份` 中修改初始密码（建议同时开启 TOTP 两步验证），然后删除 `data/.initial-admin-credentials` 文件。

---

### 方式二：非容器部署（Linux / macOS / Windows 通用）

前置要求：**Node.js >= 24.0.0**（使用官方内置 `node:sqlite`，无需安装 Python / C++ 编译工具链）。

#### 1. 一键初始化与构建
```bash
git clone https://github.com/wushuang233/MeowPress.git
cd MeowPress

# 自动检测 Node 24+、生成带随机盐值的 .env、安装前后端依赖并构建前端静态产物
npm run setup
```
编辑根目录 `.env` 文件，根据需要调整 `SITE_URL`、`HOST`、`PORT` 等参数。

#### 2. 启动生产服务

**直接运行（快速验证 / 测试）：**
```bash
npm start
```

**生产守护进程方案 A：Linux `systemd`（推荐）**
```bash
sudo useradd --system --home /opt/meowpress --shell /usr/sbin/nologin meowpress
sudo chown -R meowpress:meowpress /opt/meowpress
sudo cp deploy/systemd/meowpress.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now meowpress
sudo systemctl status meowpress
```

**生产守护进程方案 B：PM2（Linux / macOS / Windows 通用）**
```bash
npm install -g pm2
pm2 start deploy/ecosystem.config.cjs
pm2 save
pm2 startup
```

#### 3. 搭配反向代理开启 HTTPS

默认监听 `127.0.0.1:8100`，生产环境推荐配合反向代理终结 TLS：

- **Caddy（自动申请并续期 HTTPS 证书，最简单）**：参考 [deploy/caddy/Caddyfile](./deploy/caddy/Caddyfile)
- **Nginx（成熟可控）**：参考 [deploy/nginx/blog.conf](./deploy/nginx/blog.conf)

#### 4. 前后端分离开发模式
```bash
# 同时启动后端热重载 (8100) 与 Vite 开发服务器 (5173，自动代理 API 与上传文件)
npm run dev
```

---

## 环境变量说明 (`.env`)

完整模板见 [.env.example](./.env.example)：

| 变量名 | 默认值 | 说明 |
| :--- | :--- | :--- |
| `SITE_URL` | `http://localhost:8100` | 站点公网访问地址，用于 `sitemap.xml`、OG 标签与可选 RSS |
| `HOST` | `0.0.0.0` | 后端监听地址（裸机配合反代建议设为 `127.0.0.1`） |
| `BIND_ADDR` | `127.0.0.1` | Docker Compose 宿主机端口绑定地址 |
| `PORT` | `8100` | 服务监听端口 |
| `INITIAL_ADMIN_USERNAME` | `admin` | 首次启动创建的管理员用户名（仅数据库无用户时生效） |
| `INITIAL_ADMIN_DISPLAY_NAME` | `喵喵` | 首次启动管理员显示昵称 |
| `INITIAL_ADMIN_PASSWORD` | *留空自动随机* | 可选；留空则生成 20 位强密码并写入 `data/.initial-admin-credentials` |
| `IP_HASH_SALT` | *留空自动生成* | 点赞与阅读去重用匿名哈希盐值；留空自动持久化到 `data/.instance-salt` |
| `DATA_DIR` | `./data` | SQLite 数据库与凭据文件目录 |
| `UPLOADS_DIR` | `./uploads` | 用户上传图片存储目录 |
| `TRUST_PROXY` | `1` | Express `trust proxy` 层级（反代部署保持 `1`） |
| `SESSION_COOKIE_NAME` | `meowpress_sid` | 管理员会话 Cookie 名称 |
| `SESSION_TTL_DAYS` | `7` | 管理员登录会话有效期（天） |
| `MAX_UPLOAD_MB` | `15` | 单张图片上传大小上限（MB） |
| `TOTP_ISSUER` | *取自域名* | TOTP 验证器显示的签发者名称 |
| `CSP_EXTRA_SCRIPT_SRC` | *空* | 可选，逗号分隔的额外 CSP `script-src` 白名单 |
| `CSP_EXTRA_CONNECT_SRC` | *空* | 可选，逗号分隔的额外 CSP `connect-src` 白名单 |
| `CORS_ORIGIN` | *空* | 可选，前后端跨域部署时允许的 Origin 白名单 |

---

## 备份与升级

### 数据备份
- **Web 后台一键导出/恢复**：进入 `/admin/settings` -> `账号安全与备份`，可随时下载完整 JSON 备份包，或在新实例上以「增量合并 / 完整覆盖」模式一键恢复。
- **服务器离线/定时打包脚本**：使用 [scripts/backup.sh](./scripts/backup.sh) 对 SQLite WAL 数据库与 `uploads/` 目录执行原子在线热备：
  ```bash
  chmod +x scripts/backup.sh
  ./scripts/backup.sh
  # 可配合 cron 每日自动备份，默认保留最近 14 天
  ```

### 平滑升级
```bash
# Docker 部署
git pull
docker compose up -d --build

# 裸机部署
git pull
npm run install:all
npm run build
# 重启 systemd 或 pm2 服务即可
```

---

## 目录结构

```text
MeowPress/
├── backend/                  # Express + node:sqlite 后端服务
│   └── src/
│       ├── config.js         # 零依赖 .env 加载与安全配置初始化
│       ├── server.js         # HTTP 服务、安全头、静态资源与优雅停机
│       ├── db/               # SQLite Schema、默认配置与初始化逻辑
│       ├── middleware/       # 会话认证与 CSRF 防护
│       ├── routes/           # Public API / Feeds & SSR / Admin Auth / 模块化 Admin 子路由
│       └── utils/            # 安全加密、图片 EXIF 剥离、文本处理与 .env 解析
├── frontend/                 # React 19 + TypeScript + Vite 前端应用
│   ├── public/               # 矢量图标、自托管像素字库、像素块纹理
│   └── src/
│       ├── components/       # 共享组件（ErrorBoundary、SiteAvatar、MarkdownView、ThemePicker 等）
│       ├── context/          # 全局状态与主题锁定控制
│       ├── hooks/            # 列表、归档、详情与城市时钟 Hooks
│       ├── pages/admin/      # 懒加载管理后台与模块化设置页
│       └── themes/           # 6 套独立代码拆包主题插件
├── deploy/                   # 生产部署模板（Nginx / Caddy / systemd / PM2）
├── docs/screenshots/         # README 多主题演示预览图
├── scripts/                  # 跨平台初始化、开发与备份脚本
├── Dockerfile                # 多阶段最小化容器构建
├── docker-compose.yml        # 开箱即用编排文件
└── .env.example              # 环境变量配置模板
```

更详细的架构说明与自定义主题扩展指南请参阅 [ARCHITECTURE.md](./ARCHITECTURE.md)。

---

## 开源协议与贡献

- 本项目基于 [MIT License](./LICENSE) 开源，你可以自由使用、修改与分发。
- 欢迎通过 Issue 和 Pull Request 参与贡献，请先阅读 [CONTRIBUTING.md](./CONTRIBUTING.md) 与 [SECURITY.md](./SECURITY.md)。
