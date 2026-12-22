# znz-amv · 指南针「活跃市值」（0AMV）全历史数据提取

从**指南针（Compass）客户端的本地行情缓存**里，把「活跃市值 / 活筹指数（0AMV）」及同族指数的**全历史日线与分钟线**解析出来，落成一份可重复拉取、可交叉校验的数据集。

不是抓包逆向，是直接读客户端自己的缓存文件。原因见 [ADR-0001](docs/adr/0001-parse-local-cache-instead-of-reversing-network-protocol.md)：原以为存在的 `ez08` 协议在客户端里**根本不存在**（全盘 1.12 GB 二进制扫描零命中），而缓存里已经躺着完整的全历史数据。

---

## 数据规模

| 序列族 | 内容 | 条数 |
|---|---|---|
| `Z_SK` | 沪市指数（含 **0AMV 活跃市值**） | 11 条序列 / 87,170 根 |
| `Z_SA` | 深市指数 | 21 条序列 / 131,516 根 |
| `Z_MN` | 北交所指数 | 2 条序列 / 9,192 根 |
| `ZNZ_` | 综合指数（含 **0号**、**0A01**） | 4 条序列 / 24,808 根 |
| **合计** | 38 条序列 | **252,686 根日线** |

其中 **0AMV（`Z_SK0AMV`）日线 8,255 根，1993-01-03 → 2026-11-27**，收盘从 3.30 亿元涨到 141,398.41 亿元。

分钟线 15,475 根（1 分钟 / 15 分钟，含 `Z_SK0AMV`），名称表 60,525 条中文名。

### 核心恒等式

```
0AMV + 0DMV == 0号指数        8255 日全中，最大绝对误差 0.09375，最大相对误差 1.46e-07
(0AMV + 0DMV) / 0B01 == 0A01 平均股价
                              p50 误差 0.0024 元 / 股
分钟 15:00 收盘 == 日线收盘     399 个时段零错配
```

> ⚠️ **一个已知的口径例外**：缓存里的 `0B01`（流通盘指）在 **595 天（7.2%）** 上携带的是另一套流通股本口径，
> 导致乘法恒等式 `0号 ≡ 0B01 × 0A01` 最大偏离 `3.18%`（异常集中在 2022-11 之后）。
> 加法恒等式 `0AMV + 0DMV ≡ 0号` 不受影响，逐日成立。
> 需要可靠的股本因子时请用 `0号 ÷ 0A01` 重建。详见 [深度研究 §2.3](docs/0amv-deep-dive.md)。

---

## 快速开始

前置：Windows + Python 3.10+，本地装有指南针客户端（默认 `D:\Compass`）。

### 每日更新（推荐）

```powershell
.\update.ps1                 # 取数 → 增量入库 → 校验 → 导出 CSV → 重建两个页面
.\update.ps1 -Push           # 顺便 commit & push
.\update.ps1 -Snapshot       # 全量重建（丢弃旧表，谨慎使用）
.\update.ps1 -SkipCollect    # 不取数，用已有缓存重新入库
.\update.ps1 -SkipVerify     # 跳过恒等式校验
```

整个流程约 **22 秒**（其中 ~20 秒是解析 4 个 vdat 文件）。

> `update.ps1` 带 **UTF-8 BOM**。Windows PowerShell 5.1 默认按 ANSI(GBK) 读脚本，
> 没有 BOM 的话中文会乱码并直接报语法错误。用编辑器改这个文件后记得确认 BOM 还在。

### 分步执行

```powershell
# 1. 取数：直读客户端缓存；若文件被客户端独占锁定，自动建 VSS 卷影快照后拷贝
python -m znz_amv collect

# 2. 解析：增量入库（默认 upsert）；--mode snapshot 为全量重建
python -m znz_amv extract
python -m znz_amv extract --mode snapshot

# 3. 导出：单条序列导出 CSV
python -m znz_amv export --code Z_SK0AMV --csv var\znz_amv\0AMV-daily.csv

# 4. 校验：恒等式 + 分钟/日线一致性
python -m znz_amv verify

# 5. 重建页面
python var\znz_amv\build_kline_page.py
python var\znz_amv\build_bigup_page.py
```

产物落在 `var/znz_amv/`：

- `amv.sqlite` —— 主数据库，表 `bars` / `minutes` / `symbols` / `meta`（**未进版本库**，30MB 二进制且每次增量都会被改写；本地用 `python -m znz_amv extract` 重建）
- `benchmarks.sqlite` —— 宽基指数库（**未进版本库**，4MB 二进制；用 `python research/extract_benchmarks.py` 重建，见 [ADR-0003](docs/adr/0003-separate-benchmarks-db-from-local-vdat.md)）
- `0AMV-daily.csv` —— 0AMV 全历史日线（utf-8-sig）**已入库**，是本仓库可分发的数据快照
- `0amv-kline.html` —— 交互式 K 线图（自包含数据，ECharts）
- `bigup-2026-11-27.html` —— 2026-11-27 大阳线专题解读页
- `study_results/` —— 深度研究的产出（JSON / 反汇编文本）**已入库**

### 测试

```powershell
python -m unittest discover -s tests -v
```

16 个用例，分两层：

| 文件 | 覆盖 |
|---|---|
| `tests/test_upsert.py` | 合并语义单元测试：新增/更新/清理计数、float 噪声不算变更、序列之间互不干扰 |
| `tests/test_extract_integration.py` | 端到端：真跑 `extract` 子进程，验证"读不到的文件不会毁掉旧数据" |
| `tests/test_bigup_page.py` | 页面构建冒烟：真实库隐藏实际走势卡片，合成后续数据时卡片点亮且数值正确 |

---

## 深度研究（可选）

[`docs/0amv-deep-dive.md`](docs/0amv-deep-dive.md) 是一份完整的底层拆解报告：**客户端二进制逆向 + 数学反演 + 七大宽基跨市场回测 + 对照实验打假**。

它回答的问题是：「`0AMV` 到底是什么指标？民间流传的『单日跌 -2.3% 只卖不买、连续两日涨超 4% 买回』口诀到底有没有用？」

主要结论（细节见文档）：

- **算法层面**：`Z_SK0AMV` 由指南针**服务端**汇总下发，客户端不含逐股求和代码；反编译 `HCArgs.dll` 得到其内部的 `CYF` 活筹换手衰减公式 `CYF_t = [(N-1)/N·(1-h_t)·CYF_{t-1} + h_t]×100`（`N=13`）。
- **数学层面**：`0AMV` 日波动的方差中 **55.3%** 来自「活筹占比」而非股价；活筹占比日变动的 **87.6%** 可被「量能脉冲 + 涨跌非对称 + 大小盘风格差」解释。
- **实战层面**：该口诀在沪深 300 / 上证 50 上**显著跑输**买入持有，但在**中证 1000** 上把年化从 `2.39%` 提到 `5.53%`、回撤从 `-72.35%` 砍到 `-51.34%`，且优于等波动率缩放的 `0号` / `0A01` 对照组。

脚本在 `research/`，产出在 `var/znz_amv/study_results/`，需要额外的第三方依赖：

```powershell
pip install -r research\requirements.txt
```

> 脚本里的 `D:\Compass`、`D:\活跃市值` 是本机路径约定，与 `znz_amv/collect.py` 保持一致；在别的机器上使用请自行改写常量。

---

## 增量的语义

`extract` 默认走 **upsert**，逐序列比较新旧数据，只写真正变化的行：

- **新增**：库里没有的日期 → 插入
- **更新**：同日期但 OHLC/量/额变了 → 覆盖（float32 末位噪声不算变更）
- **清理**：比新数据最大日期还晚的旧行 → 删除（客户端截断历史时会发生）
- **读不到的文件 → 该部分旧数据原样保留**，并在输出里给出 warning

最后一条是 upsert 相对 snapshot 的核心价值：snapshot 会先 `DROP TABLE`，
某个市场文件当天取数失败（VSS 没建成、文件被占用等）就会把那一整块数据**永久清空**。
`tests/test_extract_integration.py::test_snapshot_mode_wipes_what_it_cannot_read`
把这个对照行为固化成了测试。

增量带来的**速度提升有限**：瓶颈在解析 4 个 vdat 文件（~20 秒），
写库那部分本来只占几秒。upsert 的价值是**安全**和**变更报告**，不是快。

> 有一个已知边界：upsert 不会清理"夹在中间"的幽灵行。
> 如果客户端删除了某个历史交易日的整根 bar（实践中不会发生），那一行会留在库里。

---

## 它是怎么工作的

### 1. 取数：绕过独占锁

客户端运行时会把 `.vdat` 缓存文件**独占锁定**。实测普通 `open()`、共享句柄、`robocopy /B` 三种手段全部失败。

最终方案是 **VSS 卷影快照**：

```powershell
wmic shadowcopy call create volume="D:\"
robocopy '\\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy1\Compass\WavMain\ANALYSE\Data\ChinaStk' <目标> day.vdat /B /R:0 /W:0
```

**不需要退出客户端。** 客户端目录全程只读，未做任何写入。

### 2. 三种容器格式（字节级反解）

**`ChinaStk\<市场>\day.vdat`** —— 日线，48 字节块头 + 250 条 28 字节记录，块步长 7048：

```
块头 48B = 16B hash + 12B NUL 填充的 ASCII 代码 + 20B 零
记录 28B = u32 YYYYMMDD + 6×f32（开 高 低 收 量 额）
```

> 块头发现有个坑：不能用正则去搜 ASCII 代码，因为 hash 里也含 ASCII 字节，会把 `Z_SK0AMV` 误吞成 `cZ_SK0AMV` 导致整体偏移、丢 7 个块。正确做法是**锚定 20 字节零尾反推代码字段位置**。

**`Min1Data\Z_SK0AMV.min1` / `.min15`** —— 分钟线：

```
头 = 'SK1M' / 'SKXM' + u32 recsize(28) + u32 count + u32 as-of 日期
记录 = 7×f32，第 0 列是 float32 分钟计数器（1 分钟 = 1/131072 单位）
```

**没有显式时间戳**。计数器在周末会被压缩（周末只算 3991 分钟，真实应为 4151），所以时间轴**必须锚定同日线序列的交易日**，不能靠计数器算术推算，否则每过一个周末就漂移约 160 分钟。见 [ADR-0002](docs/adr/0002-anchor-minute-time-axis-on-daily-series.md)。

**`ChinaStk\nametbl.dat`** —— 代码 ↔ 中文名：

代码位置 **+36** 处是 NUL 结尾的 GBK 中文名，GBK 尾字节范围 **0x40–0xFE**（排除 0x7F，否则「沪深指数」会被截成「沪」）。

实测解析：Z_SK0AMV=活跃市值、Z_SK0DMV=死筹指数、Z_SK0B01=流通盘指、ZNZ_0=流通市值、ZNZ_0A01=平均股价……

### 3. 代码映射

来自客户端 `PLUGINS\AllMarkets.xml`：

```
0AMV → Z_SK0AMV      0DMV → Z_SK0DMV      0B01 → Z_SK0B01
0    → ZNZ_0         0A01 → ZNZ_0A01
```

---

## 目录结构

```
update.ps1                   一键每日更新（取数→入库→校验→导出→重建页面）
znz_amv/                    核心包
  formats.py                三种容器的字节级解析
  collect.py                VSS 快照取数
  cli.py                    collect / extract / export / verify
tests/                      回归测试（stdlib unittest，无第三方依赖）
  test_upsert.py            合并语义单元测试
  test_extract_integration.py  端到端：读不到的文件不会毁掉旧数据
  test_bigup_page.py        页面构建冒烟测试
research/                   深度研究脚本（需 pip install -r research/requirements.txt）
  re_compass_amv.py         客户端 DLL 静态扫描（PE 头 / 字符串 / 交叉引用）
  re_deep_kdat.py           kdat 容器结构 + HCArgs 深度反汇编
  inspect_kdat_and_hc.py    kdat 与 HCArgs 的联合勘查
  disasm_amv.py             活筹/死筹相关例程反汇编
  extract_benchmarks.py     宽基指数提取 → benchmarks.sqlite
  invert_0amv_math.py       代数分解与统计反演
  check_0b01_identity.py    恒等式与 0B01 双通道异常复核
  run_0amv_study.py         情绪体检与全量回测
  render_study_tables.py    汇总表打印核验
docs/
  0amv-deep-dive.md         深度研究报告
  adr/                      架构决策记录
    0001-parse-local-cache-instead-of-reversing-network-protocol.md
    0002-anchor-minute-time-axis-on-daily-series.md
    0003-separate-benchmarks-db-from-local-vdat.md
var/znz_amv/                数据与产物
  amv.sqlite                SQLite 快照库（.gitignore 排除，本地重建）
  benchmarks.sqlite         宽基指数库（.gitignore 排除，本地重建）
  study_results/            深度研究产出（入库）
  0AMV-daily.csv            0AMV 全历史日线（入库的数据快照）
  0amv-kline.html           交互式 K 线图
  bigup-2026-11-27.html     大阳线专题解读
  build_*.py                页面生成器（数据内联，不请求外部数据）
  _analyse_bigup*.py        历史类比统计脚本
GLOSSARY.md                 领域术语表
```

---

## 已知限制

- **1993-01-03 ～ 01-14 的前 10 根是客户端初始化占位数据**（根因是 0DMV 首行偏低 170.60，前 10 日逐渐修正，机械推高 0AMV）。任何统计都应剔除，仓库里的分析脚本已默认剔除。
- **分钟数据覆盖有限**：15 分钟线自 2025-02-24，1 分钟线自 2026-08-17，均止于 2026-10-15。客户端本身只保留这么长的分钟历史。
- **活筹占比（0AMV ÷ 0号）的内部算法未做字节级反解**，只作为可观测的黑箱序列使用。
- **`0B01`（流通盘指）存在双通道异常**：595 天（7.2%）上携带的是另一套流通股本口径，与 `0号 ÷ 0A01` 最大偏离 `3.18%`。需要股本因子时用 `0号 ÷ 0A01` 重建，详见 [深度研究 §2.3](docs/0amv-deep-dive.md)。
- **增量不清理"夹在中间"的幽灵行**（见上文「增量的语义」）。

---

## 免责声明

本仓库中的数据来自**第三方商业软件的本地缓存**，仅供个人技术研究与学习使用，不构成任何投资建议。行情数据的版权归原权利人所有。

指标定义参考：[活筹指数(0AMV)](https://baike.baidu.com/item/活筹指数/1411745)、[指南针：活跃市值的妙用](https://compass.cn/shownews.php?nid=1851742)、[指南针指标说明](https://www.zixin.com.cn/doc/5358470.html)。
