# BugPk-Api 后端

[简体中文](README.md) · [English](README_EN.md)

[![LINUX DO](https://img.shields.io/badge/LINUX%20DO-%E7%A4%BE%E5%8C%BA-1f6feb?logo=discourse&logoColor=white)](https://linux.do) 本项目在 [LINUX DO](https://linux.do) 社区分享。

BugPk-Api 是一套面向开发者的**开放 API 服务平台**后端，基于 Go + [Hertz](https://github.com/cloudwego/hertz) 构建，采用 DDD 分层架构。
它同时提供管理后台接口、开放 API 网关、计费与套餐、风控、工单、内容运营、支付（支付宝 / 微信 / 虎皮椒）等能力。

> 前端管理界面在独立仓库：[jiuhunwl/bugpkapi-new-vue](https://github.com/jiuhunwl/bugpkapi-new-vue)

---

## 目录

- [功能概览](#功能概览)
- [目录结构](#目录结构)
- [运行要求](#运行要求)
- [默认管理员账号与密码](#默认管理员账号与密码)
- [数据库](#数据库)
- [系统用法](#系统用法)
- [部署方式一：纯服务器环境](#部署方式一纯服务器环境)
- [部署方式二：宝塔面板](#部署方式二宝塔面板)
- [升级与回滚](#升级与回滚)
- [环境变量参考](#环境变量参考)
- [本地开发](#本地开发)
- [打包发布](#打包发布)
- [测试与验证](#测试与验证)
- [安全说明](#安全说明)
- [许可协议](#许可协议)

---

## 功能概览

| 模块 | 能力 |
| --- | --- |
| 开放 API 网关 | `/api/{apiCode}` 统一入口，按接口配置转发上游，请求参数校验、缓存、响应广告位 |
| 接口与计费 | 接口管理、QPS 限制、套餐（全局/接口/点数）、按次计费、余额与流水 |
| 支付 | 支付宝、微信支付、虎皮椒；回调幂等、订单对账、通知重放防护 |
| 用户与权限 | RBAC 角色/菜单/按钮权限、注册与找回密码、登录滑块验证码、多场景验证码提供商（POW / GeeTest v4 / Cloudflare Turnstile） |
| 风控 | 调用日志指纹、风控快照、账号封禁、IP 地域解析 |
| 内容运营 | 站点设置、SEO、公告、广告与自定义代码、友链、捐赠与赞赏名单 |
| 数据分析 | 调用日志增量汇总（分钟/小时/天），首页与工作台看板与原始日志解耦 |
| 工单 | 用户工单与会话消息、管理端处理流 |
| 可观测 | 统一请求 ID、操作日志、`/healthz` 与 `/readyz` 健康检查 |

## 目录结构

```
.
├── cmd/                       可执行入口
│   ├── bugpk-api/             ★ 主服务
│   ├── bugpk-analytics-bench/ 分析汇总压测工具
│   ├── bugpk-keycheck/        密钥/配置自检工具
│   ├── bugpk-loadtest/        压测工具
│   └── bugpk-smtpcheck/       SMTP 连通性检查工具
├── internal/                  DDD 分层业务代码
│   ├── app/                   应用装配、路由注册、启动引导、契约测试
│   ├── config/                配置加载（config.yaml + 环境变量）
│   ├── domain/                领域模块（auth / interface / payment / risk / ticket ...）
│   ├── infra/                 基础设施（MySQL / Redis / 迁移 / 加密）
│   ├── interfaces/            HTTP 处理器与中间件
│   └── pkg/                   通用工具（密码策略、日志、请求 ID ...）
├── migrations/                golang-migrate 迁移（157 个版本，升级的唯一权威来源）
├── sql/
│   ├── full/                  全量安装 SQL（当前版本）
│   ├── upgrade/               按版本增量升级 SQL
│   └── README.md              SQL 目录说明与命名规范
├── configs/
│   └── config.yaml.example    配置模板（复制为 config.yaml）
├── deploy/
│   ├── .env.example           环境变量模板
│   ├── start.sh               启动脚本（自动加载同目录 .env）
│   ├── upgrade.sh             线上平滑升级脚本（原子替换 + 健康检查 + 自动回滚）
│   ├── 宝塔Nginx配置.conf      宝塔站点反向代理配置模板
│   └── mysql-2c2g.cnf.example 低配 MySQL 调优模板
├── docs/                      部署、运维、设计与修复记录
│   └── deployment/            部署文档 / 环境变量参考 / systemd 与 Supervisor 模板
├── scripts/                   发布与 SQL 生成工具（Node / PowerShell）
├── build-backend-release.ps1  统一打包脚本
├── 一键打包.bat                Windows 交互式打包入口
├── VERSION                    当前版本号
├── SECURITY.md                安全策略（与前端仓库内容一致）
├── README.md / README_EN.md   中英双语文档
└── go.mod / go.sum
```

## 运行要求

| 组件 | 版本 | 说明 |
| --- | --- | --- |
| Go | 1.26.10+（`go.mod` 最低版本为 1.26.10，含 GO-2026-6809 的 crypto/x509 修复；构建时保留自动工具链选择） | 仅编译期需要 |
| MySQL | 8.0+ | 必须支持 `utf8mb4`；生产按 UTC+08:00 民用时间存储 |
| Redis | 5.0+ | 会话、验证码、限流、缓存 |
| Linux | x86_64 / arm64 | 部署目标；也可在 Windows / macOS 本地开发 |

## 默认管理员账号与密码

> **重要：系统没有内置默认密码，也不会提供任何"开箱即用"的口令。**

- **账号**：`admin`（数据库 `bp_user` 中 `id = 1`，昵称"系统管理员"，绑定内置 `admin` 角色，绕过全部权限检查）
- **密码**：由部署时设置的 **`INITIAL_ADMIN_PASSWORD`** 环境变量决定，**每个环境都必须显式提供**

规则（`internal/app/initial_admin.go`）：

1. 口令长度 **8–64 个字符，且不超过 72 字节**。
2. 不允许使用任何**已公开的占位口令**，包括 `123456`、`BugPk-Api@Local2026!`、`请设置8-64位强密码`、`replace-with-a-unique-strong-bootstrap-password` —— 命中即**拒绝启动**。
3. 首次启动时：
   - 若 `bp_user.id=1` 不存在 → 用该口令**创建**管理员；
   - 若存在的哈希仍是历史公开种子哈希 → **自动轮换**为新口令，并重新授予管理员角色；
   - 若已是自定义密码 → **不会被覆盖**。
4. 初始化完成后可以移除该变量；但若数据库中仍是公开的占位口令，缺失该变量会继续拒绝启动。

**推荐做法**

```bash
# 生成一个强随机引导口令
openssl rand -base64 24
# 写入 .env
INITIAL_ADMIN_PASSWORD=<上面生成的值>
```

首次登录成功后请立即在「个人中心」修改密码，并从 `.env` 中删除 `INITIAL_ADMIN_PASSWORD`，然后重启服务。

## 数据库

数据库结构的**权威来源是 `migrations/`**（golang-migrate 格式）。`sql/` 下是供人工/DBA 使用的分发产物，详见 [`sql/README.md`](sql/README.md)。

### 全新安装（二选一）

**方式 A：导入全量 SQL（推荐用于纯服务器 / 宝塔部署）**

```bash
# 1) 建空库
mysql -uroot -p -e "CREATE DATABASE IF NOT EXISTS \`bugpk_api\` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"

# 2) 选中该空库导入（必须新开 autocommit 会话，禁止 --force）
mysql -uroot -p --database=bugpk_api < sql/full/bugpk_api_full_v1.2.34.sql
```

导入后 `schema_migrations` 会被标记为当前版本（`157:0`），随后请把 `.env` 中 **`MIGRATION_ENABLED=false`**，避免程序重复迁移。

**方式 B：交给程序自动迁移**

建一个空库，`.env` 保持 `MIGRATION_ENABLED=true`，启动后端即可自动建表。

> 全量 SQL 内置两条保护：**不含任何用户种子数据**（管理员由 `INITIAL_ADMIN_PASSWORD` 引导创建）、**不建库不切库**（要求你先选中一个空库）。目标库若已有表会直接报错中止。

### 版本升级

```bash
mysql -uroot -p --database=bugpk_api < sql/upgrade/bugpk_api_upgrade_v1.2.25.sql
```

升级包幂等：已应用过的迁移会自动跳过；遇到 `dirty=1`、未知或高于包版本的基线会**拒绝执行**。执行前请停止所有应用实例并备份数据库。

> 打包好的发布包内含 `deploy/upgrade.sh`，可自动完成「预检 → 备份 → 迁移 → 替换二进制 → 健康检查 → 失败回滚」，见下文。

## 系统用法

### 服务端点

| 路径 | 用途 |
| --- | --- |
| `/system-api/**` | 管理后台接口（对应前端管理端） |
| `/api/{apiCode}` | 开放 API 网关入口 |
| `/healthz` | 存活探针（进程级别） |
| `/readyz` | 就绪探针（依赖 MySQL / Redis 均可连通） |

> `/system-api` 必须与开放网关 `/api/{apiCode}` 分离，反向代理时不要把两者混在同一个 `location` 里，否则 API 请求会落入前端 SPA 回退。

在后台调整登录态、验证码或图床前，参见[运行时设置操作说明](docs/operations/runtime-settings.md)，特别是更换图床地址时如何保留、更换或清除授权码。

### 启动顺序

1. 加载配置：二进制**同目录**的 `config.yaml`（不存在时回退当前工作目录的 `configs/config.yaml`），随后叠加**二进制同目录 `.env`** 中的环境变量（环境变量优先级更高）。
2. 连接 MySQL / Redis。
3. 若 `MIGRATION_ENABLED=true`，对 `migrations/` 执行前向迁移。
4. 引导管理员：校验/创建/轮换 `INITIAL_ADMIN_PASSWORD` 对应的密码。
5. 启动 Hertz HTTP 服务，监听 `server.port`（默认 `8080`）。
6. 若 `FRONTEND_SERVE_ENABLED=true`，同时托管 `FRONTEND_DIST_PATH`（默认 `frontend/dist`）的静态前端。

### 前端托管两种模式

- **同域同服务（默认）**：Go 服务直接托管前端 dist，无需为 `/api`、`/system-api` 单独配置 Nginx `location`。
- **Nginx 静态站点**：把 `FRONTEND_SERVE_ENABLED` 设为 `false`，由 Nginx 提供前端静态文件并把 `/system-api`、`/api` 反代到 `127.0.0.1:8080`（模板见 `deploy/宝塔Nginx配置.conf`）。

## 部署方式一：纯服务器环境

> 适用于原生 Linux（CentOS / Ubuntu / Debian 等），不依赖任何面板。示例目录统一使用 `/www/wwwroot/bugpk-api`。

### 1. 安装依赖

```bash
# 以 Ubuntu / Debian 为例
sudo apt update
sudo apt install -y nginx mysql-server redis-server curl tar

# 确认版本
mysql --version     # 需要 8.0+
redis-cli ping      # 期望 PONG
```

CentOS / Rocky 请用 `yum`/`dnf` 安装 `nginx mysql-server redis`（MySQL 8 需先配置官方源）。

### 2. 创建数据库与账号

```sql
-- mysql -uroot -p
CREATE DATABASE IF NOT EXISTS `bugpk_api`
  DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER IF NOT EXISTS 'bugpk'@'127.0.0.1' IDENTIFIED BY '改成强密码';
GRANT ALL PRIVILEGES ON `bugpk_api`.* TO 'bugpk'@'127.0.0.1';
FLUSH PRIVILEGES;
```

若计划在同一服务器运行多个实例，用不同库名与账号隔离。

### 3. 上传并解压

```bash
sudo mkdir -p /www/wwwroot/bugpk-api
# 上传 bugpk-api_<版本>_linux_amd64.tar.gz 到服务器后：
sudo tar -xzf bugpk-api_<版本>_linux_amd64.tar.gz -C /www/wwwroot/bugpk-api
sudo chmod +x /www/wwwroot/bugpk-api/bugpk-api /www/wwwroot/bugpk-api/start.sh
```

也可以不用发布包，直接在服务器上自行编译：

```bash
cd /path/to/bugpkapi-new-go
GOOS=linux GOARCH=amd64 CGO_ENABLED=0 go build -trimpath -ldflags "-s -w" -o bugpk-api ./cmd/bugpk-api
```

### 4. 导入初始化 SQL

```bash
mysql -uroot -p --database=bugpk_api < /www/wwwroot/bugpk-api/bugpk_api_init.sql
```

### 5. 配置 `.env`

```bash
cd /www/wwwroot/bugpk-api
cp .env.example .env
chmod 600 .env
```

至少要改这 6 项：

```ini
APP_ENV=production
MIGRATION_ENABLED=false                 # 已手工导入全量 SQL，必须关闭自动迁移
DB_HOST=127.0.0.1
DB_NAME=bugpk_api
DB_USER=bugpk
DB_PASSWORD=<数据库强密码>
JWT_SECRET=<openssl rand -hex 32>
INITIAL_ADMIN_PASSWORD=<管理员强口令，8-64 位>
PAYMENT_CONFIG_SECRET=<openssl rand -hex 32>
```

生成随机密钥：

```bash
openssl rand -hex 32
```

### 6. 前台试运行（确认配置无误）

```bash
cd /www/wwwroot/bugpk-api
./bugpk-api
# 另开一个终端：
curl -fsS http://127.0.0.1:8080/healthz
curl -fsS http://127.0.0.1:8080/readyz
```

`/readyz` 返回成功说明 MySQL 与 Redis 均已连通。

### 7. 配置守护进程

**（推荐）systemd**

```bash
sudo cp deploy/bugpk-api.service /etc/systemd/system/bugpk-api.service
sudo vim /etc/systemd/system/bugpk-api.service   # 把 WorkingDirectory 与 ExecStart 改成你的真实路径
sudo systemctl daemon-reload
sudo systemctl enable --now bugpk-api
sudo systemctl status bugpk-api
sudo journalctl -u bugpk-api -f
```

模板见 `docs/deployment/templates/bugpk-api.service`，关键点：

- `WorkingDirectory` 必须是 `start.sh` 所在目录（`start.sh` 依赖相对路径加载 `.env`）。
- `Type=simple`、`Restart=always`、`RestartSec=5`。
- `TimeoutStopSec=40`（程序优雅停机窗口 30s，留 10s 余量）。

**（备选）nohup**

```bash
cd /www/wwwroot/bugpk-api
nohup ./bugpk-api >> logs/bugpk-api.log 2>&1 &
```

`nohup` 没有崩溃自愈与开机自启，仅建议临时使用。

### 8. 配置 Nginx

```bash
sudo cp deploy/宝塔Nginx配置.conf /etc/nginx/conf.d/bugpk-api.conf
sudo vim /etc/nginx/conf.d/bugpk-api.conf   # 改 server_name / root / 证书路径 / 日志路径
sudo nginx -t && sudo systemctl reload nginx
```

配置里必须存在这两段反代，否则接口会落进 SPA 回退：

```nginx
location ^~ /system-api/ { proxy_pass http://127.0.0.1:8080; ... }
location ^~ /api/        { proxy_pass http://127.0.0.1:8080; ... }
```

同时建议设置 `SERVER_TRUSTED_PROXIES=127.0.0.1`，让程序信任本机 Nginx 传递的 `X-Forwarded-For` / `X-Real-IP`。

### 9. 部署前端

前端构建产物 `dist/` 放到 Nginx 站点根目录：

```bash
# 在前端仓库执行 pnpm build 后上传 dist
sudo mkdir -p /www/wwwroot/bugpk-api/frontend
sudo cp -r dist /www/wwwroot/bugpk-api/frontend/
sudo chown -R www-data:www-data /www/wwwroot/bugpk-api/frontend   # CentOS 为 nginx:nginx
```

若希望由 Go 服务直接托管前端，则改 `.env`：

```ini
FRONTEND_SERVE_ENABLED=true
FRONTEND_DIST_PATH=frontend/dist
```

并去掉 Nginx 中前端静态站点的 `root`，只保留 `/system-api` 与 `/api` 反代。

### 10. 验收

```bash
curl -fsS http://127.0.0.1:8080/healthz && echo OK
curl -fsS http://127.0.0.1:8080/readyz  && echo OK
curl -fsS https://你的域名/  | head -5     # 前端页面
```

浏览器打开站点 → 用 `admin` + `INITIAL_ADMIN_PASSWORD` 登录 → 进入管理后台。

## 部署方式二：宝塔面板

> 适用于已安装[宝塔面板](https://www.bt.cn/)的服务器。面板版本对功能无硬性要求，以下按 8.x/9.x 界面描述。

### 1. 安装运行环境

宝塔「软件商店」依次安装：

| 软件 | 说明 |
| --- | --- |
| Nginx | 前端站点与反向代理 |
| MySQL 8.0 | 数据库（**不要选 5.7**） |
| Redis | 会话 / 验证码 / 限流 |
| Supervisor 管理器 | 进程守护（崩溃自动拉起、开机自启） |

> 宝塔新版自带「Go 项目」插件，也可以用它替代 Supervisor 直接守护编译好的二进制。

### 2. 创建数据库

「数据库」→「添加数据库」：

- 数据库名：`bugpk_api`
- 字符集：`utf8mb4`
- 用户名 / 密码：自定义强密码（记下来，稍后填进 `.env`）
- 访问权限：`本地服务器`

### 3. 导入初始化 SQL

**方式一（推荐）**：数据库列表 → 该库右侧「管理」进入 phpMyAdmin → 「导入」→ 选择发布包内的 `bugpk_api_init.sql` → 执行。

**方式二（命令行）**：

```bash
mysql -u bugpk -p --database=bugpk_api < /www/wwwroot/bugpk-api/bugpk_api_init.sql
```

### 4. 上传程序

「文件」→ 进入 `/www/wwwroot/` → 新建目录 `bugpk-api` → 上传发布包并解压（或用面板「终端」执行 `tar -xzf`）。

解压后目录应是**平铺**结构：

```
/www/wwwroot/bugpk-api/
├── bugpk-api           ← 主程序（需可执行权限）
├── config.yaml
├── .env
├── .env.example
├── start.sh
├── upgrade.sh
└── frontend/dist/      ← 若使用 Go 内置托管前端
```

在面板「终端」里补上执行权限：

```bash
chmod +x /www/wwwroot/bugpk-api/bugpk-api /www/wwwroot/bugpk-api/start.sh
```

### 5. 配置 `.env`

在面板「文件」中双击 `.env` 编辑（或复制 `.env.example` 后改名），关键项：

```ini
APP_ENV=production
MIGRATION_ENABLED=false
DB_HOST=127.0.0.1
DB_PORT=3306
DB_NAME=bugpk_api
DB_USER=bugpk
DB_PASSWORD=<第 2 步设置的密码>
JWT_SECRET=<openssl rand -hex 32>
INITIAL_ADMIN_PASSWORD=<管理员强口令>
PAYMENT_CONFIG_SECRET=<openssl rand -hex 32>
SYSTEM_CONFIG_SECRET=<openssl rand -hex 32，可留空则回退 PAYMENT_CONFIG_SECRET>
SERVER_TRUSTED_PROXIES=127.0.0.1
```

保存后建议在终端执行 `chmod 600 .env`，避免面板意外泄露。

### 6. 添加守护进程

**方案 A：Supervisor 管理器（推荐）**

「软件商店」→ Supervisor 管理器 → 「添加守护进程」，按下表填写：

| 字段 | 值 |
| --- | --- |
| 名称 | `bugpk-api` |
| 启动用户 | `root` |
| 运行目录 | `/www/wwwroot/bugpk-api` |
| 启动命令 | `bash /www/wwwroot/bugpk-api/start.sh` |
| 进程数量 | `1` |
| 自动重启 | 开启 |
| 启动延时 | `5` |

面板「日志」按钮可查看 stdout / stderr。

**方案 B：宝塔「Go 项目」插件**

「软件商店」→ Go 项目 → 添加项目：

- 项目目录：`/www/wwwroot/bugpk-api`
- 启动方式：自定义命令 / 二进制
- 启动文件：`/www/wwwroot/bugpk-api/bugpk-api`
- 端口：`8080`

> 二进制自身会加载同目录 `.env`，因此可以直接指向二进制启动，`start.sh` 只是兜底/手动启动脚本。

### 7. 创建站点并反代

「网站」→「添加站点」：

- 域名：`api-new.example.com`
- 根目录：`/www/wwwroot/bugpk-api/frontend/dist`（若由 Go 托管前端，可指向任意空目录）
- PHP 版本：**纯静态**
- 数据库：不创建（已在第 2 步建好）

创建后进入「配置文件」，用 `deploy/宝塔Nginx配置.conf` 的内容整体替换/合并，至少确认包含：

```nginx
location ^~ /system-api/ { proxy_pass http://127.0.0.1:8080; ... }
location ^~ /api/        { proxy_pass http://127.0.0.1:8080; ... }
location /               { try_files $uri $uri.html $uri/ /index.html; }
```

保存后「设置」→「SSL」申请证书并开启「强制 HTTPS」。

### 8. 部署前端

前端在独立仓库构建，把 `dist` 内容上传到站点根目录：

```bash
# 前端仓库
pnpm install
pnpm build          # 产物在 playground/dist
```

把 `playground/dist/` 内的文件上传到 `/www/wwwroot/bugpk-api/frontend/dist/`，并确保属主为 `www`：

```bash
chown -R www:www /www/wwwroot/bugpk-api/frontend/dist
```

> 前端构建前请把 `frontend/playground/.env.production` 中的 `VITE_GLOB_API_URL` 设为 `/system-api`。前后端可部署在不同机器，但浏览器登录必须通过前端同源反向代理访问后端；不要改成跨源后端绝对地址，CORS 放行不能解除刷新/退出的同源保护。

### 9. 验收

在宝塔「终端」执行：

```bash
curl -fsS http://127.0.0.1:8080/healthz && echo OK
curl -fsS http://127.0.0.1:8080/readyz  && echo OK
```

浏览器访问域名 → 用 `admin` + `INITIAL_ADMIN_PASSWORD` 登录。

### 宝塔常见问题

| 现象 | 排查方向 |
| --- | --- |
| 502 Bad Gateway | 后端进程没起来：看 Supervisor 日志；确认 `.env` 中数据库密码正确；`systemctl status` / `ps -ef \| grep bugpk-api` |
| 接口 404 但首页正常 | Nginx 缺少 `/system-api`、`/api` 反代，请求被 SPA 回退吃掉 |
| 登录提示密码错误 | `INITIAL_ADMIN_PASSWORD` 使用了公开占位口令被拒绝；查看启动日志中的拒绝原因 |
| 刷新页面 404 | 缺少 `try_files $uri $uri.html $uri/ /index.html;` |
| 上传大文件失败 | Nginx `client_max_body_size` 与程序 `server.maxRequestBodySize` 需同时放大 |
| 迁移失败留在 dirty | 手工修复数据后 `UPDATE schema_migrations SET dirty=0 WHERE version=<N>;`，**不要**把版本号强制回退为 0 |

## 升级与回滚

发布包内自带 `upgrade.sh`，实现秒级中断窗口的平滑升级：

```bash
cd /www/wwwroot/bugpk-api
bash upgrade.sh -f bugpk-api-update_<版本>_linux_amd64.tar.gz \
                --dir /www/wwwroot/bugpk-api --reload bt
```

它会：

1. 审计归档条目（拒绝绝对路径、`../` 穿越、符号链接、包内 `.env`/`config.yaml`）。
2. 用 `MANIFEST.sha256` 校验包完整性，并确保清单覆盖包内**每个**文件。
3. 读取当前 `schema_migrations`，要求 `dirty=0`；用 `mysqldump` 做一致性备份后执行前向迁移。
4. 原子替换二进制（`cp` 到临时文件 + `mv`，运行中进程持旧 inode 不受影响）。
5. 触发重启（`--reload bt` 交给宝塔守护拉起，`--reload self` 由脚本 `nohup` 拉起）。
6. 轮询 `/readyz`；**失败自动回滚**旧二进制并重启。

常用参数：

```bash
bash upgrade.sh --dry-run            # 只打印计划，不执行
bash upgrade.sh -f x.tar.gz --skip-frontend     # 只升后端
bash upgrade.sh -f x.tar.gz --skip-backend      # 只升前端
bash upgrade.sh -f x.tar.gz --skip-database     # 已单独迁移过
```

**手工回滚**：备份位于 `backup/<时间戳>/`（二进制与 `database-before.sql`），前端旧版本位于站点根目录旁的 `.dist.old.<时间戳>/`。

## 环境变量参考

完整清单与说明见 [`docs/deployment/01-环境变量参考.md`](docs/deployment/01-环境变量参考.md) 与 [`deploy/.env.example`](deploy/.env.example)。核心项：

| 变量 | 必填 | 说明 |
| --- | --- | --- |
| `APP_ENV` | 是 | `production` / `staging` / `development`。生产与预发会强制校验密钥强度、Cookie 与引导口令 |
| `MIGRATION_ENABLED` | 是 | `true` 启动时自动迁移；手工导入全量 SQL 后必须设 `false` |
| `DB_HOST` / `DB_PORT` / `DB_NAME` / `DB_USER` / `DB_PASSWORD` | 是 | MySQL 连接 |
| `REDIS_HOST` / `REDIS_PORT` / `REDIS_PASSWORD` / `REDIS_DATABASE` | 是 | Redis 连接 |
| `JWT_SECRET` | 是 | JWT 签名密钥，≥32 字节 |
| `INITIAL_ADMIN_PASSWORD` | 是 | 首次启动/轮换管理员口令，见上文 |
| `PAYMENT_CONFIG_SECRET` | 是 | 支付私钥加密密钥，≥32 字节 |
| `SYSTEM_CONFIG_SECRET` | 否 | SMTP / 短信等敏感字段加密密钥；留空回退 `PAYMENT_CONFIG_SECRET` |
| `FRONTEND_SERVE_ENABLED` / `FRONTEND_DIST_PATH` | 否 | 是否由 Go 服务托管前端及其目录 |
| `SERVER_TRUSTED_PROXIES` | 否 | 可信反向代理 IP，前置宝塔/Nginx 时填 `127.0.0.1` |
| `ANALYTICS_ENABLED` / `ANALYTICS_BATCH_SIZE` / `ANALYTICS_POLL_INTERVAL_MS` | 否 | 调用日志增量汇总 |
| `SMTP_*` | 否 | 邮件验证码与找回密码 |
| `SEO_SITE_URL` | 否 | 动态 sitemap 的站点基地址 |

`config.yaml` 与 `.env` **同时存在时，环境变量优先**；`configs/config.yaml` 已被 `.gitignore` 排除，请只提交 `config.yaml.example`。

## 本地开发

```bash
# 1) 准备数据库与 Redis（本地）
mysql -uroot -p -e "CREATE DATABASE bugpk_api DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"

# 2) 配置
cp configs/config.yaml.example configs/config.yaml
cp deploy/.env.example .env       # 填本地数据库密码、JWT_SECRET、INITIAL_ADMIN_PASSWORD

# 3) 运行（MIGRATION_ENABLED=true 时自动建表）
go run ./cmd/bugpk-api

# 或用 Makefile
make build && ./bugpk-api
```

常用命令：

```bash
make build              # 编译当前平台
make build-linux-amd64  # 交叉编译 Linux amd64
make test               # go test -count=1 ./...
make vet                # go vet ./...
make fmt                # gofmt
```

## 打包发布

Windows 开发机上：

```powershell
# 交互式（双击 一键打包.bat 后选择）
.\一键打包.bat

# CI / 非交互：升级包
.\build-backend-release.ps1 -PackageType update -Platform linux-amd64 -Version 1.2.25 -NoPrompt

# 完整部署包（含前端）
.\build-backend-release.ps1 -PackageType full -Platform linux-amd64 -Version 1.2.25 -WithFrontend -NoPrompt
```

关键参数：

| 参数 | 说明 |
| --- | --- |
| `-PackageType update` / `full` | 升级包 / 完整部署包 |
| `-Platform linux-amd64` 等 | 目标平台（仅前端/仅 SQL 包无平台维度，标记为 `noarch`） |
| `-Components "backend,frontend,sql"` | 按需组合产物组件，或用 `-NoBackend` / `-NoFrontend` / `-NoSql` |
| `-WithFrontend` | 构建前端并打包进产物 |
| `-UsePrebuiltFrontend` | 不构建，直接打包已就绪的 dist |
| `-UpgradeSql <文件名>` | 显式指定升级 SQL（默认取 `sql/upgrade/` 中与版本绑定的那个） |

升级 SQL 必须与版本绑定：打包脚本按 `bugpk_api_upgrade*_v<版本>.sql` 在 `sql/upgrade/` 下查找，且要求文件头部包含

```
-- Result: schema_migrations <目标版本>:0
```

## 测试与验证

```bash
# Go 单元测试与静态检查
go test -count=1 ./...
go vet ./...

# SQL 工件与迁移一致性（Node）
node scripts/release-policy.test.mjs
node scripts/generate-universal-upgrade.test.mjs
node scripts/release-package-platform.test.mjs

# 全量 SQL 是否与 migrations 同步
pwsh scripts/generate-full-sql.ps1 -Check

# 重新生成 SQL
pwsh scripts/generate-full-sql.ps1                                   # 全量包
node scripts/generate-universal-upgrade.mjs <版本>                    # 升级包
```

仓库级还有一整套 PowerShell 验证脚本（`scripts/`），覆盖开源合规检查、全栈验证、并发冒烟、迁移往返等，需配合本机 MySQL / Redis 使用。

## 安全说明

- `configs/config.yaml`、`.env`、`*.pem`、`*.key` 等**已在 `.gitignore` 中排除**，切勿提交。
- 所有密钥类值使用 `openssl rand -hex 32` 级别的随机串，不要复用。
- 生产环境（`APP_ENV=production`）会强制校验密钥强度、Cookie 策略与管理员引导口令；不满足会拒绝启动。
- 开放网关默认禁止访问私有网段上游（`network.allowPrivateUpstreams=false`），仅在可信内网部署时才可打开。
- `trustedProxies` 只填本部署控制的反向代理；`0.0.0.0/0`、`::/0` 这类整族 CIDR 会被拒绝。
- **不要把服务器 / 数据库地址写进仓库**：生产 IP、库主机名、跳板机地址不得出现在源码、配置模板、文档或测试夹具中，示例请用回环地址或文档保留网段（`192.0.2.0/24`、`198.51.100.0/24`、`203.0.113.0/24`）。工作区级的提交前检查会拦下任何未登记的**公网可路由 IPv4**。
- 源码中仅有**两处**开发专用值，二者都是「按设计安全」的，**不要改成构建期注入**：
  - `legacyDevelopmentAdminPassword`：它是**黑名单条目**而非默认口令 —— 用作 `INITIAL_ADMIN_PASSWORD` 会被直接拒绝，同时它是识别并自动轮换历史种子账号所必需的。
  - `developmentJWTSecret`：本地开发兜底签名密钥；`APP_ENV` 为 production / staging 时会被判定为不安全并**拒绝启动**。
- 前端 `VITE_*` 变量在构建期内联进产物，**一律视为公开**，不要写服务端密钥。
- 完整的密钥策略、第三方提供商规则与浏览器侧约定见 [`SECURITY.md`](SECURITY.md)。

## 许可协议

本项目采用 [GNU Affero General Public License v3.0](./LICENSE)（AGPL-3.0）。

AGPL 第 13 条要求：如果你修改本程序并通过网络向用户提供服务，必须向这些用户提供对应源码的获取方式。配套前端以 MIT 协议发布，详见前端仓库 LICENSE。

### 全局水印与用户 MCP（1.2.122）

迁移 156 增加全局盲水印配置与管理权限，默认关闭；157 将有效开放密钥唯一性改为每账号普通/管理员各一把。用户 MCP 地址 `/open-api/user-mcp`，普通开发密钥显式授权后可接入；管理员 MCP 仍为 `/open-api/mcp`，凭据与权限不能混用。升级前停止旧实例；回退 157 遇到两类有效密钥会拒绝执行，不自动吊销。详见 `docs/optimization/watermark-and-user-mcp-2026-12-07.md`。

### 友链申请通知持久化重试（1.2.123）

迁移 158 新增友链申请通知任务表：申请单提交时在同一事务写入申请人回执与管理员审核提醒两类任务，提交后仍即时发送，失败或进程中断后由后台按租约补发。补发复用原通知去重键，不会重复发送；历史申请不自动补发。升级前停止旧实例并备份；回退 158 会删除任务表及其中尚未补发的通知意图。详见 `docs/optimization/friend-link-notification-retry-2026-12-07.md`。

### 管理端补齐用户侧菜单（1.2.124）

迁移 159 修复管理端菜单按 `meta.audience` 过滤后父目录被移除、子页面成为孤儿节点并被丢弃的问题。`PackageMall` 与 `UserServiceSupport` 改为共享目录，管理员侧可见用户套餐购买、我的订单、资产中心、消息中心；纯用户页面（我的工单、公告中心、个人中心）继续保持 user-only。迁移同时补齐 admin 角色对非 user-only 菜单的授权，回退 159 恢复目录的 user-only 标记与重定向，已新增授权按只增不删约定保留。
