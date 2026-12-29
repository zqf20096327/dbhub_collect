# Java 常用数据库源码深挖系列 · 构建说明

本目录存放数据库系列文章及其配图。总纲见 [00-系列总纲.md](./00-系列总纲.md)，全系列索引入口见 [00-索引.html](./00-索引.html)。

- **在线索引页（GitHub Pages）**：<https://kennethfan.github.io/java-database-series/>
- **文章仓库（含文章、配图与构建脚本）**：<https://github.com/kennethfan/java-database-series>

**系列路线**：MySQL（12 篇完成）→ TiDB（10 篇完成）→ PolarDB for MySQL（8 篇规划），共 3 个子系列 / 30 篇（核心 15 + 扩展 15）。当前 2/3 子系列、22/30 篇、约 11.74 万字。

---

## 当前状态

- **MySQL 子系列**：12 篇全部完成（核心 5 + 扩展 7），58032 中文字、72 张代码截图、41 张内容配图；源码基线 MySQL 8.0.40。
  - 子系列索引：[mysql/00-索引.html](./mysql/00-索引.html)
  - 知识地图：`mysql/00-索引-figs/fig1-map.png`
  - 与中间件系列的关系：原 `java-middleware-series/mysql/` 于 2026-12-25 整体迁入，文章正文与代码截图保持原样，仅调整品牌归属、索引链接与构建脚本路径。
- **TiDB 子系列**：10 篇全部完成（核心 5 + 扩展 5），59363 中文字、60 张代码截图、60 张内容配图；源码基线 v8.5.8（TiDB/TiKV/PD/TiFlash/TiFlow）。
  - 子系列索引：[tidb/00-索引.html](./tidb/00-索引.html)
  - 知识地图：`tidb/00-索引-figs/fig1-map.png`
- **PolarDB for MySQL 子系列**：8 篇（5 核心 + 3 扩展）规划中，下一站；大纲见总纲第四部分。

## 目录结构

```
java-database-series/
├── 00-系列总纲.md / README.md
├── 00-索引.{src.md,md,html}
├── 00-索引-figs/               # 全局知识地图 + 封面
├── gen_global_index_figs.py / gen_global_index_cover.py / build_global_index_html.py
├── mobile_fig.py               # 手机版 560px 竖排单栏配图公共库
├── mysql/                      # MySQL 12 篇 + 子系列索引 + 构建/配图脚本
│   ├── 00-索引.{src.md,md,html}
│   ├── 01-InnoDB页结构.{src.md,md,html}
│   ├── build_mysql_code.py / build_mN_html.py
│   ├── gen_mN_cover.py / gen_mN_figs.py
│   └── 01-InnoDB页结构-figs/ ... (代码图、内容图、web/*.jpg、封面)
└── tidb/                       # TiDB 10 篇 + 子系列索引 + 构建/配图脚本
    ├── 00-索引.{src.md,md,html}
    ├── 01-整体架构.{src.md,md,html}
    ├── ... / 10-MySQL兼容与迁移.*
    ├── build_tidb_code.py / build_tN_html.py
    ├── gen_tN_cover.py / gen_tN_figs.py
    └── 0N-*-figs/ ... (代码图、内容图、web/*.jpg、封面)
```

## 双文件约定

| 文件 | 内容 | 用途 |
|---|---|---|
| `<篇目>.src.md` | 保留代码块原文 | 唯一可信源，用于重建代码截图与成品 |
| `<篇目>.md` | 代码块替换为 `![代码 N](...)` | 对外发布、构建 HTML |

## 构建方式

```bash
# MySQL 代码截图（先清理旧 code-*.png 再全量生成）
cd mysql && python3 build_mysql_code.py 01-InnoDB页结构

# MySQL 某篇 HTML
cd mysql && python3 build_m1_html.py

# MySQL 子系列索引
cd mysql && python3 build_mysql_index_html.py

# TiDB 子系列索引与配图
cd tidb && python3 gen_tidb_index_figs.py && python3 gen_tidb_index_cover.py && python3 build_tidb_index_html.py

# 数据库系列全局索引与配图
python3 gen_global_index_figs.py
python3 build_global_index_html.py
python3 gen_global_index_cover.py
```

## 写作与配图规范

- 每篇 8 章；反直觉问题开头 + 源码走读 + 流程图/状态图 + 默认值与面试速答。
- 代码截图每篇 ≤8 张（目标 6 张）；删减代码后其顺序、边界、异常与默认值必须写进正文/表格。
- 内容配图每篇 ≥3 张：手机版 560px 逻辑宽、竖排单栏，正文 18–20px；2x 渲染后缩到 1080px PNG，并输出 `web/*.jpg`。
- 行内代码每篇 ≤8 处（新建篇章目标 0 处），避免满屏红底代码；代码块全部转图片。
- HTML 使用相对路径引用本地图片，不内嵌 base64，不使用 `<pre>` 标签；检查无缺失图片。
- 每篇完成后同步 `.src.md` / `.md` / `.html`、配图、封面、子系列索引与数据库全局索引；新篇标题、字数、代码截图数、版本与来源说明要一致。
- 源码版本先锁定 tag/commit 再写作；涉及 TiDB / PolarDB 时先核对官方仓库与文档，禁止凭印象写默认值。

## 迁移记录

- 2026-12-25：MySQL 12 篇从 `java-middleware-series` 迁入本仓库，原中间件系列缩为 11 个子系列 / 99 篇文章；本仓库初始化为独立数据库系列（MySQL → TiDB → PolarDB）。
