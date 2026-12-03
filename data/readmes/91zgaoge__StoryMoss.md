<p align="center">
  <img src="docs/images/logo.png" alt="StoryMoss 草苔" width="140" />
</p>

<h1 align="center">StoryMoss · 草苔</h1>

<p align="center">
  🌿 <strong>越写越懂的 AI 小说创作桌面应用</strong><br/>
  幕后管理故事资产，幕前沉浸式写作，AI 在需要时随行辅助
</p>

<p align="center">
  <a href="./CHANGELOG.md"><img alt="Version" src="https://img.shields.io/badge/version-v0.99.31-gold"></a>
  <a href="./LICENSE"><img alt="License" src="https://img.shields.io/badge/license-ISC-blue.svg"></a>
  <a href="https://github.com/91zgaoge/StoryMoss/actions/workflows/build.yml"><img alt="Build" src="https://github.com/91zgaoge/StoryMoss/actions/workflows/build.yml/badge.svg"></a>
  <img alt="Platform" src="https://img.shields.io/badge/platform-macOS%20%7C%20Windows%20%7C%20Linux-lightgrey.svg">
  <img alt="Tauri" src="https://img.shields.io/badge/Tauri-2.4-orange.svg">
  <img alt="React" src="https://img.shields.io/badge/React-18-61dafb.svg">
  <img alt="Rust" src="https://img.shields.io/badge/Rust-1.95-dea584.svg">
</p>

---

## ✨ 核心特性

| | 特性 | 说明 |
| :---: | --- | --- |
| 🎬 | **双界面创作** | 幕前「墨纸」沉浸写作 + 幕后「机械」工作室管理，两套设计语言各得其所 |
| 🎛️ | **自适应幕后工作台** | 暗色主题、容器感知卡片与表单、独立面板滚动；800×600 到宽屏均无逐字竖排、固定限高裁切或悬浮遮挡 |
| 🤖 | **Agency 多代理创作** | 主创 / 管理 / 编辑审计三代理黑板并行协作，每章经 Gate v2 加权质量门（代码 0.2 / 规则 0.3 / 编辑 0.5，阈值 0.75）才交付；你的修改率作为独立信号回流 |
| 🗂️ | **语料资产** | 新闻 / 故事 / 概念 / 灵感 / 图片 / 链接 / 笔记按故事隔离；支持导入、AI 提炼、转为角色/世界观/伏笔草稿、交给导演调度 |
| 🎬 | **导演 Agent 与剧组对话** | 代理工作室三栏：导演统筹管理 / 编审 / 主创；子 agent 异步派发、心跳、租约、重试与审批；幕后可直接 @ 三个 agent |
| ⚡ | **分时介入架构** | 幕前续写走三角色主创、编辑审计后台化；划词改写仍可走完整质检——解开「质量与速度不可兼得」的根本矛盾 |
| 🧠 | **越写越懂你** | 持续学习：从创作事件观察模式 → 提炼 instinct → 确认后晋升为可复用技能；Tab 接受 / Esc 放弃还会回灌到每拍写作手法的选择（章法偏好） |
| 🧭 | **长篇记性与计划** | 续写前按需检索前文原文（【前文相关原文】只读块）；卷/弧中层计划（卷目标 / 卷末高潮 / 须兑现伏笔）；改稿后下游章纲标记待重规划、逐条勾选才落库——长篇不崩的四件套 |
| 🧪 | **判官一致率与文笔校准** | 「创作评估」按你的改动核对编辑的每条审查意见（判得准不准有数字）；文笔基线阈值经公版人类语料校准（`resources/voice_corpus/`） |
| 📝 | **PROBLEM 七元素** | 简单指令自动基于 Erik Bork 七元素增强为强力 Logline，驱动大纲与续写 |
| 🌍 | **资产强关联** | 世界观 / 故事大纲 / 场景大纲 / 用户指令四位一体显式调和，剧情不跑偏 |
| 🔄 | **资产回流** | 每章正文生成后自动提取角色 / 关系 / 世界观 / 大纲回流累积进资产库，手工编辑永不覆盖，续写越写越强关联 |
| 🔌 | **多模型适配** | OpenAI / Anthropic / Ollama / 本地 API，角色 × 任务模型路由 |
| 🔄 | **双源自动更新** | GitHub Releases 优先、官网备用；清单与下载网络故障自动换源，备用源限同一版本，签名验证始终启用 |
| 📚 | **全链路资产管理** | 角色 / 世界构建 / 场景 / 知识图谱 / 伏笔看板 / 叙事分析 / 拆书，AI 不「吃书」 |
| ❤️ | **情感回路** | 单拍强制「事件→评估→情绪变化→行动/台词→代价」因果链；批量续写按章生成 1–3 幕；关系张力账本、情感债务与读者面板；情感驱动情节，不是形容词 |
| 🧩 | **叙事契约** | 每拍先编译场契约（目标 / 具名阻力 / 转折 / 必须结果 / 情感链 / 字数），writer 按这一页写；gate 对具名阻力缺席、正文过短、契约无效硬拦截；幕后选中另一部小说即切换，生成中也不静默拒绝 |
| 🧵 | **多 write 并行** | 同一故事最多 3 个 write 任务并行；章号由数据库原子分配，Append 同章排队，资产补齐加租约，不抢号、不重复造资产 |
| 📌 | **固定语料** | 语料页「固定用于续写」后，素材以只读块进入单拍/批量 writer prompt（≤4 条、≤1200 字）；图片语料读取尺寸/摘要；deepseek-v4.1-flash 等视觉模型可读原图，作者可强制 AI 遵守/化用 |
| 🪪 | **姓名编译** | 创世角色名做重名 / 同用字 / 同姓扎堆 / 长度塌缩 / 模型陈词组合校验；常见姓可正常使用，但不再整组「林雪/沈夜/苏墨/顾寒」式二字塌缩 |

---

## 📸 界面预览

<p align="center">
  <img src="docs/images/frontstage-preview.png" alt="幕前写作界面" width="82%" />
</p>

<p align="center"><em>幕前 · 极简全屏写作，AI 输入栏随行辅助，文思模式主动给萤火提示</em></p>

<p align="center">
  <img src="docs/images/backstage-preview.png" alt="幕后工作室" width="82%" />
</p>

<p align="center"><em>幕后 · 故事 / 角色 / 世界构建 / 场景 / 知识图谱 / 代理工作室等全套资产管理</em></p>

---

## 🚀 安装与运行

### 下载预构建版本

访问官网 `https://storymoss.top` 或 GitHub Releases 页面，下载对应平台安装包后直接安装即可。

### 从源码运行

需要安装 [Node.js](https://nodejs.org/)（推荐 20 LTS）和 [Rust](https://rustup.rs/)。
仓库通过 `rust-toolchain.toml` 固定 Rust 版本为 **1.95.0**，`rustup` 会自动下载对应工具链。

```bash
# 1. 克隆仓库
git clone https://github.com/91zgaoge/StoryMoss.git
cd StoryMoss

# 2. 安装前端依赖
cd src-frontend && npm install

# 3. 安装 Tauri CLI 并运行桌面应用
cd ..
npm install -g @tauri-apps/cli
cargo tauri dev
```

> **注意**：`Cargo.lock` 已纳入版本控制。如需升级依赖，请在本地验证 `cargo clippy` / `cargo test` 通过后再提交。

### 仅运行前端（开发调试）

```bash
cd src-frontend
npm run dev
```

然后在浏览器打开 `http://localhost:5173/`。

### 构建官网落地页

```bash
cd landing
npm install
npm run build
```

构建产物位于 `landing/dist/`，可部署到任意静态托管服务。开发模式运行 `npm run dev`，测试运行 `npm run test`。

---

## 🆕 最新动态

> 完整变更日志见 [`CHANGE

[...截断...]

LOG.md`](./CHANGELOG.md)。

### v0.99.31 · 日志巡检：导入不再被一个字段作废、标题取名不再烧穿预算、快速编辑不再假冲突

- **问题**：本机 12-02 日志里，190 章导入书的知识抽取因为模型漏了一个情感字段（`sentiment`）被判「JSON 解析失败」，整份约 1.7 万字符的分析作废、连跑两次 ~100 秒的调用重来；自动取章名与场契约核对只有 256 tokens 预算，推理模型的思考链先把预算烧光，每次工具调用都要「失败—放大额度」重试一次；同一章连续两笔保存相隔 6 毫秒时，第二笔带着过期的正文指纹被后端拒绝，前端误报「另一窗口已更新」并停止保存。
- **结果**：`sentiment` 缺失时取中性默认（不再作废整段抽取）；≤1024 tokens 的工具型调用对推理模型默认低思考强度（创作长文不变）；同一章的排队保存改用自己上一笔成功写入后的新指纹，跨章仍不发送指纹。Rust **2325/17**（+2）、tsc 0、Vitest **733/3**（+1）、Playwright **144/5**、fmt/clippy/guard/prettier 全绿。

### v0.99.30 · 日志巡检：编辑审查不再无谓熔断、导入书不再刷屏

- **问题**：本机 v0.99.27 日志（11-25～12-01）里，本地编辑器审查有两次连续 3 轮被判「action JSON 解析失败：缺 type」直接熔断——它其实已经输出了完整裁决 JSON，只是没套 `{"type":"final"}` 外壳，之后只能多花两轮 LLM 走散文回退。另有一本约 190 章的导入书，因为前 185 章没有逐章摘要，每次保存都会打印 18–19 条「第 N 段数据不足」并往质量台账写同样多条重复记录。
- **结果**：工具循环现在把含 `verdict`/`dimension_scores`/`blocking_issues` 的裸裁决直接按终态收下；分层摘要发现全书没有任何逐章摘要时只提示一条（可在数据维护运行「重算」回填）并跳过。Rust **2323/17**（+2）、tsc 0、Vitest **732/3**、Playwright **144/5**、fmt/clippy/guard/prettier 全绿。

### v0.99.29 · 日志巡检：慢模型不再被每 30 秒重打

- **问题**：本机 v0.99.27 日志里，某个模型端点变慢时健康探测会每 30 秒超时一次、连续 20 多次（11-28 24 连超时、11-27 Qwen 21 连超时），每次都阻塞探测循环 30 秒，其他模型的保活被拖后；这些超时也从未计入连续失败，永远不会触发最长 1 小时的退避。
- **原因**：外层 `tokio::time::timeout(30s)` 先于探测自身的超时触发，取消探测的同时也取消了「记失败」这一步，失败计数和探测时间都停在旧值。
- **修复**：超时分支补记一次失败（状态降为「降级」而非不可用，避免把只是慢的模型踢出候选；不记为真实使用，避免按活跃 10 秒节奏继续打）。现在超时后按闲置 5 分钟一次，连续 3 次交给退避重试。
### v0.99.28 · 日志巡检：定时任务真正会跑、心跳不再 0 秒刷屏、关系图谱保语义

- **问题**：本机 v0.99.27 日志里 2 条 ERROR 都是 `Invalid cron pattern '0 9 * * *'`——前端用标准 5 字段 cron，后端 `cron` crate 要 6/7 字段，UI 创建的定时任务保存成功但从未注册执行；`[Heartbeat] fired: elapsed=0s` 一天 431 条（占 WARN 45%），每次 LLM 调用都先发一条「已等待 0 秒」；Ingest Step2 一天 31 次把 `Family/Partner`、`敌对/控制`、`同伙分账/推诿` 等可归一的关系全降级成 `RelatedTo`，知识图谱丢语义。
- **结果**：后端解析前为 5 字段补 0 秒（6/7 字段与 `@daily` 不变），既有 `续写训练 · 阴脉先生` 任务下次启动即注册；心跳先消费 tokio interval 的立即 tick，首条心跳在 10s 后发出；关系类型按英文枚举/复合后缀/中文关键词归一（`PotentialEnemy`→Enemy、`敌对/控制`→Enemy、`同门师兄妹`→Ally），Step2 prompt 改为显式枚举并禁止组合自造。Rust **2319/17**（+5）、tsc 0、Vitest **732/3**、Playwright **144/5**、fmt/clippy/guard/prettier 全绿。

### v0.99.27 · 修复任务心跳与 finish 的落库竞态

- **问题**：v0.99.26 的 macOS CI 唯一失败用例暴露真实时序——任务心跳是 fire-and-forget，`finish` 可能先写完成状态，后到的心跳被 `WHERE status IN ('running','waiting')` 静默丢弃，`turn_count` 少计；历史 tag 构建的「reporter heartbeat flake」都是它。
- **结果**：`TaskReporter` 登记未落库的心跳，`finish` 先等待它们落库（每个上限 5s）再写完成状态；心跳仍不阻塞 LLM 调用。新增 8 次心跳后 finish 的确定性回归用例。Rust **2314/17**（+1）、tsc 0、Vitest **732/3**、Playwright **144/5**、fmt/clippy/guard/prettier 全绿。

### v0.99.26 · 日志巡检：后台保活探测降频 + 探测开销收敛

- **问题**：本机 v0.99.25 一天日志里 **15,584 次健康探测 vs 45 次真实生成**——10s 保活对所有模型无条件轮询（含付费远端 `deepseek-v4` 10,413 次），凌晨无人使用也每小时 ~1,000 次；tracing 86% 的行是探测，另有 3,324 次探测顺带重新读取 `AppConfig`（DB 忙时还会新建连接池）。
- **结果**：保活改为按模型节奏——闲置模型（2 分钟无真实生成）5 分钟一次、活跃模型 10s 一次，连续失败 ≥3 的死模型交给退避重试；探测提示词加 60s 缓存，不再每次查 SQLite/AppConfig。预计探测请求降到 1,000 次/天量级，日志里真实生成与错误更容易被发现。Rust **2313/17**（+5）、tsc 0、Vitest **732/3**、Playwright **144/5**、fmt/clippy/guard/prettier 全绿。

### v0.99.25 · 日志巡检：健康探测退避失效 + 自动上传旧错误误计

- **问题**：Windows v0.99.14 日志包显示，三个不可用模型跨 24 小时各被「退避重试」93–97 次且退避值恒为 30s——`probe_model` 对调用失败返回 `Ok(success=false)`，调度器只判 `Err`，把失败当成功并不断重置退避；同时 11-23 提议上传日志时称「20 条新错误」，实际全部来自 6–15 天前（`creative_workflow.log` 只追加，旧实现只按文件 mtime 过滤）。
- **结果**：调度器改按真实 `ProbeResult.success` 判定并按 30→60→…→3600s 指数退避；自动上传错误计数增加行级时间过滤（tracing `timestamp` / 工作流 `ts` / legacy 行首时间戳）；Step2 知识生成对枚举外关系类型（真机 `同门师兄妹`）降级为 `RelatedTo`，不再让整段 JSON 解析失败。Rust **2308/17**（+4）、tsc 0、Vitest **732/3**、Playwright **144/5**、fmt/clippy/guard/prettier 全绿。

### v0.99.24 · 训练报告通用规则提升层 + 生产回归探针

- **问题**：v0.99.23 已复用训练能力，但训练报告里的具体改进仍只回灌下一轮训练；具体书名/人名/情节不能跨故事搬运。
- **结果**：新增 `training_rules` 与 V165 `training_rule_promotions`，从报告维度均分/通用信号提取 8 类不含书名/人名/情节的规则，按 key 去重累计；生产 writer/修订/genesis/auto_write/gate 自动注入规则块，装配后 `[ProductionProbes]` 核对文风/AI 腔/主线/承接/推进/口吻/节奏/钩子；旧报告升级时幂等补齐。Rust **2304/17**（+5）、tsc 0、Vitest **732/3**、Playwright **144/5**、fmt/clippy/guard/prettier 全绿。

### v0.99.23 · 续写训练能力全量复用：创世/普通续写/导演/单章均启用

- **问题**：主线投影、原文语体样本/基线、前情提要（Story