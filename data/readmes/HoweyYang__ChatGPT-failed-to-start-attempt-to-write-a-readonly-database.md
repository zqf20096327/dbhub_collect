# ChatGPT failed to start. — attempt to write a readonly database

Windows 桌面客户端启动失败的一个实际案例：**数据库残留热回滚日志，启动时的只读连接无法完成恢复。** 在保留备份后，让 SQLite 使用读写连接执行恢复，解决了本次启动故障。

![原始启动报错](assets/error.png)

```text
ChatGPT failed to start.
attempt to write a readonly database
```

本文整理于 2026-11-26。适用对象是本例使用 `.codex` 数据目录的 Windows 客户端；原始现场记录的 MSIX 包为 `OpenAI.Codex_26.1120.6357.0`，窗口显示为 ChatGPT。**不要因为窗口名称相同，就把本教程直接套用到其他版本或其他数据目录。**

## 先看结论与适用范围

本例涉及 `%USERPROFILE%\.codex\.codex-global-state.sqlite` 及其同目录的 `-journal` 文件。对保留的故障文件副本重新验证后：

| 操作 | 实测结果 |
| --- | --- |
| 只读打开并读取 schema | 重现 `attempt to write a readonly database` |
| 读写打开并执行 `PRAGMA integrity_check` | 返回 `ok` |
| 恢复后统计 `settings` 表 | 195 条记录 |
| 关闭恢复连接后检查 journal | 文件已消失 |
| 对比原始备份的 SHA-256 | 数据库与 journal 均未改变 |

这支持“热回滚日志 + 只读连接”是本例的直接故障机制。相同报错也可能来自文件权限、目录不可写、只读介质等其他原因，不能仅凭弹窗确定根因。SQLite 的 [`SQLITE_READONLY_ROLLBACK` 定义](https://www.sqlite.org/rescode.html#readonly_rollback)与本例机制一致；本次 Python 3.10 复测未提供扩展错误码，因此不把数值 776 写成客户端现场已捕获的结果。

## 安全修复步骤

### 1. 在外部终端操作，完全退出相关客户端

保存能保存的工作，正常退出 ChatGPT/Codex 桌面客户端和使用同一数据目录的 Codex CLI，再打开独立的 PowerShell。不要从正在使用该数据库的客户端内执行恢复。

可在任务管理器核实相关进程已退出。不要一上来强制结束全部同名进程；强制终止正在写库的进程可能再次留下未完成事务。无法关闭或无法确认数据库无人使用时，先停止操作。

### 2. 核实实际路径

```powershell
$dataDir = Join-Path $env:USERPROFILE '.codex'
# 如果设置了 CODEX_HOME，或曾迁移数据目录，请按实际位置修改。
$db = Join-Path $dataDir '.codex-global-state.sqlite'
Get-Item -LiteralPath $db -Force -ErrorAction Stop
Get-ChildItem -LiteralPath $dataDir -Force -File |
    Where-Object { $_.Name.StartsWith('.codex-global-state.sqlite') } |
    Select-Object Name, Length, LastWriteTime
```

目标库不存在时，停止并重新定位，不要创建一个同名空库。存在 `-journal` 只是线索，不能单独证明它是热日志；热日志还取决于有效头部、锁状态及 super-journal 等条件，详见 [SQLite 热日志判定与恢复过程](https://www.sqlite.org/lockingv3.html#hot_journals)。不要手动修改文件头。

### 3. 备份后，让 SQLite 自己恢复

需要 Python 3.10 或更新版本，不需要额外 Python 包。下载本仓库的 [recover_sqlite.py](recover_sqlite.py)，在其所在目录运行：

```powershell
python .\recover_sqlite.py --db "$db"
```

脚本会先把目标数据库和存在的 `-journal`、`-wal`、`-shm` 复制到数据库旁的新建备份目录，逐个校验 SHA-256，然后以 `mode=rw` 打开已有数据库并执行完整性检查。**该步骤会允许 SQLite 写回恢复结果。** 脚本不会删除数据库、手动删除日志、修改权限或创建缺失数据库。

备份期间必须没有程序使用该数据库。脚本的哈希校验能核对复制内容，不能替代数据库静止这一前提，也不能保证多个活跃文件的事务一致性。更全面的备份可在应用完全退出后保留整个数据目录；其中可能包含登录凭据与会话内容，只能私下保存。

正常输出包含：

```text
Backup: <新建的本地备份目录>
Integrity: ok
```

恢复可能发生在首次读取数据库时，并非只调用 `connect()` 就一定完成。若完整性检查不为 `ok`、出现权限错误或 `database is locked`，保留输出和备份，停止继续尝试；不要改成循环重试、强制删锁或批量重设权限。

**不要手动删除 `-journal` 或 `-wal`。** 前者可能保存恢复所需的原页；后者可能包含已提交、尚未写回主库的数据。SQLite 官方明确说明 [WAL 是数据库持久状态的一部分](https://www.sqlite.org/wal.html#the_wal_file)，复制或迁移数据库时不能随意丢弃。

### 4. 验证原始故障

重新启动客户端，确认能进入主界面、原有工作可打开，并检查这一次启动产生的日志是否仍有同一错误。仅有进程存在、窗口响应或完整性检查通过，都不足以证明全部功能正常。

本例的原始修复记录称，恢复后连续三次启动未出现该报错；本仓库整理时另在故障备份副本上复测了数据库恢复机制，具体见 [验证记录](VERIFICATION.md)。没有为了写教程再次修改当前正在使用的数据库或重启客户端。

本例恢复后 journal 被 SQLite 自动移除。其他数据库若使用 `PERSIST` 或 `TRUNCATE` 模式，成功恢复后也可能保留头部清零或长度为零的文件，因此文件是否消失不是通用成功标准。

## 为什么只读读取也会要求写入？

回滚日志记录事务修改前的数据页。程序或系统异常退出后，如果日志处于需要恢复的状态，SQLite 会先回滚，使数据库回到一致状态，再允许正常读取。这个恢复过程需要写数据库；只读连接无法完成它。

因此，“磁盘上的文件可写”和“当前连接按只读方式打开”是两回事。给文件加权限不能让已有只读连接变成读写连接。直接用读写连接测试还可能顺便恢复数据库，改变现场，所以应先停止使用并保存原始文件，不能把它当作完全无副作用的检查。

## 本次排查留下了什么证据？

原始教程记载，启动日志包含：

```text
windows_runtime_framework_gate_hydration_failed
errorMessage="attempt to write a readonly database"
Desktop bootstrap failed to start the main app
phase=bootstrap-import-main
```

这把范围缩小到客户端启动阶段的本地数据库访问，优先检查本地文件比反复更换网络设置更有针对性。但日志不足以证明所有网络或账号因素都不可能参与启动过程，也不能仅凭 `currentPackageFullNameResult=undefined` 推断具体代码分支。

原始记录还称，Process Monitor 捕获到 `ChatGPT.exe` 以 `Generic Read` 打开目标数据库，随后读取同名 journal，紧接着报错。本仓库未收录原始 PML/CSV，也未重新复核该抓取，因此将其标为**原始排查记录中的观察**，不当作已独立审计的原始追踪。可直接重验的故障备份副本已经重现了只读失败与读写恢复。

如需进一步定位，可使用微软官方 [Process Monitor](https://learn.microsoft.com/en-us/sysinternals/downloads/procmon)，按目标进程名和数据库路径设置过滤，仅捕获一次启动。工具可能需要管理员权限，追踪文件可能很大且含私密路径，不要把完整抓取直接公开上传。只有少量 `ReadFile` 事件，不能证明 SQLite 已完成全部热日志判定。

## 避免把小故障扩大

- 先保留数据和伴生文件，再读取检查；不要直接重置、卸载或清空整个 `.codex`。
- 不要因这一条报错就修改系统 AppX 数据库、系统服务、注册表 ACL 或沙箱权限。
- `integrity_check = ok` 表示 SQLite 结构检查通过，195 条设置记录仍可读也不能证明所有业务数据完全没有损失。未提交事务被回滚属于恢复的正常结果。
- `database is locked`、`database disk image is malformed`、`disk I/O error` 是其他故障信号，需要分别诊断，不能统一套用本例方案。

仓库仅公开整理后的说明、截图、恢复脚本与测试记录；不包含数据库、会话、配置、凭据或完整机器日志。
