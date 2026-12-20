# agy-db-plugin (DB Query Workbench)

多项目、多环境 **MySQL / TiDB** 数据库查询与工作台插件（Antigravity MCP Server + MCP App）。

## 核心特性

- **MySQL & TiDB 原生支持**：基于 `mysql2` 连接池，支持浏览库/表、表结构与索引（`SHOW FULL COLUMNS` / `SHOW INDEX` / `DDL`）、执行计划 `EXPLAIN` 与只读 SQL 查询。
- **Navicat 17 `.ncx` 一键导入 + JDBC URL 解析 + 手动维护**：
  - 在工作台「Navicat / JDBC 导入」页上传 Navicat 导出的 `.ncx` 文件（支持解析 Navicat 12–17 导出的密码与分组，自动推断 `prod`/`pre`/`test`/`dev`/`local` 环境与 MySQL/TiDB 类型），预览确认后批量导入。
  - 支持直接粘贴 `jdbc:mysql://...` 自动解析填充连接表单。
- **多项目 / 多环境工作区绑定**：
  - 可将本地项目目录（如 `D:\Projects\order-service`）绑定到不同环境的多个数据源别名（如 `prod.main`、`prod.analytics`、`test.main`），AI 排查时按项目与环境自动定位数据库。
- **严格分级安全护栏**：
  - **线上 (`prod`) / 预发 (`pre`) 永久只读**：代码层强制锁定只读，不可开启写入；查询强制 `SET SESSION TRANSACTION READ ONLY` + SQL 只读白名单 + 禁用多语句 + 自动 `LIMIT` + 超时熔断。
  - **测试 (`test`) / 开发 (`dev`) / 本地 (`local`) 默认只读、按需开启写入**：需在工作台显式勾选「允许修改写入」后才允许通过独立工具 `db_execute_write` 执行单条受控写入（且强制拦截无 `WHERE` 的 `UPDATE`/`DELETE`、`DROP TABLE`、`DROP DATABASE`、`TRUNCATE` 等高危操作）。
  - **凭据安全**：密码通过 Windows DPAPI 加密存储在 `${PLUGIN_DATA}`，永不写入代码仓库，永不暴露给模型。
  - **本地审计日志**：所有 AI 与 UI 执行的 SQL 均记录到 `${PLUGIN_DATA}/audit.jsonl`。

## 本地开发与构建

```bash
npm install
npm test
npm run build
```

## 快速安装（Windows PowerShell）

```powershell
irm https://raw.githubusercontent.com/huhyge/agy-db-plugin/main/scripts/install.ps1 | iex
```
