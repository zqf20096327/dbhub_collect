# 数据库系统课程实验（第 19 组）

北京科技大学 · 计算机与通信工程 · 物联241

| 项目 | 信息 |
| --- | --- |
| 课程 | 数据库系统（2026—2027 学年） |
| 组号 | 19 |
| 姓名 | 刘文盛 |
| 学号 | U202442515 |
| 班级 | 物联241 |
| 小组成员 | 刘文盛、吴尹珂、范先锋、雷佳锜 |

本仓库用于提交数据库系统课程的三个实验：Web 三层应用、DBMS 实现、数据库源码阅读分析，同时提供实验报告、汇报 PPT、源码与实验截图。

## 仓库结构

| 路径 | 内容 |
| --- | --- |
| [`reports/`](reports/) | 实验报告1（个人，118 页，含 33 个课后实验与 66 张截图）、实验报告2（小组，142 页）的 DOCX 与 PDF |
| [`slides/`](slides/) | 实验2《DBMS 系统实现》、实验3《PostgreSQL 源码阅读分析》翻转课堂 PPT |
| [`webapp/`](webapp/) | **EduAdmin 教务管理 Web 三层应用**：Flask 3.1 + openGauss + Docker，含 `Dockerfile`、`docker-compose.yml`、`sql/` 与完整文档 |
| [`dbms/`](dbms/) | MiniDBMS：Python 实现的存储、B+Tree、SQL、查询优化、2PL 与 ARIES 恢复，含 241 个 pytest 用例与文档 |
| [`pg-source-reading/`](pg-source-reading/) | PostgreSQL 14.11 源码阅读笔记、编译脚本与 gdb 调试记录 |
| [`labs/`](labs/) | 报告1 的正文源文件：33 个课后实验的问题记录与项目正文 |
| [`screenshots/`](screenshots/) | 实验现场截图（81 张） |
| [`docs/交付清单.md`](docs/交付清单.md) | 交付清单、文件校验与已知缺口 |

## Docker 应用：EduAdmin

`webapp/` 是实验1的完整可运行工程，后端访问国产数据库 openGauss，使用 Docker Compose 封装。

### 一键启动

```bash
git clone https://github.com/Ashineqq/database-system-labs.git
cd database-system-labs/webapp
docker compose up -d --build
```

首次启动会自动完成：

1. `opengauss` 容器初始化 `edu_admin`、`edu_app` 角色与 `webapp_db`；
2. `app` 容器等待数据库 healthy，执行 `manage.py init-db --if-empty` 建表灌数；
3. waitress 在容器内 `0.0.0.0:8000` 启动应用。

默认映射端口为 `5432`（数据库）与 `8000`（应用）。若本机端口被占用，可覆盖：

```bash
OPENGAUSS_HOST_PORT=15432 APP_HOST_PORT=18000 docker compose up -d --build
```

启动后访问：

- 应用：<http://127.0.0.1:8000>
- 健康检查：<http://127.0.0.1:8000/healthz>（返回数据库真实连通状态）
- 演示账号：`admin` / `Admin@123`

### 关键文件

| 文件 | 说明 |
| --- | --- |
| [`webapp/Dockerfile`](webapp/Dockerfile) | `python:3.11-slim`，非 root `appuser(10001)`，带健康检查 |
| [`webapp/docker-compose.yml`](webapp/docker-compose.yml) | openGauss 5.0.0 + 应用两个服务，数据卷与 healthcheck |
| [`webapp/sql/schema.sql`](webapp/sql/schema.sql) | 8 张业务表、3 个视图、14 个索引 |
| [`webapp/sql/seed.sql`](webapp/sql/seed.sql) | 演示数据（5 院系、36 学生、24 教学班、154 条选课） |
| [`webapp/docs/deployment.md`](webapp/docs/deployment.md) | 本机 venv 与 Docker Compose 两条部署路径 |
| [`webapp/docs/testing.md`](webapp/docs/testing.md) | 24 条页面与接口测试记录 |

> 实验报告1 第 7.1 节已写明本仓库链接与 `webapp/` 路径，满足课程对「Docker 应用源文件需提供网盘或 GitHub 等链接」的要求。

## 复现其他实验

### MiniDBMS

```bash
cd dbms
python -m pytest -q          # 241 个用例
python -m dbms               # 进入交互式 SQL 终端
```

### PostgreSQL 源码阅读

`pg-source-reading/build/bootstrap.sh` 为 Ubuntu 22.04 下的依赖安装与编译脚本，`build/build-log.md`、`build/gdb-sessions.md` 记录了 PostgreSQL 14.11 的编译参数与 gdb 断点会话。

## 说明

- 课程原始教材、ISO、VM 镜像与 `databaseWork2026-2027/` 未上传，原因是体积与版权；仓库只保留本人/本组产生的代码、报告、笔记与截图。
- 报告2 封面中吴尹珂、范先锋、雷佳锜的学号与班级因未提供而留空，提交前可由本人补填。
- 本仓库内容仅用于课程实验提交与学习交流。
