# 高校实验室设备借用管理系统

数据库系统实验项目：Flask + openGauss 5.0.0 + Docker Compose。

## 功能

- 学生：查看设备、提交借用申请、查看审批状态
- 教师：审批/驳回申请、归还登记、查看统计
- 管理员：设备台账、审批、归还、维修登记、统计
- 数据库事务：审批时按设备编号升序 `SELECT ... FOR UPDATE` 锁定库存，任一设备不足则整单回滚

## 目录

```
lab_equipment/
├── app.py                 # Flask 路由与业务逻辑
├── db.py                  # psycopg2 连接池
├── init_db.py             # 建库、建表、演示数据
├── schema.sql             # 表结构、约束、索引
├── templates/             # Jinja2 页面
├── static/style.css
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## 本地运行

1. 启动 openGauss，确认 5432 可连接。
2. 安装依赖：

```bash
pip install -r requirements.txt
```

3. 建库和演示数据（默认连接 `127.0.0.1:5432`，用户 `gaussdb`）：

```bash
set DB_PASSWORD=你的密码
python init_db.py
```

4. 启动：

```bash
python app.py
```

浏览器打开 <http://127.0.0.1:8000>。

## Docker Compose 部署

```bash
docker compose up -d --build
```

- Web：<http://127.0.0.1:5000>
- 数据库：`127.0.0.1:15432`，库名 `lab_equipment`
- 首次启动由 `init_db.py` 自动建库、建表、写入演示数据

停止并保留数据：

```bash
docker compose down
```

彻底删除数据卷：

```bash
docker compose down -v
```

## 演示账号

| 角色 | 用户名 | 密码 |
| --- | --- | --- |
| 学生 | student | student123 |
| 教师 | teacher | teacher123 |
| 管理员 | admin | admin123 |

## 数据库设计

核心表：`app_user`、`lab`、`category`、`equipment`、`borrow_apply`、`borrow_item`、`maintenance`。

关键约束：

- `equipment.available_qty <= total_qty`
- `borrow_apply.end_date >= start_date`
- `borrow_item.qty > 0`
- 借用明细对 `(apply_id, equipment_id)` 唯一

## 环境变量

| 变量 | 默认值 | 说明 |
| --- | --- | --- |
| `DB_HOST` | 127.0.0.1 | 数据库地址 |
| `DB_PORT` | 5432 | 数据库端口 |
| `DB_NAME` | lab_equipment | 业务库 |
| `DB_ADMIN_NAME` | postgres | 建库时连接的管理库 |
| `DB_USER` | gaussdb | 数据库用户 |
| `DB_PASSWORD` | App@12345 | 数据库密码 |
| `SECRET_KEY` | dev-only-change-me | Flask 会话密钥 |
| `PORT` | 8000 | Web 端口 |

## 说明

本项目用于数据库系统实验演示，未实现 HTTPS、CSRF Token、验证码、细粒度审计等生产级安全能力。部署到公网前应更换密码和 `SECRET_KEY`，并在反向代理层启用 HTTPS。
