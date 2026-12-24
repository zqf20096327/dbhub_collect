<div align="center">

<img src="frontend/logo.svg" alt="Seed Studio" width="96" height="96" />

# Seed Studio · AI 训练数据生产工作台

**给出一条理想问答，批量生成训练样本，核对业务事实，按场景补齐后导出。**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-42B883" alt="MIT License" /></a>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/FastAPI-API-009688" alt="FastAPI" />
  <img src="https://img.shields.io/badge/SQLite-local-336791" alt="SQLite" />
  <img src="https://img.shields.io/badge/JavaScript-ES%20Modules-F7DF1E" alt="JavaScript ES Modules" />
  <img src="https://img.shields.io/badge/Dify-optional-536DFF" alt="Dify 可选" />
  <a href="https://github.com/VenusAs/PM-dataset-engine/actions/workflows/ci.yml"><img src="https://github.com/VenusAs/PM-dataset-engine/actions/workflows/ci.yml/badge.svg?branch=main" alt="自动化测试" /></a>
</p>

[**在线体验**](https://venusas.github.io/projects/seed-studio/#demo) · [项目复盘](https://venusas.github.io/projects/seed-studio/#review) · [快速开始](#quickstart) · [评测方法](docs/evaluation.md) · [下载源码](https://github.com/VenusAs/PM-dataset-engine/archive/refs/heads/main.zip)

</div>

---

**「物流两天没更新，是不是丢件了？」** 如果业务只说明轨迹由承运商更新，回答就不能直接断定包裹丢失。把一条客服问答扩写成一批训练数据时，类似的事实偏差很容易混进去。

Seed Studio 是一个**本地运行的训练数据工作台**。你可以输入种子问答和业务规则，也可以让 Dify 根据自然语言说明生产数据。左侧筛选候选样本，右侧对照模型回答、引用事实和原始审核意见。人工剔除后，工作台重新计算每个场景还缺多少条。

> 💡 **无需 API Key 即可体验。** [打开物流客服案例](https://venusas.github.io/projects/seed-studio/#demo)，试着剔除一条回答，再从同场景的备用记录中补齐。在线示例只使用公开样本，操作留在当前浏览器。

## 🎬 操作演示

![在真实工作台中对照问答、剔除一条合格样本、按场景补齐，最后查看质量报告和导出选项](media/demo.gif)

[审阅工作台](docs/screenshots/workspace.png) · [质量报告](docs/screenshots/report.png) · [审核评测](docs/screenshots/evaluation.png) · [手机端](docs/screenshots/mobile.png)

## 📊 工作流程

```mermaid
flowchart LR
    A[种子问答与业务事实] --> B[按场景扩写]
    B --> C[规则检查与去重]
    C --> D[模型审核与引用校验]
    E[自然语言说明] --> F[Dify 生产与审核]
    F --> G[交付问答去重]
    D --> H[人工审阅]
    G --> H
    H --> I{目标达成？}
    I -->|有缺口| J[按原任务补产]
    I -->|已达标| K[导出训练集与报告]
```

## ✨ 功能特性

| 能力 | 工作台中的操作 |
| --- | --- |
| 🌱 种子扩写 | 从一条示范问答出发，配置业务事实、禁止编造的内容、语气、长度和禁用词 |
| 🧩 场景配额 | 按目标量分配场景，逐条扣减剩余名额。已满场景不再占用其他场景的配额 |
| 🔍 多层去重 | 先查完全重复和文本近似，可选向量模型分别比较问题、回答的语义相似度 |
| 📖 事实溯源 | 按 F1、F2 等编号关联业务事实，校验问题片段是否来自原回答 |
| ⚖️ 人工复核 | 同场景对照、随机抽检、纠正模型判定。用 ↑ ↓ 切换，K 保留，Delete 剔除 |
| 🔄 异常重试 | 将服务错误、无效审核结果留作待审。恢复种子任务时优先处理这些候选 |
| 📈 质量报告 | 查看淘汰分布、引用与人工改判，按阶段汇总 Token、耗时和每条合格数据的估算成本 |
| 📦 数据交付 | 下载 CSV、Alpaca JSON、淘汰报告或独立评测集 |

## 🧪 审核模型也会看错

一位买家问，买了三件商品，为什么只有两个快递单号？历史回答中写着 **“未发货的商品暂无运单号”**。审核模型仍认为它漏掉了这个解释，同时质疑查询路径是否完整。

在评测样本 **L06** 中，预置口径允许简写入口，因此参考结论为合格。你可以阅读原始意见，按自己的业务标准重新标注。修改评测标签不会改变生产任务。

![L06 的历史判定和参考标注存在分歧，右侧可以展开原始审核意见并人工确认](docs/screenshots/evaluation.png)

| 指标 | 物流示例结果 | 计算依据 |
| --- | ---: | --- |
| 生产通过率 | 83.3% | 10 条通过 / 12 条已判定候选 |
| 场景达标 | 4 / 4 | 运单查询、订单分包、物流停更、送达时间分别达到 3、3、2、2 条 |
| 历史审核准确率 | 91.7% | 11 条与预置参考一致 / 12 条可比 |
| 误杀率 | 9.1% | 1 条被淘汰 / 11 条参考合格 |
| 漏放率 | 0 / 1 | 仅有 1 条可比的参考负例 |

[评测集](examples/evaluation.json) 共 24 条，其中 12 条有历史审核结果，另外 12 条是新增边界案例。预置参考标签依据业务规则拟定，尚未经过独立人工验收。样本量有限，以上结果仅用于说明评测方法。历史任务没有记录用量和耗时，相应栏位留空。

## 🧱 技术栈

| 层 | 技术 |
| --- | --- |
| 前端 | HTML · CSS · 原生 JavaScript 模块，浏览器直接加载 |
| 后端 | Python · FastAPI · Pydantic · Uvicorn |
| 模型 | OpenAI 兼容的 Chat Completions 接口，可选 Embeddings |
| 工作流 | Dify 流式事件、CSV 结果校验 |
| 存储 | SQLite 保存任务、样本、调用记录和人工评测标签 |
| 验证 | pytest · Ruff · GitHub Actions |

## 📁 目录结构

```text
backend/
├── api/            # 任务、人工审阅、报告和导出接口
├── models/         # 请求校验与场景配额
├── services/       # 生成、审核、去重、评测与用量统计
└── database/       # SQLite 数据表与升级逻辑
frontend/           # 工作台与质量报告
workflows/dify/     # 可导入工作流与独立调试页
examples/           # 脱敏物流样本、参考评测集和示例 CSV
tests/              # 离线回归测试
scripts/            # 评测与源码打包
docs/               # 架构、部署、评测和截图
media/              # 操作演示
```

<a id="quickstart"></a>

## 🚀 快速开始

需要 Python 3.10 或以上版本。浏览器页面由 FastAPI 提供，运行工作台无需安装 Node.js。

### 1. 获取项目

```bash
git clone https://github.com/VenusAs/PM-dataset-engine.git
cd PM-dataset-engine
python3 -m venv .venv
```

### 2. 安装并启动

macOS / Linux

```bash
.venv/bin/python -m pip install -r requirements.txt
./start.sh
```

<details>
<summary>Windows PowerShell</summary>

进入项目目录后执行以下命令。

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 18767
```

</details>

### 3. 体验一次完整交付

打开 [本地工作台](http://127.0.0.1:18767/?demo=1)，选择「生产回放」，从 12 条历史候选中抽检、剔除和补产，最后点击「导出数据」。在「任务配置」中可以重置示例。

训练集包含 `instruction`、`input`、`output` 三列。下面是一条示例。

```json
{
  "instruction": "明天能到吗？",
  "input": "",
  "output": "预计送达时间由承运商提供，可能变化。若页面未显示具体时间，无法承诺明天送达。"
}
```

## ⚙️ 配置

体验示例可以跳过本节。接入真实服务时，复制 [.env.example](.env.example) 为 `.env`，按需填写后重启。

| 配置项 | 用途 |
| --- | --- |
| `LLM_API_BASE`、`LLM_API_KEY` | 生成与审核接口的版本根地址及密钥 |
| `LLM_GEN_MODEL`、`LLM_AUDIT_MODEL` | 分别指定扩写模型和审核模型 |
| `EMBEDDING_API_BASE`、`EMBEDDING_MODEL`、`EMBEDDING_API_KEY` | 配置语义去重，服务无需鉴权时可以留空密钥 |
| `DUP_THRESHOLD`、`SEMANTIC_THRESHOLD` | 文本与语义相似度阈值，默认 0.85 和 0.92 |
| `DIFY_API_BASE`、`DIFY_API_KEY` | Dify 工作流地址和应用密钥 |
| `DB_PATH` | SQLite 文件路径，默认沿用 `PM数据生产引擎/data.db` |
| `PRICE_CURRENCY`、`*_PER_M` | 币种及每百万 Token 的单价，缺少用量或价格时不估算费用 |

> 工作台默认只监听本机，适合单用户使用。请不要将带有个人数据的服务直接暴露到公网。

## 📡 API

启动后访问 [交互式接口文档](http://127.0.0.1:18767/docs)。

| 方法 | 路径 | 用途 |
| --- | --- | --- |
| POST | `/api/demo` | 打开本地示例 |
| POST | `/api/tasks` | 创建种子或 Dify 任务 |
| POST | `/api/tasks/{id}/run` | 启动、重试或按缺口补产 |
| GET | `/api/tasks/{id}/samples` | 按场景或状态获取候选 |
| POST | `/api/samples/{id}/keep`、`/api/samples/{id}/reject` | 人工保留或剔除 |
| GET | `/api/tasks/{id}/report` | 获取质量和用量统计 |
| GET | `/api/tasks/{id}/export` | 导出训练集或淘汰报告 |
| GET | `/api/evaluation` | 获取参考评测集和指标 |

```bash
curl -X POST http://127.0.0.1:18767/api/demo
curl http://127.0.0.1:18767/api/tasks/logistics-demo/report
curl -o training.json 'http://127.0.0.1:18767/api/tasks/logistics-demo/export?format=alpaca'
```

## 🤖 Dify 工作流（可选）

导入 [workflow.ifpkg](workflows/dify/workflow.ifpkg)，按[工作流说明](workflows/dify/README.md)配置模型、文件上传地址与凭据。在「新建任务」中选择 Dify，输入任务说明和 1–200 条的目标量。工作流返回的问答可以继续在本地进行人工审阅与补产。

## ✅ 测试与评测

在已激活的虚拟环境中执行以下命令。自动化测试使用临时数据库和模拟响应。

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m ruff check .
python -m scripts.evaluate --output reports/baseline.json
python -m scripts.package
```

打包结果位于 `dist/seed-studio.zip`。如需用实际模型复测，在工作台中确认参考标签、导出评测集后，按[评测说明](docs/evaluation.md)运行 `--live`。这一步会调用已配置的模型，可能产生费用。

## 📚 更多文档

- [部署、配置与旧数据升级](docs/deployment.md)
- [审核评测、去重和成本口径](docs/evaluation.md)
- [系统架构、任务状态与接口](docs/architecture.md)
- [Dify 工作流与独立调试](workflows/dify/README.md)

## 📄 许可

项目代码使用 [MIT License](LICENSE)。
