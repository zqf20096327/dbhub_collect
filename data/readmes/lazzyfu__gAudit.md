# gAudit

![GO](https://img.shields.io/badge/go-1.23-brightgreen.svg?style=flat-square)
![Download](https://img.shields.io/github/downloads/lazzyfu/gAudit/total?style=flat-square)
![License](https://img.shields.io/github/license/lazzyfu/gAudit?style=flat-square)
[![release](https://img.shields.io/github/v/release/lazzyfu/gAudit.svg)](https://github.com/lazzyfu/gAudit/releases)
<img alt="Github Stars" src="https://img.shields.io/github/stars/lazzyfu/gAudit?logo=github">

gAudit 使用 [TiDB SQL 解析器](internal/parser/parse.go) 审核 MySQL 和 TiDB 的 DDL、DML，也可单独提取 SQL 涉及的表名。

[快速开始](docs/start.md) · [审核规则](docs/rules.md) · [审核参数](docs/parameters.md) · [最佳实践](docs/practice.md)

## HTTP 接口

以下示例使用仓库 [config.json](config.json) 中的监听地址 `127.0.0.1:8082`。两个接口都接收 JSON，`sqltext` 可包含用分号分隔的多条 SQL。

| 方法和路径 | 用途 | 是否连接目标数据库 |
| --- | --- | --- |
| `POST /api/v1/audit` | 逐条审核 SQL，返回规则提示和影响行数 | 是，按需读取元数据、检查行数或获取执行计划 |
| `POST /api/v1/extract-tables` | 解析 SQL，逐条返回表名、语句类型和原文 | 否 |

## 审核 SQL

将连接信息换成目标库的审核账号和地址。假设 `db1.lab` 已存在且没有 `note` 列。示例将本次请求的 VARCHAR 长度上限设为 64，新增列长度为 128，因此会收到告警。

```bash
curl -sS -H 'Content-Type: application/json' --data-binary @- http://127.0.0.1:8082/api/v1/audit <<'JSON'
{
  "db_host": "127.0.0.1",
  "db_port": 3306,
  "db_user": "gaudit",
  "db_password": "<替换为审核账号密码>",
  "db": "db1",
  "timeout": 3000,
  "custom_audit_parameters": {
    "MAX_VARCHAR_LENGTH": 64
  },
  "sqltext": "ALTER TABLE lab ADD COLUMN note VARCHAR(128) NOT NULL DEFAULT '' COMMENT '备注'"
}
JSON
```

返回示例

```json
{
  "request_id": "e18c1a41-94eb-4ec2-bd41-13c7552caadd",
  "code": "0000",
  "data": [
    {
      "summary": [
        "列`note`长度太大（max = 64），当前varchar长度为128，请使用BLOB或TEXT类型替代[表`lab`]"
      ],
      "level": "WARN",
      "affected_rows": 0,
      "type": "AlterTable",
      "finger_id": "B7DA875688F06BB3",
      "query": "ALTER TABLE lab ADD COLUMN note VARCHAR(128) NOT NULL DEFAULT '' COMMENT '备注'",
      "extra": {
        "mergeAlter": "lab"
      }
    }
  ],
  "message": "success"
}
```

### 请求字段

| 字段 | 说明 |
| --- | --- |
| `db_host`、`db_port` | gAudit 服务可访问的目标数据库地址和端口 |
| `db_user`、`db_password` | 目标数据库的审核账号和密码 |
| `db` | 本次审核的目标库 |
| `timeout` | 连接及读写超时，单位为毫秒 |
| `custom_audit_parameters` | 可选，仅覆盖本次审核。优先级从高到低为请求、启动时读取的[配置文件](config.json)、[内置值](internal/config/config.go) |
| `sqltext` | 待审核的 SQL |

### 判断审核结果

1. 先检查 `code`。`"0001"` 表示请求失败，原因见 `message`。`"0000"` 表示请求处理成功。
2. 再检查 `data` 中的所有结果。`INFO` 表示该项通过，`WARN` 的具体原因见 `summary`。同一请求中有多条 ALTER 时，结果末尾还可能有合并提示。
3. `query` 为原始语句，`finger_id` 为 SQL 指纹标识。`affected_rows` 可以是 VALUES 行数或执行计划估算值，前置检查终止时也可能为 0。gAudit 不直接执行提交的 DDL 或 DML。

## 提取表名

只需传入 `sqltext`。下面的请求同时提取 SELECT 和 UPDATE 使用的表。

```bash
curl -sS -H 'Content-Type: application/json' --data-binary @- http://127.0.0.1:8082/api/v1/extract-tables <<'JSON'
{
  "sqltext": "SELECT id FROM lab; UPDATE lab SET a = 1 WHERE id = 2;"
}
JSON
```

返回示例

```json
{
  "request_id": "e18c1a41-94eb-4ec2-bd41-13c7552caadd",
  "code": "0000",
  "data": [
    {
      "tables": [
        "lab"
      ],
      "type": "SELECT",
      "query": "SELECT id FROM lab;"
    },
    {
      "tables": [
        "lab"
      ],
      "type": "UPDATE",
      "query": " UPDATE lab SET a = 1 WHERE id = 2;"
    }
  ],
  "message": "success"
}
```

## Python 示例

安装 `requests`，按目标环境调整 [scripts/python_api.py](scripts/python_api.py) 中的连接信息，然后运行 `python3 scripts/python_api.py`。脚本会提示输入数据库密码。导入 `GAuditApi` 类时不会发起请求。
