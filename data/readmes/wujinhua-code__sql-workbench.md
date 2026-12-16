# SQL Workbench · SQL 工作台

一个基于 Web 的 SQL 执行与审计控制台，面向 **MySQL** 与 **OceanBase**（MySQL / Oracle 兼容模式）。左侧数据库树懒加载元数据，右侧多标签页编写并执行 SQL，支持执行计划、结果导出、SQL 安全拦截与操作审计。

## 功能截图

| 主界面 | SQL 补全 | 执行结果 |
|:---:|:---:|:---:|
| ![主界面](docs/images/主界面.png) | ![SQL 补全](docs/images/sql补全.png) | ![执行结果](docs/images/执行结果.png) |

| 执行计划 | 审计日志 |
|:---:|:---:|
| ![执行计划](docs/images/执行计划.png) | ![审计日志](docs/images/审计日志.png) |

## 功能

- **登录认证**：JWT（HS256）+ BCrypt，内置 admin / write / read_only 三级角色，前端登录态 + 过期自动跳转。
- **多数据源**：MySQL / OceanBase（MySQL、Oracle 兼容模式），Druid 独立连接池，支持连通性测试。
- **数据库树**：数据源 → schema → 表 / 视图 / 索引 / 存储过程懒加载，右键查看 DDL、字段。
- **SQL 编辑器**：Monaco 关键字 / 函数 / 表名 / 字段补全、格式化、选中片段执行、快捷键执行；多标签页支持重命名、拖拽排序、中键关闭。
- **SQL 执行**：多语句脚本、手动事务（开启 / 提交 / 回滚）、超时控制、最大返回行数限制；高危操作（DROP / TRUNCATE / ALTER / 无 WHERE 全表写）二次确认。
- **执行计划**：Explain 友好展示。
- **SQL 安全**：Druid WallFilter 基于 AST 拦截高危 DDL、无 WHERE 的 delete/update、表白名单 / 黑名单，规则可配置。
- **数据脱敏**：查询结果与导出按列名关键字 + 值特征自动打码手机号 / 身份证 / 银行卡，可配置开关。
- **历史与收藏**：执行成功自动记录 SQL 历史（用户维度去重 + 最近执行），支持收藏 / 取消收藏。
- **结果集增强**：大结果集虚拟滚动、单元格双击 / 右键编辑复制完整值。
- **数据导入**：CSV / Excel 上传批量插入目标表（只读用户禁止）。
- **审计**：AOP 无侵入记录每次执行（用户、IP、数据源、SQL、类型、影响行数、耗时、状态、异常）。
- **导出**：查询结果流式导出 Excel / CSV / INSERT 语句，避免大结果集 OOM。

## 技术栈

- 后端：Spring Boot 3、MyBatis-Plus、Druid（含 druid-wall）、Lombok、Hutool（JWT / BCrypt / 工具）、Apache POI
- 前端：Vue 3、Vite、Ant Design Vue 4、Pinia、axios、monaco-editor、xlsx

## 目录结构

```
sql-console/
├── server/                 # 后端（Spring Boot，可嵌入 + 可独立运行）
│   ├── src/main/java/io/github/sqlworkbench/
│   │   ├── controller/     # REST 接口
│   │   ├── service/        # 业务 + 实现
│   │   ├── repository/     # MyBatis-Plus Mapper
│   │   ├── connection/     # 动态数据源 / 事务会话
│   │   ├── dialect/        # 方言 SPI（MySQL / OceanBase）
│   │   ├── security/       # 认证 / 数据脱敏 / WallFilter AST 拦截
│   │   ├── audit/          # 审计 AOP
│   │   ├── config/         # 自动装配 / 配置属性
│   │   ├── common/         # 统一返回 / 异常 / 工具
│   │   ├── entity/ dto/ vo/
│   │   └── SqlWorkbenchApplication.java
│   └── src/main/resources/ application.yml, schema.sql, mapper/
├── web/                    # 前端（Vue 3 + Vite）
│   ├── src/ api/ components/ views/ store/ utils/
│   └── .env.example
├── docker-compose.yml      # 一键编排
├── LICENSE                 # GPL-3.0
└── README.md
```

## 快速开始

### 方式一：Docker 一键启动（推荐）

```bash
docker compose up -d --build
```

- 前端：<http://localhost>
- 后端：<http://localhost:8080>
- 审计库 MySQL：`localhost:3306`（库 `sql_platform`，启动时自动建 `sql_audit` / `sys_user` / `sql_history` / `sql_favorite` 表）

### 方式二：本地手动启动

后端：

```bash
cd server
# 通过环境变量配置审计库与示例数据源（见 server/src/main/resources/application.yml）
mvn spring-boot:run
# 默认账号 admin / admin123（首次启动自动初始化，见 sql.auth.default-admin-*）
```

前端：

```bash
cd web
cp .env.example .env   # 按需修改 VITE_PROXY_TARGET / VITE_AUTH_TOKEN
npm install
npm run dev
```

## 接口列表

| 方法 | 路径 | 说明 |
|---|---|---|
| POST | `/api/auth/login` | 登录，返回 JWT 与用户信息 |
| GET | `/api/auth/me` | 当前登录用户信息 |
| GET | `/api/sql/datasource/list` | 数据源列表 |
| POST | `/api/sql/datasource/test` | 数据源连通性测试 |
| GET | `/api/sql/schema/list` | schema 列表 |
| GET | `/api/sql/table/list` | 表 / 视图列表 |
| GET | `/api/sql/table/columns` | 字段列表 |
| GET | `/api/sql/table/index` | 索引列表 |
| GET | `/api/sql/table/ddl` | 表 DDL |
| GET | `/api/sql/procedure/list` | 存储过程列表 |
| POST | `/api/sql/execute` | 执行 SQL（含手动事务） |
| POST | `/api/sql/risk-check` | 高危操作风险检查（二次确认） |
| POST | `/api/sql/explain` | 执行计划 |
| GET | `/api/sql/audit/list` | 审计日志分页查询 |
| GET | `/api/sql/history/list` | 当前用户 SQL 历史 |
| GET | `/api/sql/favorite/list` | 当前用户收藏列表 |
| POST | `/api/sql/favorite/save` | 新增收藏 |
| POST | `/api/sql/favorite/delete` | 删除收藏 |
| POST | `/api/sql/import` | 数据导入（CSV / Excel 到表） |
| POST | `/api/sql/export` | 流式导出（xlsx / csv / sql） |

## 配置说明

所有配置集中在 `server/src/main/resources/application.yml`，关键项：

| 配置 | 说明 |
|---|---|
| `spring.datasource` | 审计库（`sql_audit` 表所在库），默认走 `SQL_AUDIT_DB_*` 环境变量 |
| `sql.execute.default-timeout-seconds` | 单条 SQL 默认超时（秒） |
| `sql.execute.default-max-rows` | 默认最大返回行数 |
| `sql.transaction.*` | 事务会话超时与回收周期 |
| `sql.export.max-export-rows` / `insert-batch-size` | 导出上限与 INSERT 批大小 |
| `sql.auth.*` | 登录认证（开关、JWT 密钥 / 有效期、默认管理员账号密码） |
| `sql.mask.*` | 结果集脱敏（开关、列名关键字、值特征兜底） |
| `sql.wall.*` | SQL 安全规则（开关、DDL 拦截、无 WHERE 拦截、表 / 函数黑白名单） |
| `spring.servlet.multipart.*` | 数据导入上传大小限制 |
| `sql.datasources` | 受管数据源列表 |

## 安全说明

- **鉴权**：内置 JWT 登录认证（HS256）+ BCrypt 密码，三级角色 `admin` / `write` / `read_only`。只读用户仅可执行 SELECT，禁止数据导入。生产环境务必通过环境变量覆盖 `sql.auth.jwt-secret` 与默认管理员密码。若需与外部网关集成，可将 `sql.auth.enabled` 设为 `false`，回退到请求头 `X-User-Id` / `X-User-Name` 注入的鉴权模式。
- **凭据**：数据库连接信息通过环境变量注入，不要将真实密码提交到仓库。
- **SQL 拦截**：`sql.wall` 规则基于 Druid AST 语法树（非字符串匹配），可拦截高危 DDL、无 WHERE 的 delete/update 等。

## License

[GPL-3.0](LICENSE)

Copyright (c) 2026 wujinhua-code
