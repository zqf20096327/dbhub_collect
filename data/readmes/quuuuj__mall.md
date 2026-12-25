# mall — 全栈电商系统

![License](https://img.shields.io/badge/License-GPL--3.0-blue.svg)
![Spring Boot](https://img.shields.io/badge/Spring%20Boot-3.2.5-brightgreen.svg)
![Vue](https://img.shields.io/badge/Vue-3.4-brightgreen.svg)

基于 Spring Boot 3 + Vue 3 的 B2C 电商平台，覆盖用户注册登录、商品浏览、购物车、下单、支付全流程，并内置高并发秒杀系统与多 Agent 智能客服。

## 在线体验

- **用户门户（商城前台）**：https://mall.qiujie.net.cn
- **管理后台（运营端）**：https://mall.qiujie.net.cn/admin/
- **默认测试账号**：用户名 `admin` / 密码 `123456`（登录页已预填）
- **项目文档**： 自由的猎人（公众号）

## 项目介绍

| 模块 | 说明 | 技术栈 | 端口 |
|------|------|--------|------|
| **mall-server** | 后端服务，REST API | Spring Boot 3.2.5 + MyBatis-Plus + MySQL + Redis + RabbitMQ + Elasticsearch + Sa-Token | 8800 |
| **mall-admin** | 管理后台前端 | Vue 3.4 + Element Plus + Pinia + ECharts + UnoCSS | 3002 |
| **mall-portal** | 用户门户前端 | Vue 3.4 + Element Plus + Pinia | 3001 |
| **mall-customer** | 多 Agent 智能客服（独立服务） | LangGraph + LangChain + FastAPI + Redis + Qdrant + PaddleOCR | 8000 |

> 支付为**模拟支付**：订单提交后本地生成支付流水号，未接入真实第三方支付渠道。

## 核心亮点

- ⚡ **秒杀高并发方案**：Redis Lua 脚本原子扣减库存防超卖；RabbitMQ 消息削峰异步下单；消费失败自动重试（最多 3 次），超限回滚库存；用户级防重与消费幂等
- 🤖 **多 Agent 智能客服**：基于 LangGraph 编排 Supervisor 路由、FAQ 前置短路 + 混合检索（向量+BM25→RRF→精排→阈值判定）、订单只读查询与工单处理 Agent，出口合规审查兜底；知识库在管理后台以上传文档方式维护（解析→清洗→分块→向量化入库，扫描件走 PaddleOCR），并提供检索测试台对比参数效果；Python 经 MCP 调用后端工具，工单落库并回流会话；全链路 SSE 流式响应，会话持久化与历史上下文管理
- ⏰ **订单超时取消双保险**：RabbitMQ 延迟队列（TTL 10 分钟）到期自动取消订单并恢复库存，前端倒计时轮询兜底
- 🔍 **Elasticsearch 商品搜索**：商品文档同步 + 定时增量同步任务，关键词/分类检索
- 🔐 **认证与安全**：Sa-Token 双端登录态隔离、同端互踢（同账号新登录踢掉旧会话）；`@RateLimit` 注解 + Redis 滑动窗口限流；Redis SETNX 分布式锁；布隆过滤器防缓存穿透
- 🗄 **多级缓存**：Redis + Caffeine 本地缓存，首页、商品、秒杀场次等热点数据自动缓存与失效
- 📊 **管理看板**：ECharts 数据可视化——销售趋势、分类销量 TOP5、订单状态概览
- 📁 **Excel 导入导出**：基于 POI 的注解式表格导入导出

## 页面截图

### 用户门户（mall-portal）

| 首页 | 商品分类 | 商品详情 |
|------|---------|---------|
| ![门户首页](img/readme/portal-home.png) | ![商品分类](img/readme/portal-product-list.png) | ![商品详情](img/readme/portal-product-detail.png) |

| 限时秒杀 | 购物车 | 订单列表 |
|---------|--------|---------|
| ![限时秒杀](img/readme/portal-seckill.png) | ![购物车](img/readme/portal-cart.png) | ![订单列表](img/readme/portal-orders.png) |

| 智能客服 |
|---------|
| ![智能客服](img/readme/portal-customer.png) |

### 管理后台（mall-admin）

| 数据看板 | 商品管理 |
|---------|---------|
| ![数据看板](img/readme/admin-home.png) | ![商品管理](img/readme/admin-product.png) |

| 订单管理 | 秒杀管理 |
|---------|---------|
| ![订单管理](img/readme/admin-order.png) | ![秒杀管理](img/readme/admin-seckill.png) |

## 核心业务流程

### 普通购物流程

```mermaid
flowchart LR
    A[注册 / 登录] --> B[浏览商品<br/>首页 / 分类 / ES 搜索]
    B --> C[商品详情]
    C --> D[加入购物车]
    D --> E[确认订单<br/>填写地址 / 选择配送方式]
    E --> F[提交订单]
    F --> G[模拟支付]
    G --> H[管理端发货]
    H --> I[确认收货]
```

### 秒杀流程

```mermaid
flowchart TD
    A[管理端创建秒杀场次] --> B[用户点击抢购]
    B --> C[限流拦截器<br/>滑动窗口限流]
    C --> D[Lua 脚本原子操作<br/>库存初始化 / 防重检查 / 扣 Redis 库存]
    D -->|库存不足或重复抢购| F[返回失败]
    D -->|扣减成功| E[发送秒杀消息至 RabbitMQ]
    E --> G[消费者异步下单<br/>幂等检查 → DB 扣库存 → 创建订单]
    G -->|失败且重试小于 3 次| H[进入重试延迟队列<br/>5 秒后重新消费]
    G -->|失败且重试达 3 次| I[回滚 Redis 库存]
    G -->|成功| J[结果写入 Redis<br/>前端轮询获取秒杀结果]
    J --> K{10 分钟内是否支付}
    K -->|未支付| L[延迟队列到期<br/>自动取消订单并恢复库存]
    K -->|已支付| M[订单完成]
```

## 技术栈

### 后端（mall-server）

| 技术 | 版本 | 用途 |
|------|------|------|
| Spring Boot | 3.2.5 | 基础框架（Java 17） |
| MyBatis-Plus | 3.5.5 | ORM 数据访问 |
| MySQL | 8.0 | 关系数据库（Druid 连接池） |
| Redis | 7 | 缓存 / 分布式锁 / 限流 / 秒杀库存 |
| RabbitMQ | 3 | 秒杀异步下单 / 订单超时取消 |
| Elasticsearch | 7.17 | 商品全文搜索 |
| Sa-Token | 1.39 | 双端认证 / 会话管理 |
| springdoc-openapi | 2.3 | API 文档（Swagger UI） |

### 智能客服（mall-customer）

| 技术 | 版本 | 用途 |
|------|------|------|
| LangGraph | 0.2+ | 多 Agent 流程图编排（Supervisor 架构） |
| LangChain | 0.3+ | LLM 交互与 Prompt 工程 |
| FastAPI | 0.115+ | 高性能 Web 框架（SSE 流式聊天、REST API） |
| Redis | 7 | 短期会话记忆（多轮对话上下文） |
| Qdrant | 1.12+ | 知识库向量检索（dense + BM25 sparse 双向量混合召回） |
| jieba | 0.42+ | 中文分词，生成 BM25 稀疏向量 |
| PaddleOCR | 3.x | 扫描件 PDF / 图片的 OCR 文字识别（可选依赖） |

### 前端

| 技术 | mall-admin | mall-portal |
|------|-----------|-------------|
| Vue | 3.4 | 3.4 |
| Element Plus | 2.5 | 2.5 |
| Pinia | ✅ | ✅ |
| Vue Router | ✅ | ✅ |
| ECharts | ✅ | — |
| UnoCSS | ✅ | — |
| Vite | 5 | 5 |

## 系统架构图

```mermaid
flowchart LR
    B[浏览器]

    subgraph 前端
        P[用户门户 mall-portal<br/>:3001]
        A[管理后台 mall-admin<br/>:3002]
    end

    S[mall-server 后端<br/>:8800]
    C[mall-customer 智能客服<br/>:8000]

    subgraph 中间件 Docker 容器
        M[(MySQL 8<br/>:3306)]
        R[(Redis 7<br/>:6379)]
        Q[RabbitMQ 3<br/>:5672]
        E[(Elasticsearch 7<br/>:19200)]
        V[(Qdrant<br/>:6333)]
    end

    B --> P
    B --> A
    P -->|/portal-api 代理| S
    A -->|/admin-api 代理| S
    S -->|WebClient SSE| C
    C --> R
    C --> V
    S --> M
    S --> R
    S --> Q
    S --> E
```

## 目录结构

```
mall/
├── db/
│   └── mall.sql                       # 全量建表 + 种子数据，中间件首启时自动导入
├── img/
│   └── readme/                        # README 引用的页面截图
├── docs/
│   ├── note/                          # 智能客服系列技术笔记
│   └── tutorial/                      # 《Spring Boot 商城实战》系列教程
├── docker/
│   └── local/
│       └── docker-compose.yml         # 本地中间件编排：MySQL 8 / Redis 7 / RabbitMQ / Elasticsearch
│
├── mall-server/                       # 后端服务，Spring Boot 3.2.5，端口 8800
│   ├── src/main/java/com/qiujie/
│   │   ├── MallApplication.java       # 启动类
│   │   ├── controller/
│   │   │   ├── admin/                 # 管理端接口（/admin）：商品、订单、用户、分类、秒杀、工单、知识库
│   │   │   └── portal/                # 门户端接口（/portal）：认证、购物车、下单、秒杀、客服中继
│   │   ├── service/  impl/            # 业务逻辑：service/ 为接口，impl/ 为实现
│   │   ├── mapper/                    # MyBatis-Plus Mapper，多表 SQL 由 resources/mapper/*.xml 提供
│   │   ├── entity/                    # 数据库实体，@TableName 映射表名
│   │   ├── dto/  vo/                  # 入参（*Request）与出参（*VO）
│   │   ├── enums/                     # 业务枚举，MyBatis-Plus 自动映射
│   │   ├── cache/                     # 多级缓存封装：逻辑过期防击穿、商品 ID 集合防穿透、销量榜聚合
│   │   ├── es/                        # Elasticsearch：商品文档模型、检索仓库、启动初始化与增量同步任务
│   │   ├── mq/                        # RabbitMQ 消费者：秒杀异步下单、订单超时取消，及对应消息体
│   │   ├── config/                    # Sa-Token、Redis 前缀序列化、RabbitMQ 拓扑、MCP 工具端点、Swagger 等
│   │   ├── interceptor/               # 注解限流拦截器、MCP 内部 Token 校验
│   │   ├── client/                    # 调用 Python 知识库管理服务的 HTTP 客户端
│   │   ├── common/                    # 统一响应体、Redis Key 常量、SSE 帧封装、Key 前缀序列化器
│   │   ├── annotation/                # @RateLimit 限流、@ExcelColumn 表格列映射
│   │   ├── exception/                 # 业务异常与全局异常处理器（统一映射为业务码）
│   │   └── util/                      # 验证码、设备识别（同端互踢）、Excel 导入导出
│   └── src/main/resources/
│       ├── application*.yml           # 三层配置：通用占位符 / 本地开发 / 生产
│       └── mapper/                    # 手写 SQL 的 XML 映射
│
├── mall-admin/                        # 管理后台，Vue 3.4 + Element Plus，端口 3002
│   └── src/
│       ├── api/                       # 按业务域拆分的接口封装，统一走 /admin-api 代理
│       ├── views/                     # 页面：看板、商品、订单、用户、分类、秒杀、工单、知识库管理
│       ├── stores/modules/            # Pinia：登录态、用户、菜单、标签页、枚举字典
│       ├── components/                # 布局骨架：侧边栏、顶栏、标签页
│       ├── composables/               # 组合式函数（图片地址拼装等）
│       ├── router/                    # 路由表与登录守卫
│       ├── styles/                    # 全局样式与 Element Plus 变量覆盖
│       └── utils/                     # Axios 封装、Token 读写
│
├── mall-portal/                       # 用户门户，Vue 3.4 + Element Plus，端口 3001
│   └── src/
│       ├── api/                       # 认证、商品、购物车、订单、客服接口封装，走 /portal-api 代理
│       ├── views/                     # 页面：首页、商品列表/详情、搜索、秒杀、购物车、结算、订单、个人中心
│       ├── components/                # 业务组件：客服悬浮窗、支付弹窗、商品卡片、步骤条等
│       ├── stores/                    # Pinia：登录态、用户信息
│       ├── router/                    # 路由表与登录守卫
│       └── utils/                     # Axios 封装、Token 读写
│
└── mall-customer/                     # 多 Agent 智能客服，FastAPI，端口 8000，独立进程
    ├── agent/                         # LangGraph 工作流：graph.py 负责编排，其余文件名与节点名一一对应
    ├── api/                           # FastAPI 入口、SSE 协议编码、知识库管理接口
    ├── retrieval/                     # 混合检索链：FAQ 短路 → 向量/BM25 双路召回 → RRF → 精排 → 阈值
    ├── storage/                       # Qdrant 双向量存储（dense + sparse）、embedding 封装
    ├── document/                      # 上传文档流水线：解析（扫描件走 OCR）→ 清洗 → 分块
    ├── memory/                        # 工作记忆（进程内）、短期记忆（Redis checkpoint）
    ├── tools/                         # MCP 客户端，经 /mcp 调用建单与订单查询工具
    ├── tracing/                       # OpenTelemetry 链路上报
    ├── eval/                          # 离线评测：task/ compliance/ rag/ 三模块，各自含 cases.json 与 run.py
    └── knowledge_base/                # 政策文档种子（25 篇），线上知识库以 MySQL + Qdrant 为准
```

## 本地启动

### 前置要求

- JDK 17+、Maven 3
- Node.js 18+、npm
- Python 3.11+、pip（仅 `mall-customer` 智能客服模块需要）
- Docker（中间件统一由 Docker 容器提供，无需本机安装 MySQL/Redis 等）

### 1. 启动中间件

```bash
docker compose -f docker/local/docker-compose.yml up -d
```

首次启动 MySQL 会自动执行 `db/mall.sql` 初始化库表和种子数据。

### 2. 启动后端（端口 8800）

```bash
cd mall-server
# 首次运行请复制配置模板（.env 默认使用占位符，图片服务将自动走 NoOp 降级模式）
cp .env.example .env
./mvnw spring-boot:run -Dspring-boot.run.profiles=dev
```

> **关于 OSS 配置**：本地开发环境通过 `mall-server/.env` 文件配置 OSS 连接信息（模板见 `.env.example`）。未填入真实 AccessKey 时系统会自动启用 NoOp 降级模式，不影响服务启动及大部分业务功能（仅上传/删除图片报错）。中间件连接配置已内置在 `application-dev.yml` 中，无需额外调整。

### 3. 启动管理后台（端口 3002）

```bash
cd mall-admin
npm install
npm run dev
```

访问：http://localhost:3002/admin/

### 4. 启动用户门户（端口 3001）

```bash
cd mall-portal
npm install
npm run dev
```

访问：http://localhost:3001

### 5. 启动智能客服（端口 8000，可选）

```bash
cd mall-customer
pip install -r requirements.txt
# 处理扫描件 PDF / 图片时才需要 OCR 依赖（首次运行会下载约 1-2GB 模型）
pip install -r requirements-ocr.txt
cp .env.example .env    # 需配置 MODEL_NAME、OPENAI_API_KEY、OPENAI_BASE_URL、RERANK_* 与 INTERNAL_API_TOKEN
python -m api.main
```

`INTERNAL_API_TOKEN` 需与 `mall-server` 的 `MALL_CUSTOMER_TOKEN` 一致，否则对话请求会被拒绝。该服务只接受带 `Authorization: Bearer <token>` 的调用。向量检索依赖本地 Qdrant（docker-compose 中的 `qdrant` 服务，端口 6333）。

## 默认账号

| 端 | 用户名 | 密码 | 说明 |
|----|--------|------|------|
| 管理端 | `admin` | `123456` | 管理员，登录框已预填 |
| 门户端 | `user` | `123456` | 测试用户（也可用 admin 登录门户） |

