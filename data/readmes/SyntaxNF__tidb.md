# TiDB SNF

本仓库维护 TiDB 的 SNF（Syntax Normal Form）模板，用于阅读 SQL 语法，并为语法编辑器和 SQL 生成器提供结构化输入。

## 语法参考与覆盖范围

参见 [TiDB 官方 SQL 参考](https://docs.pingcap.com/tidb/stable/sql-statement-create-table/)。当前模板覆盖常用的数据库、表、列、索引、约束、分区和视图 DDL，以及授权和表维护操作；不代表覆盖 TiDB 的全部 SQL 语法。

## 目录

- `create/`、`alter/`、`drop/`：数据库对象及账号的创建、修改与删除。
- `auth/`：授权与撤销授权。
- `other/`：表统计信息收集与截断。

## 使用

模板按 SQL 语句组织，同一语句的变体使用 `CASE`。语法分支不等同于消费方开放的操作；版本兼容、权限、对象状态及执行流程由消费方决定。

## 维护与检查

维护 `.snf` 源文件，不手工修改生成的 `*.snf.json`。检查模板时，以对应的官方 SQL 文档为准；JSON 生成和集成验证由使用这些定义的工作区负责。
