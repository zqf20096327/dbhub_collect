# gaussdb-bug-generalize (v6.0 — 极简增量错误知识库 + 三大独立 Skill)

> **1 个极简 3 抽屉错误知识库（`error-knowledge/`）+ 1 套 0-依赖 Python 引擎（`core/`）+ 3 个职责单一的独立 Skill（`skills/`）**，面向 **GaussDB / openGauss** C++ 数据库内核：
> 1. **`gaussdb-error-kb-miner`** — 历史批导与后续新增 DTS 走**同一条增量管道**：自动过滤噪音、拒收一次性笔误（只留 `cases.jsonl`）、仅将**本仓特有隐性坑**沉淀为 **4 行局部规则**（`rules/<module>.md`），自动去重合并并做源码漂移校验。
> 2. **`gaussdb-pr-review`** — 0-Token `path + symbol` 精准挂载（无关 MR `$0.00` 直接 `quiet_skip`），仅对命中的 1～5 条 4 行规则执行 Mini-Skeptic 审查（`BLOCK`/`WARN`/`APPROVE`）。
> 3. **`gaussdb-bug-generalize`** — 单 Bug 举一反三（修后 `--commit`/`--diff`、修前 `--location`）+ **按单条具体规则定向扫雷（`--rule RULE-xxx`）** + SARIF 2.1.0 CI 导出。

---

## 极简目录结构

```text
gaussdb-bug-generalize/
├── error-knowledge/                   # 【唯一错误知识库】（可通过 GAUSSDB_KB_DIR 指向公司共享仓）
│   ├── rules/                         # ① 4 行局部避坑规则（按模块分文件，仅存本仓特有隐性约束）
│   │   ├── replication.md
│   │   ├── job_and_priv.md
│   │   ├── opfusion.md
│   │   ├── concurrency_lifecycle.md
│   │   ├── ddl_and_executor.md
│   │   └── storage_codec.md
│   ├── exclusions.md                  # ② 误报豁免与内核事实清单（17 条，专治 C++ 内核误报）
│   ├── cases.jsonl                    # ③ 历史 DTS 案例索引（1 行 1 单，幂等去重 + 历史前科提示）
│   └── symmetry-map.json              # 17 个内核对称族 + 1-hop 关联图
├── core/                              # 【0-依赖 Python 3 标准库引擎】
│   ├── kb_store.py                    # 读写 rules/*.md、exclusions.md、cases.jsonl + 漂移校验
│   ├── ingest_dts.py                  # 历史批导 & 增量新增 DTS 统一入口（prepare / apply）
│   ├── match_kb.py                    # 0-Token path+symbol 精准挂载器（含 quiet_skip）
│   ├── extract_seed_context.py        # Stage 0（--commit / --diff / --location / --rule）
│   ├── mine_dts_batch.py              # Git diff 提取与非内核噪音过滤底层库
│   ├── report_to_sarif.py             # SARIF 2.1.0 / JSON CI 导出
│   └── verify_sql_repro.py            # 可选 Stage 4b SQL/ASan 沙箱验证
├── skills/                            # 【3 个独立轻量 Skill】
│   ├── gaussdb-error-kb-miner/        # 增量学习 DTS → 4 行规则
│   ├── gaussdb-pr-review/             # 0-Token 挂载 → 高精度增量 PR 审查
│   └── gaussdb-bug-generalize/        # 举一反三 & --rule 定向扫雷
├── scripts/install_skills.py          # 一键安装并同步 3 个 Skill 到 Claude Code & Antigravity
├── tests/test_skill_scripts.py        # 12 项确定性单元测试
└── evals/                             # RSI 与增量学习/Review 评测集
```

---

## 快速上手

```bash
# 1. 一键安装 3 个独立 Skill（自动同步至 ~/.claude/skills 与 ~/.gemini/config/skills）
python scripts/install_skills.py

# 可选：指向团队共享错误知识库目录
export GAUSSDB_KB_DIR=/path/to/company-error-knowledge

# 2. 历史批导或后续增量灌入新 DTS（同一条管道）
python core/ingest_dts.py prepare --corpus new_dts.json --repo /path/to/openGauss-server --out worklist.json
python core/ingest_dts.py apply --decisions decisions.json --repo /path/to/openGauss-server --auto-promote

# 3. 0-Token PR 规则挂载 & 知识库漂移体检
python core/match_kb.py --repo /path/to/openGauss-server --commit <mr-sha>
python core/kb_store.py verify --repo /path/to/openGauss-server --strict

# 4. 单 Bug 举一反三 / 规则定向挖洞 / 单元测试
python core/extract_seed_context.py --repo /path/to/openGauss-server --rule RULE-JOB-002
python -m unittest discover -s tests -v
```

---

## v6.0 Claude Code 实测亮点（`openGauss-server`，0 误报）

- **两批次增量学习（15 条真实 DTS）**：Batch 1（10 条）+ Batch 2（6 条含 1 条重复单）→ 自动过滤 2 条噪音单（0 Token）、自动幂等跳过 1 条重复单（0 Token）、严格拒收 3 条一次性笔误仅留 `cases.jsonl`、提炼 10 条高密度 4 行仓内隐性规则（`kb_store.py verify --strict` 100% PASS）。
- **PR Review 盲测**：3/3 干净负样本全部 `quiet_skip=true`（`$0.00`）；正样本 `42faa1351c` 精准命中 `RULE-JOB-001` 并输出 `BLOCK`（`P1=1`，`208.2s` / `$1.40`，比旧版 75 行大模板快 39%、省 21%）。
- **规则定向挖洞（`--rule RULE-JOB-002`）**：仅 `499.4s` / `$4.72`（比旧版省 43%），挖出 **5 个源码实锤未修复缺陷（0 误报）**，含 **2 个全新 P1 安全漏洞**（`pg_read_binary_file_blocks` 无权限读取他人数据页、`pg_create_physical_replication_slot_extern` 先切 WAL/清理归档后鉴权）与 3 个 `cbmfuncs.cpp` P2 权限缺陷。
