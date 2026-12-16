# TiDB BR 定时全量备份

使用 Bash 调用 TiDB BR 的 `backup full`，可选择 NAS 或 S3 作为备份目标。每次运行使用独立的备份路径，默认保留 7 天。

## 环境要求

- Linux，具备 Bash、GNU coreutils、GNU findutils 和 util-linux。
- 安装与 TiDB 集群版本匹配的 BR，运行脚本的机器能连接 PD 和 TiKV。PD 地址支持逗号分隔，集群启用了 mTLS 时配置 CA、证书和私钥的文件路径。［[BR 命令手册](https://docs.pingcap.com/tidb/stable/use-br-command-line-tool/)］
- NAS 模式需要先挂载共享卷。S3 模式需要 AWS CLI v2，并且 BR 和 TiKV 都能访问 S3 服务。

## 配置与运行

```bash
cp backup.conf.example backup.conf
chmod 600 backup.conf
```

在 `backup.conf` 中填写 `PD_ENDPOINTS`、`BR_BIN` 和 `LOG_DIR`。用 `RETENTION_DAYS` 设置保留天数，单位为 24 小时，默认 `7`。每个集群和备份目标使用独立的备份目录或 S3 前缀，也各自使用一个日志目录。NAS 模式下，`LOG_DIR` 可以与 `NAS_BACKUP_DIR` 相同。配置文件由 Bash 加载，使用自己管理的配置文件。

### NAS

```bash
STORAGE_TYPE='nas'
NAS_MOUNT_POINT='/mnt/tidb-backups'
NAS_BACKUP_DIR='/mnt/tidb-backups/cluster-a'
```

先在 BR 主机和所有 TiKV 节点挂载同一个共享卷，使用一致的绝对路径。预先创建 `NAS_BACKUP_DIR`，让 BR 和 TiKV 的运行账号都能写入备份目录，且 cron 账号能清理其中的文件。两者使用不同账号时，在 NAS 上设置能继承的共享用户组或默认 ACL。脚本使用 `local://` 调用 BR，并在备份和清理前检查本机挂载。［[PingCAP 共享存储说明](https://docs.pingcap.com/tidb/stable/backup-and-restore-faq/#where-are-the-backed-up-files-stored-when-i-use-local-storage)］

### S3

```bash
STORAGE_TYPE='s3'
S3_URI='s3://example-backups/tidb/cluster-a'
S3_REGION='us-east-1'
AWS_BIN='/usr/local/bin/aws'
# S3_ENDPOINT_URL='https://s3.example.net'
# export AWS_PROFILE='tidb-backup'
```

`S3_URI` 需要包含专用前缀，路径段可使用字母、数字、点、下划线和连字符。先创建存储桶，再为运行 cron 的账号配置 IAM 角色、AWS 凭据文件或 AWS 凭据环境变量。使用命名 profile 时，在环境或配置中导出 `AWS_PROFILE`。凭据留在 AWS 凭据提供方。BR 和 AWS CLI 需要访问同一个存储桶与前缀。［[PingCAP S3 凭据与权限](https://docs.pingcap.com/tidb/stable/backup-and-restore-storages/#authentication)］

- 对于 MinIO 等 S3 兼容服务，设置 `S3_ENDPOINT_URL`，并在所用的 AWS CLI profile 中根据服务要求将 `s3.addressing_style` 设为 `path`。［[AWS CLI S3 配置](https://docs.aws.amazon.com/cli/latest/topic/s3-config.html)］
- `S3_SEND_CREDENTIALS` 默认为 `true`。BR 和 TiKV 各自使用可访问备份存储的 IAM 角色时，设为 `false`。
- 执行账号需要桶的 `s3:ListBucket` 权限，以及备份前缀的 `s3:GetObject`、`s3:PutObject`、`s3:DeleteObject` 和 BR 所需的 `s3:AbortMultipartUpload` 权限。

### 添加 cron

把项目放到固定目录，例如 `/opt/tidb-br-backup`。先用将要运行 cron 的账号执行一次，确认备份成功并检查日志。

```bash
/bin/bash /opt/tidb-br-backup/tidb-br-backup.sh /opt/tidb-br-backup/backup.conf
```

省略配置文件参数时，脚本读取同目录下的 `backup.conf`。以下示例每天凌晨 2 点按 cron 所用时区执行，脚本日志使用北京时间。请先创建 `cron.log` 的父目录并确认执行账号有写权限，再在该账号的 `crontab -e` 中添加以下一行。每个备份目标安排在一台机器上调度。

```cron
0 2 * * * TZ=Asia/Shanghai /bin/bash /opt/tidb-br-backup/tidb-br-backup.sh >> /var/log/tidb-br/cluster-a/cron.log 2>&1
```

## 清理与日志

- BR 返回成功且脚本检查 `backupmeta` 非空后，按备份开始时间清理过期数据。只处理当前目标下由脚本登记的备份。同一日志目录的任务通过 `flock` 防止重叠执行。
- 备份失败时跳过本轮清理，之前的备份继续保留。失败留下的备份文件在过期后随下一次成功的备份清理。清理单个备份失败时会保留登记标记，后续成功运行可重试。
- S3 清理针对当前对象。桶开启版本控制时，用 S3 Lifecycle 回收非当前版本和过期删除标记。未完成的分段上传也可通过 Lifecycle 回收。［[S3 Lifecycle 操作](https://docs.aws.amazon.com/AmazonS3/latest/userguide/intro-lifecycle-rules.html)］
- `cron.log` 通过 `>> ... 2>&1` 追加脚本输出，包括初始化错误、备份开始与结果、清理结果和锁冲突。手动运行时可直接在终端查看进度。
- `LOG_DIR/backup.log` 同时记录脚本运行状态和挂载检查、清理等命令的错误详情。
- 脚本每次只调用一次 `br backup full`。`full-*` 存放全量备份数据，`br-logs-full-*` 存放该次运行的 `br.log` 和 `console.log`，分别记录 BR 详细日志和控制台输出。
- 脚本日志默认使用运行环境的本地时区，并标明 UTC 偏移，例如 `2026-12-14T09:36:22+08:00`。可在 `backup.conf` 中加上 `export TZ=Asia/Shanghai` 固定使用北京时间。备份保留期限只适用于备份数据。
- 退出码 `0` 表示备份与清理均成功，`75` 表示已有同一任务运行。备份或清理失败均返回非零，具体阶段和 BR 退出码可在 `backup.log` 查看。
