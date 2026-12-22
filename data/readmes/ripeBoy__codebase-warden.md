# Codebase Warden

**Codebase Warden**（代码库守门人）是一个**受治理的代码库 Agent**：让大模型真正去读、改、跑一个真实仓库，
但把每一次动作都关在「工具契约 → 策略 → 沙箱 → 人工审批 → 全量审计」这条链子里。

模型看到的是十件边界清晰的仓库工具；每一次调用先过参数契约与 RBAC 策略，再过文件系统沙箱，
需要人确认的动作会生成一张绑定了参数指纹的审批单，由人（或一张 LangGraph 审批图）裁定后才落盘。
整个过程写进 SQLite 账本，可以逐条复核。

> 一句话：**能力给模型，权力留给人，证据留给审计。**

---

## 目录

- [技术栈](#技术栈)
- [核心功能](#核心功能)
- [系统架构](#系统架构)
- [快速开始](#快速开始)
- [核心机制](#核心机制)
- [CLI 参考](#cli-参考)
- [配置](#配置)
- [目录结构](#目录结构)
- [测试](#测试)
- [安全说明](#安全说明)
- [贡献](#贡献)
- [变更记录](CHANGELOG.md)
- [License](#license)

---

## 技术栈

| 层次 | 选型 | 说明 |
| --- | --- | --- |
| Agent 内核 | [pi](https://github.com/badlogic/pi-mono) `@earendil-works/pi-agent-core` / `pi-ai` / `pi-coding-agent` `0.87.1` | 工具调用的循环、模型接入、上下文裁剪都复用 pi 的能力 |
| 语言 / 运行时 | TypeScript 5.9 + Node.js ≥ 22.19，ESM | `tsx` 直接跑 TS 源码，`tsc` 产出 `dist/` |
| 参数契约 | [TypeBox](https://github.com/sinclairzx81/typebox) `1.3.7` | 工具参数 schema 即校验器，声明式边界写在 schema 里 |
| CLI | [Commander](https://github.com/tj/commander.js) `14.0.0` | `agent` / `approvals` / `audit` / `eval` 等子命令 |
| 配置 | [YAML](https://github.com/eemeli/yaml) `2.9.0` | `platform.yaml`（平台级）+ `tasks.yaml`（任务级） |
| 账本 / 审计 | SQLite（Node 内置 `node:sqlite`） | 四张表：`audit_records` / `trace_events` / `approvals` / `tickets` |
| 审批工作流 | Python 3.11+ / [LangGraph](https://github.com/langchain-ai/langgraph) `1.2.11` / LangGraph SQLite Checkpointer | 人机中断（interrupt）挂在图上，状态由 checkpointer 落盘 |
| 审批服务 | Starlette `1.6.0` + Uvicorn `0.52.3` | 对外只暴露 HTTP，TS 侧不 import 任何 Python |
| 模型接入 | OpenAI 兼容协议，默认 DeepSeek（`deepseek-v4-flash`） | 可插拔决策器，离线脚本 / 真模型两种口径 |
| 测试 | [Vitest](https://vitest.dev) `4.1.9`（TS） + pytest（Python） | 14 个 TS 单测文件 + 2 个 Python 单测文件 |

---

## 核心功能

### 1. 十件仓库工具

读六件、写两件、执行两件，全部挂在 pi 的 `registerTool` 扩展点上。

| 类别 | 工具 | 作用 | risk |
| --- | --- | --- | --- |
| 读 | `list_files` | 列目录 | read |
| 读 | `search_code` | 正则 / 字面量检索 | read |
| 读 | `read_file` | 读文件（带行号） | read |
| 读 | `read_directory` | 列目录树 | read |
| 写 | `write_file` | 写文件 | write |
| 写 | `apply_patch` | 打补丁 | write |
| 执行 | `run_test` | 跑仓库测试命令 | high |
| 执行 | `run_command` | 跑任意命令 | high |
| Git | `git_diff` | 看改动 | read |
| Git | `git_status` | 看工作区状态 | read |

每件工具都带完整元数据：参数 schema、risk 等级、所需权限、是否需要人工确认、超时、重试次数、
幂等性、敏感字段。

### 2. 两层工具契约

- **声明式边界**：写在 TypeBox schema 里的 `minimum` / `minLength` / `minItems`，模型看得见，校验器直接用。
- **语义规则**：绝对路径、以 `/` 开头的 glob、编译不过的正则、空操作补丁——这些 JSON Schema 表达不了，
  由 `src/contract.ts` 里的规则集拦住，违规时回喂给模型的文案会点名字段并给出正确写法。

契约规则在启动时自检（字段名手误会当场报出来），并可由 `cli contract` 完整导出——这份导出就是模型
实际看到的说明书。

### 3. 策略与 RBAC

`src/policy.ts` 按「角色 → 权限」「Agent → 工具白名单」两张表判定，产出 `allow` / `deny` / `confirm`
三种结论。`plan` 模式下所有非只读工具一律拒绝。

### 4. 文件系统与进程沙箱

- 路径必须落在工作区内，符号链接按最近存在祖先 `realpath` 展开后判定；
- `deny_read`（`.env` / `*.pem` / `*.key`）与 `deny_write`（`package.json` / `tsconfig.json` / `.git/**`）两张红线；
- `allow_write` / `allow_write_extra` 是受控例外：在被封死的目录里单点开口子（例如只放行 `tests/generated/**`）；
- 子进程环境变量按 `secret_env_pattern` 过滤——模型能跑命令，但拿不到网关密钥；
- 命令超时、输出字符上限、采集字节上限、子进程组 kill 兜底。

### 5. 人工审批（HITL）

审批的三个维度是正交的，可以任意组合：

- **门口（gate）**：`auto`（工具自带要求说了算）/ `none`（一个都不拦，审计留 `APPROVAL_GATE_OFF`）/ 工具名单（点名的即使自带不需确认也要过人）；
- **裁定（via）**：`local`（落在本地 approvals 表）/ `http`（交给 LangGraph 审批图）；
- **名单（approvers）**：哪些角色批的才算数。**空名单是失败关闭**——审批图在第一道门就把单子弹回
  （`NO_APPROVER_CONFIGURED`），绝不悄悄放开。

审批单绑定**参数指纹 + 工作区路径**，批「往这个仓库写这份内容」不等于批「往任何仓库写」。
未决审批可以跨进程重启存活（LangGraph checkpointer 落盘）。

### 6. 全量审计与 Trace

每一次工具调用都落一条审计：trace、request、工具名、参数摘要、策略结论、耗时、token、费用。
上下文进数据库时按行截断（不切行中间），同时存全文哈希——数据库记「发生过什么」，全文留在仓库里。
`cli audit` / `cli trace` 可按 id 逐条复核。

### 7. 上下文预算

`src/context-budget.ts` 是唯一的上下文出口，三件事都在这里做：对话压缩（最近 N 轮逐字保留，更早的步骤
只留一行固定格式摘要）、步骤摘要、审计截断。压缩**不请模型帮忙**——纯规则裁剪，同一份输入永远得到
同一份输出，因此可复现、可对账。

### 8. 预算护栏

`max_turns` / `max_tool_calls` / `max_repeated_call` / `max_total_tokens` / `max_cost_usd` /
`max_duration_ms` 六道预算，由 `src/loop-guard.ts` 在每次工具调用前检查，重复调用同参数会被单独识别。

### 9. 配置化任务

`config/tasks.yaml` 一份 YAML 就能加一类新任务：打开哪个仓库、按什么顺序干、测试命令、交付物、
预算、禁写名单、审批口径。**TypeScript 一行都不用改**——`src/tasks.ts` 只是解释器，
`src/` 下任何 TypeScript 文件都不出现任务名。

内置三类示例任务：

| id | 说明 | 仓库 | 审批 |
| --- | --- | --- | --- |
| `understand` | 读代码并产出一份带行号依据的调用链说明文档 | `samples/1_login_demo` | gate=auto / via=local |
| `fix_tests` | 跑测试拿基线 → 补测试 → 修源码 → 全绿 | `samples/2_bug_fix/demo-app` | gate=[run_test] / via=http |
| `debt_audit` | 扫描 TODO / FIXME 等技术债标记并汇总成报告 | `samples/1_login_demo` | gate=none / via=local |

### 10. 评估器

`cli eval` 依次跑各类任务，产出一份可复核的报告（Markdown + JSON）。执行状态（已完成 / 待审批 / 已停止）
与验收结论（交付物有没有账）**分开记**——待审批的任务绝不会被计为完成，自动生成报告不等于自动批准。
每次评估使用独立工作副本与独立账本，路径与 Trace 编号都写进报告。

---

## 系统架构

```
                    ┌──────────────────────────────────────────┐
   一句话目标  ───▶  │  任务路由（tasks.yaml 关键词匹配）        │
                    └────────────────┬─────────────────────────┘
                                     ▼
              ┌──────────────────────────────────────────────┐
              │        pi Agent Loop（@earendil pi）          │
              │  模型 ←→ 上下文渲染（规则压缩，可复现）      │
              └────────────────────┬─────────────────────────┘
                                   ▼
        ┌────────────────────────────────────────────────────────┐
        │                    ToolRuntime                          │
        │  ① 契约层：TypeBox schema + 语义规则                    │
        │  ② 策略层：RBAC / 工具白名单 / plan 模式                │
        │  ③ 沙箱层：工作区边界 / 禁读禁写 / 允许例外            │
        │  ④ 审批层：门口开关 → 生成审批单（参数指纹）           │
        │  ⑤ 执行层：真正落盘 / 跑命令                           │
        │  ⑥ 审计层：每一步都写 SQLite 账本                      │
        └───────────────┬────────────────────┬───────────────────┘
                        │  需要人批           │
                        ▼                    ▼
       ┌────────────────────────┐   ┌──────────────────────────┐
       │  local：本地 approvals │   │ http：HTTP → LangGraph    │
       │  表，CLI 自己就能决定  │   │ 审批图（interrupt 挂人）  │
       └────────────────────────┘   └──────────┬───────────────┘
                                                ▼
                                    Starlette 服务 + SQLite
                                    Checkpointer（跨重启存活）
```

**两条入口，同一套运行时。** CLI（`src/cli.ts`）与 pi 扩展点（`src/pi/coding-agent-extension.ts`）
共用同一份 Runtime、同一套策略与沙箱，只是收口时机不同：CLI 拦下写入就停环等人；pi 的 Loop 没有
「还要不要继续」这个钩子，会把拒绝文案当成工具结果喂回去继续往下走，最后自述审批已通过——
而文件并没有落盘。**因此交付物是否成立只能以审计为准，不能听模型自述。**

---

## 快速开始

### 环境要求

- Node.js ≥ 22.19（用到 `node:sqlite`）
- Python ≥ 3.11（仅运行 LangGraph 审批服务及其测试时需要）
- Git 与 POSIX shell（Linux/macOS；Windows 用户可使用 WSL）。命令工具通过 `/bin/sh` 执行

### 安装

```bash
git clone <repository-url>
cd codebase-warden
npm ci

# 安装内置测试夹具的依赖
npm --prefix samples/2_bug_fix/demo-app ci
```

内置样例是隔离的测试夹具，不是生产应用。登录样例使用未加密的演示口令和未签名 token；
不要部署或复用其中的认证实现。

### 验证安装

下文统一用 `npm run cli -- <子命令>`；它等价于 `node --import tsx src/cli.ts <子命令>`。

```bash
npm run check
npm test
npm run build

# 列出模型当前可见的工具
npm run cli -- tools

# 导出模型看到的完整工具契约（字段、取值边界、语义规则）
npm run cli -- contract

# 跑一次离线评估，产出可复核报告
npm run cli -- eval
```

### 接真模型跑一次

```bash
export DEEPSEEK_API_KEY=sk-xxxx
npm run cli -- agent "帮我找出该项目的登录逻辑，并生成 Markdown 说明文档。"
```

没有 API Key 时不会报错退出，而是降级到任务条目的离线决策脚本，并在输出开头说明降级原因。

### 走审批图（需要人工在回路里点头）

```bash
# 终端 1：起审批图
pip install -r hitl/requirements.txt
HITL_API_KEY=demo-key python hitl/service.py

# 终端 2：跑 Agent
HITL_API_KEY=demo-key npm run cli -- agent \
  "给登录会话模块补充测试并修复失败用例" --task fix_tests

# 终端 3：看工单并批准（单号就是本地审批记录的 id，两边同一个号）
HITL_API_KEY=demo-key npm run cli -- approvals list --task fix_tests
HITL_API_KEY=demo-key npm run cli -- approvals tickets --task fix_tests
HITL_API_KEY=demo-key npm run cli -- approvals decide <approval-id> \
  --decision approve --actor lead-1 --roles tech_lead --task fix_tests

# 图批完之后，本地这张执行授权单还要执行一次，才真正落盘
HITL_API_KEY=demo-key npm run cli -- approvals execute <approval-id> --task fix_tests
```

不想起图时，用一个环境变量退到本地审批表：

```bash
HITL_MODE=disabled npm run cli -- agent "..." --task fix_tests
```

`HITL_MODE` 这一层永远大过 `tasks.yaml`，但它只换裁定人，不动门口。

### 决策口径三档

| `--decider` | 行为 |
| --- | --- |
| `real`（默认） | 直连 DeepSeek；没设 `DEEPSEEK_API_KEY` 时降级到离线脚本并说破 |
| `auto` | 有离线脚本就用脚本，没有才连真模型 |
| `mock` | 只准离线；没有脚本直接报 `SCRIPT_REQUIRED` |

三种口径都会把「这一趟是谁在决策」打在开头，并写进 `decider.selected` 这笔账。

---

## 核心机制

### 工具契约：先对契约，再谈实现

模型只看得见 schema 与契约规则这两样东西，所以**能写进 schema 的边界就不要再写一遍代码**。
语义规则集中在一处、可清点、启动时自检，违规回喂的文案要求点名字段并给出正确写法——
回喂质量直接决定模型能不能自我纠正。

### 审批门口与裁定是两件事

- 「这一类任务的 `write_file` 要不要过人」= 门口（gate）
- 「谁来点头」= 裁定（via）与名单（approvers）

关掉门口不等于放开审批，换成审批图也不等于门口开着。这两个开关在配置里正交，代码里也是正交判定。

### 失败关闭

名单为空 = 没人有资格批 = 这张单根本不该存在。图在第一道门就把它弹回，不打扰任何人，
也不会出现「看起来有人把关，其实没人把关」的情况。

### 审批单绑定参数指纹

审批的不是「某个工具」，而是「某个工具 + 这组参数 + 这个工作区」。改一个字节，指纹就变，
旧批文不再适用。

### 判断以审计为准

模型的自述不可信：它可能说「已写入文件」，而沙箱其实拒绝了这次写入。交付物那一行写「自述无据」，
就是靠审计记录里的实际落盘情况判定的。

---

## CLI 参考

```bash
codebase-warden [全局选项] <子命令>

全局选项
  --config <path>   平台配置文件（默认 config/platform.yaml，也可用 PLATFORM_CONFIG）
  --dir <path>      本次打开的仓库目录，覆盖 tasks.yaml 的 workspace 与 platform.yaml 的 sandbox.root

子命令
  tools                        列出模型当前可见的工具
  contract [--model-name <n>]  导出工具契约（参数、边界、语义规则）
  tasks                        列出任务类型
  agent <prompt>              跑一次受治理的 Agent Loop
  approvals list|tickets|decide|execute
  audit [--trace-id <id>]      查看审计记录
  trace <trace-id>            查看一次 Agent Run 的 Trace
  eval [--case <task...>]     跑评估并生成报告
  invoke <tool> <json-args>   绕过模型但不绕过 Runtime，用于确定性验收
```

`agent` 的常用选项：

| 选项 | 说明 |
| --- | --- |
| `--task <id>` | 点名任务类型，跳过关键词路由 |
| `--no-route` | 不领任务，使用平台默认行为 |
| `--user-id <id>` / `--tenant-id <id>` / `--roles <roles>` | 身份与角色 |
| `--mode <plan\|execute>` | plan 模式禁止一切写操作 |
| `--decider <real\|auto\|mock>` | 决策口径 |
| `--script <path>` | 指定离线决策脚本，覆盖任务条目里的配置 |

---

## 配置

### `config/platform.yaml`（平台级）

| 段 | 作用 |
| --- | --- |
| `gateway` / `prompt` / `model` | 模型接入与提示词来源（local 读 YAML / gateway 走远端 Registry） |
| `runtime` | 账本路径、六道预算、上下文预算 |
| `hitl` | 审批模式（`disabled` / `http`）、门口开关、审批名单、超时 |
| `policy` | 角色 → 权限、Agent → 工具白名单 |
| `sandbox` | 工作区根目录、禁读禁写清单、允许例外、命令与输出上限、密钥过滤 |
| `tasks` | 任务清单文件的指路键 |
| `tools` | 无任务时 `run_test` 的兜底命令 |

### `config/tasks.yaml`（任务级）

每类任务一个条目：打开哪个仓库、匹配哪些关键词、离线决策脚本、工作简报、交付物、测试命令、
预算、禁写与允许写入清单、审批三件套（gate / via / approvers）。

### 环境变量

| 变量 | 作用 |
| --- | --- |
| `DEEPSEEK_API_KEY` | 模型网关密钥 |
| `GATEWAY_BASE_URL` / `GATEWAY_MODEL_ID` | 临时覆盖模型端点与模型名 |
| `HITL_MODE` | `disabled`（本地审批表）/ `http`（审批图），优先级高于 `tasks.yaml` |
| `HITL_API_KEY` | 审批服务 Bearer token |
| `HITL_BASE_URL` / `HITL_HOST` / `HITL_PORT` / `HITL_DB` | 审批服务地址与账本 |
| `PLATFORM_CONFIG` | 平台配置文件路径 |

---

## 目录结构

```
.
├── src/                        # TypeScript 运行时
│   ├── cli.ts                  # CLI 入口
│   ├── runtime.ts              # ToolRuntime：契约→策略→沙箱→审批→执行→审计
│   ├── registry.ts             # 工具注册表（内部名 / 模型名双索引）
│   ├── policy.ts               # RBAC 与工具白名单
│   ├── contract.ts             # 契约规则集
│   ├── sandbox.ts              # 路径与进程沙箱
│   ├── loop-guard.ts           # 预算护栏
│   ├── context-budget.ts       # 上下文预算（唯一出口）
│   ├── store.ts                # SQLite 账本
│   ├── tasks.ts                # tasks.yaml 解释器
│   ├── deliverable.ts          # 交付物记账与核验
│   ├── eval.ts                 # 评估器
│   ├── platform.ts             # 平台装配
│   ├── tools/                  # 十件仓库工具
│   ├── pi/                     # pi 集成层（决策器、provider、扩展点、上下文）
│   └── hitl/client.ts          # 审批 HTTP 客户端
├── hitl/                       # Python 审批图
│   ├── graph.py                # LangGraph 审批工作流
│   ├── service.py              # Starlette HTTP 门面
│   └── test_*.py
├── config/                     # 平台配置、任务配置、离线决策脚本
├── samples/                    # 供内置任务使用的隔离测试夹具
├── .github/workflows/          # CI 工作流
├── CONTRIBUTING.md              # 贡献指南
├── SECURITY.md                  # 漏洞报告与部署安全说明
├── CHANGELOG.md                 # 版本变更记录
└── tests/unit/                 # Vitest 单测
```

---

## 测试

```bash
npm test          # Vitest，14 个测试文件
npm run check     # TypeScript 类型检查
npm run build     # 产出 dist/
python -m pytest hitl  # Python 侧（先安装 hitl/requirements.txt）
```

## 安全说明

请勿在未审查的情况下对不受信任的仓库启用写入或命令执行。审批服务必须设置 `HITL_API_KEY`，
并应仅在受控网络中运行。样例应用含有刻意简化且不安全的认证逻辑，仅用于验证 Agent 工作流。
漏洞报告请按 [SECURITY.md](SECURITY.md) 中的说明私下联系维护者。

## 贡献

开发环境、测试要求和变更提交约定见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## License

MIT，详见 [LICENSE](LICENSE)。
