# AI Health OS（本地优先的 AI 个人健康与减脂管理系统）

> **Local-First + SQLite + Obsidian + AI Agent** 驱动的零负担健康追踪工具。  
> **作者亲测实用**：这套系统陪伴作者完成了 **成功减重 15 kg** 的全过程——不用在复杂 App 里手动搜食物、点选克重，只需像聊天一样发一句话或一张饭菜照片给 AI，数据自动入库 SQLite 并刷新交互式健康看板。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-3776AB.svg)](https://www.python.org/)
[![Zero Core Dependencies](https://img.shields.io/badge/Core_Deps-Stdlib_Only-10B981.svg)](requirements.txt)
[![Obsidian Compatible](https://img.shields.io/badge/Obsidian-Compatible-7C3AED.svg)](https://obsidian.md/)

> 本仓库是 [personal-life-os](https://github.com/wangjinbing174-del/personal-life-os) 中 **健康管理支柱** 的独立轻量版，专门面向 **健身、减脂、增肌与日常体重管理** 人群。

---

## 效果预览（本地交互看板）

![个人健康交互看板预览](docs/health-dashboard-preview.png)

> 以上为内置虚拟示例数据一键渲染的效果（支持明暗主题切换、近 14/30/60 天/全部历史切换、7 日均重曲线、力量训练日标记、热量/蛋白质/添加糖/钠多维度柱状图）。

---

## 核心痛点与亮点

传统减脂/健身记录最大的问题是**摩擦力太高**（每天查热量表、手动录入半小时，坚持不到两周就放弃）。**AI Health OS** 的解决思路是：

- **对话即记录（AI-Native）**：内置 [`AGENTS.md`](AGENTS.md) 协作规范，搭配 Antigravity / Claude Code / Cursor / Codex 等 AI 助手使用时，发一句“午餐吃了煎鸡胸肉 200g、米饭一碗、西兰花”或直接发餐前餐后照片，AI 自动估算热量与三大营养素并调用脚本写入本地数据库。
- **SQLite 单一事实源 + 自动生成双视图**：
  - 自动渲染 **Obsidian 友好的 Markdown 总览**（`健康总览.md`）与按月归档的 `每日流水/`；
  - 自动生成 **本地交互式 HTML 看板**（`健康看板.html`），打开浏览器即可直观查看体重趋势、热量与蛋白质达标率、训练频率与身体指标。
- **支持穿戴设备与表格迁移**：内置小米运动健康（MiFitness）CSV 导入（`import-xiaomi`）及 Excel 导出/旧表迁移（`export-excel` / `migrate-excel`）。
- **零外部依赖、100% 本地私密**：核心 CLI（近 2000 行 `scripts/health_db.py`）仅依赖 Python 标准库，所有体重、照片与记录全部保存在本地硬盘。

---

## 目录结构

```text
ai-health-os/
├── AGENTS.md                   # AI 助手协作规范（报餐/报重/报训练/刷新看板）
├── scripts/
│   ├── health_db.py            # 核心引擎（SQLite 管理 + Markdown/HTML 看板渲染 + 小米导入）
│   └── init_demo.py            # 一键生成 14 天虚拟演示数据
├── 体重图设置.json              # 体重趋势图参数配置（支持 reduce/gain/maintain 目标模式）
├── 个人档案.md                  # 身高、目标体重、热量/蛋白基线模板
├── 训练计划.md                  # 每周力量与有氧训练模板
├── 健康事件与用药记录.md         # 补剂、体检、不适事件记录模板
├── 健康总览.md                  # 自动生成的 Obsidian 总览视图
├── 健康看板.html                # 自动生成的交互式本地网页看板
└── 每日流水/                    # 自动生成的按月每日饮食/体重/训练流水
```

---

## 3 分钟快速体验（Demo）

### 1. 克隆仓库并生成演示数据
无需安装任何第三方库（仅需 Python 3.10+）：

```bash
git clone https://github.com/wangjinbing174-del/ai-health-os.git
cd ai-health-os
python scripts/init_demo.py
```

### 2. 查看看板效果
- 浏览器直接打开 **`健康看板.html`** 查看交互式健康数据看板；
- 用 **Obsidian** 打开仓库根目录，查看 **`健康总览.md`** 与 `每日流水/`。

---

## 开始你的个人健康记录

### 1. 清空演示库并设定个人目标
删除演示数据库 `数据/health.db` 后，设定你的基础目标参数（也可按需编辑 `个人档案.md`）：

```bash
python scripts/health_db.py set-setting --key height_cm --label 身高 --value 175 --unit cm
python scripts/health_db.py set-setting --key initial_weight_kg --label 初始体重 --value 78.0 --unit kg
python scripts/health_db.py set-setting --key target_weight_kg --label 目标体重 --value 65.0 --unit kg
python scripts/health_db.py set-setting --key calorie_target_kcal --label 每日热量目标 --value 1800 --unit kcal
python scripts/health_db.py set-setting --key protein_target_g --label 每日蛋白目标 --value 120 --unit g
```

### 2. 日常记录命令（或直接交给 AI 助手调用）

```bash
# 记录体重与腰围
python scripts/health_db.py log-weight --date 2026-01-01 --kg 77.6 --condition 晨起空腹
python scripts/health_db.py log-waist --date 2026-01-01 --cm 86.0

# 记录饮食
python scripts/health_db.py log-meal --date 2026-01-01 --meal-type 午餐 \
  --food "香煎鸡胸肉200g+杂粮饭+西兰花" --kcal 650 --protein 52 --carbs 65 --fat 14

# 记录训练
python scripts/health_db.py log-workout --date 2026-01-01 --type 力量训练 \
  --summary "胸肩三头 45 分钟" --duration 45

# 刷新 Obsidian 总览、每日流水与 HTML 交互看板
python scripts/health_db.py render-dashboard
```

### 3. 进阶功能
- **导入小米运动健康数据**：`python scripts/health_db.py import-xiaomi --src <小米导出目录>`
- **导出为 Excel 备份**（需先 `pip install openpyxl`）：`python scripts/health_db.py export-excel --out backup.xlsx`
- **数据库滚动备份**：`python scripts/health_db.py backup`

---

## 隐私与免责声明

- `.gitignore` 已默认忽略 `数据/*.db`、`每次饮食照片/`、`手环记录信息/`、`_备份归档/`，防止个人健康隐私误推到公开仓库。
- 本项目仅作为个人日常饮食、体重与运动记录工具，**不构成任何医疗建议，不能替代专业医生的诊断或处方**。

## License

[MIT License](LICENSE) — 欢迎 Star、Fork，祝你早日达成理想体态！
