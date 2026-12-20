<p align="center">
  <img src="docs/logo.svg" alt="FastAPI AI Starter" width="96">
</p>

# FastAPI AI Starter

面向 AI Web 应用的生产级 FastAPI 模板：异步 SQLModel 栈、JWT 双令牌认证、OpenAI 兼容的 LLM 对话（流式 / 非流式）、Celery 任务、PostgreSQL/pgvector + Redis，自带迁移、可观测性与 CI。

![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.168+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 特性

- **原生依赖注入**：FastAPI `Depends` + `lifespan`，无自研容器；事务边界 = 一次请求
- **认证**：注册 / 登录 / 刷新 / 登出；刷新令牌落库、原地轮换；`token_version` 让登出立即失效所有设备
- **LLM 对话**：OpenAI 兼容客户端（换 provider 只改 base_url），非流式 + SSE 流式，usage 计量与成本护栏
- **迁移解耦**：`migrate` 服务执行迁移，应用启动只校验版本，不一致拒绝启动
- **统一响应**：成功与错误同一信封，`X-Request-ID` 贯穿日志与响应头
- **可观测性**：`/healthz` `/readyz` `/metrics`，可选 OTLP 追踪
- **开箱即用**：多阶段非 root 镜像、compose 拆分、CI（lint / 类型 / 迁移校验 / 测试门槛 80%）

技术栈：FastAPI · SQLModel · PostgreSQL + pgvector · Celery + Redis · openai SDK · UV · Ruff / MyPy / Pytest · Loguru · Prometheus / OpenTelemetry

## 快速开始

要求：Python 3.12+、Docker

```bash
git clone https://github.com/your-username/fastapi-ai-starter.git
cd fastapi-ai-starter

curl -LsSf https://astral.sh/uv/install.sh | sh
uv sync
cp .env.example .env      # 至少改 DB_PASSWORD / REDIS_PASSWORD / JWT_SECRET

docker compose up -d      # pgvector / redis 健康 → migrate → web / worker / nginx
```

打开 <http://localhost:8000/docs>。

本地开发：`docker compose up -d pgvector redis`（把 `.env` 的 `DB_HOST` 改成 `localhost`），再 `uv run main.py`。

## API

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/v1/auth/{register,login,refresh,logout}` | 注册 / 登录 / 刷新 / 登出 |
| GET | `/api/v1/auth/me` | 当前用户 |
| POST | `/api/v1/chat` | 非流式对话 |
| POST | `/api/v1/chat/stream` | SSE 流式对话 |
| GET | `/healthz` `/readyz` `/metrics` | 探针与指标 |

所有响应统一为 `{"code", "message", "data"}`（错误也用同一信封），并带 `X-Request-ID`。对话无状态：请求自带完整 `messages`。

```bash
curl -N -X POST http://localhost:8000/api/v1/chat/stream \
  -H "Authorization: Bearer $ACCESS_TOKEN" -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"用一句话解释 RAG"}]}'
```

## 项目结构

```
app/
├── main.py       # create_app：中间件、异常处理、路由、lifespan
├── core/         # 配置、认证原语、中间件、可观测性（叶子模块）
├── db/           # 引擎与 Session、迁移、models/
├── api/          # 路由、DTO、统一错误处理、健康探针
├── ai/           # LLM 客户端（OpenAI 兼容）
└── logging/      # loguru 与 request-id

celery_tasks/     # Celery 应用、配置、任务
alembic/          # 数据库迁移
tests/            # 单元 + SQLite 集成测试
```

## 配置

必需：`ENVIRONMENT`、`DB_HOST/PORT/USER/PASSWORD/NAME`、`REDIS_HOST/PORT/PASSWORD`、`JWT_SECRET`（≥ 32 字节）。
可选：`LLM_*`（未配置 API Key 时 chat 返回 503）、`CORS_ORIGINS`、`AUTO_MIGRATE`、`LOG_LEVEL`、`OTEL_*` 等，完整列表见 [`.env.example`](.env.example)。

生产环境（`ENVIRONMENT=production`）会拒绝 `CORS_ORIGINS=*`、`AUTO_MIGRATE=true` 与短 `JWT_SECRET`。

## 开发

```bash
./scripts/migration.sh "描述"   # 生成迁移
./scripts/migrate.sh            # 应用迁移
uv run pytest --cov             # 测试 + 覆盖率门槛 80%
uv run ruff check . && uv run ruff format . && uv run mypy .
```

扩展：模型放 `app/db/models/<name>.py`（模型 + 数据访问），端点放 `app/api/v1/`，任务放 `celery_tasks/workers/` 并在 `celeryconfig.py` 的 `include` 登记；换 LLM 协议实现 `app/ai/client.py` 的 `LLMClient` 协议即可。

## 部署与安全

- compose：`migrate`（一次性迁移）→ `web` / `worker` / `nginx`；数据库与 Redis 不暴露端口
- 镜像多阶段构建、非 root 运行；生产日志为 JSON，仅输出 stderr
- 密码 bcrypt 哈希；DTO 与 ORM 分离，密码哈希不会出现在响应中
- 敏感配置用 `SecretStr`；日志关闭 `diagnose`；Celery 禁用 pickle

## 设计取舍

- **对话无状态**：只提供调用闭环，历史持久化 / RAG / 工具调用留给业务扩展
- **刷新令牌存 PostgreSQL**：会话数据需要持久与可审计，Redis 留到限流 / 配额需求出现时再引入
- **不引入 LLM 框架**：官方 SDK + 一层薄封装，避免框架锁定

## License

MIT
