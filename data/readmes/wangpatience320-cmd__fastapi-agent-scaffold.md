# FastAPI 后端脚手架

从原项目抽取的 Python 3.11 后端起点，保留了分层结构、统一响应和请求追踪、JWT 与角色鉴权、SQLAlchemy、可选 Redis，以及 LangGraph 对话和知识检索。示例使用通用账号和 Markdown 文档，适合复制后接入新项目的业务模块。

## 本地启动

在项目根目录打开 PowerShell。默认使用 SQLite，无需启动 Docker 或配置模型服务。请使用 Python 3.11。如果 `python` 命令指向 Windows 应用商店别名，将下方 `$bootstrapPython` 改为已安装的 Python 3.11 可执行文件路径。

```powershell
$bootstrapPython = 'python'
# Windows 用户安装的常见路径
# $bootstrapPython = Join-Path $env:LOCALAPPDATA 'Programs\Python\Python311\python.exe'
& $bootstrapPython -m venv .venv
$scaffoldPython = '.\.venv\Scripts\python.exe'
& $scaffoldPython -m pip install -r requirements.txt
Copy-Item .env.example .env
& $scaffoldPython -c "import secrets; print(secrets.token_urlsafe(48))"
```

将最后一条命令生成的随机值写入 `.env` 的 `JWT_SECRET`，然后初始化数据库并创建账号。创建账号时会提示输入密码。

```powershell
& $scaffoldPython -m scripts.init_db
& $scaffoldPython -m scripts.create_user developer --role admin
& $scaffoldPython -m scripts.run --reload
```

打开 [API 文档](http://127.0.0.1:8000/api/docs)。调用 `POST /api/auth/login` 获取 `data.access_token`，在文档的 `Authorize` 中填入该 Token，即可调试 `GET /api/auth/me` 和 `POST /api/chat`。

`GET /api/health` 检查进程存活。`GET /api/ready` 检查数据库可达且初始化表存在，并报告 Redis 状态。请求可传入 `X-Trace-Id`，响应头和响应体返回同一个追踪 ID。

## Agent 与知识库

`POST /api/chat` 的默认模式是 `rag`。可以用下面的请求体验本地检索。

```json
{"agent_type":"rag","message":"怎样修改 Markdown 知识库目录？"}
```

- `rag` 在 `KNOWLEDGE_DIR` 下检索 UTF-8 Markdown，返回片段及出处。配置模型后会基于片段生成回答，未配置时直接返回相关片段。文档变更后重启服务以重建索引。
- `chat` 直接调用 OpenAI 兼容的对话模型。两种模式共用 `LLM_BASE_URL`、`LLM_API_KEY` 和 `LLM_MODEL`。`LLM_FALLBACK_MODEL` 可填写同一服务上的备用模型。

## 接入 MySQL 和 Redis

- MySQL。在 `.env` 中设置 `DB_BACKEND=mysql` 和 `MYSQL_*`，并将 `MYSQL_PASS` 设为自定义密码。使用本地容器时运行 `docker compose --profile database up -d mysql`，待 MySQL 就绪后再执行 `scripts.init_db` 和 `scripts.create_user`。外部 MySQL 可直接填写连接参数。
- Redis。使用本地容器时运行 `docker compose --profile cache up -d redis`，再设置 `REDIS_URL=redis://127.0.0.1:6379/0`。业务代码可通过 `app.config.database.get_redis()` 获取客户端，未配置时返回 `None`。
- 并行运行多个副本时，为每个副本设置不同的 `COMPOSE_PROJECT_NAME` 和本地端口。

## 扩展入口

- `app/api` 放路由，在 `app/main.py` 注册。路由可复用 `get_db`、`get_current_user` 和 `require_roles` 依赖。
- `app/model` 放 SQLAlchemy 实体和 Pydantic 请求模型，`app/service` 放业务逻辑和模型调用。
- `app/agent/workflow.py` 定义 LangGraph 节点和分支，`app/tool` 放可供工作流调用的工具。
- `scripts/init_db.py` 使用 ORM 元数据创建缺失的表。已有表的结构变更需要单独的数据库迁移。

## 开发检查

```powershell
& $scaffoldPython -m pip install -r requirements-dev.txt
& $scaffoldPython -m pytest
& $scaffoldPython -m ruff check app scripts tests
```
