# colab-init

用于快速初始化 Google Colab 运行环境的 Jupyter Notebook 集合，目前包含两种在 Colab 中部署并初始化 **TiDB** 集群的方案。

## Notebook 列表

| Notebook | 部署方式 | 适用场景 | 一键打开 |
| --- | --- | --- | --- |
| [`tidb_playground_colab.ipynb`](./tidb_playground_colab.ipynb) | `tiup playground` | 轻量、启动快、适合单节点功能验证与 SQL 测试 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/libaio725-ops/colab-init/blob/main/tidb_playground_colab.ipynb) |
| [`tidb_cluster_colab.ipynb`](./tidb_cluster_colab.ipynb) | `tiup cluster` | 模拟多节点集群拓扑（PD / TiKV / TiDB 多实例），体验 `tiup cluster` 运维流程 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/libaio725-ops/colab-init/blob/main/tidb_cluster_colab.ipynb) |

## 主要功能

- **参数化配置**：使用 Colab `@param` 表单字段配置 TiDB 版本、节点数量、监听端口、数据目录、是否启用 TiFlash / Monitor 等。
- **环境与依赖初始化**：自动检查 CPU / 内存 / 磁盘资源，安装 `mysql-client`、`jq`、`pymysql` 等常用工具。
- **可选运维工具**：按需安装 `dumpling`、`tidb-lightning`、`br` 等 TiUP 组件，并附带基础命令示例。
- **健康检查与连接测试**：等待集群就绪后检查集群状态，提供 `mysql` CLI 与 Python `pymysql` 两种连接和 CRUD 示例。
- **启停与清理**：包含优雅停止、重启和清理数据目录的单元格。

## 注意事项

1. **资源限制**：免费版 Colab 通常提供约 2 vCPU / 12 GB 内存，建议在 `tidb_cluster_colab.ipynb` 中保持精简拓扑（如 `1 PD + 1~3 TiKV + 1 TiDB`，默认关闭 TiFlash 和 Monitor）。
2. **临时环境**：Colab 实例释放后本地数据会被清空，如需持久化请提前将导出文件保存到 Google Drive。
3. **SSH 说明**：`tiup cluster` 需要通过 SSH 连接目标主机，`tidb_cluster_colab.ipynb` 会自动在 Colab 容器内启动本地 `sshd` 并配置 `127.0.0.1` 免密登录。
