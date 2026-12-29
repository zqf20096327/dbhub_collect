# 基于 TiDB 与 MongoDB 的大学生成长行为异构数据存储与分析平台

> 《大数据存储实践》课程设计 · 个人独立完成
>
> 代码仓库：https://github.com/zzh891625235-oss/bigdata-course-design

本项目以大学生成长行为管理为业务场景，研究 **分布式关系型数据库 TiDB** 与 **文档数据库 MongoDB** 的多模异构数据存储方案，重点完成海量学习行为数据（千万级）的存储建模、数据倾斜特征构建、跨库联合分析、存储性能压测以及分布式高可用故障演练。

---

## 1. 异构存储选型与分工

平台不是把两套数据库简单堆在一起，而是按数据本身的结构特征与访问模式分配存储引擎：

| 存储引擎 | 部署形态 | 承担的数据 | 选择理由 |
| --- | --- | --- | --- |
| **TiDB**（兼容 MySQL 协议） | 3 PD + 3 TiKV（Raft 3 副本）+ TiDB SQL 节点 | 用户、学生档案、学习计划、通知、成长记录、课程等 12 张结构化关系表；学习行为事件表 `learning_behavior_event`；OULAD 学习日志表 `learning_behavior_log` 与 `AUTO_RANDOM` 对照表 | 结构化强 Schema、多维条件聚合（GROUP BY 课程/事件类型/时间窗）、事务一致性；TiKV Raft 多副本支撑写扩展与故障切换实验；支持 `AUTO_RANDOM` 缓解单调主键写热点 |
| **MongoDB** | 文档型数据库（3 节点副本集 `rs0`，端口 27017/27018/27019） | AI 对话消息 `chat_message`、AI 规划文档 `ai_plan`、成长简历文档 `resume`、学习事件原始上下文 `learning_event_context` | 半结构化 JSON 嵌套（上下文轨迹、计划条目、简历模块）无需固定列；天然适合存储 60~180KB 大文档与长文本；支持按 `eventId`、`userId` 建索引与跨库文档组装 |

跨库关联方式：TiDB `learning_behavior_event.event_id` 与 MongoDB `learning_event_context.eventId` 通过应用层逻辑键关联（不使用数据库级外键），已抽样回查验证用户 ID、事件类型、时间与时长完全一致。

---

## 2. 部署架构

```
┌──────────────────────────── Windows 本机 ────────────────────────────┐
│  Vue 3 + Vite 前端 (npm run dev)  ──►  Spring Boot 后端 (:8080)        │
│  （含存储性能测试页面）                 MyBatis-Plus + Spring Data Mongo │
└────────────────────────────────────┬────────────────────────────────┘
                                     │ TCP (192.168.71.129:4000 / 27017 / 2379)
┌──────────────────────────── Ubuntu 虚拟机 (VMware) ──────────────────┐
│  Docker 数据目录位于独立 80GB 数据盘 /data/docker                       │
│  ┌─ TiDB v7.5.1 SQL 层 (:4000)                                        │
│  ├─ PD v7.5.1 × 3  (pd1 / pd2 / pd3，Raft 元数据与调度，:2379)         │
│  ├─ TiKV × 3      (tikv1 / tikv2 / tikv3，数据 3 副本，:20160)         │
│  └─ MongoDB 8.0 副本集 rs0 (mongo / mongo2 / mongo3，:27017/27018/27019)│
└──────────────────────────────────────────────────────────────────────┘
```

- 单机多实例 TiKV 缓存限制通过挂载 `源码/tikv.toml`（`storage.block-cache.capacity = "512MB"`）实现，避免 3 实例占满虚拟机物理内存。
- 详细部署参数与踩坑修正见 [源码/部署说明.md](源码/部署说明.md)。

---

## 3. 数据规模与 M1 实测结果（已完成并实跑验证）

数据策略采用 **真实公开数据集（OULAD，英国开放大学学习分析数据集）+ 可控合成数据**：前者保证真实学生点击行为与天然长尾分布，后者按课设要求精确构造热点 Key、单调键和大 Value 特征。

### 3.1 实测数据规模（虚拟机数据库实查）

| 类别 | 表 / 集合 | 实测行数（文档数） | 说明 |
| --- | --- | --- | --- |
| TiDB | `learning_behavior_log` | **10,655,280** | OULAD 真实数据全量，数据约 519.8MB + 索引 353.4MB（单副本逻辑值） |
| TiDB | `learning_behavior_log_opt` | 1,000,000 | `AUTO_RANDOM(5)` 主键对照表，导入耗时约 33.2 秒 |
| TiDB | `learning_behavior_event` | 1,000,000 | 课设 8 字段学习行为事件表（含 JSON `extra_data`） |
| TiDB | `study_plan` / `notification` | 2,000,000 / 1,000,000 | 合成业务数据 |
| TiDB | `growth_record` | 1,000,000 | 含大文本（最长单条 6,185 汉字） |
| TiDB | `user` / `student_profile` | 各 100,000 | 合成用户与学生档案 |
| MongoDB | `chat_message` | 1,000,000 | 逻辑大小约 1512MB（磁盘压缩后约 280MB），**5,032 个文档 >50KB** |
| MongoDB | `learning_event_context` | 100,000 | 学习事件原始上下文，含 470 个 >50KB 大文档 |
| **合计** | **业务数据总量** | **17,955,283 条** | **远超 100 万条下限要求** |

### 3.2 三类数据倾斜实测验证

- **热点 Key**：`learning_behavior_event` 中 Top5 热点用户贡献 **30.01%** 事件、Top5 热门课程贡献 **37.22%** 事件；OULAD 真实数据 Top10 学习资源占总记录的 **12.01%**（共 6,268 个资源，呈自然长尾）。
- **单调键**：`event_id` 为 1～1,000,000 显式连续递增，`event_time` 从 `2025-01-01` 起按时间顺序单调铺开至 `2026-10-13`。
- **大 Value**：TiDB `growth_record.description` 存在约 9~21KB 的长文本记录；MongoDB 两个集合均含 60~180KB 的大文档。
- **写热点对照实验基础**：按 `id >> 58` 统计主键高位分片桶，普通自增表 `learning_behavior_log` 的 **100% 记录落在分片桶 0**（写热点集中于单一 Region）；而 `AUTO_RANDOM(5)` 对照表 **100 万行均匀打散到 0～31 全部 32 个分片桶**。
- **7 种事件类型**：`COURSE_STUDY` 31.96%、`VIEW_COURSE` 23.96%、`CHECK_IN` 12.02%、`QUIZ_SUBMIT` 10.04%、`PLAN_COMPLETE` 9.01%、`COMPETITION_VIEW` 7.05%、`FAVORITE` 5.97%。

完整的验证报告、原始导入日志、各表 CSV 抽样和 20 个 Sheet 的 Excel 汇总已归档在仓库 `experiments/` 目录。

---

## 4. 项目模块进度

| 模块 | 内容 | 状态 |
| --- | --- | --- |
| **M1 数据层** | TiDB 3 副本集群与 MongoDB 容器编排、建表 SQL、OULAD 导入与合成数据生成、分布验证脚本、样本导出 | ✅ 已完成并全量实跑 |
| **M2 跨库核心功能** | ① 海量学习行为分析（TiDB 指标聚合 + Mongo 原始上下文回查）；② AI 动态学习规划（读取 TiDB 档案 + Mongo 历史规划/对话，**保留历史版本**）；③ 成长档案生成（TiDB 五类记录聚合 → Mongo 简历/总结，**保留版本**） | ✅ 已完成并实测（报告见 `experiments/m2-verify/`） |
| **M3 存储性能测试模块** | 独立的「存储性能测试」前端页面 + 后端接口：批量写、单查询延迟、并发 10/50/100、热点读写、大文档读写、空间统计、P50/P99 汇总表与图表 | ✅ 已完成并实跑（报告与 SVG 图表见 `experiments/bench-m3/`） |
| **M4 故障与降级演练** | ① TiKV Raft leader 故障切换（0 写失败，最大跨 Region 尾延迟 15.18s，约 4.07s 起选出新 Leader）；② MongoDB 3 节点副本集 `rs0` 选举（SIGKILL 硬杀写中断约 9.31s、263 次确认写入三节点零丢失；优雅停机交接 0 失败）；③ AI 服务降级（`LLM → OFFLINE_RULE → LLM`，接口全程 200，历史版本全保留） | ✅ 已完成并实跑（总报告与原始日志见 `experiments/m4-report/`） |
| **课程设计报告与答辩材料** | 按实训指导书格式规范撰写约 20 页课程设计报告、20 页学术蓝答辩 PPT、系统演示说明与问答预演 | ✅ 已完成（见 `报告与答辩/`） |
| **OULAD 大数据分析中心（扩展模块）** | 独立「数据分析」前端页面 + 后端接口：1065 万行真实 OULAD 点击明细联合三张官方维表（资源类型 `vle`、学籍结局 `studentInfo`、课程长度 `courses`），提供课程×期次热力图点击下钻、学习节律、资源类型分布、学生二八长尾分层、学业结局关联与学生个体轨迹查询 | ✅ 已完成并联调（实测报告与原始 JSON 见 `experiments/oulad-analytics/`） |

### 4.1 最终交付文件（`报告与答辩/`）

- [课程设计报告（.docx）](报告与答辩/课程设计报告-基于TiDB与MongoDB的大学生成长行为异构数据存储与分析平台.docx)：封面、自动目录（三级标题 47 条带页码）、摘要与关键词、八章正文（含七维度分工论证表、三个跨库功能、M3 全量压测表图、M4 三组演练及 7.4 节分布式协议专节）、10 条真实参考文献与附录。
- [答辩 PPT（.pptx）](报告与答辩/答辩PPT-基于TiDB与MongoDB的大学生成长行为异构数据存储与分析平台.pptx)：20 页学术蓝风格，含分工论证表、跨机部署架构、原生数据图表、Raft 选举时间轴与协议-现象对应表。
- [系统运行及演示说明](报告与答辩/系统运行及演示说明.md)：从 10 个容器状态检查、后端/前端启动到四个跨库/压测页面演示及三组故障现场重演的完整脚本。
- [答辩问答预演](报告与答辩/答辩问答预演.md)：覆盖选型不可替代性、数据真实性、倾斜验证、P50/P99 与 AUTO_RANDOM 短窗口解读、Raft 长尾延迟、Mongo 硬杀 vs 优雅停机、AI 降级退避等高频问题的参考答案。

---

## 5. 仓库目录结构

```
.
├── README.md                        ← 项目总览（本文件）
├── README-课设操作手册.md            ← 从集群启动到数据导入、本机联调的完整操作步骤
├── docs/
│   └── 数据分布设计.md               ← 热点 Key / 单调键 / 大 Value 生成公式与分布设计
├── data-sources/
│   └── README.md                    ← OULAD 官方下载地址与目录放置说明（原始大 CSV 不进 Git）
├── experiments/
│   ├── verify/                      ← M1 全量数据验证报告（Markdown + JSON）
│   └── m1-export/                   ← 各表真实抽样 CSV、跨库关联核对 JSON 与 20-Sheet Excel 汇总
└── 源码/
    ├── docker-compose-cluster.yml   ← 3PD + 3TiKV + TiDB + MongoDB×3 副本集容器编排
    ├── tikv.toml                    ← TiKV block-cache / write-buffer 内存限制配置
    ├── database/                    ← 12 张基础表 SQL + 课设事件表与日志表 SQL（course-tables.sql）
    ├── scripts/                     ← import-oulad.py / gen-bigdata.py / verify-data.py / bench.py 等
    ├── docs/                        ← 课程设计技术方案、架构、数据库、API、部署文档
    ├── backend/                     ← Spring Boot 2.7 + MyBatis-Plus + Spring Data MongoDB 后端
    └── frontend/                    ← Vue 3 + Vite 前端
```

## 6. 快速开始与复现

1. 按 [data-sources/README.md](data-sources/README.md) 下载 OULAD 数据集并放到指定目录。
2. 按 [源码/部署说明.md](源码/部署说明.md) 在虚拟机启动容器集群并初始化 6 个 SQL 文件。
3. 按 [README-课设操作手册.md](README-课设操作手册.md) 执行全量数据导入与 `verify-data.py` 验证。
4. 在本机配置 `DB_HOST=192.168.71.129`、`MONGO_URI=mongodb://192.168.71.129:27017,192.168.71.129:27018,192.168.71.129:27019/zhitu_ai?replicaSet=rs0` 启动后端（`:8080`）与前端。

> 课程与业务说明：平台代码承载于大学生成长规划系统（含课程地图、竞赛推荐、AI 助手、成长档案等业务模块），其中「竞赛」相关业务表与事件类型（如竞赛浏览、竞赛训练）属于课设规定的行为数据维度。

---

## 7. 五大核心功能升级与实验材料索引（最终交付）

按课程设计改造要求，在原有 Vue 3 + Spring Boot 平台上完成五大功能与现有页面改造（全量后端单元测试 **166 项全部通过**）：

| 功能 / 页面 | 入口路由 | 核心说明 |
|---|---|---|
| 首页数据库运行状态卡 | `/home` | 实时展示 TiDB/Mongo 集群健康、TiKV/PD 在线数、Region 与 Mongo Primary、核心表/集合规模（`GET /api/distributed/summary`） |
| 功能一：百万级学习行为分析 | `/home/behavior` | 100 万行 `learning_behavior_event` 多维筛选聚合 + Mongo `learning_event_context` 按 `eventId` 跨库回查，含热点 Key 倾斜 |
| 功能二：异构存储性能测试 | `/home/storage-bench` | 批量写（自增 vs AUTO_RANDOM）、四类单查询、10/50/100 并发、热点对比、10KB~500KB 大文档、空间与压缩率统计；压测参数/指标/原始日志落 `storage_bench_record` |
| 功能三：跨库 AI 动态学习规划 | `/home/plan` | 融合 TiDB 学业与行为数据 + Mongo 历史规划/反馈上下文，支持五类规划、反馈闭环、Mongo 版本递增不覆盖与版本差异对比 |
| 功能四：成长档案跨库分析 | `/home/growth`、`/home/resume` | 六维能力雷达等五类真实图表、区分个人成果与批量流水、Mongo `growth_archive` 版本快照与能力变化对比；AI简历保留 Mongo 多版本 |
| 功能五：分布式监控与容错演练 | `/home/distributed`（第 13 个导航「分布式实验」） | PD/TiKV/Mongo rs0/10 容器实时监控；TiKV Raft 与 Mongo Primary 受控故障演练；AI 降级实验与 `ai_call_event` 遥测；跨库双向关联归档与 JSON 导出 |
| AI 助手跨库工具 | `/home/assistant` | 新增第 10 个工具 `get_cross_db_insight`，单次调用真实联查 TiDB + MongoDB；支持 Function Calling、MCP 接口调用与离线规则编排 |
| 数据分析（行为与倾斜） | `/home/oulad-analytics` | OULAD 真实点击行为统计、二八分层热点倾斜与长尾分析，并提供直达百万级 7 类行为与热点 Key 页的链接 |

### 关键交付文档与实验材料

- **数据库设计说明（含实验一分工不可替代性论证表）**：[docs/数据库设计说明.md](docs/数据库设计说明.md)
- **实验二/三/四/五原始材料总索引**：[experiments/实验材料总索引.md](experiments/实验材料总索引.md)
- **功能五与 AI 降级实跑归档 JSON + 汇总报告 + Agent 跨库工具原始证据**：[experiments/fault-lab/](experiments/fault-lab/)
- **操作手册（含新环境变量 `PD_URL` / `VM_SSH_TARGET` 与一键启动脚本说明）**：[README-课设操作手册.md](README-课设操作手册.md)
- **系统运行及演示说明（含答辩演示路线与实测数字）**：[报告与答辩/系统运行及演示说明.md](报告与答辩/系统运行及演示说明.md)
- **实验表 DDL**：`源码/database/course-tables.sql`（`learning_behavior_event`、`storage_bench_record`、`fault_experiment_record`、`raft_fault_probe`、`ai_call_event` 等）
