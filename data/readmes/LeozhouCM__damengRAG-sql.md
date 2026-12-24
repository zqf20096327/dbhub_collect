# 达梦慢 SQL 优化报告系统

> 本文件是什么：项目唯一的总说明，面向人阅读。写清当前范围、依据、目录、运行命令、清洗/切块/标签规则、1B 检索与评测结果、已知限制。代码细节看 `src/knowledge/ingest.py` 和 `src/knowledge/retrieval.py` 的文件头；历史实验记录在 `docs/experiments/`，变更记录在 `CHANGELOG.md`。

武汉达梦 4-1 毕业设计项目。系统只生成“慢 SQL 优化报告草稿”：不连接生产库、不执行 SQL、不自动创建索引或修改参数、不替代人工判断；证据不足时必须降级为“资料不足/需人工确认”。

当前完成的是 **1A（31 个来源的清洗、标题化、父子块切分、角色/内容类型标注、标签与校验，2026-12-23 重切后 1,807 子块 / 514 父块）** 和 **1B（bge-base-zh-v1.5 + Chroma + BM25/RRF 检索、100 题评测集重锚、单标签 v1 对照、多标签 v2 实验、v2.1.2 多视图动态权重候选（无消融））**。索引目录按约定不进 Git；质量通过线尚未确定，所有指标只作为基线/候选数据。报告正文生成尚未开始。

## 1. 依据

| 内容 | 依据 |
| --- | --- |
| 配置 `settings.yaml` + 不提交 `.env` | 实践计划书 §3(四) |
| 四类主题 | 实践计划书 §4(一) |
| 清洗、标题化、代码块/表格处理 | 实践计划书 §4(二) |
| 构建流程、统计项 | 实践计划书 §4(五) |
| 20 块人工抽看、变更记录 | 实践计划书 §4(六) |
| 小块检索 + 父块补上下文；检索块 128 token；重叠 0 最好 | DM-RAG 论文 §V（ICDE 2026） |
| `chunk_target_chars=200`、`chunk_max_chars=300`、`chunk_overlap_chars=0` | 论文 128 token 的中文工程换算：按 1 token≈1.5 汉字取 200 字，上限 300 字；字符数不是论文原话 |
| 角色（问题/原因/办法/验证/概念/步骤/参考/总结） | 本项目报告拼接约定：报告按“问题 → 证据 → 原因 → 办法 → 验证”组织，角色用于检索和查漏 |
| 父子块（`root_id` / `parent_id` / `chunk_index`）与 1,500 字父块上限 | DM-RAG 论文 §V 的层次切块与父块展开；`parent_max_chars=1500` 为本项目工程限长 |
| 多角色标签 `role_tags`（v2） | 本项目为“单标签 vs 多标签”对照实验设计的规则标签：主角色仍为 `section_role`，`role_tags` 由 `config/tags.yaml` 的 `chunk_role_rules` 按内容/标题正则追加；不是论文原方法 |
| v2.1.2 多视图动态权重检索 | 本项目候选实现（版本名 v2.1.2；脚本标识沿用 v2.1）：查询只读 `question / sql_text / plan_text`，逐视图 dense+BM25 名次 RRF（k=60），跨视图按当前查询分数分布的 QPP 可靠性动态加权；角色线索等权计数后名次融合；root 按强匹配优先逐级字典序选择。**不使用任何离线消融固定权重**；RRF k=60 来自 RRF 原论文默认，QPP top-10 为固定工程默认（见 `docs/experiments/2026-12-24-v21动态权重无消融.md`），不改题/gold/索引 |
| `sentence-transformers`、`chromadb` 等检索依赖 | 实践计划书 表41 |
| `BAAI/bge-base-zh-v1.5`（不用 small） | 用户 2026-11-26 明确要求：small 太小，选 bge-base 或 Qwen embedding；本项目取 bge-base，768 维、512 token，查询指令按模型卡 |
| BM25 + 向量 + RRF、父块展开 | DM-RAG 论文 §V；RRF `k=60` 为论文/RRF 原论文常用值 |
| 100 题评测集与重锚副本 | 本项目自建；题目来自 1A 语料实际章节，不是论文的 1,324 QA；重锚只改 `gold_parents` / `gold_section_paths`，规则见 `scripts/reanchor_eval_questions.py` |
| 检索指标与单/多角色对照口径 | 本项目自建；计算见 `scripts/eval_retrieval.py`，结果解释见 `docs/experiments/` 相应报告 |
| 原始资料、索引目录不进 Git | 实践计划书 表41/§4；项目理解 表12 |

变更说明：实践计划书原定“200–400 块、单块 800 字、重叠 80”。1A v1 按该规则产出 296 块，但单块平均 859 字、最长 15,876 字；组会决定按 DM-RAG 论文改为“小块检索 + 父块补上下文”。随后经历 1A v2（27 来源 / 1,502 块 / 240 父块）、知识库扩容（31 来源 / 1,985 块 / 312 父块）和 2026-12-23 切块、父块、角色与标签规则修复后重切（31 来源 / **1,807 块 / 514 父块**）。完整过程见 `CHANGELOG.md` 与 `docs/experiments/2026-12-23-知识库扩容与切块复核.md`。

## 2. 目录

```text
config/
  settings.yaml          1A 路径/切块参数 + 1B 模型/召回/角色/父块参数
  tags.yaml              四类主题、操作符、参数、SQL 特征、角色、内容类型、chunk_role_rules
src/knowledge/
  config.py              配置读取、路径解析、Chroma 相对 ASCII 路径校验
  ingest.py              清洗、标题化、切块、父子块、角色、role_tags、标签、统计
  retrieval.py           dense/BM25/RRF 召回、角色候选、选 root、选块、补角色、父块展开、证据（v1 对照）
  retrieval_v21.py       v2.1 多视图查询、QPP 动态视图权重、RRF 软角色排序、强匹配优先 root、评测/CLI 候选入口
scripts/
  build_chunks.py        来源登记；清洗 + 切块 + 打标签（已包含 role_tags）
  backfill_role_tags.py  不重切，只给现有 chunks 补 role_tags 并校验其他字段不变
  check_chunks.py        校验 chunks/stats，生成 20 子块 + 10 父块人工抽看清单
  build_index.py         1B 建索引：Chroma 向量 + BM25 token + index_meta.json
  search.py              1B 单条查询 CLI（默认 v1 single；--version v2.1 支持 --sql/--plan）
  eval_retrieval.py      1B 评测（支持 --retrieval-version v1|v2.1、--role-mode single|multi、100 题、重锚题）
  reanchor_eval_questions.py  只重锚 100 题副本的 gold_parents/gold_section_paths
  validate_eval_questions.py  100 题评测集结构/来源一致性校验
tests/
  test_ingest.py         切块/父块/角色/role_tags/标签/元数据单元测试
  test_retrieval.py      single/multi 角色口径、角色推断、RRF、选案例、父块、证据
  test_retrieval_v21.py  v2.1 输入白名单、多视图、QPP 动态权重、等权角色线索、强匹配优先 root、名额/去重
README.md                本文件（唯一根 README）
CHANGELOG.md             按日期记录数据/规则变更与验证结果
docs/experiments/
  2026-12-23-知识库扩容与切块复核.md       扩容、20 块抽检与重切修复记录
  2026-12-23-100题评测集验收.md             100 题结构、来源一致性与验收记录
  2026-12-23-100题检索评测.md               100 题重锚、单标签 v1 基线与历史 20 题归档说明
  2026-12-23-角色单标签与多标签对照.md      v1 single vs v2 multi 对照实验
  2026-12-23-v21多视图混合检索初版.md       v2.1 初版历史记录（消融权重已删除，已被取代）
  2026-12-24-v21动态权重无消融.md          版本名 v2.1.2：删除消融权重后的动态权重算法、评测与边界
data/
  raw/dm_cases/          26 篇案例原始 Markdown（不进 Git）
  raw/dm_docs/           5 篇手册/社区文档原始 Markdown（不进 Git）
  registry/sources.json  31 条来源登记（可进 Git；原始文档不进）
  interim/cleaned/       清洗后的 Markdown（不进 Git）
  processed/             chunks.jsonl、stats.json、spot_check_20.md（不进 Git）
  index/                 Chroma、BM25 token、index_meta.json（不进 Git）
  eval/
    questions_100.jsonl             正式 100 题（原始建题版本，未改写）
    questions_100_reanchored.jsonl  重锚后的实验副本（只改 gold_parents/gold_section_paths）
    reanchor_100_summary.json       重锚统计
    runs/2026-11-26-20题基线/       第一次 20 题基线归档（questions/eval_metrics/eval_report）
    runs/2026-12-23-角色对照-v1-single/  v1 单标签评测结果
    runs/2026-12-23-角色对照-v2-multi/   v2 多标签评测结果
    runs/2026-12-23-v21-初版/        v2.1 初版（消融权重，已被取代）历史评测结果
    runs/2026-12-24-v21-动态权重/    v2.1.2 无消融动态权重评测结果（运行时标识 v2.1）
    _work/                          建题过程草稿与校验脚本（不进正式口径）
  logs/                  构建告警、来源登记报告、索引构建日志（不进 Git）
```

`data/_backup_before_role_experiment/`、`data/_backup_before_task1/`、`data/_backup_reports_20261223/` 是实验和文档整理前的本地备份，不属于按约定进入 Git 的正式产物。

## 3. 环境与运行

实际验证环境：Windows + Python 3.12.3（实践计划书要求 Python 3.11+）。本机使用 `./.venv/Scripts/python.exe`，系统 `python` 是 WindowsApps alias，会直接退出（exit code 49），不要使用。

```bash
# 创建虚拟环境并安装（依赖版本见 requirements.txt）
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt

# 把 26 篇案例放到 data/raw/dm_cases/，把 5 篇手册/社区文档放到 data/raw/dm_docs/
# 所有脚本必须从项目根目录运行（Chroma 的相对 ASCII 路径检查要求）
```

1A 构建与校验：

```bash
# 1. 扫描两个目录，登记来源、版本、H1 类型
python scripts/build_chunks.py --register-only

# 2. 清洗、切块、打标签（已包含 role_tags；会重写 data/processed/chunks.jsonl、stats.json）
python scripts/build_chunks.py

# 3. 校验并生成 20 子块 + 10 父块人工抽看清单
python scripts/check_chunks.py

# 4. 单元测试（必须指定 tests 目录，避免收集到本地备份目录）
python -m pytest -q tests
```

不重新切块、只给现有 chunks 补 `role_tags`（本次对照实验的实际数据准备命令）：

```bash
python scripts/backfill_role_tags.py \
  --verify-against data/_backup_before_role_experiment/data_processed/chunks.jsonl
```

1B 索引、查询与评测：

```bash
# 5. 建索引（首次或 chunks/tags/模型变化后必须加 --force；离线时带离线环境变量）
python scripts/build_index.py --force
# 离线（本机已有 bge 缓存）：
# HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 python scripts/build_index.py --force

# 6. 单条查询（人工看角色、父块上下文、证据；默认走 v1 single 角色口径）
python scripts/search.py --query "这条 SQL 为什么没走索引，应该怎么优化？" --show-context
# v2.1 候选查询（可同时传入 SQL/执行计划视图）：
python scripts/search.py --version v2.1 --query "..." --sql "select ..." --plan "..." --show-context

# 7. 100 题单标签 v1 基线（离线时需要 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1）
HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 python scripts/eval_retrieval.py --role-mode single \
  --questions data/eval/questions_100_reanchored.jsonl \
  --output-dir data/eval/runs/2026-12-23-角色对照-v1-single

# 8. 100 题多标签 v2 对照
HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 python scripts/eval_retrieval.py --role-mode multi \
  --questions data/eval/questions_100_reanchored.jsonl \
  --output-dir data/eval/runs/2026-12-23-角色对照-v2-multi

# 9. 100 题 v2.1.2 动态权重候选（多视图 question_sql_plan；无离线消融权重；脚本标识沿用 v2.1）
HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 python scripts/eval_retrieval.py \
  --retrieval-version v2.1 --query-mode question_sql_plan \
  --questions data/eval/questions_100_reanchored.jsonl \
  --output-dir data/eval/runs/2026-12-24-v21-动态权重
```

说明：

- `scripts/search.py` 默认仍调用 v1 `search()`（single 角色口径），没有 `--role-mode` 参数；`multi` 通过 `eval_retrieval.py --role-mode multi` 或 Python API `search(..., role_mode="multi")` 使用。`--version v2.1` 走 `search_v21()`，读 `settings.yaml` 的 `retrieval_v21` 段。
- v2.1.2 当前评测输出目录 `data/eval/runs/2026-12-24-v21-动态权重/`（运行时 `retrieval_version` 记录为 v2.1）；本次是现有 100 题上的同集探索性结果，未达全部 ≥85% 目标，差距与“为什么比消融初版低”见 `docs/experiments/2026-12-24-v21动态权重无消融.md`。初版 `data/eval/runs/2026-12-23-v21-初版/` 保留为历史对照，其消融权重已从代码和配置删除。
- 如果 chunks 发生重切，先跑 `scripts/reanchor_eval_questions.py` 生成重锚副本，再评测；正式 `data/eval/questions_100.jsonl` 不被重锚脚本修改。
- **1B 脚本必须从项目根目录运行**：Chroma 1.5.9 在 Windows 下用含中文的绝对路径建库/加载会失败（新进程重开报 `Error loading hnsw index`）；代码把 `data/index/chroma` 转成相对当前目录的 ASCII 路径，不满足时直接报错。
- `requirements.txt` 固定 `PyYAML==6.0.3`、`pytest==9.2.0`、`sentence-transformers==6.3.0`、`chromadb==1.5.9`、`jieba==0.42.1`、`rank-bm25==0.2.2`；`torch` 由 sentence-transformers 传递安装，本机为 2.15.0+cpu。

## 4. 清洗与切块规则

### 4.1 H1 分类

登记时把 H1 下的正文分为四类，避免把推广链接或代码误当摘要：

- `none`：H1 后直接是 H2。
- `boilerplate`：只有 `ps：`、公众号、推荐文章链接等推广内容；清洗时删除。
- `abstract`：真正的摘要/概述；即使不足 80 字也保留独立块。
- `content`：H1 下含代码或表格；按普通正文章节切块。

### 4.2 清洗与标题化

- 删除 H1 与第一个 H2 之间的推广正文、水平分割线。
- 把 4 空格缩进代码转换为三个反引号围栏；同一段缩进代码按内容拆成 `sql` 与 `text`（执行计划）。
- 代码中的 `--` 注释保留；注释不作为切块边界。
- 纯编号标题 `## 01` 若下一行是粗体标签（如 `**原始SQL**`），改成 `## 01 原始SQL`；无法自动补标题的写入告警，不猜测。
- 纯编号且没有正文的分组标题只作分组标记，不进入 `section_path`，由子标题承担语义。
- 清洗结果写入 `data/interim/cleaned/`，便于复核；`chunks.jsonl` 不手工编辑。

### 4.3 父子块

- **父块 = 文章里的一个标题节**，不单独切、不单独入库。父块编号 `parent_id = <source_id>-pNNN`，同一父块内子块按 `chunk_index` 从 1 连续编号。
- **父块长度上限 1,500 字**（`parent_max_chars=1500`）：超过的标题节按子块顺序拆成多个父块并重编 `parent_id`，同一父块内 `chunk_index` 重排；单个子块本身超过 1,500 字时保留整块，标 `oversize_parent_chunk`。
- **子块 = 检索单位**：目标 200 字，单块不超过 300 字，生产参数不重叠。
- 检索命中子块后，用 `parent_id` 把同一节的子块按 `chunk_index` 拼回父块，作为上下文；父块不重复建索引。
- `section_role` 是节一级角色（同一父块内相同）；`role_tags` 是 2026-12-23 新增的 chunk 级多角色标签，只用于 `multi` 对照实验，不改变主角色。

### 4.4 子块切分（2026-12-23 修复后）

- 正文：超过 300 字才按句号/问号/分号等自然边界切，目标 200 字；切分不切小数、不切列表编号；不足 80 字的短引导句先攒着，贴到后面的代码或表格上，避免“构造数据”四个字单独成块。
- 代码：
  - 短代码与前面的说明同块；超过 300 字按完整 SQL 语句切分（不在 PL/SQL 内部加分号处硬切），每段重新加三个反引号围栏，标 `code_split`。
  - 单条 SQL/单行本身超过预算时保留整条/整行，标 `oversize_sql` / `oversize_line`，不把一条 SQL 从中间切断。
  - 代码不按注释切，避免把一句 SQL 从注释处切断；代码前文不重复、不截断（修复早期 `code_context_repeated` 问题）。
- 计划与表格：
  - 混合围栏中的 Markdown 计划表拆为表格单元并记 `plan_table`；ASCII/竖线表格超过 300 字按行拆，每块重复表头，标 `table_split`，引导句和表标题只放第一块；单行超长保留整行，标 `table_row_oversize`。
  - 无表头表格记 `table_without_header` 并进入告警，不猜测补表头。
- 短块合并：只在**同父块、同角色、同内容类型**内合并，合并后不超过 300 字，标 `merged_short`；合不了的保留，标 `short_chunk`，交给校验和人工抽看。
- H1 真摘要即使不足 80 字也保持独立，不参与合并。
- 常见质量标记：`code_split`、`text_split`、`table_split`、`stat_code`、`table_code`、`plan_table`、`short_chunk`、`merged_short`、`oversize_line`、`oversize_table`、`oversize_sql`、`oversize_parent_chunk`、`table_row_oversize`、`table_without_header`。

### 4.5 角色、内容类型与多角色标签

**主角色 `section_role`（单标签，节级）**：

- 按标题和 `section_path` 上下文匹配 `config/tags.yaml`（`section_roles` / `manual_section_roles`），先命中先算；支持父级 `section_path` 继承、操作方法标题归步骤、问号标题归问题等规则。
- 案例：问题 / 原因 / 办法 / 验证 / 概念 / 步骤 / 总结；标题看不出时记“未分类”。
- 手册：步骤 / 参考 / 总结；其余默认“概念”，不把手册的“优化”硬当成案例的“办法”。
- H1 是文档标题，统一记“概念”。
- `refine_chunk_role` 会按块内容/证据标记修正明显错标：如统计输出/ET 表/结果对比修正为验证，原因分析文字修正为原因；执行计划块在“验证”父节下保持验证。
- 内容类型判断“这一块包含什么”，顺序为：执行计划 → 统计输出 → SQL → 表格 → 命令 → 文字；确定 `plan_table` / `stat_code` / `table_code` 等标记后统一重判 `content_type`。
- 证据（执行计划/统计输出）用 `content_type` 表示，不占 `section_role` 角色名额；也不追加 `role_tags`。

**多角色标签 `role_tags`（v2，chunk 级）**：

- 第一位始终是主角色 `section_role`；随后按 `ROLE_ORDER` 依次检查 `config/tags.yaml` 的 `chunk_role_rules`：`title` 规则匹配 `chunk.title`，`content` 规则匹配 `chunk.text`（正则，`re.I`）。命中且尚未存在的角色追加，跳过“未分类”。
- `content_type` 为 `执行计划` 或 `统计输出` 的块直接只保留主角色，不追加角色。
- 一个块可以有多个角色，例如“概念+办法”“步骤+办法”“概念+原因”；这解决的是单标签下“一块既讲概念又给操作办法，但单角色只能进一个候选池”的问题。
- `single` 模式只读 `section_role`；`multi` 模式读 `section_role` 与 `role_tags` 的去重并集（主角色在前）。同一批 1,807 块、同一索引、同一 100 题、同一检索参数，唯一变量是角色候选口径。

当前标签分布（1,807 块）：

| 口径 | 数值 |
| --- | --- |
| 主角色 `section_role` | 概念 564、问题 332、办法 311、步骤 299、验证 265、总结 18、原因 11、参考 6、未分类 1 |
| `role_tags` 覆盖（多标签命中计数） | 概念 597、办法 525、问题 393、步骤 322、验证 321、原因 91、参考 36、总结 29、未分类 1 |
| 多角色块 | 393 / 1,807（21.7%）；平均每块 1.28 个角色 |
| 多角色块按主角色 | 概念 171/564、步骤 91/299、办法 49/311、问题 40/332、验证 22/265、总结 12/18、参考 5/6、原因 3/11 |
| 最常见组合（主角色+追加） | 概念+办法 67、步骤+办法 41、概念+原因 21、问题+办法 17、办法+验证 14、办法+原因 13、验证+问题 12、步骤+验证 11 |
| 证据块多角色数 | 0（执行计划/统计输出块不追加角色） |

### 4.6 元数据与标签

`chunks.jsonl` 每块固定字段：

`chunk_id`、`root_id`、`parent_id`、`chunk_index`、`source_type`、`source_name`、`source_url`、`section_path`、`title`、`section_role`、`role_tags`、`content_type`、`tags`、`version`、`text`。

`_flags`、`_oversize` 等以下划线开头的内部字段只参与 `stats.json` 的 `flagged_chunks`，不写入 `chunks.jsonl`。

标签规则、可复现，1A 不使用 LLM 打标签：

- 主题：执行计划 / 索引 / 统计信息 / SQL写法，允许多标签；没有命中时不虚构“其他”，进入 QC。
- 操作符：只从 `#` 开头的计划行抽取，多词操作符整体保留。
- 参数：精确匹配语料中实际出现的参数；表名、索引名不算。
- SQL 特征：`SELECT *`、前导模糊、函数包列、隐式转换、连接方式、子查询、分页、排序、绑定变量；只做显式文本/正则匹配；`分页` 仅匹配真实分页/取前 N 行语境，`ROWNUM` 造数不误标。
- 角色标签：主角色规则和 `chunk_role_rules` 都在 `config/tags.yaml`；新增词必须有语料出处，不做泛化猜测。
- 标签顺序：主题 → 操作符 → 参数 → SQL 特征，去重。

## 5. 当前 1A 结果（2026-12-23 重切后）

| 项目 | 数值 |
| --- | ---: |
| 来源 | 31（case 26、doc 5） |
| 子块 | **1,807**（case 1,066、doc 741） |
| 父块 | **514** |
| 平均每父块子块数 / 最多 | 3.52 / 10 |
| 子块平均字数 | 250.6 |
| 子块字数 p50 / p90 | 232 / 310 |
| 子块最短 / 最长 | 18 / 2,895 |
| 不足 80 字 | 63（其中 54 标 `short_chunk`，9 个 H1 摘要按规则保留） |
| 超过 300 字 | 205（保住完整 SQL/表格而不从中间切断的取舍；相关标记 `oversize_line` 94、`oversize_table` 110、`oversize_sql` 57、`oversize_parent_chunk` 6，标记可叠加） |
| 超 1,500 字父块 | 6（均为单个超长 SQL 子块独占父块，见下） |
| 重复文本 | 24 组、33 个多余块（原文重复，未删除） |
| 主题覆盖（多标签） | 执行计划 1,238、SQL写法 619、索引 263、统计信息 88 |
| 内容类型 | 执行计划 645、SQL 457、文字 384、表格 224、统计输出 97 |
| 质量标记块（`flagged_chunks` 条目） | 1,249（同一块可多标记；含 `code_split` 1,014、`table_split` 79、`text_split` 79 等） |
| 校验 | `scripts/check_chunks.py` 退出码 0、errors 0、warnings 1,752；`pytest -q tests` 69 passed |

6 个超过 1,500 字的父块（均是单个超长 SQL 子块独占父块，不硬切）：

| 父块 | 字数 | 对应子块 |
| --- | ---: | --- |
| `case-012-p001` | 2,001 | `case-012-c001` |
| `case-012-p006` | 2,113 | `case-012-c013` |
| `case-018-p002` | 2,042 | `case-018-c002` |
| `case-019-p002` | 2,886 | `case-019-c002` |
| `case-019-p008` | 2,895 | `case-019-c027` |
| `case-026-p004` | 2,569 | `case-026-c008` |

已知限制（不掩盖）：

1. **超长块仍是取舍**：205 个块超过 300 字，6 个父块超过 1,500 字；硬切会破坏 SQL/计划语义，1B 编码按 `max_seq_length=512` 可能截断超长块，`oversize_*` 标记保留供检查。
2. **主角色仍有 1 个未分类、原因等主角色偏少**：主角色是节标题级单标签，规则不能覆盖全部语义；v2 的 `role_tags` 是规则附加标签，不是人工标注，可能存在误追加，需结合对照结果判断。
3. **多角色标签只到规则级验证**：393 个多角色块没有逐块人工确认；证据块明确不追加角色。
4. **重复块未在 1A 删除**：删掉会丢失“问题”或“验证”语境；检索侧按 `chunk_id` 去重，原文重复保留在数据中。
5. **20 块人工复核未重做**：重切后 `data/processed/spot_check_20.md` 已按新块重新生成，但尚未按最严标准重新逐项勾选；复核结论以 `docs/experiments/2026-12-23-知识库扩容与切块复核.md` 中记录的旧轮与重切数据为准。

## 6. DM-RAG 公开语料的使用边界

论文和公开仓库的情况（2026-11-26 核对，后续不改）：

- 论文：DM-RAG: Enhancing User Support in Dameng Databases with Retrieval-Augmented Generation，ICDE 2026，DOI `10.1109/ICDE65706.2026.00304`。
- 公开语料仓库：`https://github.com/johnnyhuangcs/Dameng_Corpus`，当前约 380 个 `.md` 文件，覆盖 `common_question`、`quick_start`、`app-dev`、`sql_development_guide`、`operations_guide`、`product_manual`。
- 仓库 README 写明：数据集归武汉达梦数据库股份有限公司所有；任何使用、复制、修改需事先取得书面许可；联系 `huangqiang@dameng.com`。
- 仓库里**没有**论文所说的 1,324 条 QA 对，也没有评测 JSON；论文声称的 QA 对需要向作者申请。
- 语料是 DM8 文档；本项目的案例是 DM8，手册样章是 DM9，版本字段已分开记录，不能混用。

建议的使用方式（未执行，先不动仓库）：

1. 先发邮件申请书面许可，说明只用于毕业设计、非商业、不对外分发；没有许可不下载入库。
2. 获许可后只取与慢 SQL 相关的目录（`product_manual` 的 SQL 优化/系统管理员、`sql_development_guide`、`operations_guide` 的性能诊断部分），不整库拷贝。
3. 原始文件继续放 `data/raw/` 且不进 Git，不把语料再分发；来源登记保留仓库 URL 和版本。
4. 1,324 条 QA 对单独向作者申请；拿到后只作为评测集，不混入知识库，避免“考题进题库”。

## 7. 1B 检索与评测

### 7.1 检索流程（代码：`src/knowledge/retrieval.py`）

1. **加载索引**：`load_search_index()` 读取 `chunks.jsonl`（1,807 块，校验 `chunks_sha256`）、Chroma 集合 `dm_slow_sql_v2`（cosine）、BM25 token 与 `tags_sha256`，建立 `by_id` / `by_parent` / `by_root` 映射；父块不单独建索引。
2. **推断角色**：`infer_required_roles()` 只做问句里的显式词匹配，不做语义猜测；推断为空时退回全局子块检索。评测时同时跑“喂 gold 角色”和“问句推断角色”两种路径。
3. **子块召回**：`child_recall()` 做两路各取 `recall_depth=50`：dense（bge-base-zh-v1.5 向量余弦）与 BM25（jieba 精确模式 + `tags.yaml` 词表，`BM25Okapi(k1=1.5, b=0.75)`）；`rrf_fuse(k=60)` 在子块级融合。
4. **角色候选**：`role_candidates(..., role_mode)` 按角色从融合候选取前 `role_candidate_depth=10` 个父块，每个父块只留一个代表子块。`single` 只认 `section_role`；`multi` 认 `section_role` 与 `role_tags` 的并集。
5. **选案例**：`select_root()` 先比“覆盖了几个必需角色”，再比“各角色最佳候选 RRF 分数和”，最后按 `root_id` 排序保证确定性。
6. **按角色名额取块**：`select_role_chunks()` 只在选中的 root 内取；每角色每父块最多一个子块；名额问题 2 / 原因 3 / 办法 3 / 验证 2，概念/步骤等补充角色默认 2。
7. **缺角色补一次**：`backfill_missing_roles(..., role_mode)` 只在已选 root 内做一次局部召回，按角色口径找第一个可用块；补不到保留 `missing_roles`，不无限重试。
8. **父块展开**：`expand_parent()` 对每个选中子块取同父块前后各 `parent_window=2` 块；命中子块先无条件放入，再按距离放兄弟块；单角色与单父块各有 `1,500` 字上限（只约束补充兄弟块，极端情况下命中块本身可略超）。
9. **取证据**：`assemble_evidence()` 在选中 root 内按 `content_type` 找“执行计划/统计输出”，先已选父块、再同案例其他父块，两类轮转，最多 `evidence_quota=3` 条；证据不占角色名额。
10. **返回与兜底**：`search()` 返回 `selected`、`role_contexts`、`evidence`、`missing_roles`、`backfilled_roles`、候选前 3、`context_chars`、`elapsed_ms`、`role_mode` 等；无角色要求时走 `global_top_k=5` 的纯子块全局基线。`scripts/search.py` 与 `scripts/eval_retrieval.py` 共用这一入口。

### 7.2 100 题评测集与重锚

- 正式评测集：`data/eval/questions_100.jsonl`（100 题 = 90 有答案 + 10 资料不足；input_type question 40 / sql_only 30 / sql_plus_plan 30；topic 执行计划 30 / SQL写法 30 / 索引 27 / 统计信息 13；覆盖 31 个来源）。结构与来源一致性验收见 `docs/experiments/2026-12-23-100题评测集验收.md`。
- 重切后实验副本：`data/eval/questions_100_reanchored.jsonl`，只重写 `gold_parents` / `gold_section_paths`；共 69 题发生变化、21 题不变，旧父块引用 265 个全部解析，拆成多父块的引用 93 个，新父块引用 577 个，46 题 gold 父块扩展；冻结字段差异 0，`gold_evidence` 未改动 100 题，errors 0。
- `gold_evidence` 本次未重锚，检索指标不读取它；正式评测/生成前再按新块回填。
- 100 题中 q01–q20 为旧 20 题子集；因语料、切块、索引和锚点都已变化，不与 2026-11-26 的第一次 20 题基线直接比较（见 §7.9）。

### 7.3 指标口径

| 指标 | 计算口径 | 说明 |
| --- | --- | --- |
| `CaseHit@1` | 最终选中的 `root_id` 是否等于 gold root | 选对案例/手册；不区分章节 |
| `CaseHit@1（推断角色）` | 不喂 gold 角色，用问句规则推断角色后选 root | 检查角色推断误差是否带偏案例 |
| `RoleRecall@3`（macro / micro） | 每个 gold 角色看该角色候选 top3 父块是否命中 gold；macro 每题等权，micro 每个角色实例等权 | 只看角色候选，不看最终选块 |
| `RoleMRR@3` | 第一个 gold 父块在角色候选 top3 中的名次倒数，未命中记 0 | macro / micro |
| `RoleLabelCoverage` | gold 父块下存在可充当该角色的子块的角色实例比例 | single/multi 标签可达性 |
| `Conditional RoleRecall@3` | 只在标签可达角色实例中统计 top3 命中率 | 分离标签不可达与排序失败 |
| `RoleCoverage` | 最终每个必需角色是否都有选中块（不看是否 gold） | 100% 只说明不空栏 |
| `RoleGoldCoverage` | 最终选块落在 gold 父块的角色比例 | 更接近报告实际用料 |
| `EvidenceCoverage` | 要求的 `required_content_types` 出现在最终返回上下文（角色上下文 + 证据）中的比例 | 100 题口径按 `gold_evidence` 中的内容类型（可为 SQL/文字等）；历史 20 题基线按当时的证据列表口径，不能直接混比 |
| `MissingRoleCount` | 最终仍缺的角色数，均值/最大 | 缺角色只补一次后的结果 |
| `ContextChars` | 角色上下文 + 证据按 `chunk_id` 去重后的字符数 | 报告草稿读多少原文 |
| `SelectedChunkCount` | 最终选中子块数（所有角色之和） | 受角色名额约束 |
| `Global Recall@5` | 纯子块全局 top5 中是否出现任意 gold 父块 | 不用角色的基线 |
| 角色推断 exact / coverage / Jaccard | 推断角色集合与 gold 集合比较 | 问句规则覆盖情况 |
| `latency_ms` | `search()` 内部单题耗时，均值 / P50 / P90 | 本机 CPU、单次运行，非正式性能基准 |

### 7.4 当前索引（2026-12-23 重建）

- 数据：31 个来源、1,807 个子块、514 个父块；Chroma 集合 `dm_slow_sql_v2`（cosine）1,807 条向量，BM25 1,807 篇；模型 `BAAI/bge-base-zh-v1.5`（768 维、最大 512 token）。
- 索引元数据 `data/index/index_meta.json`：`built_at=2026-12-23T10:12:42.111597+00:00`，`chunks_sha256=6ab3764bff22e65458693f0ab36485527baa2d67a924218c769fe535559211fa`，`tags_sha256=5dc8283c33f931886ce32c061f966664c94d750b831e5ceaaaadbf1013a21e4f`，`elapsed_sec=899.877`（离线缓存模型重建，日志 `data/logs/build_index_role_experiment.log`），索引约 19.98 MB。
- 标签统计：主角色 概念 564、问题 332、办法 311、步骤 299、验证 265、总结 18、原因 11、参考 6、未分类 1；`role_tags` 覆盖 概念 597、办法 525、问题 393、步骤 322、验证 321、原因 91、参考 36、总结 29、未分类 1；多角色块 393（21.7%），平均每块角色数 1.28。
- 内容类型：执行计划 645、SQL 457、文字 384、表格 224、统计输出 97。

### 7.5 100 题 v1 单标签评测（90 道有答案题）

- 详细口径、预检、拆分与失败解释见 `docs/experiments/2026-12-23-100题检索评测.md`；逐题表见 `data/eval/runs/2026-12-23-角色对照-v1-single/eval_report.md`。
- 核心结果（`role_mode=single`，只读 `section_role`）：CaseHit@1 61.1%（55/90）；CaseHit@1（推断角色）43.3%；RoleRecall@3 macro 38.1% / micro 34.0%（83/244）；RoleMRR@3 macro 34.1% / micro 29.8%；RoleLabelCoverage 60.2%（147/244）；Conditional RoleRecall@3 56.5%；RoleCoverage 80.9%；RoleGoldCoverage 38.8%；EvidenceCoverage 93.2%（77/90 题全覆盖）；MissingRoleCount 均值 0.60 / 最大 2（47 题共 54 个缺失实例）；ContextChars 均值 2018.9 / 最大 3735；选中子块均值 3.22；Global Recall@5 76.7%；角色推断 exact 33.3% / coverage 36.7% / Jaccard 61.7%；单题耗时均值 384.5 ms。
- 预检：errors 0；single 标签可达 147/244，multi 标签可达 198/244；角色漂移 warning 63 题；q01 两次检索确定性通过。评测脚本对 `required_content_types` 的修正是按 6 种内容类型校验，并按最终返回上下文计算内容类型覆盖（不改题、不改块、不改索引；`pytest` 69 passed）。

### 7.6 100 题 v2 多标签对照与对比结论

- 唯一变量为角色候选机制：v1 `role_mode=single` 只读 `section_role`；v2 `role_mode=multi` 读 `section_role + role_tags`。同一批 1,807 块、同一索引、同一重锚 100 题、同一检索参数；完整分析见 `docs/experiments/2026-12-23-角色单标签与多标签对照.md`。
- 总体对比（v1 → v2）：CaseHit@1 61.1% → 60.0%（-1.1pp，55→54/90）；RoleRecall@3 macro 38.1% → 47.8% / micro 34.0% → 44.3%（83→108/244，净 +25）；RoleMRR@3 micro 29.8% → 35.2%；RoleLabelCoverage 60.2% → 81.1%；Conditional RoleRecall@3 56.5% → 54.5%（原可达实例命中 83→77，新增可达 51 个实例命中 31 个）；RoleCoverage 80.9% → 98.1%；RoleGoldCoverage 38.8% → 41.8%；EvidenceCoverage 93.2% → 92.8%；MissingRoleCount 均值 0.60 → 0.07（47→6 题）；ContextChars 均值 2018.9 → 2035.0（最大 3735→4312）；选中子块均值 3.22 → 4.37；Global Recall@5 均为 76.7%；单题耗时均值 384.5 → 379.9 ms（单次运行，非性能基准）。
- 拆分与代价：四个主题 RoleRecall@3 micro 均上升；原因命中 9→20、办法 28→36、验证 4→6。案例级新增选对 11 题、丢失 12 题（净 -1），执行计划 CaseHit@1 -15.4pp、sql_plus_plan -18.5pp；old20 子集 CaseHit@1 75.0%→65.0%、RoleRecall micro 60.0%→48.6%。RoleGoldCoverage 仅 +3.0pp，证据覆盖 -0.5pp；选中子块/上下文略增，候选池平均 6.95→9.42（深度 10）。
- 结论与建议：`multi` 主要提升角色标签可达性和角色候选召回、几乎消除缺角色；但**没有提升案例级准确率**，且原可达实例存在候选稀释、非 gold 案例虚假覆盖导致的回退。因此不能宣称 v2 全面优于 v1；当前保持 `single` 为默认，`multi` 作为可选实验模式，建议先收紧 `role_tags` 误标、修正 root 覆盖/排序口径并复盘执行计划、sql_plus_plan、old20 子集后再决定是否切换。

### 7.7 v2.1.2 多视图动态权重检索（无消融候选）

- 版本命名：版本名为 **v2.1.2**；为兼容既有命令与历史评测产物，脚本入口仍用 `--retrieval-version v2.1` / `--version v2.1`，模块仍为 `retrieval_v21.py`。
- 实现与配置：`src/knowledge/retrieval_v21.py`、`config/settings.yaml` 的 `retrieval_v21` 段；v1 保持对照。**已删除 v2.1 初版全部离线消融固定权重**（dense/BM25/meta/code 权重、视图权重、角色亲和权重、root 加权和与置信阈值），改为：视图内 dense/BM25 RRF（k=60）；跨视图按当前查询分数分布的 QPP 可靠性动态加权；角色线索等权计数后名次 RRF；root 按最强匹配、强度和、强覆盖、原始覆盖、`root_id` 逐级字典序。完整算法、删除清单与结果见 `docs/experiments/2026-12-24-v21动态权重无消融.md`；初版 `docs/experiments/2026-12-23-v21多视图混合检索初版.md` 仅作历史记录。
- 核心结果（`--retrieval-version v2.1 --query-mode question_sql_plan`，90 道有答案题，同集单次运行）：CaseHit@1 **74.4%**（v1 61.1%）；推断角色 CaseHit@1 66.7%（v1 43.3%）；RoleRecall@3 macro 56.1% / micro 55.7%（136/244，v1 38.1% / 34.0%）；RoleMRR@3 macro 47.8% / micro 47.1%；RoleLabelCoverage 60.2%（诊断，未变）；Conditional RoleRecall@3 **76.9%**（113/147，v1 56.5%）；RoleCoverage 100.0%；RoleGoldCoverage 56.9%（v1 38.8%）；EvidenceCoverage 96.1%；MissingRoleCount 0；ContextChars 均值 2859.5 / P50 2684.0 / 最大 8303；选中子块均值 6.83；Global Recall@5 **87.8%**（v1 76.7%）；角色推断 exact/coverage/Jaccard 33.3%/36.7%/61.7%；单题耗时均值 685.1 ms / P50 375.0 / P90 1596.8（单次运行，非性能基准）。
- 与初版关系：指标低于初版（初版 CaseHit@1 88.9%、RoleRecall@3 micro 70.5%、RoleGoldCoverage 68.1%），因为初版权重是在同一 90 题上做离线特征消融选出的，存在同集选参偏差；本次删除全部消融权重后公式先冻结再只跑一次，结果只能作为同集探索性基线，不能当作独立新题泛化证明。相对 v1 仍有提升：CaseHit@1 +13.3pp、RoleRecall@3 micro +21.7pp、RoleGoldCoverage +18.1pp、Global Recall@5 +11.1pp。
- 拆分：question 输入 CaseHit@1 52.8%、RoleRecall@3 macro 52.3%；sql_only 81.5% / 59.0%；sql_plus_plan 96.3% / 58.3%。四个主题 CaseHit@1：SQL写法 77.8%、执行计划 80.8%、索引 61.5%、统计信息 81.8%。仍低于 85% 的项集中在 RoleRecall@3、RoleGoldCoverage、Conditional RoleRecall@3、question 输入 CaseHit；瓶颈仍是 single 标签可达率 60.2%、角色排序与角色推断未改。
- 验证：`pytest -q tests` 86 passed（含配置无消融字段断言）；100 题评测完整跑通、q01 确定性检查通过；未改题、gold、chunks、索引、指标定义。

### 7.8 当前失败模式与边界

- 单标签结构性不可达：244 个角色实例中 97 个在 single 下不可达（原因 45/55、办法 21/72、问题 13/50 等），multi 后仍剩 46 个不可达（原因 22、问题 8、办法 5、步骤 4、验证 3、参考 4）。
- 角色候选/排序失败：v1 中 64 个可达角色实例 top3 未命中（含 9 个候选为空）；最终 47 题仍缺角色，原因缺失 35 个实例。案例未命中 35/90，集中在执行计划（12/26）和索引（11/26）。
- 内容类型覆盖：v1 有 13/90 题未全覆盖（q09、q31、q37、q40、q41、q49、q50、q55、q58、q74、q83、q85、q89），其中 8 题选错 root；其余 5 题（q40、q41、q49、q58、q89）root 选对但最终上下文仍缺所需类型，多为要求 `SQL/文字` 却缺其中一类，q40、q41、q89 证据列表为空。
- 标签耗时/权重风险：`role_tags` 为 `chunk_role_rules` 正则规则追加，393 个多角色块未人工逐块复核；证据类块未追加；多标签会让非 gold 案例在覆盖数/分数上超过原 gold（详见角色对照报告 §4.4）。
- 未完成/未验证：`gold_evidence` 未重锚；重切后 20 块未按最严标准重新人工勾选；生成层、引用校验与证据不足降级尚未实现；未设质量通过线；未做参数调优、rerank、embedding 微调。

### 7.9 历史第一次 20 题基线（2026-11-26，已归档，不与本轮混算）

- 语料：1A v2，27 个来源（26 篇案例 + `doc-001` 手册样章），1,502 个子块、240 个父块，平均每父块 6.26 块；无 `doc-002`～`doc-005`。
- 题目：20 题（即现 100 题中的 q01–q20）；4 个主题各 5 题；17 个 gold root；12 道多角色、3 道三角色及以上、14 道带证据类型；doc-001 有 4 题为已记录例外。
- 当时指标（等价于只读 `section_role` 的单标签口径）：CaseHit@1 95.0%（19/20，推断角色同为 95.0%）；RoleRecall@3 macro 80.0%、micro 77.1%（27/35）；RoleMRR@3 macro 65.1%、micro 60.5%；RoleCoverage 100.0%；RoleGoldCoverage 85.0%；EvidenceCoverage 85.7%（14 题；q05/q09 的 gold 本身没有要求类型，可评估 12 题为 100%）；MissingRoleCount 均值/最大 0/0；ContextChars 均值/P50/最大 1,620.0/1,546.0/2,961；选中子块均值 2.50；Global Recall@5 70.0%；角色推断 exact/coverage/Jaccard 均 100.0%；单题耗时均值/P50/P90 118.4/68.5/94.5 ms；`pytest` 52 passed。
- 已知失败：q19 在近义案例 `case-012`/`case-021` 之间选错；q13 root 选对 doc-001 但“手动收集”步骤未进 top3；q05/q09 题目要求证据类型但 gold 案例原文没有该类型；8/35 个角色实例 top3 未命中（q02 验证、q03 问题、q04 办法、q06 验证、q13 步骤、q18 问题、q19 问题、q19 办法）。
- 归档：`data/eval/runs/2026-11-26-20题基线/` 下的 `questions.jsonl`、`eval_metrics.json`、`eval_report.md`。
- 不可直接比较：来源、块数（1,502→1,807）、父块数（240→514）、切块/角色/标签规则、`section_role` 分布、旧 20 题在 100 题中的 `gold_parents`/`gold_section_paths` 锚点以及索引均已变化。该基线只作历史参考，详细指标与失败解释见 `docs/experiments/2026-12-23-100题检索评测.md`。

## 8. 产物与复现

复现命令见 §3。主要产物位置：

| 产物 | 路径 |
| --- | --- |
| 当前块、统计、抽看清单 | `data/processed/chunks.jsonl`、`data/processed/stats.json`、`data/processed/spot_check_20.md` |
| 当前索引 | `data/index/chroma/`、`data/index/bm25_tokens.jsonl`、`data/index/index_meta.json` |
| 正式 100 题（未改） | `data/eval/questions_100.jsonl` |
| 重锚实验副本与统计 | `data/eval/questions_100_reanchored.jsonl`、`data/eval/reanchor_100_summary.json` |
| v1 单标签评测 | `data/eval/runs/2026-12-23-角色对照-v1-single/eval_metrics.json`、`eval_report.md`；日志 `data/logs/eval_v1_single.log` |
| v2 多标签评测 | `data/eval/runs/2026-12-23-角色对照-v2-multi/eval_metrics.json`、`eval_report.md`；日志 `data/logs/eval_v2_multi.log` |
| v2.1 动态权重候选评测（当前） | `data/eval/runs/2026-12-24-v21-动态权重/eval_metrics.json`、`eval_report.md`；配置 `config/settings.yaml` 的 `retrieval_v21` 段 |
| v2.1 初版历史评测（消融权重，已删除） | `data/eval/runs/2026-12-23-v21-初版/eval_metrics.json`、`eval_report.md` |
| 索引重建日志 | `data/logs/build_index_role_experiment.log` |
| 历史 20 题基线归档 | `data/eval/runs/2026-11-26-20题基线/` |
| 实验记录 | `docs/experiments/` 下 6 份：知识库扩容与切块复核、100题评测集验收、100题检索评测、角色单标签与多标签对照、v2.1 多视图混合检索初版（历史）、v2.1 动态权重无消融 |
| 变更记录 | `CHANGELOG.md` |

本地备份目录（`data/_backup_before_role_experiment/`、`data/_backup_before_task1/`、`data/_backup_reports_20261223/`）仅用于追溯，不属于正式交付产物。

## 9. 已知限制与未完成

- **质量通过线未定**：`RoleRecall@3`、`RoleGoldCoverage` 等数只是基线和对照数据，不预设“合格/不合格”；本报告和实验文档都不宣称已通过验收线。
- **只到检索层**：1B 只做到角色上下文 + 证据；报告正文生成、引用编号、证据不足降级文案尚未实现，本次也未评生成质量。
- **`gold_evidence` 未重锚**：本次 100 题重锚只改 `gold_parents`/`gold_section_paths`，`gold_evidence` 保留原值，正式评测/生成前需按新父块与块号回填；当前检索指标不读取它。
- **未重做 20 块人工复核**：重切后 `spot_check_20.md` 已重新生成（含 `role_tags`）但未按最严标准重新逐项勾选；旧轮复核结论保留在合并报告的旧轮记录中。
- **标签规则局限**：主角色仍有 1 个未分类、原因等主角色偏少；`role_tags` 由正则规则生成，393 个多角色块未逐块人工确认，可能误追加（证据块已明确不追加）；100 题对照显示多标签提升角色召回和减少缺角色，但未提升 CaseHit@1，且存在候选稀释，后续需按最严标准人工抽检并收紧规则。
- **检索/评测未做项**：v2.1 已删除全部离线消融权重，改为查询级动态权重（不改题/gold），当前 90 道有答案题结果（CaseHit@1 74.4%、RoleRecall@3 56.1/55.7、RoleGoldCoverage 56.9%、Conditional 76.9%、推断 CaseHit 66.7%）是现有题集上的同集探索性结果，未达全部 ≥85% 目标，也不构成独立新题泛化证明；未做 rerank、embedding 领域微调、切块尺寸/重叠参数对照；BM25/dense 基础参数仍是工程值。
- **100 题语义边界**：100 题通过的是结构/来源一致性/配额校验，不等于逐题语义人工验收；已知源数据/切块缺陷与部分题的证据/角色边界见 `docs/experiments/2026-12-23-100题评测集验收.md` 与 `2026-12-23-知识库扩容与切块复核.md`。
- **运行限制**：Chroma 1.5.9 + Windows 必须从项目根目录运行且使用相对 ASCII 路径；系统 `python` 为 WindowsApps alias，本机一律使用 `./.venv/Scripts/python.exe`。
- **索引与原始资料不进 Git**：本地产物与备份只用于本地复现/追溯。


