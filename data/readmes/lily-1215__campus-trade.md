# 闲易 CampusTrade

**让闲置，继续发光。** 面向校园的二手物品发布与沟通平台。

Vue 3 · TypeScript · FastAPI · openGauss · Redis · Docker Compose · 华为云 ECS

从 **发布闲置 → 公开留言砍价 → 申请私聊 → 卖家同意 → 交换联系方式**，提供完整的交易沟通流程，并接入大模型辅助整理发布内容。

**[在线演示](http://119.3.254.2/) · [完整架构与开发交接](项目现状与开发交接.md) · [评论与私聊设计](评论与私聊升级说明.md) · [Redis 设计](Redis分类缓存说明.md)**

> 演示入口使用 **HTTP**，不是 HTTPS。ECS 按需开机，站点可能暂时不可用。可自行注册体验普通功能；不公开管理员账号、数据库密码或模型 API Key。

## 功能一览

| 模块 | 已实现功能 |
| --- | --- |
| 用户 | 注册、登录、JWT 认证、修改昵称、查看发布者信息 |
| 闲置商品 | 发布、编辑、删除、搜索、分类筛选、分页、上下架、标记已售 |
| 图片与收藏 | 真实图片校验与上传、商品封面、收藏及取消收藏 |
| 公开留言 | 评论、回复、公开砍价、删除本人留言、管理员处理违规留言 |
| 双方同意的私聊 | 买家申请、卖家接受或拒绝、历史消息、未读数、已读状态、结束会话 |
| 联系方式 | 在已同意的会话内自愿分享、修改和撤回 |
| AI 发布助手 | 草稿生成建议、校验、预览、应用到表单，由用户确认发布 |
| 平台管理 | 分类 CRUD、查看全站商品、下架商品 |

这是软件体系结构课程项目，当前交易方式为双方沟通与线下交接，没有订单、在线支付或资金结算。

## 系统架构

四个后端服务独立运行，使用专属数据库账号，通过 HTTP 接口协作。单台 ECS 上共七个容器。

```mermaid
flowchart TB
    B["浏览器：Vue 3 / TypeScript"]
    subgraph ECS["华为云 ECS · Docker Compose"]
        N["Nginx：静态页面与统一 API 入口"]
        U["用户服务"]
        I["商品服务：商品、分类、收藏、评论、图片"]
        C["沟通服务：申请、消息、联系方式、已读"]
        A["AI 发布助手服务"]
        subgraph PG["一个 openGauss 容器"]
            UD[(user_db)]
            ID[(item_db)]
            CD[(chat_db)]
        end
        R["Redis：分类缓存与写入限流"]
        V[("图片持久化卷")]
        N -->|"/api/users"| U
        N -->|"/api/items"| I
        N -->|"/api/chat"| C
        N -->|"/api/ai"| A
        U --> UD
        I --> ID
        C --> CD
        I --> R
        C --> R
        I --> V
        I -.->|评论者昵称| U
        C -.->|双方昵称| U
        C -.->|核实商品| I
        A -.->|有效分类| I
    end
    B <-->|HTTP| N
    A --> LLM["外部大模型 API"]
```

| 服务 | 数据归属 | 关键职责 |
| --- | --- | --- |
| user-service | user_db / user_app | 密码验证、JWT 签发、个人与公开资料 |
| item-service | item_db / item_app | 商品与评论、分类缓存、图片与收藏 |
| chat-service | chat_db / chat_app | 双方同意、参与者权限、消息与已读 |
| ai-service | 无业务数据库凭据 | 调用分类接口和模型，校验发布建议 |

**架构要点：**

- Vue 在浏览器执行，Nginx 提供构建产物并按路径反向代理。
- 服务只访问自身业务库，跨服务信息通过 HTTP 获取。
- Redis 分类缓存默认 60 秒 TTL，修改后失效，读取故障回退数据库。
- Redis Lua 原子计数限制刷评论、申请和消息；限流不可用时拒绝相关新写入。
- 消息、联系方式和已读游标保存在 openGauss，Redis 不保存聊天正文。
- 数据库与图片使用持久化数据卷，生命周期独立于应用容器。

## 演示流程

1. 注册两个账号，分别作为买家和卖家。
2. 卖家发布商品，可使用 AI 整理标题与描述。
3. 买家在详情页留言询问、公开砍价并申请私聊。
4. 卖家在“我的消息”中同意，双方发送消息、交换联系方式。
5. 任一方结束会话；线下交接后卖家可将商品标记为已售。

聊天面板每 4 秒短轮询增量消息，后台标签页暂停刷新；未使用 WebSocket。未同意或已结束的会话不能发消息；管理员也不能读取不属于自己的私聊。

AI 采用“生成 → 校验 → 预览 → 用户确认”的受控流程，不直接写商品库或自动交易。

## 本地开发

需要 Python 3.12、Node.js 24，以及准备好三个业务库和账号的 openGauss 6.0。容器模式需要 Docker Engine / Desktop 和新版 Docker Compose。

### 安装与配置

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.lock
npm --prefix frontend ci
```

首次配置时复制 .env.example 为 .env；已有文件请保留。在本机填写 DB_HOST / DB_PORT、USER_DB_*、ITEM_DB_*、CHAT_DB_* 和至少 32 字符的随机 JWT_SECRET。数据库和 schema 需提前准备，参考 [数据库部署说明](deploy/database/README.md) 与 [社交功能升级说明](评论与私聊升级说明.md)。

使用自己的 ECS 数据库时，可建立 SSH 隧道，不必公网开放数据库端口：

```powershell
ssh -N -o ExitOnForwardFailure=yes -L 127.0.0.1:15432:127.0.0.1:15432 root@YOUR_ECS_IP
```

原生后端连接 127.0.0.1:15432；本机容器使用 host.docker.internal:15432；ECS 容器使用 campus-opengauss:5432。

三个业务库与账号均已准备后，首次初始化：

```powershell
.\.venv\Scripts\python.exe -m backend.manage init-db
.\.venv\Scripts\python.exe -m backend.manage init-social
.\.venv\Scripts\python.exe -m backend.manage create-admin
```

没有默认管理员密码。初始化保留已有数据，不会自动迁移已有表的新字段。

### 启动

```powershell
# 原生开发：四个后端 + Vite，入口 http://127.0.0.1:5173/
.\scripts\start-local.ps1

# 或 Docker 模式：入口 http://127.0.0.1:8080/
.\scripts\start-containers.ps1
```

原生用户 / 商品 / AI / 沟通服务分别监听 8001 / 8002 / 8003 / 8004，均有 /docs。远端数据库模式需保持开发隧道。

容器脚本默认使用 compose.mirror.yaml 的第三方基础镜像副本；能访问官方镜像仓库时可使用 -OfficialRegistry。副本不由华为或本项目维护。

### 可选 AI 配置

.env 中填写 LLM_BASE_URL、LLM_MODEL、LLM_API_KEY。供应商需兼容 /chat/completions 和 JSON 输出。Key 仅供后端使用；未配置时仍能手动发布。真实调用可能产生供应商费用。

## 验证与测试

```powershell
.\.venv\Scripts\python.exe -m pytest -q
npm --prefix frontend run build
```

自动化测试使用明确注入的临时 SQLite 和 HTTP mock；生产数据库连接失败时不会自动切换到 SQLite。

已记录本地业务测试、真实 Redis Lua 并发限流，以及部署后真实 openGauss 上的评论、同意私聊、消息、联系方式和权限验证。范围与证据见 [验证记录](验证记录.md)。

## ECS 容器部署

本机构建 → 导出镜像 → SCP 上传 → ECS 导入 → Compose 启动。现有脚本及迁移注意事项见 [交接文档](项目现状与开发交接.md)。脚本含当前部署路径约定，复用到其他主机前应检查。

```bash
# 镜像、配置、数据库和表均准备好后执行
cd /opt/campus-trade/app
docker compose -f compose.yaml -f compose.ecs.yaml up -d --no-build --pull never --wait
```

ECS 配置复用已有数据库容器与网络，不会自动安装整个基础环境。升级前备份三个业务库和图片，避免使用 down -v 删除数据卷。

## 目录导航

```text
backend/                四个服务、认证、数据结构、缓存与限流
frontend/               Vue 页面、评论/私聊组件、Nginx、Dockerfile
deploy/database/        openGauss 部署与账号初始化
scripts/                启动、打包、部署、联调
tests/                  业务、缓存、私聊与建库测试
compose*.yaml           本地/ECS/镜像来源配置
项目现状与开发交接.md    后续开发入口、完整架构与注意事项
```

## 当前边界

- 单台 ECS 部署，尚未实现高可用；三个业务库共用一个 openGauss 实例。
- 四个服务共用后端镜像构建方案，业务进程和容器独立。
- Redis 缓存为最终一致，重启或淘汰可能清除限流计数。
- 演示入口为 HTTP；不是生产级安全与运维方案。
- 消息采用短轮询；AI 不包含 RAG 或自主交易 Agent。
- 图片使用本地数据卷，未迁移到 OBS；持久化不等于备份。

## 继续开发

先读 [项目现状与开发交接](项目现状与开发交接.md)，完成变更后同步更新交接文档和验证记录，区分代码完成、本地通过、云端部署和公网验收。

仓库日常提交、换电脑开发与展示更新方式见 [GitHub 发布与更新](GitHub发布与更新.md)。GitHub 推送不会自动更新 ECS。

.env、.env.demo、Redis secret、镜像归档、部署包及真实上传文件不提交到仓库。
