<div align="center">

<img src="frontend/logo.svg" alt="Seed Studio" width="96" height="96" />

# Seed Studio · AI 训练数据生产工作台

**用业务事实核对每条回答，把审阅意见和优秀样例带进下一轮生成。**

<p>
  <a href="https://github.com/VenusAs/PM-dataset-engine/releases/tag/v0.3.0"><img src="https://img.shields.io/badge/Release-v0.3.0-16825F" alt="v0.3.0 发布说明" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-42B883" alt="MIT License" /></a>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/FastAPI-API-009688" alt="FastAPI" />
  <img src="https://img.shields.io/badge/SQLite-local-336791" alt="SQLite" />
  <a href="https://github.com/VenusAs/PM-dataset-engine/actions/workflows/ci.yml"><img src="https://github.com/VenusAs/PM-dataset-engine/actions/workflows/ci.yml/badge.svg?branch=main" alt="自动化测试" /></a>
</p>

[**免 Key 在线体验**](https://venusas.github.io/projects/seed-studio/#demo) · [项目复盘](https://venusas.github.io/projects/seed-studio/#review) · [快速开始](#quickstart) · [配置 API Key](#api-settings) · [下载 v0.3.0 源码](https://github.com/VenusAs/PM-dataset-engine/releases/download/v0.3.0/seed-studio.zip)

</div>

---

**「下单两件，为什么只有一个单号？」** 假设模型回答「部分商品可能单独发货，建议查看订单详情。」这句话没有明显错误，却漏掉了买家最关心的解释。**未发货的包裹暂时没有运单号。**

Seed Studio 是面向产品经理和业务审核人员的本地工作台。给它一条理想问答和一份业务事实清单，就能按场景扩写训练数据。审阅时可以对照事实原文、纠正模型误判，把好回答收藏为 **Golden 样例**，再带着修改意见补齐缺少的样本。

## 🎬 21 秒看完一次审阅与补产

![在物流客服工作台里对照问答、剔除一条回答、按场景补齐并导出](media/demo.gif)

> 动图展示早期版本的审阅流程。[在线回放物流案例](https://venusas.github.io/projects/seed-studio/#demo)无需密钥，补产使用预存问答。要让生成模型按你的意见和 Golden 样例重新扩写，请[在本机启动工作台](#quickstart)。

<a id="review-loop"></a>

## ⭐ v0.3.0 · 把审阅意见用在下一批

以「订单分包」为例。审阅时，选出一条值得模仿的回答，再把另一条回答缺少的信息写进补产意见。下图使用本地工作台和模拟样本。

| ① 收藏一条值得参考的回答 | ② 确认本轮补产条件 |
| :---: | :---: |
| [![加入 Golden 样例库，填写标签和入选理由](docs/screenshots/golden.png)](docs/screenshots/golden.png) | [![订单分包缺一条，补充意见并选择一条 Golden 作为参考](docs/screenshots/refill.png)](docs/screenshots/refill.png) |

1. **收藏好回答。** 在通过的样本上点「加入 Golden」，可改写示范问答、填写标签和入选理由。收藏会将样本标为人工保留。编辑收藏只改副本，剔除或替换源样本会将它移出样例库。
2. **说明哪里需要改。** 点「剔除」，勾选「信息不足」，写下「先解释同一订单可能分包，再说明未发货的包裹暂无单号」。也可以直接剔除，稍后集中填写。
3. **只补缺少的场景。** 点「按缺口补产」，勾选备注并点「将勾选意见写入下方」。确认意见和参考样例，选择是否沿用意见，再点「开始补产」。只有意见框里的内容会作为人工要求发给生成模型。
4. **检查这一轮用了什么。** 在「质量报告 → 任务报告」展开「生产与补产记录」，查看模板版本、补产意见、逐批参考的问答及成本。工作台和报告页都能按名称、状态和日期切换任务。

下面这条示范回答同时解释了分包原因、单号出现的条件和查询入口。

> 同一订单可能分成多个包裹发货，未发货的包裹暂时没有运单号。你可以打开「我的订单 → 订单详情 → 物流信息」，逐个查看已发货的包裹。

[业务事实库](docs/screenshots/facts.png) · [新建任务](docs/screenshots/new-task.png) · [审阅工作台](docs/screenshots/workspace.png) · [质量报告](docs/screenshots/report.png) · [手机端](docs/screenshots/mobile.png) · [完整更新日志](https://github.com/VenusAs/PM-dataset-engine/releases/tag/v0.3.0)

<a id="quickstart"></a>

## 🚀 快速开始

需要 **Python 3.10 或以上版本**。FastAPI 直接提供浏览器页面，无需安装 Node.js。下载并解压 [seed-studio.zip](https://github.com/VenusAs/PM-dataset-engine/releases/download/v0.3.0/seed-studio.zip)，进入 `seed-studio` 目录。也可以使用 Git 获取项目。

```bash
git clone https://github.com/VenusAs/PM-dataset-engine.git
cd PM-dataset-engine
```

**macOS / Linux**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
sh start.sh
```

<details>
<summary>Windows PowerShell</summary>

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 18767
```

</details>

启动后打开 [Seed Studio 工作台](http://127.0.0.1:18767/)。首次使用建议从物流示例开始。

| 想做什么 | 操作入口 |
| --- | --- |
| 先体验审阅 | 打开[物流示例](http://127.0.0.1:18767/?demo=1)，从 12 条候选中抽检、改判或导出。可在「任务配置」中重置示例 |
| 用自己的问答生产 | 在 [API 设置](#api-settings) 填写模型配置。点「新建任务」，输入种子问答、业务事实、目标数和覆盖场景。未配置密钥时可以保存待运行 |
| 复用已有资料 | 在[业务事实库](http://127.0.0.1:18767/?view=facts)从历史任务或 TXT 文件导入规则，在 [Golden 样例库](http://127.0.0.1:18767/?view=golden) 按场景、标签和来源筛选，勾选后用于新任务 |
| 中断或继续生产 | 点「停止任务」保留已入库的样本，之后点「继续生产」按缺口补齐。已发出的请求可能继续计费，迟到的结果不会写入样本库 |
| 查看旧任务 | 在[任务历史](http://127.0.0.1:18767/?view=history)打开、复制或导出任务，也可以从工作台和质量报告直接切换 |

> **从 v0.2.0 升级**　先停止服务，备份 `PM数据生产引擎/data.db` 或 `DB_PATH` 指向的数据库。v0.3.0 统一使用 Python 种子扩写，已移除 Dify 入口和运行依赖。旧版外接任务仍可查阅和导出，无法再次运行。详见[升级说明](docs/deployment.md#从旧版升级)。

<a id="workflow"></a>

## 📊 从种子问答到训练集

```mermaid
flowchart TD
    A["示范问答 + F1 / F2 业务事实"] --> B["按场景配额分批扩写"]
    B --> C["硬规则与去重<br/>指纹 · Jaccard · 可选向量"]
    C --> D["模型审核事实引用<br/>程序校验编号与原文片段"]
    D --> E["人工审阅<br/>保留 · 剔除 · 同场景替换"]
    E -->|收藏| G["Golden 样例库"]
    G -. 手选或按场景匹配 .-> B
    E -->|有缺口| R["选择剔除原因，编辑补产意见"]
    R -->|按缺口补产| B
    E -->|查看与导出| H["任务报告 · 训练集 · 淘汰报告"]
    E -. 对照 L06 历史分歧 .-> J["独立参考集 L01–L24<br/>准确率 · 误杀率 · 漏放率"]
    classDef focus fill:#173b30,stroke:#55b58a,color:#e8fff2
    class A,E,H focus
```

### 业务事实、Golden 和补产意见分别怎么用？

| 输入 | 填写内容 | 影响范围 |
| --- | --- | --- |
| **业务事实** | 核实过的产品规则、限制或时效。每行一条，系统自动编号 | 限定回答可以使用的事实。提供清单后，审核模型判定通过时必须引用至少一条。任务保存创建时的原文和模板版本 |
| **Golden 样例** | 人工认可的问答，用来示范结构、措辞和解决思路 | 默认关闭。可手选，或按缺口场景自动匹配本任务收藏和手选样例。跨任务引用须手选。每批默认最多 3 条，可设为 1–10 条 |
| **补产意见** | 希望下一轮怎么改。可以汇总多条剔除原因，再编辑成一句要求 | 只影响生成提示词，审核仍按原任务标准执行。取消「本任务后续补产沿用这段意见」即可仅本轮使用 |

**引用能查到，结论仍需核对。** 物流示例中 `F3` 说明「尚未发货的包裹没有运单号」，据此无法承诺「明天一定发货」。程序能检查编号存在、问题片段来自回答原文，业务人员仍需判断这些事实能否支撑结论。

**配额和去重一起生效。** 物流示例的 10 条目标按运单查询、订单分包、物流停更和送达时间分为 3、3、2、2 条。剔除一条「订单分包」只会留下该场景的一个缺口。种子、合格问答、人工剔除的问答及本轮引用的 Golden 都参与去重。与内置评测集问答指纹重合的收藏仅供复盘。

<details>
<summary>查看审阅快捷键、异常重试和导出格式</summary>

- 用 ↑ / ↓ 切换候选，K 保留，Delete 快速剔除。想写备注时点击「剔除」。也可以随机抽检或做同场景对照。
- 服务异常或无效审核结论会保留为待审，重试时优先处理。达到候选上限或连续三批没有新增合格样本时，本轮停止扩写。
- 合格训练集支持 CSV 和 Alpaca JSON，包含 `instruction`、`input`、`output`。淘汰报告保留原因和审核依据。Golden 样例库可单独导出 CSV 或 JSON。

```json
{
  "instruction": "明天能到吗？",
  "input": "",
  "output": "预计送达时间由承运商提供，可能变化。若页面未显示具体时间，无法承诺明天送达。"
}
```

</details>

<a id="judge"></a>

## 🧪 任务报告和评测示例分别看什么？

**任务报告** 跟随你选中的任务，展示自动通过率、最终保留率、人工剔除率和人机分歧率。审阅人通常会优先检查可疑样本，因此人机分歧率只反映已复核的样本。

**评测示例** 使用独立的物流参考集，对照历史审核结论与参考标签。切换任务或在 API 设置中换模型都不会触发复测。要验证当前审核模型，请先确认参考标签，再按[命令行复测说明](docs/evaluation.md#使用人工标注复测)运行 `--live`。

### L06 · 审核模型错在哪里？

买家问「我买了三样东西，为什么物流页面只显示两个快递单号？」历史回答中写着 **“未发货的商品暂无运单号”**。审核模型仍认为它漏掉了这个解释，同时质疑查询路径是否完整。

核对 **L06** 时，可以查 `F2`（同一订单可能分包发货）和 `F3`（尚未发货的包裹没有运单号）。回答已经解释了单号数量，预置口径也允许把入口简写为「订单详情」，所以参考结论为合格。

在本地物流示例点击「查看 L06 评测案例」，展开原始意见和业务事实。**调整参考标签**会重新计算本机的历史审核评测指标。要**改判生产样本**，点击「在审阅台查看 → 人工保留」，场景已满时选一条同场景回答替换。两个结果独立保存。

![L06 的历史判定和参考标注存在分歧，右侧可以展开原始审核意见并人工确认](docs/screenshots/evaluation.png)

| 指标 | 物流示例结果 | 计算依据 |
| --- | ---: | --- |
| 初始保留率 | 83.3% | 10 条通过 / 12 条已判定候选 |
| 场景达标 | 4 / 4 | 运单查询、订单分包、物流停更、送达时间分别达到 3、3、2、2 条 |
| 历史审核准确率 | 91.7% | 11 条与预置参考一致 / 12 条可比 |
| 误杀率 | 9.1% | 1 条被淘汰 / 11 条参考合格 |
| 漏放率 | 0 / 1 | 仅有 1 条可比的参考负例 |

[评测集](examples/evaluation.json) 共 24 条，L01–L12 有历史判定，L13–L24 是待测边界案例。预置标签尚未经过独立人工验收，可比负例只有一条。以上结果用于演示评测方法，无法据此推断线上表现或给某一款模型打分。历史任务缺少的用量和耗时留空。

<a id="api-settings"></a>

## ⚙️ 配置自己的 API Key

每位使用者都可以在本机填写自己的密钥。生成模型负责扩写，审核模型负责核对候选与事实。两者共用同一组接口地址和密钥。详见[模型选型与配置策略](#models)。

1. 在本地工作台点击右上角 **API 设置 → 生成与审核**，也可以[直接打开本机设置](http://127.0.0.1:18767/?view=settings)。
2. 填写兼容 OpenAI 的接口根地址（如 `https://example.com/v1`）、自己的 API Key 和两个模型 ID。使用百炼时可点「填入百炼示例」，再按账号实际开通的模型调整。生成与审核也可以填同一个模型。
3. 可先点「测试连接」查询模型列表，再点 **保存并应用**。无需重启。部分服务不提供模型列表，仍可直接保存后用小任务验证。真实生产可能产生费用。

<p align="center"><img src="docs/screenshots/settings.png" alt="本机 API 设置，填写服务地址、API Key、生成模型和审核模型" width="820"></p>

默认配置只在本次服务运行期间有效。勾选「在本机记住配置」会将密钥**明文**保存到 Git 已忽略的 `secrets/` 目录。「清除配置」会移除对应的页面设置并恢复启动配置。请勿分享该目录、`.env` 或包含密钥的截图。

语义去重使用单独的设置页，按需启用。有关存储、清除和排错，见[本地部署说明](docs/deployment.md)。

<details>
<summary>环境变量、去重阈值和计价配置</summary>

也可复制 [.env.example](.env.example) 为 `.env`，按需填写后重启。每项服务优先使用工作台保存的配置，其次是系统环境变量和 `.env`。价格、阈值和数据库路径仍由环境变量配置。

| 配置项 | 用途 |
| --- | --- |
| `LLM_API_BASE`、`LLM_API_KEY` | 生成与审核接口的版本根地址及密钥 |
| `LLM_GEN_MODEL`、`LLM_AUDIT_MODEL` | 分别指定扩写模型和审核模型 |
| `EMBEDDING_API_BASE`、`EMBEDDING_MODEL`、`EMBEDDING_API_KEY` | 配置语义去重，服务无需鉴权时可以留空密钥 |
| `DUP_THRESHOLD`、`SEMANTIC_THRESHOLD` | 文本与语义相似度阈值，默认 0.85 和 0.92 |
| `DB_PATH` | SQLite 文件路径，默认沿用 `PM数据生产引擎/data.db` |
| `PRICE_CURRENCY`、`*_PER_M` | 币种与[每百万 Token 单价](docs/evaluation.md#成本与耗时)，用于估算费用 |

</details>

> 工作台默认只监听本机，适合单用户使用。真实生产时，问答、业务事实、补产意见及选用的 Golden 问答会发往配置的模型服务。请先脱敏，避免将本地数据库或密钥提交到仓库。

<a id="models"></a>

## 🤖 模型选型与配置策略

在本机工作台右上角打开「[API 设置](#api-settings)」，填写自己的接口地址、API Key 和模型名。未配置时可回放示例。下表里的 Qwen 组合来自 [macOS 快捷启动脚本](PM数据生产引擎/加载Qwen并启动.command)，温度来自 [Python 调用代码](backend/services/client.py)。

| 环节 | 预设或选型建议 | 配置与取舍 |
| --- | --- | --- |
| 种子扩写 | `qwen3.8-flash` 或低延迟生成模型 | `LLM_GEN_MODEL`，`temperature=0.8`。每批最多请求 20 条，在批量吞吐和表达多样性之间取舍 |
| 事实审核（Judge） | `qwen3.8-max` 或擅长核对证据的模型 | `LLM_AUDIT_MODEL`，`temperature=0` 降低采样波动。逐条核对事实、相关性和风格，程序再验证编号与原文 |
| 语义去重（可选） | 适合业务语言的 Embedding 模型，默认关闭 | `EMBEDDING_MODEL`。先用本地规则筛查，再比较问题和回答两侧的向量相似度，默认阈值均为 0.92 |

**生成用快模型，审核用强模型。** 扩写需要多种问法，部分候选会在本地筛掉。把逐条推理的预算留给事实审核，更适合识别擅自承诺和遗漏依据。脚本预设的两个 Qwen 属于同一模型家族。若担心相同盲点，可在同一兼容接口下试用不同模型家族的 Judge，用同一批人工确认的样本验证效果。

**如何决定是否换模型？** 对退款、赔付等高风险承诺，先逐条检查漏放。对同义改写和路径简写，重点检查误杀。用 [复测命令](docs/evaluation.md) 比较新旧 Judge 都有判定的样本（`matched`），再对同一生产任务配置比较耗时和每条合格成本。误杀会增加补产量，漏放可能让不合格回答进入训练集。

**每条合格样本花了多少钱？** 为生成和审核分别填入输入、输出的每百万 Token 单价（`*_PER_M`）。每次估算费用为 `(输入 Token × 输入单价 + 输出 Token × 输出单价) ÷ 1,000,000`。汇总各轮生成、审核、可选向量费用，再除以当前合格数，得到每条合格成本。重试和补产计入总额。用量、价格不全或币种混用时保留明细，无法计算的项目显示为「—」。

<a id="sister-project"></a>

## 🧭 Seed Studio 与 SynthData Factory 如何分工？

已有可靠问答时，可以先用 Seed Studio 确认业务事实和审核标准，再将审定的规则写入 SynthData Factory 的系统提示词。只有行业需求时，可以直接从姊妹项目规划场景，先抽查小批样本再扩量。

| 维度 | Seed Studio · PM-dataset-engine | [SynthData Factory](https://github.com/VenusAs/synthdata-factory) |
| --- | --- | --- |
| 起点 | 一条理想问答和可追溯的业务事实 | 无种子，一句话冷启动 |
| 生产 | 按场景扩写，人工审阅，带着 Golden 和意见补产 | 四维正交矩阵与闭合 Schema，限速并发生成，支持 5,000 行虚拟表格与可选本地 CPU 推理 |
| 质量验证 | 核对事实引用和原文，评测 Judge 误杀与漏放 | 80/20 防泄漏拆分，核验 LLaMA-Factory 与 Axolotl 的 Loss Mask |
| 交付 | 审阅后的 CSV / Alpaca JSON、改判记录与成本报告 | 分层训练集、留出评测集和训练器核验工具 |

## 🧱 技术栈

| 层 | 技术 |
| --- | --- |
| 前端 | HTML · CSS · 原生 JavaScript 模块，浏览器直接加载 |
| 后端 | Python · FastAPI · Pydantic · Uvicorn |
| 模型 | OpenAI 兼容的 Chat Completions 接口，可选 Embeddings |
| 存储 | SQLite 保存任务、事实模板、Golden、调用记录和评测标签 |
| 验证 | pytest · Ruff · GitHub Actions |

<details>
<summary>查看项目目录结构</summary>

```text
backend/
├── api/            # 任务、审阅、资料库、报告和导出接口
├── models/         # 请求校验与场景配额
├── services/       # 生成、审核、去重、评测与用量统计
└── database/       # SQLite 数据表与升级逻辑
frontend/           # 工作台、资料库与质量报告
examples/           # 脱敏物流样本、参考评测集和示例 CSV
tests/              # 离线回归测试
scripts/            # 评测与源码打包
docs/               # 架构、部署、评测和截图
media/              # 操作演示
```

</details>

## 📡 API

启动后访问[交互式接口文档](http://127.0.0.1:18767/docs)。以下命令使用本地物流示例，无需模型密钥。

```bash
curl -X POST http://127.0.0.1:18767/api/demo
curl http://127.0.0.1:18767/api/tasks/logistics-demo/report
curl -o training.json 'http://127.0.0.1:18767/api/tasks/logistics-demo/export?format=alpaca'
```

<details>
<summary>查看常用接口</summary>

| 方法 | 路径 | 用途 |
| --- | --- | --- |
| GET | `/api/config/check` | 查看配置状态，不返回密钥 |
| PUT / DELETE | `/api/config/{service}` | 在本机设置或清除连接，详见[配置接口](docs/architecture.md) |
| POST | `/api/config/{service}/test` | 在本机测试连接，不保存配置 |
| POST | `/api/demo` | 打开本地示例 |
| GET / POST | `/api/tasks` | 分页查询历史任务或创建种子任务 |
| GET / POST | `/api/fact-sets` | 查看或创建业务事实模板 |
| GET | `/api/golden` | 查看 Golden 样例库 |
| POST | `/api/samples/{id}/golden` | 将合格样本收藏为 Golden |
| PUT | `/api/samples/{id}/feedback` | 编辑人工剔除原因 |
| POST | `/api/tasks/{id}/run` | 启动、重试或提交 `feedback`、`carry_feedback`、`golden` 按缺口补产 |
| POST | `/api/tasks/{id}/stop` | 停止当前轮次并保留已入库的样本 |
| GET | `/api/tasks/{id}/samples` | 按场景或状态获取候选 |
| POST | `/api/samples/{id}/keep`、`/api/samples/{id}/reject` | 人工保留或剔除 |
| GET | `/api/tasks/{id}/report` | 获取质量、分轮条件、引用和用量统计 |
| GET | `/api/tasks/{id}/export` | 导出训练集或淘汰报告 |
| GET | `/api/evaluation` | 获取参考评测集和指标 |

</details>

## ✅ 测试与评测

在已激活的虚拟环境中执行以下命令。自动化测试使用临时数据库和模拟响应。

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m ruff check .
python -m ruff format --check .
python -m scripts.evaluate --output reports/baseline.json
python -m scripts.package
```

打包结果位于 `dist/seed-studio.zip`。如需用实际模型复测，在工作台中确认参考标签、导出评测集后，按[评测说明](docs/evaluation.md)运行 `--live`。命令行复测从环境变量或 `.env` 读取审核配置，不读取工作台保存的密钥，实际调用会产生用量。

## 📚 更多文档

- [生产流程](#workflow) · [审核评测示例](#judge) · [模型选型](#models) · [姊妹项目对比](#sister-project)
- [部署、配置与旧数据升级](docs/deployment.md)
- [审核评测、去重和成本口径](docs/evaluation.md)
- [系统架构、任务状态与接口](docs/architecture.md)

## 📄 许可

项目代码使用 [MIT License](LICENSE)。
