# Enterprise Copilot Agent

Enterprise Copilot Agent 是一套提供浏览器工作台的企业客服系统。用户可以查询订单、核对售后政策、登记待审核工单，或生成人工交接草稿。工作台支持 SSE 流式对话、Java 多智能体和 Python LangGraph 三种模式，并展示执行计划、审查结果和工作流轨迹。

Java 端基于 Java 21、Spring Boot 3.4 和 Spring AI 接入 DeepSeek，由 Planner、Executor 和 Critic 完成任务规划、工具调用和结果复核。Python 端使用 FastAPI 和 LangGraph 按售后规则分流，经鉴权的 HTTP 接口回调 Java 查单和事务建单。RAG 提供售后政策依据，MySQL 保存订单、工单和审计记录，Redis 管理跨实例的会话记忆与请求限流。

## 架构

```mermaid
flowchart LR
    Client["客户端"] --> Security["Spring Security<br/>登录会话 / RBAC / CSRF"]
    Security --> API["Spring MVC<br/>同步 JSON / SSE / 多智能体"]
    API --> Guard["请求校验<br/>Redis + Lua 限流 / 提示词护栏"]
    Guard -->|同步 / SSE| Agent["现有对话链路<br/>Spring AI ChatClient"]
    Guard -->|multi-agent| Planner["Planner<br/>意图分流 / JSON 计划"]
    Guard -->|langgraph| Bridge["Java 工作流网关<br/>政策依据 / HTTP / 审计"]
    Bridge --> Graph["Python FastAPI<br/>LangGraph 条件路由"]
    Graph -->|HTTP 回调| Internal["Java 内部订单和工单接口"]
    Internal --> Tools
    Planner -->|简单请求| Agent
    Planner -->|复杂任务| Executor["Executor<br/>按计划执行"]
    Agent --> RAG["售后政策检索<br/>向量、关键词与订单规则"]
    Executor --> RAG
    Executor -->|草稿和实际工具结果| Critic["Critic<br/>独立复核"]
    Critic -->|驳回一次| Revision["Executor 修订回复"]
    Revision -->|再次复核| Critic
    Critic -->|通过或达到反思上限| Final["结构化轨迹与最终回复"]
    Agent <--> Memory["Redis 会话记忆<br/>滑动窗口与摘要"]
    Executor --> Memory
    Final --> Memory
    Agent <--> Tools["业务工具<br/>订单归属 / 政策与事务校验"]
    Executor <--> Tools
    Tools --> DB[("MySQL<br/>订单、工单、对话审计")]
    Security --> Review["客服审核工单"]
    Review --> DB
    DB --> Outbox["Outbox 发布任务"]
    Outbox --> Rabbit[("RabbitMQ")]
    Rabbit --> Inbox["通知消费者"]
    Inbox --> DB
    API --> DB
    DB --> Metrics["实时指标 API"]
    API --> Telemetry["Actuator / Micrometer"]
```

## 工程亮点

| 能力 | 设计 |
| --- | --- |
| 登录与权限 | Spring Security 管理登录会话和 CSRF。聊天、会话清理、限流与业务工具使用已登录账号的 ID，客服另有指标查看与知识库刷新权限。 |
| 流式对话 | 同步和 SSE 使用同一套 ChatClient 与系统提示。SSE 保留原始文本分片，工具 JDBC 调用在工作线程执行。 |
| Redis 记忆 | 按用户与会话分桶，TTL 为 24 小时。超过 10 条消息后保留 1 条规则摘要和最近 6 条原话。提交完整问答，清空后在途请求无法恢复旧历史。 |
| 售后长期记忆 | 在新会话查询最近一次本人售后工单及实时状态。MySQL 单独保存用户主动设置的答复格式，用户可查看和清除。 |
| 业务工具 | 支持查单、列订单、查工单和创建售后工单。先校验订单归属与售后政策，再在持有订单行锁的事务内检查并创建工单。重复的待审核申请返回原单号。 |
| 工单审核与通知 | 审核结果和 Outbox 事件同事务提交。发布任务在收到 RabbitMQ 确认后记录发送成功，消费者按事件 ID 去重并写入客户收件箱。 |
| 政策检索 | Markdown 分片通过向量与关键词联合排序，综合门槛为 0.65。默认用本地 N-gram 向量和 JSON 缓存，可配置独立的 OpenAI 兼容 Embedding 接口。政策原文仅注入当轮系统消息。 |
| 请求治理 | Redis Lua 使用服务端时钟，每个用户在滚动 60 秒内最多 15 次，超限返回 429 和 `Retry-After`。提示词护栏命中返回 403，审计只保存规则标记。 |
| 可观测性 | Actuator 暴露健康状态和 Micrometer 指标，支持 Prometheus 采集。对话审计另在 MySQL 聚合请求量、会话量、平均延迟和工具排行。 |
| 多智能体 | Planner 和 Critic 通过 Spring AI `.entity(...)` 转换 JSON 为 Java Record，并在本地校验必填字段和建单步骤。Executor 仅暴露计划中的工具，按序执行并将实际工具结果交给 Critic。反思最多一次，单独修订答复，原始问题与最终答复按会话写入 Redis。 |
| 跨语言工作流 | Java 完成限流、输入校验、政策检索和审计。Python 用 LangGraph 条件边处理建单、人工核对与咨询，通过具备服务间鉴权的 Java HTTP 接口读取订单和登记工单。 |

### 简历描述

基于 Spring AI 实现企业客服的 Plan-and-Solve 编排。以结构化计划分流简单请求与多步业务，结合售后政策和实际工具回执进行独立复核，限制单轮工具调用与反思次数，并接入 Redis 会话记忆、MySQL 事务校验和统一审计。

## Docker Compose 启动

需要 Docker Engine 与 Compose。Windows 可使用启用 WSL 2 的 Docker Desktop，镜像使用 Linux 容器。以下命令适用于 PowerShell 7。账号密码和模型密钥也可存入仓库根目录已被 Git 忽略的 `.env` 文件。

```powershell
$env:COPILOT_CUSTOMER_1001_PASSWORD = Read-Host -MaskInput 'U1001 登录密码'
$env:COPILOT_CUSTOMER_1002_PASSWORD = Read-Host -MaskInput 'U1002 登录密码'
$env:COPILOT_SUPPORT_PASSWORD = Read-Host -MaskInput 'S1001 登录密码'
$env:DEEPSEEK_API_KEY = Read-Host -MaskInput 'DeepSeek API Key'
docker compose up --build -d
docker compose ps
Invoke-RestMethod http://127.0.0.1:8080/api/health/check
```

暂时没有模型密钥时，可以省略其配置。健康检查、知识库检索和客服指标仍可用。需要模型的对话通过输入校验后返回 503。

- 应用默认发布到宿主机 `127.0.0.1:8080`。端口冲突时可设置 `APP_PORT=18080`。MySQL、Redis 和 RabbitMQ 使用 Compose 内部网络。
- MySQL 首次启动时加载初始业务表和三笔演示订单。应用启动时执行 `db/ticket-review.sql`，为新库或已有卷补齐审核记录、Outbox 和站内通知表。命名卷保存 MySQL、Redis、RabbitMQ 和知识索引的数据。
- Compose 提供本机演示密码。可通过 `MYSQL_ROOT_PASSWORD`、`MYSQL_USER` 和 `MYSQL_PASSWORD` 覆盖。首次创建 MySQL 数据卷时设置这些变量。
- RabbitMQ 的 Compose 演示账号可通过 `RABBITMQ_USER` 和 `RABBITMQ_PASSWORD` 覆盖。首次创建 RabbitM

[...截断...]

Q 数据卷时设置这些变量。
- 可选配置 `EMBEDDING_BASE_URL`、`EMBEDDING_API_KEY` 和 `EMBEDDING_MODEL` 切换向量模型。通过 `EMBEDDING_PATH` 覆盖默认的 `/v1/embeddings` 路径。

停止应用与中间件时运行 `docker compose down`。查看启动日志可运行 `docker compose logs -f app`。

## 登录与权限

启动 Java 服务后，访问 http://127.0.0.1:8080/ 并登录工作台。只为有配置密码的账号启用登录。每个账号可以使用流式对话、多智能体和 LangGraph 模式，查看自己的对话和执行轨迹。

| 账号 | 权限 |
| --- | --- |
| 客户 `U1001`、`U1002` | 对话、清空自己的会话、检索售后政策、查看自己的站内通知。订单及工单仍按登录账号校验归属。 |
| 客服 `S1001` | 使用自己的会话、检索售后政策、审核工单、查看汇总指标和按配置刷新知识库。 |
| 匿名访问者 | 登录、获取登录表单所需的 CSRF 令牌和查看服务健康状态。 |

## API 示例

以下命令以 `U1001` 登录，将 Cookie 保存到 `$copilotSession`，并使用登录后签发的 CSRF 令牌发起聊天请求。浏览器工作台会自动带上会话 Cookie 和令牌。

```powershell
$base = 'http://127.0.0.1:8080'
$loginCsrf = (Invoke-RestMethod "$base/api/auth/csrf" -SessionVariable copilotSession).data
$loginBody = @{ username = 'U1001'; password = $env:COPILOT_CUSTOMER_1001_PASSWORD }
$loginBody[$loginCsrf.parameterName] = $loginCsrf.token
Invoke-WebRequest "$base/login" -Method Post -ContentType 'application/x-www-form-urlencoded' -Body $loginBody -WebSession $copilotSession | Out-Null

$account = (Invoke-RestMethod "$base/api/auth/session" -WebSession $copilotSession).data
$csrfHeaders = @{}
$csrfHeaders[$account.csrfHeader] = $account.csrfToken
$body = @{
    sessionId = 'resume-demo-01'
    message = '请帮我查询订单 ORD-2026001 的状态'
} | ConvertTo-Json -Compress

Invoke-RestMethod "$base/api/chat" -Method Post -WebSession $copilotSession -Headers $csrfHeaders -ContentType 'application/json; charset=utf-8' -Body $body
```

所有聊天入口共用 `sessionId` 和 `message` 请求字段。即使旧客户端发送了 `userId`，也始终以登录账号为准。刷新知识库、清空记忆和退出登录同样需要 CSRF 令牌。

| 请求 | 用途 |
| --- | --- |
| `POST /api/chat/stream` | 流式返回 SSE 文本。 |
| `POST /api/chat/multi-agent` | 返回 `plan`、`review`、`reflectionTriggered`、`toolsInvoked`、`totalLatencyMs` 和 `finalReply`。简单任务沿用原链路，`review` 为 `null`。 |
| `GET /api/health/check` | 返回应用、MySQL 和 Redis 的状态。 |
| `GET /api/knowledge/search?query=专线宽带已经完成了能退款吗` | 返回政策内容、综合分、文档名和条款编号。 |
| `POST /api/knowledge/reload` | 客服重新加载受信任的 Markdown，验证成功后原子切换索引。 |
| `DELETE /api/chat/memory/resume-demo-01` | 清空登录账号在指定会话下的 Redis 记忆。 |
| `GET /api/metrics/summary` | 客服查看审计请求数、独立会话数、平均延迟和工具分布。 |
| `POST /api/feedback/{turnId}` | 客户给自己的已完成回复评价，写请求需要 CSRF。 |
| `GET /api/feedback/badcases`、`GET /api/feedback/badcases/{turnId}` | 客服查看负反馈队列和对话详情。 |
| `POST /api/feedback/badcases/{turnId}/triage`、`GET /api/feedback/badcases/{turnId}/regression` | 客服记录归因并导出政策类回归题。 |

用相同的请求体调用 `POST /api/chat/multi-agent`。示例复合请求是 `列出我名下的订单，逐笔核对能否自助退款。对符合条件的订单提交退款申请，原因是项目取消。` 该请求会登记符合条件的待审核工单。仅需演示审查流程时，可以提问 `先列出我名下的订单，再逐笔说明退款条件。`

复杂任务最多执行 32 次业务工具调用。批量判断按当前用户的订单类型与状态提取适用条款，实际建单仍在事务中逐笔校验。反思轮沿用原工具回执，不执行新操作。第二次审查仍驳回时，响应会提示人工核对，并保留实际建单回执。

## 售后长期记忆与用户画像

短期对话仍按账号和会话写入 Redis。跨会话需要接续售后时，Java 用登录账号同时校验订单归属和工单申请人，从 MySQL 查询最近 90 天内最新的一张工单。返回关联订单、问题类型和实时审核状态。例如，客户提交退款后可关闭对话，等客服审核结束，再从新会话查询同一工单的进展。

画像只保存用户明确设置的答复格式。客服业务状态由订单和工单读取，画像表只保存账号键、格式枚举和更新时间。格式指令适用于 Java 单 Agent、SSE 与多 Agent 的生成回复。普通 LangGraph 回复沿用工作流内部的格式，以下命令在四个聊天入口均可直接处理。

| 在聊天中发送 | 效果 |
| --- | --- |
| 以后请简短回答 | 保存简短答复偏好，保留必要的业务条件。 |
| 以后请分步骤回答 | 保存分步骤答复偏好。 |
| 查看我的售后画像 | 读取当前答复偏好和最近工单。 |
| 上次工单进展 | 查询本人最近工单的实时进展。 |
| 清除我的答复偏好 | 删除保存的答复偏好。 |

清空 Redis 会话只清除当前会话的上下文。后续建单仍按当轮请求、订单所有权和售后政策重新校验。

## 工单审核与站内通知

客服从待审核列表取得工单号，并提交 `APPROVED` 或 `REJECTED` 及审核原因。工单从 `OPEN` 进入终态。工单不存在时返回 404，已经审核时返回 409。审核记录包含当前客服账号、原因和时间。退款等资金操作由后续业务流程处理。

| 请求 | 权限与结果 |
| --- | --- |
| `GET /api/tickets/pending?limit=20` | 客服按创建时间读取待审核工单。 |
| `POST /api/tickets/{ticketNo}/review` | 客服提交审核，需携带登录会话和 CSRF 令牌。 |
| `GET /api/notifications?limit=20` | 客户从自己的收件箱读取审核结果，最新的通知排在前面。 |

沿用 API 示例的登录步骤，以 `S1001` 建立客服会话。下列命令审核第一张待审核工单。

```powershell
$pending = (Invoke-RestMethod "$base/api/tickets/pending" -WebSession $copilotSession).data
$ticketNo = $pending[0].ticketNo
$review = @{ decision = 'APPROVED'; reason = '已核对订单和售后政策' } | ConvertTo-Json -Compress
Invoke-RestMethod "$base/api/tickets/$ticketNo/review" -Method Post -WebSession $copilotSession -Headers $csrfHeaders -ContentType 'application/json; charset=utf-