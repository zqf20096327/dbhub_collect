# TiDB SNF

本仓库维护 TiDB 的 SNF（Syntax Normal Form）语法定义。`.snf` 源文件按 SQL 语句组织，可供阅读，也可编译后用于语法编辑器和 SQL 生成器。

## 版本基线与覆盖范围

以 PingCAP 的 [TiDB v8.5 LTS SQL 文档](https://github.com/pingcap/docs/blob/release-8.5/sql-statements/sql-statement-overview.md)为主要参考，不指定全仓统一最低版本。个别功能的版本要求及[与 MySQL 的差异](https://github.com/pingcap/docs/blob/release-8.5/mysql-compatibility.md)应按具体语句核对。

模板主要覆盖数据库、表、列、索引、约束、分区、视图、账号角色、授权与表维护。包含聚簇主键、RANGE/LIST/HASH/KEY 分区及分区交换等 TiDB 写法；尚未单独建模 `AUTO_RANDOM`、建表时的 `CHECK`、TTL、放置规则及向量索引。存在模板不代表覆盖该语句的所有变体，也不代表 [Winds Studio](https://cnb.cool/winds/studio) 已开放对应操作。

## 目录

- `create/`、`alter/`、`drop/`：数据库对象及账号的创建、修改与删除。
- `auth/`：授权与撤销授权。
- `other/`：表统计信息收集与截断。

## 使用

使用 [snf-parser](https://github.com/SyntaxNF/parser) 读取 `.snf` 文件，选择顶层入口，再由消费方提供标识符、表达式、类型和语句体等输入。SNF 记号、定义指令与 AST 接口统一见 [parser 使用说明](https://github.com/SyntaxNF/parser#使用)和 [SNF 参考](https://github.com/SyntaxNF/parser/blob/main/docs/snf-reference.md)。

同一语句的变体使用 `CASE`。版本判断、操作映射、分支限制、输入处理、权限与执行均由消费方负责。Studio 通过 Git 子模块引用本仓库，在集成工作区编译和发布 `.snf.json`。

生成器应遵循 [parser 的生成约定](https://github.com/SyntaxNF/parser/blob/main/docs/snf-reference.md#生成时的分组间隔)，并清理模板结构产生的 SQL 圆括号内尾逗号，保留调用方提供的输入文本。

## 方言输入约定

- 标识符、数据类型、表达式、视图查询与复杂分区片段按所在 SQL 上下文提供；嵌套内容不是独立的语句入口。
- 聚簇索引、分区、约束和权限按 TiDB 的版本及对象条件选择，不套用同名 MySQL 子句。

## 维护与检查

定义文件放入对应语句目录，文件名使用小写和连字符；首行保留官方来源，不手工修改或提交生成的 `*.snf.json`。

本仓库没有独立验证脚本；源模板编译与集成验证由 Studio 工作区负责。`pnpm build:snf` 是从 Studio 根目录编译和构建所有方言发布产物的入口，不会在 TiDB 上执行 SQL。
