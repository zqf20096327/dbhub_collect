# footprint-workbench

个人数字足迹自查与公开信息聚合工作台（OSINT Workbench）。采用 **L1（无状态容器运行环境）+ L2（统一 SQLite 数据模型）** 分层架构。

一句话概括：各开源工具负责「收集」，本项目的 `adapters/` 负责「归一化与幂等去重」，所有公开线索统一落入同一个 SQLite，支持多规则自动关联、交互式网页排查、人工复核标注以及离线 HTML 报告导出。

> **合规与使用边界声明（重要）**
> - 本项目定位是**个人数字足迹自查工具**（检查自己的网名、邮箱、公开照片在互联网上暴露了多少信息）与**合法授权的安全研究**，不是“查人/开盒”工具。
> - 只处理**公开可访问**的信息，不查询、不存储、不接入任何泄露数据库或非公开接口。
> - 所有“是否同一人/同一资产”的关联边仅为候选线索，**必须人工复核**，不得直接作为结论使用。
> - 请严格遵守当地法律法规（如《中华人民共和国个人信息保护法》及《刑法》第 253 条之一），严禁针对特定自然人进行未经授权的画像聚合或隐私收集。

---

## 目录结构

```text
footprint-workbench/
├─ docker/
│  └─ Dockerfile           L1：镜像定义（开源工具 + Python 运行时）
├─ db/
│  └─ schema.sql           L2：实体 / 观测 / 关联 / 任务 / 标注表与视图
├─ adapters/               各工具原始产出 → 归一化实体/观测/关联（支持幂等去重）
│  ├─ base.py              共用底座（Case 类：entity / obs / link / 域名归一化）
│  ├─ maigret.py           用户名横向枚举（含头像/简介等公开资料提取）
│  ├─ holehe.py            邮箱注册检测（支持 txt / csv）
│  ├─ exiftool.py          照片 EXIF（GPS 坐标 / 相机设备指纹）
│  ├─ spiderfoot.py        域名 / 邮箱 / 资产 CSV
│  └─ douyin.py            社媒适配器骨架（默认关闭，按实际结构启用）
├─ pipeline/
│  ├─ case.py              建案件、查看概况、路径管理
│  ├─ import_all.py        批量导入 raw/ 到 case.db
│  ├─ link.py              多规则关联引擎（头像 pHash / 同站 / 同设备 / 邮箱域名）
│  └─ report.py            生成自包含离线 HTML 报告（含人工复核结论与页内检索）
├─ web/                    工作台服务端 + 无构建链单页前端
│  ├─ app.py               FastAPI 接口（案件/Raw上传/实体/图谱/标注/导出/SSE）
│  ├─ jobs.py              后台任务执行（参数列表安全启动 + 进程组中止 + SSE）
│  └─ static/              5 视图单页前端（含离线 Canvas 力导向图兜底）
├─ cases/                  案件数据（每案独立目录，已 .gitignore 屏蔽）
├─ report/                 生成的 HTML 报告与 CSV/JSON 导出（按案件分子目录，已 .gitignore）
├─ tests/
│  └─ test_workbench.py    零外部依赖单元测试
└─ scripts/
   ├─ ui.ps1               工作台：启动 / 停止 / 状态 / 日志
   ├─ run.ps1              宿主入口：进入容器 shell
   ├─ audit.ps1            命令行一键跑：建案 → 抓取 → 导入 → 关联 → 报告
   ├─ selfcheck.py         容器内自检（依赖/模块/路由/案件）
   └─ demo.py              离线假数据跑通全链路（验证用）
```

**分层原则**：代码和数据全部留在宿主机（通过 volume 挂载进容器），容器保持无状态；修改 adapter 或前端无需 rebuild，删容器不丢数据。

---

## 快速开始

### 0. 构建镜像（首次约 5–10 分钟）

```powershell
git clone https://github.com/<your-username>/footprint-workbench.git
cd footprint-workbench
docker build -t footprint-workbench -f docker\Dockerfile .
```

### 1. 离线自检与单元测试（无需 Docker / 无需联网）

```powershell
# 运行单元测试
python -m unittest discover -s tests -v

# 用假数据跑通 schema → import → link → report 全链路
python scripts\demo.py
```

演示报告会自动生成在 `report/_DEMO/report.html`。

### 2. 启动图形工作台（推荐）

```powershell
.\scripts\ui.ps1
```

服务仅绑定宿主回环 `http://127.0.0.1:8090`（不对外暴露），启动后自动打开浏览器。

```powershell
.\scripts\ui.ps1 status   # 查看状态
.\scripts\ui.ps1 logs     # 查看日志
.\scripts\ui.ps1 stop     # 停止服务
```

### 3. 命令行一键跑（可选）

```powershell
.\scripts\audit.ps1 MY_HANDLE
.\scripts\audit.ps1 MY_HANDLE -Email me@example.com -TopSites 300
.\scripts\audit.ps1 MY_HANDLE -Proxy socks5://host.docker.internal:1080
```

---

## 工作台功能（`web/`）

| 视图 | 用途 | 核心能力 |
|---|---|---|
| **总览** | 案件仪表盘与 Raw 文件管理 | KPI 概览、复核进度条、可点击跳转的类型/来源分布图、**拖拽上传/删除** `raw/` 原始文件 |
| **运行** | 在线执行工具与流水线 | `maigret`、`holehe`、`exiftool`、`import`、`link`、`report` 及 **⚡ 一键流水线**；SSE 实时日志、关键字过滤、进程组中止、任务历史回看 |
| **结果** | 实体检索与明细排查 | 多维筛选（类型/来源/标注状态/仅多源/排序/全文检索）、内联标注、关联跳转、头像预览、GPS 地图跳转、一键导出 **CSV / JSON** |
| **关联图** | 实体关系可视化 | 类型图例显隐、关系与最小权重滑块过滤、节点检查器内联标注、导出 PNG；CDN 不可达时自动切换内置**离线 Canvas 力导向画布** |
| **标注** | 人工复核队列（核心） | 左列表 + 右实时证据预览，支持快捷键（`↑`/`↓` 或 `j`/`k` 切换，`1` 确认、`2` 排除、`3` 存疑、`0` 清除），备注自动持久化 |

所有生成的 HTML 报告和导出的 CSV/JSON 均保存在 `report/<案件名>/` 目录下。

---

## 数据模型与关联规则

### 核心表（`db/schema.sql`）

| 表 | 含义 | 关键字段 |
|---|---|---|
| `entities` | 归一化实体 | `kind`（`account`/`email`/`phone`/`person`/`domain`/`location`/`image`/`org`）、`value`、`label` |
| `observations` | 工具观测到的事实（幂等去重） | `source`、`field`、`value`、`url`、`confidence` |
| `links` | 两个实体之间的无向候选边 | `kind`、`weight`、`evidence`（JSON） |
| `annotations` | 人工复核结论（持久化保留） | `verdict`（`confirm`/`exclude`/`unknown`）、`note` |
| `jobs` | 后台任务执行记录 | `tool`、`params`、`status`、`exit_code`、`started_at`、`finished_at` |

### 多规则关联引擎（`pipeline/link.py`）

- `same_avatar`：并发下载头像并计算 pHash 距离（支持代理与阈值调节）
- `same_site`：跨工具对齐同一归一化域名下的账号实体（如 `holehe` 与 `maigret`）
- `same_device`：关联共享同一相机序列号或相同品牌+型号的照片实体
- `email_domain`：将自定义域名邮箱与案件内匹配的 `domain` 实体关联（自动跳过公共免费邮箱域）

---

## 扩展新的 Adapter

1. 复制 `adapters/maigret.py` 并重命名；
2. 仅通过 `case.entity()`、`case.obs()`、`case.link()` 写入归一化数据；
3. 在 `pipeline/import_all.py` 的 `REGISTRY` 与 `pipeline/case.py` 的 `RAW_SLOTS` 中登记目录名。

---

## 能力边界

**能回答的：**
- 某个用户名在哪些公开网站存在主页
- 某个邮箱在哪些支持的网站注册过账号
- 公开照片中是否残留 GPS 坐标与拍摄设备信息
- 不同平台的公开账号是否存在头像相似、同站或同设备指纹等候选关联

**不能回答的：**
- 手机号 → 真实姓名
- 姓名 → 身份证号 / 家庭住址
- 任何依赖平台内部接口或泄露数据库的数据

---

## 许可证

本项目基于 [MIT License](LICENSE) 开源。
