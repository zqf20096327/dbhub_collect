<div align="center">

<img src="./public/antd-logo.svg" alt="映物 Studio 工作台图标" width="96" height="96" />

# 映物 Studio · AI 商拍

**上传一张商品图，先确认拍摄方案，再生成纯商品图和人物使用图。**

<p>
  <img src="https://img.shields.io/badge/Node.js-22.12%2B-339933" alt="Node.js 22.12+" />
  <img src="https://img.shields.io/badge/Express-5-000000" alt="Express 5" />
  <img src="https://img.shields.io/badge/React-19-61DAFB" alt="React 19" />
  <img src="https://img.shields.io/badge/Vite-7-646CFF" alt="Vite 7" />
  <img src="https://img.shields.io/badge/SQLite-3-003B57" alt="SQLite 3" />
  <img src="https://img.shields.io/badge/Docker-Compose-2496ED" alt="Docker Compose" />
</p>

[操作演示](#-操作演示) · [快速开始](#-快速开始) · [Docker 部署](#-docker-部署) · [API](#-api)

</div>

---

在工作台左侧上传原图，选好画幅、场景和张数，点击 **「分析并规划」**。右侧画布会列出商品特征和每张照片的拍摄方案。你可以逐张调整布景、构图和光线，再点击 **「确认方案并生成」**。

> 💡 在 **「补充要求」** 里写整组照片的风格，比如「自然光，突出橘红色釉面的光泽」。只想给一张图加道具，就在它的 **「场景描述」** 里加上「左下角放一只可颂」。

## 🎬 操作演示

![在映物 Studio 上传马克杯原图，修改窗边早餐的拍摄方案，预览成片并选择打包下载](./media/demo.gif)

演示录自工作台，使用预置的模型响应，通过 API [逐张生成](#逐张生成) 4 张静物照和 4 张人物使用照。

## 📊 工作流程

```mermaid
flowchart LR
    A["上传商品图"] --> B["识别商品<br/>规划场景"]
    B --> C["编辑方案<br/>确认生成"]
    C --> D["按场景生图"]
    D -->|成功| E["预览成片"]
    D -->|失败| F["重试这一张"]
    F --> D
    E --> G["单张 PNG<br/>打包 ZIP"]
```

## ✨ 功能特性

| 功能 | 说明 |
| --- | --- |
| 📷 商品识别 | 上传一张 JPG、PNG 或 WebP 图片，最大 12 MB。视觉模型识别商品的外形、材质和标识。 |
| 🖼️ 画幅选择 | 支持 `1:1`、`3:4`、`4:3`、`2:3`、`3:2`、`16:9` 和 `9:16`，默认 `3:4`。 |
| 🎭 场景搭配 | 可选「纯商品」「人物使用」「商品 + 人物」。混合模式下两类平分张数，奇数时纯商品图多一张。 |
| ✍️ 方案编辑 | 网页可选 1–8 张，整组要求最多 500 字。每张图的标题和描述可以单独修改。 |
| 🔄 单张重试 | 某张图生成失败后，可修改描述再点「重试这一张」，保留已完成的成片。 |
| 📦 预览与导出 | 点击缩略图放大预览，按 `Esc` 关闭。可单独下载 PNG，或将已完成的图片打包为 ZIP。 |
| 🗂️ 我的记录 | 登录后可查看当前账号最近更新的 100 条拍摄记录，点击缩略图重新打开成片。 |

## 🧱 技术栈

| 层 | 技术 |
| --- | --- |
| 🎨 前端 | React 19 · Vite 7 · Lucide React · CSS |
| ⚙️ 后端 | Node.js · Express 5 · Multer · Zod · express-rate-limit |
| 🤖 模型 | 通过 OpenAI 兼容的 Chat Completions 接口分别调用视觉模型和生图模型 |
| 📸 图像与导出 | Sharp 处理原图并按画幅裁切成片，Archiver 打包 ZIP |
| 💾 存储 | SQLite 保存账号、会话和请求记录，文件系统保存原图、任务 JSON 和成片 |

## 📁 目录结构

```text
src/                 # React 工作台、登录页、历史记录与样式
public/              # 工作台图标等静态资源
server/index.js      # HTTP 接口、任务队列、文件下载与前端托管
server/model.js      # 商品分析、场景分配、方案校验与生图
server/accounts.js   # 账号、会话与拍摄记录
tests/               # 账号和模型测试
media/               # README 操作演示
data/                # 默认运行目录，首次启动时创建，Git 已忽略
.env.example         # 环境变量模板
vite.config.js       # 开发服务器与 API 代理
Dockerfile           # 生产镜像构建
docker-compose.yml   # 端口映射与数据卷
```

## 🚀 快速开始

### 1. 下载项目并配置模型

```bash
git clone https://github.com/VenusAs/yingwu-product-studio.git
cd yingwu-product-studio
cp -n .env.example .env
```

首次启动前，编辑项目根目录的 `.env`，至少修改以下两项。

| 变量 | 需要填写的内容 |
| --- | --- |
| `AIHUBMIX_API_KEY` | 可调用视觉模型和生图模型的密钥。默认使用 AIHubMix，其他服务见[模型配置](#模型配置)。 |
| `APP_PASSWORD` | 将模板中的占位密码换成至少 12 个字符的强密码，用于创建 `admin` 账号。 |

> ⚠️ 已有 `.env` 时请直接编辑。请勿将密钥、密码或 `data/` 中的用户数据提交到仓库。

### 2. 启动工作台

本地运行推荐 **Node.js 24** 或 **22.x（至少 22.13）**，并安装 npm。使用 [Docker 部署](#-docker-部署) 可跳过本地安装。

如果使用 [`package.json`](./package.json) 声明的最低版本 Node.js 22.12.0，请先在终端执行 `export NODE_OPTIONS=--experimental-sqlite`，以启用后端和测试需要的 [`node:sqlite`](https://nodejs.org/api/sqlite.html#sqlite)。

```bash
npm ci
npm run build
npm start
```

打开 <http://127.0.0.1:3000>，用 `admin` 和刚设置的密码登录，也可点击「没有账号？注册」创建个人账号。

> ⚠️ **在网页上试拍时，建议把数量从默认的 8 张改成 1 张。** 当前版本同时生成多张图片时，后端可能因多个场景写入同一个临时文件而退出。需要整组图片时，可通过 API [逐张生成](#逐张生成)。

### 3. 本地开发（可选）

开发时先停止 `npm start`，在两个终端中分别运行以下命令。

| 终端 | 命令 | 默认地址 |
| --- | --- | --- |
| 后端 | `npm run server` | <http://127.0.0.1:3000> |
| 前端 | `npm run dev` | <http://127.0.0.1:5173> |

打开 Vite 在终端中显示的地址。前端通过 [`vite.config.js`](./vite.config.js) 将 `/api` 请求转发给后端，修改后端端口时请同步修改代理地址。

## ⚙️ 配置

### 模型配置

视觉模型需要支持图片输入和 JSON 输出，生图模型需要支持参考图输入并返回图片数据。两者共用同一个 HTTPS 服务地址和密钥。

| 变量 | 用途 | 默认值 |
| --- | --- | --- |
| `AIHUBMIX_API_KEY` | 模型密钥，也可用 `OPENAI_API_KEY` | 空 |
| `AIHUBMIX_BASE_URL` | 接口根地址，程序会追加 `/chat/completions` | `https://aihubmix.com/v1` |
| `VISION_MODEL` | 分析商品并返回拍摄方案 | `gemini-3.1-flash-lite-nothink` |
| `IMAGE_MODEL` | 根据原图和单张场景描述生成图片 | `gemini-3.1-flash-image` |
| `AIHUBMIX_FALLBACK_IPS` | 仅用于 `aihubmix.com`，优先尝试列表中的 IP，再尝试域名 | `128.121.146.228` |

使用 `OPENAI_BASE_URL` 时，请先清空模板中的 `AIHUBMIX_BASE_URL`，后者优先。更换服务时也要填写对应的两个模型名称。

### 服务与存储

| 变量 | 用途 | 默认值 |
| --- | --- | --- |
| `APP_PASSWORD` | 仅在 `admin` 不存在时设置初始密码。更改该值不会重置已有密码。 | 需替换占位值 |
| `HTTP_PORT` | 后端监听端口 | `3000` |
| `COOKIE_SECURE` | 通过 HTTPS 访问时可设为 `true` | `false` |
| `MAX_IMAGES` | 后端单次任务的张数上限，网页最多可选 8 张 | `8` |
| `MAX_ACTIVE_JOBS` | 分析和生图共享的并发模型调用上限 | `2` |
| `DATA_DIR` | 存放 `studio.db`、`uploads/` 和 `jobs/` 的目录 | `./data` |

[配置模板](./.env.example) 中的 `GEMINI_BASE_URL`、`IMAGE_SIZE` 和 `PUBLIC_ORIGIN` 目前未被服务读取。各画幅的输出尺寸见 [`server/model.js`](./server/model.js)。

## 📡 API

注册和登录成功后，服务端会设置有效期为 7 天的 `studio_session` Cookie。访问拍摄任务、图片和历史记录时需携带该 Cookie。

| 方法 | 路径 | 说明 |
| --- | --- | --- |
| GET | `/api/health` | 查看服务状态、模型名称及密钥和初始密码的配置状态 |
| POST | `/api/register` | 提交 `username` 和 `password`，注册并登录 |
| POST | `/api/login` | 使用账号和密码登录 |
| GET | `/api/session` | 查询登录状态与当前用户名 |
| POST | `/api/logout` | 注销会话 |
| POST | `/api/jobs` | 上传商品图并启动分析，返回任务 `id` |
| GET | `/api/jobs/{id}` | 查询商品特征、场景方案及逐张生成状态 |
| PATCH | `/api/jobs/{id}` | 提交 `scenes` 数组，每项包含 `id`、`title` 和 `description` |
| POST | `/api/jobs/{id}/generate` | 生成未完成的场景，传入 `sceneIds` 数组可指定要重试的场景 |
| GET | `/api/jobs/{id}/scenes/{sceneId}/image` | 获取单张 PNG |
| GET | `/api/jobs/{id}/archive` | 下载已完成图片的 ZIP 压缩包 |
| GET | `/api/logs` | 查看当前账号的拍摄记录 |

创建任务时使用 `multipart/form-data`，提交 `image`、`ratio`、`type`、`count` 和可选的 `brief`。`type` 可取 `product`（纯商品）、`human`（人物使用）或 `both`（混合）。

### 逐张生成

分析和生成请求都会返回 `202`，表示服务端已接收任务。要在同一任务中逐张生成并打包，可按以下顺序调用接口。

1. 创建任务后轮询 `GET /api/jobs/{id}`，等待 `status` 变为 `planned`。如需修改拍摄方案，先用 `PATCH` 保存。
2. 调用 `POST /api/jobs/{id}/generate`，每次只传一个场景 ID，例如 `{"sceneIds":["<sceneId>"]}`。
3. 等任务回到 `done`，检查该场景的 `ready` 和 `error`。确认完成后再提交下一张。
4. 所有场景都就绪后，访问 `GET /api/jobs/{id}/archive` 下载整组图片。

## 🐳 Docker 部署

完成[下载和配置](#1-下载项目并配置模型)后，在项目根目录运行以下命令。

```bash
docker compose up -d --build
```

打开 <http://localhost:8791>。默认将宿主机的 `8791` 端口映射到容器的 `3000` 端口，数据卷 `studio-data` 挂载到 `/app/data`。更改容器内端口或数据目录时，请同步调整 [Compose 配置](./docker-compose.yml)。

> ⚠️ 工作台默认开放注册，所有账号共用服务端的模型密钥。部署到公网前，请限制访问范围，并确认上传的商品图片可以发送给所配置的模型服务。

## 🧪 测试

```bash
npm test
```

测试覆盖密码校验、会话、账号间的记录隔离、场景分配、方案解析和图片处理。测试使用模拟响应，无需真实密钥。

服务启动后，可在另一个终端检查本地配置。Docker 部署时将端口换为 `8791`。

```bash
curl http://127.0.0.1:3000/api/health
```

返回的 `configured` 表示已填写模型密钥，实际调用能否成功还取决于密钥权限和模型可用性。
