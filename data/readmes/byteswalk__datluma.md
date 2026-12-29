# DATLUMA（数览）

跨平台数据库管理工具，后端 Rust，前端 Web UI，形态是 Tauri 桌面应用加可选的浏览器模式。

- 设计文档：`docs/superpowers/specs/2026-10-22-datluma-design.md`
- 实施计划：`docs/superpowers/plans/`

## 开发

```bash
cargo build --workspace
cargo test --workspace
```

## 集成测试数据库

驱动的一致性测试需要真实数据库。连接 URL 从环境变量读取，未设置时对应测试会自动跳过：

| 环境变量 | 示例 |
|---|---|
| `DATLUMA_TEST_MYSQL_URL` | `mysql://root:datluma@127.0.0.1:3306/datluma_test` |
| `DATLUMA_TEST_MARIADB_URL` | `mysql://root:datluma@127.0.0.1:3307/datluma_test` |
| `DATLUMA_TEST_PG_URL` | `postgres://postgres:datluma@127.0.0.1:5432/datluma_test` |
| `DATLUMA_TEST_DM_URL` | `dm://SYSDBA:密码@127.0.0.1:5236` |
| `DATLUMA_TEST_ORACLE_URL` | `oracle://datluma:datluma@127.0.0.1:1521/FREEPDB1` |
| `DATLUMA_TEST_SQLSERVER_URL` | `sqlserver://sa:密码@127.0.0.1:1433/datluma_test` |

- 达梦走 JDBC 桥接，驱动 jar 所在目录可以用 URL 参数 `jdbc_dir` 指定，不指定时用内置的驱动。Oracle 默认在运行时加载本机的 Instant Client，目录用 `oracle_client_lib_dir` 指定，不指定时会按 `ORACLE_HOME`、PATH 和常见安装位置自动查找。

有 Docker 时可以一键启动这三个测试库：

```bash
docker compose -f docker/docker-compose.test.yml up -d
```

PowerShell 中设置环境变量：`$env:DATLUMA_TEST_MYSQL_URL = "mysql://root:datluma@127.0.0.1:3306/datluma_test"`

## 许可

Copyright 2026 大连博渊数字科技有限公司。源代码以 [Apache License 2.0](LICENSE) 发布，可以免费使用（包括商业用途）、修改和分发。

- 该许可不包括“DATLUMA”“数览”名称、Logo 和吉祥物形象的使用权，见 [NOTICE](NOTICE)。
- 安装包里的第三方组件适用各自的许可，其中部分数据库驱动不是开源软件，见 [THIRD-PARTY-NOTICES](THIRD-PARTY-NOTICES) 和[安装包补充条款](licenses/BINARY-TERMS.txt)。
- 依赖有变化时，运行 `node scripts/gen-licenses.mjs` 更新开源库声明。

问题反馈：<https://github.com/byteswalk/datluma/issues>。商务合作、授权和安全漏洞请发邮件到 <contact@boyuanshuzi.com>，漏洞请不要公开提 issue。
