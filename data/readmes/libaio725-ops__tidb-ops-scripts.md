# tidb-ops-scripts

TiDB 运维与割接工具脚本集，当前包含 `tidb_cutover_tools` 割接工具（权限回收/回滚 + 全集群连接清理）。

## 目录结构

```text
tidb-ops-scripts/
├── README.md
├── requirements.txt
└── tidb_cutover_tools/
    ├── config.example.yaml      # 配置模板（复制为 config.yaml 后使用，不入库）
    ├── tidb_revoke_privs.py     # 权限回收与回滚脚本（默认 Dry-Run）
    └── tidb_kill_connections.py # 全集群连接清理脚本（默认 Dry-Run 兼巡检）
```

## 环境准备

- **Python 3.6+**
- 安装依赖：

```bash
pip install -r requirements.txt
```

## 配置说明

复制配置模板为本地 `config.yaml`（已在 `.gitignore` 中排除，不会提交到仓库）：

```bash
cd tidb_cutover_tools
cp config.example.yaml config.yaml
```

按实际环境编辑 `config.yaml`：

```yaml
connection:
  host: "127.0.0.1"     # 入口 TiDB 地址（建议直连某一节点或 VIP）
  port: 4000
  user: "root"
  password: ""          # 建议留空，运行时通过环境变量 TIDB_PASSWORD 传入

# 可选：手动指定所有 TiDB 节点 IP:Port；留空则自动从 INFORMATION_SCHEMA.CLUSTER_INFO 发现
tidb_nodes: []
  # - "192.0.2.1:4000"
  # - "192.0.2.2:4000"

# 强制白名单（按 User 名匹配，绝对不回收权限、不 Kill 连接；root 会始终内置保护）
whitelist_users:
  - "root"
  # - "ticdc_user"
  # - "dm_user"
  # - "monitor_user"
  # - "unused_role"     # 注意：未分配给任何用户的孤立 RBAC 角色不在 mysql.role_edges 中，需按需加入白名单
```

建议通过环境变量传入密码，避免明文落盘：

```bash
export TIDB_PASSWORD='your_root_password'
```

## 标准割接执行流程

> 割接时请遵循 **「先回收权限 → 再清理存量连接 → 必要时回滚权限」** 的顺序，防止连接池在权限未回收前重连继续写入。

以下命令均建议在 `tidb_cutover_tools/` 目录下执行（脚本会在当前工作目录自动生成 `logs/` 与 `backups/`）。

### 1. 权限回收（`tidb_revoke_privs.py`）

- 默认 **Dry-Run** 模式：不会修改数据库，但会按账号分组生成权限备份快照（`backups/rollback_grants_<timestamp>.sql`），方便提前复核。
- 自动跳过 `whitelist_users` 中的账号以及 `mysql.role_edges` 中已分配的 RBAC 角色本身；兼容普通权限、`WITH GRANT OPTION`、RBAC 角色授权与 `DEFAULT ROLE`。

```bash
# 1) Dry-Run 预览待回收权限并生成备份快照
python3 tidb_revoke_privs.py -c config.yaml

# 2) 正式执行回收（需输入 yes 二次确认；回收前会再次落盘快照，完成后等待 2 秒双重复核）
python3 tidb_revoke_privs.py -c config.yaml --execute
```

### 2. 全集群连接清理（`tidb_kill_connections.py`）

- 自动从 `INFORMATION_SCHEMA.CLUSTER_INFO` 发现所有 TiDB 节点（或使用 `config.yaml` 中的 `tidb_nodes`），逐节点直连采集非白名单会话并执行 `KILL TIDB <id>`。
- 某节点无非白名单连接时自动跳过；清理完成后等待 2 秒通过 `INFORMATION_SCHEMA.CLUSTER_PROCESSLIST` 做全集群残留复查。

```bash
# 1) Dry-Run 巡检各节点非白名单活跃连接
python3 tidb_kill_connections.py -c config.yaml

# 2) 正式执行清理（需输入 yes 二次确认）
python3 tidb_kill_connections.py -c config.yaml --execute
```

### 3. 权限回滚（如需回退割接）

使用回收前生成的 `backups/rollback_grants_<timestamp>.sql` 恢复权限与默认角色：

```bash
# 1) Dry-Run 预览回滚 SQL（按账号 / 默认角色分组展示）
python3 tidb_revoke_privs.py -c config.yaml --rollback backups/rollback_grants_YYYYMMDD_HHMMSS.sql

# 2) 正式执行回滚（需输入 yes 二次确认）
python3 tidb_revoke_privs.py -c config.yaml --rollback backups/rollback_grants_YYYYMMDD_HHMMSS.sql --execute
```

## 参数速查

| 脚本 | 参数 | 说明 |
| --- | --- | --- |
| `tidb_revoke_privs.py` | `-c, --config` | 配置文件路径，默认 `config.yaml` |
| `tidb_revoke_privs.py` | `--execute` | 正式执行变更（不加则默认 Dry-Run） |
| `tidb_revoke_privs.py` | `--rollback SQL_FILE` | 指定备份 SQL 文件执行权限回滚 |
| `tidb_kill_connections.py` | `-c, --config` | 配置文件路径，默认 `config.yaml` |
| `tidb_kill_connections.py` | `--execute` | 正式执行 Kill（不加则默认 Dry-Run 巡检） |

## 日志与备份产物

- `logs/revoke_<YYYYMMDD_HHMMSS>.log`：权限回收/回滚执行日志
- `logs/kill_<YYYYMMDD_HHMMSS>.log`：连接巡检/清理执行日志
- `backups/rollback_grants_<YYYYMMDD_HHMMSS>.sql`：按 `-- Account:` 与 `-- Default Roles` 分组的权限回滚快照

## 注意事项

1. **安全机制**：两个脚本默认均为 Dry-Run，正式执行必须显式添加 `--execute` 并手动输入 `yes` 二次确认。
2. **孤立 RBAC 角色**：脚本通过 `mysql.role_edges` 识别已分配角色；如果集群中存在已创建但未授予任何用户的角色，请将其加入 `whitelist_users`。
3. **回滚前提**：脚本仅回收/恢复权限（`REVOKE` / `GRANT` / `SET DEFAULT ROLE`），不会 `DROP USER`；回滚后建议等待 2 秒让各节点权限缓存刷新，业务连接池重连即可恢复。
4. **节点发现权限**：运行账号（默认 `root`）需具备查询 `mysql.user`、`mysql.role_edges`、`mysql.default_roles`、`INFORMATION_SCHEMA.CLUSTER_INFO`、`INFORMATION_SCHEMA.CLUSTER_PROCESSLIST` 以及执行 `REVOKE`、`GRANT`、`KILL` 的权限。
