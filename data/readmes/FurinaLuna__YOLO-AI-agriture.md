<div align="center">

# 🌱 智慧农作物病虫害监测与诊断系统

**YOLO11 视觉检测 × 大语言模型诊断 × 农业业务管理 —— 一套可落地的开源智慧农业平台**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Spring Boot](https://img.shields.io/badge/Spring%20Boot-2.3.7-6DB33F?logo=springboot&logoColor=white)](#)
[![Vue 3](https://img.shields.io/badge/Vue-3-42b883?logo=vuedotjs&logoColor=white)](#)
[![YOLO11](https://img.shields.io/badge/YOLO-11-00d4ff?logo=yolo&logoColor=black)](#)
[![Python](https://img.shields.io/badge/Python-3.8%20~%203.11-3776AB?logo=python&logoColor=white)](#)
[![软著](https://img.shields.io/badge/软著登记-2026SR0631476-blue)](#-软件著作权)
[![GitHub stars](https://img.shields.io/github/stars/FurinaLuna/YOLO-AI-agriture?style=social)](https://github.com/FurinaLuna/YOLO-AI-agriture/stargazers)

[快速开始](#-快速开始) · [核心功能](#-核心功能) · [系统架构](#-系统架构) · [模型说明](#-模型与识别类别) · [API 文档](docs/api.md) · [部署指南](docs/deployment.md)

</div>

---

## 📖 项目简介

本项目面向**智慧农业 / 数字乡村**场景，将 **YOLO11 目标检测**、**大语言模型农技问答**与**农业业务管理**整合为一个可运行、可二次开发的完整系统：

- 🖼 **图片识别**：上传或拍摄作物叶片，自动检测病虫害并生成防治建议
- 🎥 **视频 / 摄像头识别**：逐帧检测并导出标注视频，Socket.IO 实时推送进度
- 🧪 **病虫害知识库**：覆盖 9 种作物、56 个病虫害类别，含症状与防治方法
- 🚜 **业务管理**：作物档案、农事记录、环境监测、温室控制、采购 / 库存 / 种植管理
- 📊 **数据大屏**：独立大屏页面，展示环境指标、识别统计与产量趋势
- 👥 **权限体系**：管理员 / 普通用户，登录鉴权、用户与菜单管理

> 前后端分离、开箱即用：内置模型权重、数据库脚本与演示数据，按「快速开始」五步即可本地跑通。

<div align="center">
<img src="docs/assets/screenshot-login.jpg" alt="登录页" width="760">
</div>

## ✨ 核心功能

| 模块 | 说明 |
| :--- | :--- |
| 🔍 病虫害识别 | 图片 / 视频 / 摄像头三种方式；YOLO11 多类别检测，可调置信度阈值 |
| 🧠 智能诊断 | 识别结果交给大语言模型，输出病因分析与防治建议（支持流式） |
| 🌡 环境监测 | 温度、湿度、光照、CO₂、土壤 PH / 湿度等实时数据曲线 |
| 🏠 智能温室 | 补光灯、风扇、水泵、遮阳等设备开关与自动策略 |
| 🌾 农事管理 | 作物档案、种植计划、施肥 / 打药 / 灌溉记录 |
| 📦 物资管理 | 采购、入库、库存预警与出入库流水 |
| 📚 病虫害库 | 9 种作物 56 类病虫害图文档案，支持检索 |
| 📈 数据大屏 | ECharts 可视化大屏，汇总识别量、环境与产量数据 |
| 👤 系统管理 | 用户、角色、菜单、图片 / 视频识别记录 |

## 🏗 系统架构

```mermaid
flowchart LR
    subgraph Browser["浏览器"]
        FE["Vue 3 + Element Plus<br/>管理后台 / 数据大屏"]
    end

    FE -- "/api · /files" --> BE["Spring Boot :9999<br/>MyBatis-Plus"]
    FE -- "/flask" --> AI["Flask :5000<br/>YOLO11 + Socket.IO"]
    FE <-. "WebSocket /socket.io" .-> AI

    AI -- "结果上传 + 记录回传" --> BE
    BE --> DB[("MySQL 8<br/>cropdisease")]
    BE --> FS[("本地文件<br/>backend/files")]
    BE --> QW["和风天气 API"]
```

- **前端**：Vue 3 + TypeScript + Vite + Element Plus + Pinia + ECharts
- **后端**：Spring Boot 2.3 + MyBatis-Plus + MySQL，统一 `Result` 响应
- **AI 服务**：Flask + Ultralytics YOLO11 + OpenCV + Flask-SocketIO
- **开发代理**：Vite 将 `/api` → `:9999`、`/flask` → `:5000`，前端无需写死地址

## 🚀 快速开始

### 环境要求

| 依赖 | 版本 | 说明 |
| :--- | :--- | :--- |
| JDK | 8 / 11 / 17 | 推荐 8 或 11 |
| Maven | 3.6+ | 构建后端 |
| Node.js | 16+ | 构建前端 |
| Python | 3.8 ~ 3.11 | AI 服务（3.12+ 依赖兼容性未验证） |
| MySQL | 5.7 / 8.0 | 业务数据库 |
| ffmpeg | 任意 | 视频与摄像头识别需要，可选 |

### 1. 克隆仓库

```bash
git clone https://github.com/FurinaLuna/YOLO-AI-agriture.git
cd YOLO-AI-agriture
```

### 2. 初始化数据库

```bash
mysql -u root -p -e "CREATE DATABASE IF NOT EXISTS cropdisease DEFAULT CHARSET utf8mb4;"
mysql -u root -p cropdisease < database/cropdisease.sql
```

> 也可使用 `scripts/init-db.sh`（Linux/macOS）或 `scripts/init-db.ps1`（Windows）。

### 3. 启动 AI 服务

模型权重已随仓库提供（`ai-service/weights/*.pt`），无需额外下载。

```bash
cd ai-service
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt  # 首次安装较慢，GPU 用户请先装对应 CUDA 版 torch
python main.py                   # http://localhost:5000
```

如需使用自己的权重，替换 `weights/<crop>_best.pt`，或：

```bash
WEIGHTS_BASE_URL=https://your-host/weights ./scripts/download-weights.sh
```

### 4. 启动后端

```bash
cd backend
export DB_USERNAME=root DB_PASSWORD=你的密码   # Windows: set DB_USERNAME=root
mvn spring-boot:run                            # http://localhost:9999
```

常用环境变量：`DB_URL`、`DB_USERNAME`、`DB_PASSWORD`、`SERVER_PORT`、`AI_SERVICE_URL`、`WEATHER_API_KEY`、`FILE_UPLOAD_DIR`。

### 5. 启动前端

```bash
cd frontend
cp .env.example .env.development   # Windows: copy .env.example .env.development
npm install
npm run dev                        # http://localhost:8100
```

打开 <http://localhost:8100>，使用演示账号登录：

| 账号 | 密码 | 角色 |
| :--- | :--- | :--- |
| `admin` | `admin` | 管理员 |
| `user` | `user` | 普通用户 |

> ⚠️ 部署到公网前，请务必修改演示账号密码、数据库密码与各类 API Key。

## 📁 目录结构

```
.
├── frontend/            # Vue 3 前端（views / api / router / stores / theme）
├── backend/             # Spring Boot 后端（controller / entity / mapper / dto）
├── ai-service/          # Flask AI 服务（main.py / predict / weights）
├── database/            # MySQL 建库脚本与演示数据
├── scripts/             # 建库、下载权重、本地启动脚本
├── docs/                # API / 架构 / 部署 / UI 设计文档
└── README.md
```

## 🧠 模型与识别类别

| 权重文件 | 作物 | `kind` | 类别数 |
| :--- | :--- | :--- | :---: |
| `corn_best.pt` | 玉米 | `corn` | 7 |
| `rice_best.pt` | 水稻 | `rice` | 8 |
| `wheat_best.pt` | 小麦 | `wheat` | 8 |
| `potato_best.pt` | 马铃薯 | `potato` | 3 |
| `tomato_best.pt` | 番茄 | `tomato` | 9 |
| `cotton_best.pt` | 棉花 | `cotton` | 5 |
| `apple_best.pt` | 苹果 | `apple` | 4 |
| `grape_best.pt` | 葡萄 | `grape` | 5 |
| `strawberry_best.pt` | 草莓 | `strawberry` | 7 |

- 类别顺序与训练时 `data.yaml` 一致，映射表见 `ai-service/predict/predictImg.py` 的 `KIND_LABELS`
- 新增作物：准备 YOLO 格式数据集 → 参考 `ai-service/train.py` 训练 → 按 `<crop>_best.pt` 放入 `weights/` → 补 `KIND_LABELS`
- 模型基于 [Ultralytics YOLO11](https://github.com/ultralytics/ultralytics)，遵循 **AGPL-3.0**，商用请自行评估合规性

## ⚙️ 配置项

<details>
<summary><b>后端</b>（backend/src/main/resources/application.properties）</summary>

| 配置 | 环境变量 | 默认值 |
| :--- | :--- | :--- |
| 数据库地址 | `DB_URL` | `jdbc:mysql://localhost:3306/cropdisease` |
| 数据库账号 | `DB_USERNAME` | `root` |
| 数据库密码 | `DB_PASSWORD` | — |
| 服务端口 | `SERVER_PORT` | `9999` |
| AI 服务地址 | `AI_SERVICE_URL` | `http://localhost:5000` |
| 天气 Key | `WEATHER_API_KEY` | 空（未配置时天气接口返回 503） |
| 上传目录 | `FILE_UPLOAD_DIR` | `files` |
| 文件访问主机 | `FILE_HOST` | `localhost` |
</details>

<details>
<summary><b>AI 服务</b></summary>

| 环境变量 | 说明 | 默认值 |
| :--- | :--- | :--- |
| `BACKEND_URL` | 回传结果的后端地址 | `http://localhost:9999` |
| `AI_HOST` | 监听地址 | `0.0.0.0` |
| `AI_PORT` | 监听端口 | `5000` |
| `LOG_LEVEL` | 日志级别 | `INFO` |
</details>

<details>
<summary><b>前端</b>（frontend/.env.example）</summary>

| 变量 | 说明 | 默认 |
| :--- | :--- | :--- |
| `VITE_PORT` | 开发端口 | `8100` |
| `VITE_API_DOMAIN` | 后端地址，留空走同源 `/api` | 空 |
| `VITE_AI_DOMAIN` | AI 地址，留空走同源 `/flask` | 空 |
| `VITE_AI_WS_URL` | Socket.IO 地址，留空自动推断 | 空 |
| `VITE_GLM_API_KEY` | 智能问答大模型 Key（建议生产改为后端代理） | 空 |
</details>

## 📡 主要接口

| 服务 | 接口 | 说明 |
| :--- | :--- | :--- |
| 后端 | `POST /user/login` | 登录 |
| 后端 | `POST /flask/predict` | 图片识别（转发 AI 并落库） |
| 后端 | `GET /file_names` 等 | 各业务模块 CRUD |
| 后端 | `GET /files/{flag}` | 文件访问 / 预览 |
| AI | `POST /predictImg` | 图片识别 |
| AI | `GET /predictVideo` / `GET /predictCamera` | 视频 / 摄像头流式识别 |
| AI | `GET /file_names` / `GET /stopCamera` | 权重列表 / 停止摄像头 |

完整参数与响应示例见 **[docs/api.md](docs/api.md)**。

## 🖥 部署

生产环境推荐 **Nginx 同源反向代理**：`/api` → 后端、`/flask` → AI、`/socket.io/` → AI、`/files` → 后端；
AI 服务使用 `gunicorn -k eventlet -w 1 main:app` 承载 Socket.IO。

- 完整 Nginx 配置、systemd 托管、环境变量与检查清单：[docs/deployment.md](docs/deployment.md)
- 架构与数据流转：[docs/architecture.md](docs/architecture.md)
- UI 设计规范：[docs/ui-design.md](docs/ui-design.md)

## ❓ 常见问题

<details>
<summary>识别提示「置信度低于阈值」？</summary>

调低前端置信度滑动条（默认 0.5），或确认所选权重与作物 `kind` 一致。
</details>

<details>
<summary>视频识别没有输出？</summary>

安装 ffmpeg 并加入 `PATH`（`ffmpeg -version` 验证），同时确认 `ai-service/runs/video/` 可写。
</details>

<details>
<summary>摄像头页面打不开？</summary>

浏览器仅在 `https` 或 `localhost` 下允许访问摄像头，生产环境请配置 HTTPS。
</details>

<details>
<summary>天气接口 503？</summary>

未配置 `WEATHER_API_KEY`。到 [和风天气控制台](https://dev.qweather.com/) 申请后写入环境变量。
</details>

<details>
<summary>上传大文件失败？</summary>

同时放宽后端 `spring.servlet.multipart.max-file-size` 与 Nginx `client_max_body_size`。
</details>

## 🤝 贡献

欢迎 Issue / PR：Bug 反馈请附复现步骤、日志与运行环境；新增模型请说明数据集与类别顺序。
详见 [CONTRIBUTING.md](CONTRIBUTING.md)。如果这个项目对你有帮助，点一个 ⭐ 是最好的支持。

## 📄 软件著作权

本项目已取得中华人民共和国国家版权局**计算机软件著作权登记**：

- 软件名称：基于YOLO与大语言模型的智慧农作物病虫害监测与诊断系统 V1.0
- 登记号：**2026SR0631476** ｜ 证书号：软著登字第 17845757 号
- 证书文件：[docs/assets/software-copyright.pdf](docs/assets/software-copyright.pdf)

<div align="center">
<img src="docs/assets/software-copyright-preview.jpg" width="420" alt="计算机软件著作权登记证书">
</div>

## 📜 License

[MIT](LICENSE) © 2026 FurinaLuna

> 第三方组件版权归原作者所有：Ultralytics YOLO11（AGPL-3.0）、Spring Boot、Vue、Element Plus、ECharts、和风天气 API 等。

<div align="center">

如果项目对你有帮助，欢迎 ⭐ Star 与 Fork 支持持续维护 🙌

</div>
