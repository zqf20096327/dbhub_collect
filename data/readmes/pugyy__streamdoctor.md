<div align="center">

# StreamDoctor

**Apache Flink® diagnostics · Read-only capture · Offline incident replay**<br>
**Apache Flink® 作业诊断 · 只读采集 · 离线故障回放**

[![Release](https://img.shields.io/github/v/release/pugyy/streamdoctor?style=flat-square&color=244acb)](https://github.com/pugyy/streamdoctor/releases/latest)
[![CI](https://github.com/pugyy/streamdoctor/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/pugyy/streamdoctor/actions/workflows/check.yml)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue?style=flat-square)](LICENSE)
[![Java](https://img.shields.io/badge/Java-17%2B-ef7b29?style=flat-square)](pom.xml)
[![Flink](https://img.shields.io/badge/REST%20tested-Flink%202.3.1%20%2B%202.4.0-red?style=flat-square)](.github/workflows/check.yml)

**[English](#english) · [中文](#中文) · [Live demo](https://pugyy.github.io/streamdoctor/) · [在线演示](https://pugyy.github.io/streamdoctor/?lang=zh) · [Download / 下载](https://github.com/pugyy/streamdoctor/releases/latest)**

</div>

---

## English

[Features](#features) · [Quickstart](#quickstart) · [Incident walkthrough](#incident-walkthrough) · [CLI](#command-line) · [Fault lab](#warehouse-lab) · [FAQ](#faq) · [Releases](#version-history)

StreamDoctor turns Apache Flink REST metrics into an offline HTML report. Trace a finding to the operator, subtask and sampling round, even after the job is gone.

**1,228 records/s. 0% backpressure. Why did the watermark stop?**

In a local fault experiment, Flink kept writing orders to MySQL. Checkpoints finished in 12.5 ms on average. Yet all 64,554 orders we checked in the database had the same event timestamp. StreamDoctor traced the stall to the first place it was visible, the source output at V01.

[**Replay the incident →**](https://pugyy.github.io/streamdoctor/Timeline-en.html#window-2) · [Check the independent measurements](https://pugyy.github.io/streamdoctor/Warehouse-en.html#eventtime/frozen) · [Download v0.6.0](https://github.com/pugyy/streamdoctor/releases/tag/v0.6.0)

[![The middle window matches WM-01 at V01 while the sink still handles 1,228 records per second](docs/assets/timeline.png)](https://pugyy.github.io/streamdoctor/Timeline-en.html#window-2)

### Features

[中文对照](#功能概览)

**New in v0.6.0** · Use `probe` to check coverage, `watch` to record consecutive windows and `timeline` to replay them. Run from a terminal or the desktop app with read-only access. No agents, job changes or cluster restarts.

| On-call question | Evidence to follow |
| --- | --- |
| **Are events advancing?** | [Watermarks](https://pugyy.github.io/streamdoctor/Timeline-en.html#window-2) alongside record counter changes for the same subtask. Idle or interrupted samples break the chain. |
| **Where does pressure build?** | [Backpressure](https://pugyy.github.io/streamdoctor/StreamDoctor-en.html#slow-sink) on one side of an edge and a busy downstream subtask in the same round. |
| **Kafka partition or hot key?** | Compare [source imbalance](https://pugyy.github.io/streamdoctor/Warehouse-en.html#resilience/partition) with [skew after `keyBy`](https://pugyy.github.io/streamdoctor/StreamDoctor-en.html#hot-key). Inspect `pendingRecords` separately from committed offsets. |
| **Why are checkpoints late?** | [Inspect each phase](https://pugyy.github.io/streamdoctor/Checkpoint-en.html#checkpoint-phases) down to the peak subtask. Check failed attempts triggered during the window. |
| **Did the fix hold?** | [Compare windows](https://pugyy.github.io/streamdoctor/Handoff-en.html#comparison) against a baseline. Check coverage and execution identity, then export a Markdown handoff or JSON for CI. |

```mermaid
flowchart LR
  A["Flink REST · GET"] --> B["Preflight & capture"]
  B --> C["Local JSON snapshots"]
  C --> D["Offline replay"]
  D --> E["Interactive HTML"]
  D --> F["Markdown / JSON / CI"]
```

### Quickstart

[中文对照](#快速开始)

| Start here | What to do |
| --- | --- |
| [**Open the demo**](https://pugyy.github.io/streamdoctor/) | Explore a recorded job in your browser. No install or account required. |
| [**Windows x64 ZIP**](https://github.com/pugyy/streamdoctor/releases/download/v0.6.0/StreamDoctor-0.6.0-windows-x64.zip) | Extract it and double-click **Start Studio.cmd**. Includes Temurin 17. |
| [**Portable ZIP**](https://github.com/pugyy/streamdoctor/releases/download/v0.6.0/StreamDoctor-0.6.0-analyzer.zip) | Bring Java 17+ on Linux, macOS or Windows. The examples work offline. |
| [**Source**](https://github.com/pugyy/streamdoctor/tree/v0.6.0) | Use JDK 21 and Maven 3.9 to build the analyzer and optional fault lab. |

[Release checksums](https://github.com/pugyy/streamdoctor/releases/tag/v0.6.0) · [Operator guide](docs/Operations.en.md) · [Rule reference](docs/Rules.en.md) · [Test results](docs/Validation-v0.6.0.md)

**Try the recording.** From the extracted ZIP, run the following with Java on your path. On Windows, you can replace `java -jar streamdoctor.jar` with `.\streamdoctor-en.cmd`.

```sh
java -jar streamdoctor.jar --lang en timeline examples --out incident.html
java -jar streamdoctor.jar --lang en diagnose examples/window-002.json
```

Open `incident.html`. Choose window **02** and **Event time**. Inspect the stalled subtasks, then go to **03** and compare with **Previous window**. For a quick start without a terminal, open the bundled `Timeline-en.html`.

**Build and replay from source**

```sh
git clone https://github.com/pugyy/streamdoctor.git
cd streamdoctor
mvn -B -ntp verify
java -jar target/streamdoctor.jar --lang en timeline warehouse/evidence/eventtime --out demo.html
```

### Incident walkthrough

[中文对照](#故障复盘)

**The timestamp stayed fixed while records kept moving.** In this single-host experiment we held the event timestamp constant in the producer. StreamDoctor saw only Flink metrics. The lab separately counted distinct event timestamps in MySQL to check what happened.

| Window | Sink input · records/s | Orders checked in MySQL | Distinct event times | Finding |
| --- | ---: | ---: | ---: | --- |
| [01 · Baseline](https://pugyy.github.io/streamdoctor/Timeline-en.html#window-1) | 1,257 | 65,472 | 900 | — |
| [02 · Fixed timestamp](https://pugyy.github.io/streamdoctor/Timeline-en.html#window-2) | **1,228** | **64,554** | **1** | **WM-01 · V01** |
| [03 · Restored](https://pugyy.github.io/streamdoctor/Timeline-en.html#window-3) | 1,224 | 65,631 | 908 | — |

All 4 source subtasks kept counting records while their output watermarks stayed flat for at least 47 seconds. V02 and V03 showed the same stalled value. StreamDoctor groups those observations under V01 and retains evidence for each subtask. On your job, also check idle partitions, emission intervals and replayed timestamps.

[Original snapshot](warehouse/evidence/eventtime/frozen/snapshot.json) · [Independent counts](warehouse/evidence/eventtime/measurements.json) · [How WM-01 works](docs/Rules.en.md#event-time)

**A different pattern looks like Kafka lag.** In a separate run, adding 430 ms per MySQL batch cut sink input from 1,202 to 480 records/s. Upstream backpressure reached 77.3%. After removing the delay the sink recovered to 1,204 records/s, while the Kafka group still trailed by 2,100 offsets. The lab checked again after draining. Only then did the gap reach zero.

[Inspect the slow writes](https://pugyy.github.io/streamdoctor/Warehouse-en.html#verify/backlog) · [Compare against baseline](https://pugyy.github.io/streamdoctor/Handoff-en.html#comparison) · [Check the final counts](warehouse/evidence/verify/measurements.json)

### Command line

[中文对照](#命令行)

Start in the extracted ZIP. Replace the example URL with an authorized Flink REST endpoint. For multiple running jobs, append `--job-id` and the 32-character lowercase hex ID from `list` to each online command that selects a job. Choose fresh output paths.

```sh
java -jar streamdoctor.jar --lang en list --endpoint http://127.0.0.1:8081
java -jar streamdoctor.jar --lang en probe --endpoint http://127.0.0.1:8081 --duration 60s --interval 12s --watermarks
java -jar streamdoctor.jar --lang en watch --endpoint http://127.0.0.1:8081 --duration 60s --interval 12s --windows 3 --watermarks --out incident-01
```

`probe` estimates coverage and REST load before recording. `watch` saves each window immediately. Open `incident-01/timeline.html` or read `summary.json`. For one window, use `doctor` with the same capture options and omit `--windows`.

| Workflow | Commands |
| --- | --- |
| Find the job and check access | `list` · `probe` |
| Save a snapshot, a report or a recording | `capture` · `doctor` · `watch` |
| Inspect saved evidence | `diagnose` · `report` · `diff` · `timeline` |
| Explore examples or run a local job | `demo` · `recovery-report` · `lab` (requires the lab build) |

**Use it in CI.** The first command saves a handoff. The second saves the comparison and returns `3` because this sample adds `CP-02`, `LAG-02` and `BP-02`.

```sh
java -jar streamdoctor.jar --lang en diff baseline-snapshot.json backlog-snapshot.json --format markdown --out handoff.md
java -jar streamdoctor.jar --lang en diff baseline-snapshot.json backlog-snapshot.json --format json --out review.json --fail-on-new --require-complete
```

| Exit | Meaning |
| --- | --- |
| `0` | Command succeeded. Without a gate this includes runs with findings. |
| `1` / `2` | File, snapshot or REST failure / invalid arguments or rule profile. |
| `3` | `--fail-on-finding` matched, or `--fail-on-new` confirmed a new or changed match. |
| `4` | A requested quality check failed or the comparison could not establish a clean result. |

[Authentication, limits and gate precedence](docs/Operations.en.md) · [Explain coverage and thresholds](docs/Rules.en.md)

### Warehouse lab

[中文对照](#数仓实验室)

The [interactive lab](https://pugyy.github.io/streamdoctor/Warehouse-en.html) ships with **5 suites covering 20 windows**. Across those archived runs, 2,420,025 synthetic orders reconciled by count and amount. Each suite used fresh data and finished with a zero committed offset gap. All services ran on one host.

```mermaid
flowchart LR
  A["Kafka 3.9.1 · 4 partitions"] --> B["V01 · Orders"]
  subgraph cluster["Flink 2.3.1 · 1 JobManager · 2 TaskManagers"]
    B --> C["V02 · Key by customer"]
    C --> D["V03 · JDBC batches"]
  end
  D --> E["MySQL 9.5 · Order facts"]
```

| Try a failure | Compare against |
| --- | --- |
| [Slow sink](https://pugyy.github.io/streamdoctor/Warehouse-en.html#pipeline/slow-sink) · [Hot key](https://pugyy.github.io/streamdoctor/Warehouse-en.html#pipeline/hot-key) · [Partition skew](https://pugyy.github.io/streamdoctor/Warehouse-en.html#resilience/partition) | The subtask that first diverges and the pressure on each incoming edge. |
| [Slow checkpoint](https://pugyy.github.io/streamdoctor/Warehouse-en.html#pipeline/checkpoint) · [Timeout](https://pugyy.github.io/streamdoctor/Warehouse-en.html#resilience/cp-timeout) | Recent successful durations and the IDs of attempts that actually failed. |
| [Worker exit](https://pugyy.github.io/streamdoctor/Warehouse-en.html#pipeline/worker-loss) · [JDBC disconnect](https://pugyy.github.io/streamdoctor/Warehouse-en.html#disconnect/jdbc-loss) · [Resubmission](https://pugyy.github.io/streamdoctor/Warehouse-en.html#pipeline/parallelism2) | Execution changes, time back to `RUNNING` and the later backlog check. |
| [Stalled watermark](https://pugyy.github.io/streamdoctor/Warehouse-en.html#eventtime/frozen) | An independent timestamp count from the database. |

On Windows, install Python and MySQL Server, then run `build.cmd` from source. In **Warehouse Lab.cmd**, choose **7** for the event-time experiment or **5** for all suites. Allow about 38 minutes for the complete run. [Setup and isolation](warehouse/README.en.md) · [Archived data](warehouse/evidence) · [SQL](warehouse/warehouse.sql)

[![Slow MySQL writes and independently measured Kafka offsets in the lab](docs/assets/warehouse.png)](https://pugyy.github.io/streamdoctor/Warehouse-en.html#verify/backlog)

### FAQ

[中文对照](#常见问题)

**What leaves the cluster?** The analyzer reads metrics via GET and writes reports locally. No job names, endpoint URLs, request headers or business records are saved in the snapshot. Files still reveal timing, topology, performance and execution fingerprints. Review them before sharing.

**How much does a capture cost?** Each window allows up to 1,200 requests with 4 workers by default. On a simulated 1,024-subtask job, 3 rounds of rotation sampled 192 distinct subtasks versus 64 with fixed sampling, both using 207 requests. Use `--sampling fixed` for counter continuity when capped. [Method and limits](docs/Validation-v0.6.0.md)

**Can a clean report miss an incident?** Yes. Check rule coverage, gaps and execution stability. A source may omit `pendingRecords`. Rotating samples can miss a short stall. A restarted job may no longer be comparable. [See an interrupted capture](https://pugyy.github.io/streamdoctor/Recovery-en.html)

**What has been tested?** 120 automated tests, bilingual replay of all 20 archived windows and real Flink 2.3.1 / 2.4.0 mini-clusters. The full warehouse used Flink 2.3.1. Validate multi-host failover, permissions and capacity in your own environment.

### Version history

[中文对照](#版本历史)

| Version | Changes |
| --- | --- |
| [**0.6.0**](https://github.com/pugyy/streamdoctor/releases/tag/v0.6.0) | Preflight, rotating sampling, watermark diagnostics, multi-window recording and offline replay, plus a Windows package with Java. |
| **0.5.0** | Compare findings by rule family, export a Markdown handoff and gate new matches or incomplete inputs in CI. |
| **0.4.0** | Bound concurrent sampling, redistribute spare slots and inspect checkpoint phase peaks by vertex and subtask. Read both snapshot formats. |
| **0.3.0** | Add rule coverage, CI exit codes, configurable thresholds and gateway authentication. Fix missing metric reporting, option errors, version consistency, snapshot selection and file handling. |
| **0.2.2** | Filter evidence rows, export individual snapshots and switch themes. Reuse warm metric discovery and replay 17 windows in one JVM. |
| **0.2.1** | Bilingual Studio, CLI findings and reports. Replay tests check that both languages return the same evidence. |
| **0.2.0** | Kafka–Flink–MySQL lab, source backlog rules, rising backpressure and repeated checkpoint failures. |
| **0.1.2** | Three-window recovery replay, checkpoint window checks and safeguards for snapshot comparisons. |

For a missed finding or false alarm, share the Flink version, sampling interval and expected behavior. A synthetic example is enough. Omit credentials, cluster addresses and production data. [Contributing](CONTRIBUTING.md) · [Open an issue](https://github.com/pugyy/streamdoctor/issues/new/choose)

StreamDoctor is an independent project licensed under [Apache-2.0](LICENSE). Apache Flink® is a trademark of the Apache Software Foundation.

---

## 中文

[功能概览](#功能概览) · [快速开始](#快速开始) · [故障复盘](#故障复盘) · [命令行](#命令行) · [数仓实验室](#数仓实验室) · [常见问题](#常见问题) · [版本历史](#版本历史)

StreamDoctor 把 Apache Flink REST 指标整理成一份可离线查看的 HTML 报告。即使作业已经下线，也能从告警查到对应的节点、子任务和采样轮次。

**每秒 1,228 条，反压 0%，为什么 Watermark 停了？**

在一次本地故障实验中，Flink 仍在往 MySQL 写订单，Checkpoint 平均只用 12.5 毫秒。但我们从数据库抽查了 64,554 条订单，事件时间全都相同。StreamDoctor 标出了最早观测到停滞的位置，也就是源节点 V01 的输出端。

[**回放故障现场 →**](https://pugyy.github.io/streamdoctor/Timeline.html#window-2) · [核对独立测量数据](https://pugyy.github.io/streamdoctor/Warehouse.html#eventtime/frozen) · [下载 v0.6.0](https://github.com/pugyy/streamdoctor/releases/tag/v0.6.0)

[![中间窗口的 WM-01 在 V01 命中，末端每秒仍接收 1,228 条记录](docs/assets/timeline-zh.png)](https://pugyy.github.io/streamdoctor/Timeline.html#window-2)

### 功能概览

[English](#features)

**v0.6.0 新增** · 用 `probe` 预检覆盖范围，`watch` 连续记录，`timeline` 离线回放。命令行和桌面工作台都能使用，只需读取权限，无需安装探针、改动作业或重启集群。

| 排障问题 | 从哪里查起 |
| --- | --- |
| **事件时间在推进吗？** | [对照 Watermark](https://pugyy.github.io/streamdoctor/Timeline.html#window-2) 和同一子任务的记录计数增量。空闲或采样中断会打断连续判断。 |
| **反压从哪里传来？** | [沿拓扑查看反压](https://pugyy.github.io/streamdoctor/StreamDoctor.html#slow-sink)，对照同一轮的上游反压和下游子任务忙碌度。 |
| **Kafka 分区不均还是热点 Key？** | 对照[源端负载](https://pugyy.github.io/streamdoctor/Warehouse.html#resilience/partition)和 [`keyBy` 后的倾斜](https://pugyy.github.io/streamdoctor/StreamDoctor.html#hot-key)，分别核实 `pendingRecords` 和消费组已提交位点。 |
| **Checkpoint 慢在哪一步？** | [按阶段查看耗时](https://pugyy.github.io/streamdoctor/Checkpoint.html#checkpoint-phases)，下钻到峰值子任务，并核对窗口内触发的失败记录。 |
| **处理后真的恢复了吗？** | [对照基线](https://pugyy.github.io/streamdoctor/Handoff.html#comparison)，核对覆盖范围和执行实例，再导出 Markdown 交接单或供 CI 读取的 JSON。 |

```mermaid
flowchart LR
  A["Flink REST · GET"] --> B["预检与采集"]
  B --> C["本地 JSON 快照"]
  C --> D["离线回放"]
  D --> E["交互式 HTML"]
  D --> F["Markdown / JSON / CI"]
```

### 快速开始

[English](#quickstart)

| 选择入口 | 操作 |
| --- | --- |
| [**在线体验**](https://pugyy.github.io/streamdoctor/?lang=zh) | 直接在浏览器查看实测作业，无需安装或登录。 |
| [**Windows x64 版**](https://github.com/pugyy/streamdoctor/releases/download/v0.6.0/StreamDoctor-0.6.0-windows-x64.zip) | 解压后双击 **启动工作台.cmd**，内含 Temurin 17。 |
| [**跨平台便携版**](https://github.com/pugyy/streamdoctor/releases/download/v0.6.0/StreamDoctor-0.6.0-analyzer.zip) | Linux、macOS 或 Windows 自备 Java 17+，内置样例可离线运行。 |
| [**从源码构建**](https://github.com/pugyy/streamdoctor/tree/v0.6.0) | 使用 JDK 21 和 Maven 3.9 构建分析器及可选的故障实验室。 |

[发布包校验值](https://github.com/pugyy/streamdoctor/releases/tag/v0.6.0) · [运维手册](docs/运维手册.md) · [诊断规则](docs/诊断规则.md) · [实测记录](docs/验证记录-v0.6.0.md)

**先跑一遍样例。** 在压缩包解压目录执行以下命令，需要能直接运行 Java。Windows 下可将 `java -jar streamdoctor.jar` 换成 `.\streamdoctor.cmd`。

```sh
java -jar streamdoctor.jar --lang zh timeline examples --out incident.html
java -jar streamdoctor.jar --lang zh diagnose examples/window-002.json
```

打开 `incident.html`，选窗口 **02** 和「事件时间」，查看停滞的子任务。再选 **03**，将对比参照切到「上一窗口」。也可以直接打开包里的 `Timeline.html`，全程无需终端。

**从源码构建并回放**

```sh
git clone https://github.com/pugyy/streamdoctor.git
cd streamdoctor
mvn -B -ntp verify
java -jar target/streamdoctor.jar --lang zh timeline warehouse/evidence/eventtime --out demo.html
```

### 故障复盘

[English](#incident-walkthrough)

**订单一直在写，事件时间却停在原地。** 这次单机实验把生产端的事件时间戳固定住。StreamDoctor 只读取 Flink 指标，实验控制器另外在 MySQL 统计不同的事件时间戳，交叉核对诊断结果。

| 窗口 | 末端输入 · 条/秒 | MySQL 抽查订单 | 不同事件时间数 | 诊断 |
| --- | ---: | ---: | ---: | --- |
| [01 · 基线](https://pugyy.github.io/streamdoctor/Timeline.html#window-1) | 1,257 | 65,472 | 900 | — |
| [02 · 固定时间戳](https://pugyy.github.io/streamdoctor/Timeline.html#window-2) | **1,228** | **64,554** | **1** | **WM-01 · V01** |
| [03 · 恢复](https://pugyy.github.io/streamdoctor/Timeline.html#window-3) | 1,224 | 65,631 | 908 | — |

4 个源端子任务的记录计数持续增长，输出 Watermark 至少 47 秒没有推进。V02 和 V03 也观测到相同的停滞值，报告把它们合并到 V01，并保留每个子任务的证据。排查自己的作业时，还要核对空闲分区、发射间隔和历史数据回放。

[原始快照](warehouse/evidence/eventtime/frozen/snapshot.json) · [独立计数](warehouse/evidence/eventtime/measurements.json) · [WM-01 触发条件](docs/诊断规则.md#事件时间)

**另一次故障先表现为 Kafka 积压。** 给 MySQL 每批写入增加 430 毫秒延迟后，末端输入从每秒 1,202 条降到 480 条，上游反压升到 77.3%。撤掉延迟后，末端恢复到每秒 1,204 条，Kafka 消费组仍落后 2,100 个位点。实验控制器等数据排空后再次核对，才确认位点差归零。

[查看慢写现场](https://pugyy.github.io/streamdoctor/Warehouse.html#verify/backlog) · [与基线对比](https://pugyy.github.io/streamdoctor/Handoff.html#comparison) · [核对最终账目](warehouse/evidence/verify/measurements.json)

### 命令行

[English](#command-line)

在解压目录执行，示例地址请换成已授权的 Flink REST 地址。若同时运行多个作业，请在需要选择作业的在线命令后加 `--job-id` 和 `list` 返回的 32 位小写十六进制 ID。每次使用新的输出路径。

```sh
java -jar streamdoctor.jar --lang zh list --endpoint http://127.0.0.1:8081
java -jar streamdoctor.jar --lang zh probe --endpoint http://127.0.0.1:8081 --duration 60s --interval 12s --watermarks
java -jar streamdoctor.jar --lang zh watch --endpoint http://127.0.0.1:8081 --duration 60s --interval 12s --windows 3 --watermarks --out incident-01
```

`probe` 先估算覆盖范围和 REST 请求量。`watch` 每完成一个窗口就保存一次。打开 `incident-01/timeline.html` 或读取 `summary.json`。只查一个窗口时，把 `watch` 换成 `doctor`，去掉 `--windows` 即可。

| 场景 | 命令 |
| --- | --- |
| 选择作业，检查权限 | `list` · `probe` |
| 保存快照、报告或连续记录 | `capture` · `doctor` · `watch` |
| 分析本地证据 | `diagnose` · `report` · `diff` · `timeline` |
| 查看样例或运行本地作业 | `demo` · `recovery-report` · `lab`（最后一项需构建实验模块） |

**用于 CI。** 第一条命令保存交接单。第二条命令保存对比结果后返回 `3`，因为样例新增了 `CP-02`、`LAG-02` 和 `BP-02`。

```sh
java -jar streamdoctor.jar --lang zh diff baseline-snapshot.json backlog-snapshot.json --format markdown --out handoff.md
java -jar streamdoctor.jar --lang zh diff baseline-snapshot.json backlog-snapshot.json --format json --out review.json --fail-on-new --require-complete
```

| 退出码 | 含义 |
| --- | --- |
| `0` | 命令成功。未启用门禁时，命中规则也会返回成功。 |
| `1` / `2` | 文件、快照或 REST 错误 / 参数或规则配置错误。 |
| `3` | `--fail-on-finding` 检出告警，或 `--fail-on-new` 确认告警新增或变化。 |
| `4` | 未通过指定的质量检查，或证据不足以确认对比结果。 |

[认证、资源限制与门禁优先级](docs/运维手册.md) · [覆盖范围与阈值](docs/诊断规则.md)

### 数仓实验室

[English](#warehouse-lab)

[交互式实验室](https://pugyy.github.io/streamdoctor/Warehouse.html)收录 **5 组实验、20 个窗口**。归档批次累计处理 2,420,025 条合成订单，数量和金额对账一致。每组都从空库开始，结束时 Kafka 已提交位点差归零。所有服务均运行在同一台主机上。

```mermaid
flowchart LR
  A["Kafka 3.9.1 · 4 分区"] --> B["V01 · 订单源"]
  subgraph cluster["Flink 2.3.1 · 1 JobManager · 2 TaskManagers"]
    B --> C["V02 · 按客户分组"]
    C --> D["V03 · JDBC 批量写入"]
  end
  D --> E["MySQL 9.5 · 订单事实表"]
```

| 故障场景 | 对照数据 |
| --- | --- |
| [慢写入](https://pugyy.github.io/streamdoctor/Warehouse.html#pipeline/slow-sink) · [热点 Key](https://pugyy.github.io/streamdoctor/Warehouse.html#pipeline/hot-key) · [分区不均](https://pugyy.github.io/streamdoctor/Warehouse.html#resilience/partition) | 最早出现偏差的子任务与各条输入边上的反压。 |
| [慢 Checkpoint](https://pugyy.github.io/streamdoctor/Warehouse.html#pipeline/checkpoint) · [超时](https://pugyy.github.io/streamdoctor/Warehouse.html#resilience/cp-timeout) | 近期成功记录的耗时和实际失败的 Checkpoint ID。 |
| [节点退出](https://pugyy.github.io/streamdoctor/Warehouse.html#pipeline/worker-loss) · [JDBC 断连](https://pugyy.github.io/streamdoctor/Warehouse.html#disconnect/jdbc-loss) · [重新提交](https://pugyy.github.io/streamdoctor/Warehouse.html#pipeline/parallelism2) | 执行实例变化、回到 `RUNNING` 的时间，以及后续的积压核对。 |
| [Watermark 停滞](https://pugyy.github.io/streamdoctor/Warehouse.html#eventtime/frozen) | 数据库独立统计的事件时间数量。 |

Windows 上安装 Python 和 MySQL Server 后，在源码目录运行 `build.cmd`。打开 **启动数仓实验室.cmd**，选 **7** 复现事件时间停滞，选 **5** 运行全部实验，全程约 38 分钟。[环境与隔离](warehouse/README.md) · [归档数据](warehouse/evidence) · [SQL](warehouse/warehouse.sql)

[![MySQL 慢写和实验独立测量的 Kafka 位点](docs/assets/warehouse-zh.png)](https://pugyy.github.io/streamdoctor/Warehouse.html#verify/backlog)

### 常见问题

[English](#faq)

**采集会带走哪些信息？** 分析器通过 GET 读取指标，结果保存在本地。快照不保存作业名、接口地址、请求头或业务记录。时间、拓扑、性能和执行实例指纹仍可能敏感，分享前请复核。

**采集开销有多大？** 每个窗口最多 1,200 次请求，默认并发 4。在模拟的 1,024 个子任务上，轮换采样用 3 轮覆盖了 192 个不同子任务，固定采样覆盖 64 个，两种方式均为 207 次请求。采样名额受限时，可用 `--sampling fixed` 连续观察同一组计数器。[测试方法与边界](docs/验证记录-v0.6.0.md)

**没有告警就代表正常吗？** 先检查规则覆盖、采样缺口和执行实例稳定性。源端可能缺少 `pendingRecords`，轮换采样可能错过短暂停滞，作业重启后也可能与基线不可比。[查看中断样例](https://pugyy.github.io/streamdoctor/Recovery.html)

**验证到了哪一步？** 120 项自动化测试、20 个归档窗口的双语回放，以及真实 Flink 2.3.1 / 2.4.0 小型集群验证。完整数仓使用 Flink 2.3.1。多机容灾、权限和容量仍需在实际环境中验证。

### 版本历史

[English](#version-history)

| 版本 | 主要变化 |
| --- | --- |
| [**0.6.0**](https://github.com/pugyy/streamdoctor/releases/tag/v0.6.0) | 采集前预检、轮换采样、Watermark 诊断、多窗口连续记录和离线回放，提供内置 Java 的 Windows 包。 |
| **0.5.0** | 按规则组对比告警，导出 Markdown 排障交接单，支持在 CI 中拦截新增告警或不完整的输入。 |
| **0.4.0** | 支持限并发采集并重新分配空余采样名额，按节点和子任务查看 Checkpoint 阶段峰值。兼容新旧快照。 |
| **0.3.0** | 新增规则覆盖、CI 退出码、可配置阈值和网关认证。修复采样缺口、参数报错、版本同步、快照选择与保存问题。 |
| **0.2.2** | 筛选命中证据、导出单个快照、切换主题。复用已就绪的指标列表，在一个 JVM 内回放 17 个窗口。 |
| **0.2.1** | 工作台、命令行诊断和报告支持双语。回放测试核对中英文返回的证据是否一致。 |
| **0.2.0** | 引入 Kafka–Flink–MySQL 实验室，新增源端积压、反压趋势及 Checkpoint 多次失败诊断。 |
| **0.1.2** | 支持三阶段恢复回放、Checkpoint 窗口校验和快照可比性检查。 |

反馈漏报或误报时，请提供 Flink 版本、采样间隔和预期行为。用合成样例即可，请勿附带凭据、集群地址或生产数据。 [参与贡献](CONTRIBUTING.md) · [提交问题](https://github.com/pugyy/streamdoctor/issues/new/choose)

StreamDoctor 是独立项目，采用 [Apache-2.0](LICENSE) 许可证。Apache Flink® 是 Apache 软件基金会的商标。
