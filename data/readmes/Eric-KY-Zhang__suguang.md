<div align="center">

# 溯光 Lookback

**一份长期记忆，五个 AI 助手共用，全部存在你自己的电脑上。**

[English](README.en.md) · 中文 · [🎬 宣传视频](https://github.com/Eric-KY-Zhang/suguang/releases/latest) · [架构图解](architecture.html)

[![tests](https://github.com/Eric-KY-Zhang/suguang/actions/workflows/tests.yml/badge.svg)](https://github.com/Eric-KY-Zhang/suguang/actions/workflows/tests.yml)
![license](https://img.shields.io/badge/license-Apache--2.0-blue)
![python](https://img.shields.io/badge/python-3.12-3776ab)
![local](https://img.shields.io/badge/data-local_only-f0a03c)
![mcp](https://img.shields.io/badge/MCP-19_tools-7b61ff)

<img src="docs/images/atlas.gif" alt="记忆星图：点一颗星，它的关联连成知识图谱" width="900">

<sub>记忆星图：每条记忆是一颗星，点开一颗，它和其他记忆的前因后果连成知识图谱。截图和视频里的记忆全部是虚构的演示数据。</sub>

</div>

## 一分钟看懂

你同时在用好几个 AI 助手（Claude Code、Codex、Antigravity、Grok Build、DeepSeek Harness……）。每开一个新对话、每换一个助手，都要重新交代一遍：“我是做什么的”“汇报要先写结论”“上次那个乱码是这么修的”。

**溯光让它们共用一份记忆。** 你在任何一个助手里说过一次的偏好、做过的决定、踩过的坑，换一个助手、开一个新对话，它都记得。

| | 没有溯光 | 有了溯光 |
|---|---|---|
| 换一个助手 | 从头再解释一遍 | 它已经知道你是谁、你习惯怎么做事 |
| 记忆存在哪 | 各家云端，各存各的 | 你电脑上的一个文件，自己掌握 |
| 记下了什么 | 模型自动总结，你很少去看 | 有一个工作台，随时翻看、更正、整理 |
| 说法冲突时 | 新的盖掉旧的 | 先比证据：你亲口说的 > 有出处的文件 > AI 的推断 |
| 记错了 | 不知道从哪改 | 每次改动有版本，删除先进回收站，每天自动备份 |

```mermaid
flowchart LR
    A["Claude Code"] --> M
    B["Codex"] --> M
    C["Antigravity"] --> M
    D["Grok Build"] --> M
    E["DeepSeek Harness"] --> M
    M(("溯光<br/>本机服务<br/>127.0.0.1")) --> DB[("一个 SQLite 文件<br/>+ 本地向量检索")]
    M --> W["溯光工作台<br/>（浏览器）"]
```

它是怎么工作的，用大白话说就是三步：

1. **说一次**：你在对话里说了一件以后还用得上的事（偏好、决定、踩坑和解法）。
2. **它来记**：助手通过 MCP 写进溯光；写入前要过关——查重、写清来源和发生时间、推断的内容有条数上限。
3. **处处用**：下次任何一个助手开工前先查一下溯光，用上了就回报一次；你在工作台里能看到每条记忆被谁、在什么时候用过。

### 🎬 81 秒看完

<a href="https://github.com/Eric-KY-Zhang/suguang/releases/latest"><img src="docs/images/video-poster.jpg" alt="溯光宣传视频" width="640"></a>

宣传视频（1080p 60fps，带原创配乐）在 [Releases](https://github.com/Eric-KY-Zhang/suguang/releases/latest) 里，文件名 `suguang-promo-1080p.mp4`，可以直接下载转发。

## 工作台一览

浏览器打开 <http://127.0.0.1:8765> 就是“溯光”工作台，中文界面，不加载任何外部脚本、字体或图片。

### 今日：打开就知道最近发生了什么

一共多少条记忆、本周新增多少、谁改了什么、哪些最常被用到，还有一个跟着页面滚动的黑洞。

<img src="docs/images/01-home.jpg" alt="今日页" width="100%">

### 记忆星图：每条记忆都是一颗星

同一主题的记忆聚成星座，红色的是你亲手标的重点。底部的时间轴可以拖动，看记忆是怎么一天天长出来的。

<img src="docs/images/03-atlas.jpg" alt="记忆星图" width="100%">

点开一颗星，它和其他记忆之间的关系（促成、后续、依据、相关……）连成一张知识图谱，右侧是这条记忆的详情。

<img src="docs/images/02-atlas-graph.jpg" alt="知识图谱与详情" width="100%">

### 五维书架：在时间里穿行

纵深是时间，颜色是分类，书架按分类或主题排，越亮表示用得越多，红色发光的是重点记忆。可以用滚轮在年份之间穿行，也可以点“漫游”让镜头自己飞。

<img src="docs/images/04-bookshelf.jpg" alt="五维书架" width="100%">

### 来源级别：分得清是谁说的

每条记忆都有一个 0–100 的来源级别：你亲口说的或亲自核对过的排第一级，有文件出处的第二级，AI 的推断第三级。点开能看到每一项是怎么加减的。

<img src="docs/images/05-detail.jpg" alt="记忆详情与来源级别" width="100%">

<table>
<tr>
<td width="50%"><b>写入时先查重</b><br>在工作台写一条记忆，还没保存就提示“可能已经记过”，同一件事不会记两遍。<br><br><img src="docs/images/06-editor.jpg" alt="写入记忆"></td>
<td width="50%"><b>Ctrl K 随处搜索</b><br>按关键词或意思找记忆，也能直接跳到任何页面。<br><br><img src="docs/images/07-palette.jpg" alt="命令面板"></td>
</tr>
<tr>
<td width="50%"><b>分类与主题，拖一拖就整理好</b><br>6 个分类固定，主题随你的工作调整：拖动卡片换顺序，拖到另一张上就是合并。<br><br><img src="docs/images/08-taxonomy.jpg" alt="分类与主题"></td>
<td width="50%"><b>记忆健康</b><br>有多少条、近 30 天 AI 真正用上了多少、哪些常被搜到却从没用上（可能过时了）。<br><br><img src="docs/images/09-health.jpg" alt="记忆健康"></td>
</tr>
</table>

## 四条原则

- **共用**：一处记下，几个助手都能用。
- **少而准**：你亲口说的、一个月后仍然成立的事默认记；助手自己推断的要过准入、查重和条数上限。操作日志、测试结果、一次性的完成报告都不记。
- **证据优先于新旧**：你亲口说的 > 有出处的文件或系统记录 > 助手的推断。推断不能并入或改写你说过的话，这一级由服务强制（管不到的情形见 [architecture.html](architecture.html)“冲突与证据”）。
- **可追溯、可退回**：每次改动都有版本和操作日志，合并保留原文，删除先进回收站，每天自动备份。

更完整的图解在 [architecture.html](architecture.html)：下载仓库后用浏览器打开，有通俗版和技术版两种讲法。

## 功能清单

- **19 个 MCP 工具**：写入、检索、目录、使用回报、版本、恢复、整理建议、主题表、记忆关联等。
- **写入关卡**：准入依据、来源和核实日期、完全重复、全库相近比对、同一个坑只计数、推断写入的条数上限、删除指纹（删掉的内容不会被自动写回）。
- **混合检索**：中文双字词与英文关键词（BM25）、本地向量、分段向量（长记忆的后半段也能搜到），按项目范围逐级扩展并标明来源。
- **回合检查钩子**：你的话可能有长期信息、工具报错后修好、或每 10 轮时，才提醒助手检查要不要记；会话开始带上你的协作偏好。提示词覆盖中文和部分英文。
- **主动召回**（Claude Code，默认关）：你发消息或工具报错时，递几条强相关记忆的编号和标题。
- **每周顺手整理**：不用定时任务，距上次整理满 7 天（第一次从最早的记忆算起）且有东西可整理时，在一次正常会话的回答之后合并重复、写摘要。
- **来源级别**：每条记忆按来源有多权威算出 0–100 分，能看到每一项加减。
- **发生时间**：每条记忆记下事情实际发生的时间（可到年、月或日，也可标“仍在持续”），不只是写入日期；五维书架和记忆星图的时间轴按它排，检索可按发生时间段筛选。
- **记忆关联与知识图谱**：记忆之间可以连一句带原因的关联（促成、后续、属于、依据、解决、不一致、相关，`memory_relate`），记忆星图把它们画成一张知识图谱，有关联的记忆聚成星座。
- **重点记忆与我已核对**：你亲手标的重点记忆（书架和星图里是红色）和在工作台勾过“我已核对”的记忆都算你本人的话，来源级别升到第一级，助手不能改写、合并或删除。
- **好读、少重复**：每条写入带一句短标题，来源写成普通人能核对的句子；换了说法的重复在写入时就被拦下，分在不同分类里的近似重复交给每周整理。
- **工作台“溯光”**：今日、记忆星图、五维书架、记忆健康、回收站；拖动整理主题；写入和编辑带归档建议；命令面板（Ctrl K）。没有构建步骤，不加载外部脚本、字体、图片或音频。
- **导出**：每天一份文本导出（JSONL + Markdown），不靠本服务也能读；`export.py --verify` 用导出文件临时重建一个库来逐条比对，比完即删。它不是恢复用的，恢复请用数据库备份。

## 要求

- Python 3.12（锁定的依赖版本在 3.12 上测试）。它的 `sqlite3` 模块须支持加载扩展（sqlite-vec 需要）；有些 macOS 上的 Python 不支持，可改用 Homebrew 的。检查方法，没有报错就可以：

  ```
  python -c "import sqlite3; sqlite3.connect(':memory:').enable_load_extension(True)"
  ```
- 约 135 MB 的模型文件，首次下载需要能访问 huggingface.co（或在 `.env` 里用 `HF_ENDPOINT` 指定镜像）；之后离线运行，CPU 就够。模型不在本仓库里，2026-11-29 模型页标注为 Apache-2.0，许可以它的[模型页](https://huggingface.co/onnx-community/paraphrase-multilingual-MiniLM-L12-v2-ONNX)为准，使用或再分发前请自己核对。
- 工作台需要较新的浏览器；记忆星图和五维书架用 WebGL2，没有时退回简化画面。
- 只用服务和工作台不需要任何客户端；要让助手用上，需要上面五个客户端之一，或别的支持 HTTP MCP 的客户端。

## 安装

### 最简单：下载安装包，一键安装

1. 在 [Releases](https://github.com/Eric-KY-Zhang/suguang/releases/latest) 下载 `suguang-<版本>.zip`，解压到一个不会再挪动的文件夹（路径最好不带空格和特殊字符）。
2. 先装好 [Python 3.12](https://www.python.org/downloads/)（Windows 安装时勾选 “Add python.exe to PATH”）。
3. 在解压出的文件夹里运行安装脚本，它会建虚拟环境、装依赖、下载并校验模型、启动服务，最后打开工作台。再运行一次是安全的，做过的步骤会跳过。

   ```powershell
   # Windows：在文件夹里右键“在终端中打开”，然后
   powershell -ExecutionPolicy Bypass -File install.ps1
   ```

   ```bash
   # macOS / Linux
   bash install.sh
   ```

装好以后看下面的[连接客户端](#连接客户端)，让 AI 助手用上它。

### 手动安装

先取得代码（或下载 ZIP 解压）。放在不会再挪动的位置，钩子里写的是绝对路径；路径最好不带空格和特殊字符。

```
git clone https://github.com/Eric-KY-Zhang/suguang.git suguang
cd suguang
```

Windows（PowerShell）。第二行只对这个窗口放开脚本执行；不放开的话 `Activate.ps1` 会被默认的执行策略拦下，后面的 `python` 就不是虚拟环境里的：

```powershell
py -3.12 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.lock.txt
python scripts/download_model.py
python scripts/service.py start
```

macOS / Linux：

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.lock.txt
python scripts/download_model.py
python scripts/service.py start
```

然后打开 <http://127.0.0.1:8765>。以下命令都假定虚拟环境已激活。

```
python scripts/service.py start      # 后台启动，等到能应答为止
python scripts/service.py status     # 进程、地址、数据库和健康状况
python scripts/service.py stop       # 停止，并把 WAL 并回主库
python scripts/service.py run        # 前台运行，Ctrl+C 停止
```

Windows 上另有 `scripts\start.ps1`、`stop.ps1`、`status.ps1`，`scripts\autostart.ps1` 设为登录自启（`-Disable` 取消）。没有放开执行策略的窗口这样运行：`powershell -ExecutionPolicy Bypass -File scripts\autostart.ps1`。日志在 `logs/server.*.log`。

### 安装之后

两个开关，代码里的默认值如下，随时可改：

| 开关 | 默认 | 另一个值 | 作用 |
|---|---|---|---|
| 审核模式 `review-mode` | `user` | `auto` | `user`：事实类的合并、改写和冲突留给你在工作台决定；`auto`：全部由助手按规则处理，每一步可退回 |
| 主动召回 `recall-mode` | `off` | `on` | 递相关记忆的线索（目前只有 Claude Code） |

```powershell
# PowerShell
Invoke-RestMethod http://127.0.0.1:8765/api/workbench/review-mode -Method Post -ContentType application/json -Body '{"mode":"auto"}'
Invoke-RestMethod http://127.0.0.1:8765/api/workbench/recall-mode -Method Post -ContentType application/json -Body '{"mode":"on"}'
```

```bash
# bash / zsh
curl -X POST http://127.0.0.1:8765/api/workbench/review-mode -H 'Content-Type: application/json' -d '{"mode":"auto"}'
curl -X POST http://127.0.0.1:8765/api/workbench/recall-mode -H 'Content-Type: application/json' -d '{"mode":"on"}'
```

主题表默认 11 个（专题研究、客户与市场、财务与预算、团队与组织、协作工具、电脑与软件、记忆系统、职业与发展、协作偏好、个人档案、家庭与生活）。在工作台“记忆健康 → 分类与主题”里改成自己的；“协作偏好”锁定，因为会话开始只带它。

## 连接客户端

下面三个脚本会改你主目录里的客户端配置，所以默认只预演：先看输出，再加 `--apply`。它们只管这台电脑上已经装了的客户端（或用 `--client` 点名的）；写入前备份到 `config-backups/`，遇到冲突就停下，不覆盖别的设置。`--apply` 之前先关掉客户端。

```
# 1. MCP 接入
python scripts/configure_clients.py
python scripts/configure_clients.py --apply

# 2. 回合检查钩子
python scripts/configure_turn_review.py
python scripts/configure_turn_review.py --apply

# 3. 把共享规则写进客户端的全局规则文件；写入时必须点名客户端
python scripts/sync_lifecycle_rules.py
python scripts/sync_lifecycle_rules.py --apply --client claude-code --client codex
```

只配一个客户端：`configure_clients.py --apply --client claude-code`（第二步同样）。`--check` 只检查，有待改动时退出码为 1。

| 客户端 | `--client` | MCP 配置 | 规则文件 | 钩子 |
|---|---|---|---|---|
| Claude Code | `claude-code` | `~/.claude.json` | `~/.claude/CLAUDE.md` | `~/.claude/settings.json` |
| Codex | `codex` | `~/.codex/config.toml` | `~/.codex/AGENTS.md` | `~/.codex/hooks.json` |
| Antigravity | `antigravity` | `~/.gemini/config/mcp_config.json` | `~/.gemini/GEMINI.md` | `~/.gemini/config/hooks.json` |
| Grok Build | `grok-build` | `~/.grok/config.toml` | `~/.grok/AGENTS.md` | `~/.grok/hooks/agent-memory-turn-review.json` |
| DeepSeek Harness | `deepseek-harness` | `~/.dsh/profiles/*/cordis.patch.yml` | `~/.dsh/AGENTS.md` | 同一个 profile，另在 `client-configs/` 生成一个文件 |

- 改配置只证明配置写入了；重开会话（或重载 MCP）后，客户端才会用新工具和新规则。
- 别的客户端：把 HTTP MCP 地址设为 `http://127.0.0.1:8765/mcp`，服务名 `agent_memory`。只支持 stdio 的客户端，用 `python scripts/configure_clients.py --print-stdio <客户端标识>` 打印一段经 `mcp_bridge.py` 转接的配置。
  - 写入和使用回报只认已知的标识：上表五个，加上 `.env` 里 `AGENT_MEMORY_EXTRA_CLIENTS` 列出的（例如 `AGENT_MEMORY_EXTRA_CLIENTS=cursor,my-cli`，改完重启服务）。不在其中的标识能检索，写入会被拒绝（422）。
  - 这些客户端没有钩子，共享规则（`SHARED_MEMORY_POLICY.md` 的内容）要自己放进它的规则文件。
- 不要设置固定的 `X-Agent-ID` 请求头：`/mcp` 会把它当作没写的 `agent_id`，检索就按作者筛选了。
- 共享规则要求助手只用这一份记忆。各客户端自带的自动记忆，建议在它自己的设置里关掉，否则会有两份。

规则原文是 [SHARED_MEMORY_POLICY.md](SHARED_MEMORY_POLICY.md)。改了之后重新同步。

## 配置

把 `.env.example` 复制为 `.env` 再改，或设同名环境变量（环境变量优先）。改完重启服务。改了端口要同步更新客户端：`configure_clients.py` 不会覆盖旧地址，先从客户端配置里删掉旧的 `agent_memory` 一项再运行；规则也要重新同步。

| 变量 | 默认 | 说明 |
|---|---|---|
| `AGENT_MEMORY_PORT` | `8765` | 端口。监听地址固定为 `127.0.0.1`，不能改 |
| `AGENT_MEMORY_DB` | `data/memory.sqlite3` | 数据库文件；相对路径从项目文件夹算起 |
| `AGENT_MEMORY_BACKUPS_DIR` | `backups` | 备份文件夹 |
| `AGENT_MEMORY_MODELS` | `models` | 向量模型文件夹 |
| `AGENT_MEMORY_UTC_OFFSET` | 空 | 固定时区，如 `+08:00` 或 `UTC`；空着用电脑自己的时区。每日任务、服务端的日期和自然周按它算；工作台里的日期和时间按浏览器的时区显示，两边不一致时，零点前后会差一天 |
| `AGENT_MEMORY_EXTRA_CLIENTS` | 空 | 另外允许写入的客户端标识，小写字母、数字和连字符，逗号分隔 |
| `AGENT_MEMORY_BACKUPS` | `on` | `off`：不做每日数据库备份 |
| `HF_ENDPOINT` | `https://huggingface.co` | 下载模型用的镜像，校验和照样核对 |
| `MCP_MEMORY_ONNX_PROVIDERS` | 空 | 指定 ONNX Runtime 的 provider；空着时有加速器就用，否则用 CPU |
| `MCP_MEMORY_SQLITE_PRAGMAS` | 空 | 覆盖 SQLite 连接参数，如 `busy_timeout=10000` |

## 数据、备份与恢复

- 全部记忆在 `data/memory.sqlite3`（WAL 模式，旁边会有 `-wal`、`-shm`）。
- **自动备份**：每天 08:30（错过就在之后第一次启动时）备份到 `backups/memory-*.sqlite3`，保留 30 天且至少 5 份。手动：`python scripts/backup.py`；`--dry-run` 预览轮转，`--mirror <路径>` 另存一份。默认备份和数据库在同一块硬盘上，异地副本要自己留。
- **文本导出**：每天一份到 `backups/text/<时间>/`，保留 30 份：`memories.jsonl`、`events.jsonl`、`subjects.json`、按分类分组的 `memories.md`、`manifest.json`。手动：`python scripts/export.py`（`--versions` 带历史版本，`--verify` 用导出重建并比对，`--db <副本>` 导出副本）。
- **恢复**：停服，把当前数据库及 `-wal`、`-shm` 移到别处保留，把备份复制成 `data/memory.sqlite3`，再启动。
- **向量可重建**：`python scripts/reembed.py --check` 核对，去掉 `--check` 重建。
- **90 天过期**：默认关闭，只能由你打开：Windows 用 `scripts\expiry.ps1 -Enable`，其他系统用 `curl -X POST http://127.0.0.1:8765/api/workbench/expiry -H 'Content-Type: application/json' -d '{"enabled":true}'`（`false` 关闭）。前提是近 30 天活跃的客户端都回报过实际使用。
- **卸载**：停服、取消自启；从客户端配置里删掉 `agent_memory` 一项、钩子条目和规则文件里 `<!-- suguang-memory-policy:start -->` 到 `<!-- suguang-memory-policy:end -->` 的内容（改动前的文件在 `config-backups/`）。**数据、备份和文本导出默认都在项目文件夹里**，删之前先把要留的拷到外面：`python scripts/backup.py --mirror <项目外的文件夹>`（数据库，能恢复），需要时再 `python scripts/export.py --out <项目外的文件夹>`（能直接读的文本，不能用来恢复）。最后删除项目文件夹。
- **彻底清除一条**：在工作台永久删除，会清掉正文和版本；但已有的数据库备份（30 天，至少 5 份）和文本导出（30 份）里还有它，要立刻清除须自己删那些文件。

## 升级与搬家

升级：

```
python scripts/backup.py
python scripts/service.py stop
git pull
python -m pip install -r requirements.lock.txt
python scripts/download_model.py --check     # 报错就去掉 --check 重新下载
python scripts/service.py start
python scripts/configure_turn_review.py      # 预演；有待改动再加 --apply
python scripts/sync_lifecycle_rules.py       # 预演；同上，要加 --client
```

搬到别的文件夹：钩子、stdio 配置和登录自启里写的是旧的绝对路径，`configure_turn_review.py` 遇到另一处安装的钩子会停下。所以先停服、取消自启、删掉各客户端里的钩子条目（和用到的 stdio 条目），再移动文件夹，删掉并重建 `.venv`，然后重跑 `configure_turn_review.py --apply`。HTTP 接入只写端口，不受影响。

只想停用某个客户端的钩子：从它的钩子文件里删掉命令含 `turn_review_hook.py` 的条目。

## 测试

```
python scripts/run_tests.py
```

每个 `scripts/test_*.py` 单独一个进程，全部用临时数据库，不碰你的数据；需要先下载模型。`scripts/verify.py` 是对运行中服务的协议验收，会写入再删除几条测试记录，只在需要时用（先 `verify.py`，重启服务，再 `verify.py --cleanup`）。检索评测要自己写用例，见 [RETRIEVAL.md](RETRIEVAL.md)。

## 隐私与安全

- 服务只监听 `127.0.0.1`，**没有登录**：同一台电脑上的任何程序都能读写全部记忆。只接受发给 `127.0.0.1` 或 `localhost` 的请求，别的网站的页面发来的会被拒绝（403）。不要用反向代理、内网穿透或端口转发暴露它。
- 记忆、向量、日志、备份都在本机，明文存放；服务运行时不访问外网。模型只在安装时下载，并校验 SHA-256。
- 钩子在本机读你的消息（Claude Code 还读会话记录）判断要不要检查，把会话编号和信号标签发给本机服务；Claude Code 另外把你的消息（最多 2,000 字）、工具失败时的工具名和报错开头发给本机服务，用于主动召回。不发往任何外部主机。
- 永久删除一条记忆后，已有的备份和文本导出里仍有它，直到轮转掉。
- 检索日志里的查询原文（最多 500 字）保留 180 天后置空。
- 带给云端助手的记忆会进入那次对话，厂商看得到。不要把密码、密钥存成记忆。

完整的威胁模型和漏洞报告方式见 [SECURITY.md](SECURITY.md)。

## 局限

- 工作台界面、服务的中文提示和默认主题只有中文；共享规则是英文，夹着中文主题名。
- 在 Windows 上开发和使用；macOS、Linux 的启动方式已写好，没有在真机上试过。五个客户端也只在 Windows 上接过。
- 写入只认内置的五个客户端标识和 `AGENT_MEMORY_EXTRA_CLIENTS` 里列出的；后者没有钩子和自动配置。
- 自动踩坑信号和主动召回只支持 Claude Code；Grok Build 的事件不支持注入，拿不到会话开始的偏好和线索。
- 单人、单机使用，没有账户和权限；标签只用于组织，不是权限边界。
- 准入只校验结构，内容是否属实、是否真的是用户说的，由写入的助手判断。使用次数靠客户端自报，会偏低。
- 检索用的是 384 维的多语言小模型，意思相近但用词完全不同的内容可能搜不到。

## 文档

| 文件 | 内容 |
|---|---|
| [architecture.html](architecture.html) | 架构图解，通俗版与技术版 |
| [LIFECYCLE.md](LIFECYCLE.md) | 写入、分类、审核、时效、来源级别、整理、接口 |
| [RETRIEVAL.md](RETRIEVAL.md) | 检索、目录、项目别名、评测、向量 |
| [SHARED_MEMORY_POLICY.md](SHARED_MEMORY_POLICY.md) | 同步到各客户端的共享规则 |
| [CONTRIBUTING.md](CONTRIBUTING.md) · [SECURITY.md](SECURITY.md) · [CHANGELOG.md](CHANGELOG.md) | 参与、安全、版本 |

## 许可

[Apache License 2.0](LICENSE)。项目最早运行在 mcp-memory-service（Copyright 2024 Heinrich Krupp，Apache-2.0）上，沿用了它的部分工具定义、表结构和回答文案，清单见 [NOTICE](NOTICE)；工作台用到的第三方片段（MIT、ISC 等）也列在那里。
