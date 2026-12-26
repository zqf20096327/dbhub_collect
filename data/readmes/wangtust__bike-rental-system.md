# 公共自行车租赁管理系统

西安交通大学《数据库前沿技术》小作业，选课序号21，需求编号1：城市公共自行车租赁管理系统。

项目统一使用 **OceanBase Database**。前端为 Next.js，后端为 FastAPI、SQLAlchemy 和 PyMySQL，实现用户、射频卡、自行车、充值终端管理，以及租车、归还扣费、充值和历史记录查询。

## 本机启动

当前 OceanBase 社区版容器为 `bike-oceanbase-course`，连接地址 `127.0.0.1:2883`，租户账户 `root@test`，数据库 `bike_rental_course`。私有配置保存在 `.env.oceanbase`；启动时复制到 `.env`，请勿提交密码文件。

已安装依赖时，从项目根目录执行：

```bash
bash start_local.sh
```

该命令启动 OceanBase 容器及前后端。也可以直接执行 `bash scripts/start_course.sh`。如果数据库已启动、只需要启动应用，执行 `bash start_ob_local.sh`。

- 前端：http://localhost:3001
- API文档：http://localhost:8000/docs
- 演示账号：`admin` / `admin123`

首次安装应用依赖：

```bash
python3 -m venv backend/.venv
backend/.venv/bin/python -m pip install -r backend/requirements.txt
(cd frontend && npm install)
```

部署文件 `compose.experiments.yml` 使用持久化数据卷。停止数据库并保留数据：

```bash
sudo docker compose --env-file .env.oceanbase -f compose.experiments.yml stop
```

`compose.yml` 是包含数据库、后端、前端的另一套完整容器部署，使用独立数据卷及端口配置；本机课程数据和实验使用 `compose.experiments.yml`。

## 课程实验与报告

```bash
bash scripts/run_course.sh
```

包括六表CRUD、每表10万条批量数据、索引及多表JOIN优化、1/10/100客户端并发控制、数据结构变更与恢复，以及B+树、冲突可串行性判别和Paxos算法测试。恢复实验适合造数前的小数据；重复整套实验前请归档已有结果并评估导出耗时。

结果保存在 `results/course/`，报告和图片保存在 `report/`。报告使用用户提供的 XJTU LaTeX 模板副本：

```bash
backend/.venv/bin/python scripts/course_report.py
backend/.venv/bin/python scripts/course_latex.py
make -C report/latex
```

PDF构建输出为 `report/latex/build/main.pdf`。详细步骤见 [实验说明](report/EXPERIMENT_GUIDE.md)。

## 目录

| 目录 | 内容 |
| --- | --- |
| `backend/` | API、业务事务和测试 |
| `frontend/` | 管理界面 |
| `database/` | OceanBase SQL |
| `algorithms/` | 数据库核心算法 |
| `scripts/` | 启动、实验和报告生成 |
| `docs/` | 数据库设计 |
| `report/latex/` | LaTeX报告源文件 |
| `results/course/` | 实测结果与日志 |

SQLite仅用于显式指定临时数据库的单元测试；应用启动和正式实验均使用OceanBase，不再默认回退到本地文件数据库。
