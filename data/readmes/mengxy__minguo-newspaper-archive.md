# 百年前的今天 · 民国历史报纸档案（1911–1949）

[![Live Demo](https://img.shields.io/badge/Live%20Demo-bainian.today-1B52A4?style=for-the-badge&logo=cloudflare&logoColor=white)](https://bainian.today/)
[![GitHub stars](https://img.shields.io/github/stars/mengxy/minguo-newspaper-archive?style=for-the-badge&logo=github)](https://github.com/mengxy/minguo-newspaper-archive/stargazers)
[![License](https://img.shields.io/github/license/mengxy/minguo-newspaper-archive?style=for-the-badge)](LICENSE)

[![Node.js](https://img.shields.io/badge/Node.js-%E2%89%A522.5-339933?logo=node.js&logoColor=white)](https://nodejs.org/)
[![Playwright](https://img.shields.io/badge/Playwright-Chromium-2EAD33?logo=playwright&logoColor=white)](https://playwright.dev/)
[![PaddleOCR-VL](https://img.shields.io/badge/OCR-PaddleOCR--VL%201.8-FF6F00)](scripts/paddleocr-vl-ocr.py)
[![SQLite FTS5](https://img.shields.io/badge/Search-SQLite%20%2F%20D1%20FTS5-003B57?logo=sqlite&logoColor=white)](migrations/0001_archive_schema.sql)
[![Cloudflare Workers](https://img.shields.io/badge/Deploy-Cloudflare%20Workers%20%2B%20D1-F38020?logo=cloudflare&logoColor=white)](wrangler.jsonc)

![原报扫描 → 自适应增强 → 双框定位与终审 → 高清切片 → 网站与交互舆图](assets/readme-hero.jpg)

**把 1911–1949 年的竖排繁体旧报高清扫描件，自动变成可检索的史料库、精准到一条新闻的剪报，和每天更新的「百年前的今天」网站。**

一条命令抓取当日原报 → 本地 OCR 转录全版文字 → AI 定位并裁出每一条新闻的高清切片 → 同步至 Cloudflare D1 与静态边缘站点。每天 00:00，网站自动翻开一百年前同月同日的报纸，支持整版图文对照阅读与跨日中文全文检索。

> 🌐 **在线体验：[https://bainian.today/](https://bainian.today/)**
> · 「左图右史」首页与交互舆图：[/map/](https://bainian.today/map/)
> · 跨日全文检索（D1 FTS5）：[/search](https://bainian.today/search)
> · 版面图文对照阅读器（示例）：[/day/1926-12-17/shenbao/1/](https://bainian.today/day/1926-12-17/shenbao/1/)
> · 单日原报汇总（示例）：[/day/1926-12-17/](https://bainian.today/day/1926-12-17/)
> · 全部归档：[/archive/](https://bainian.today/archive/) · 只读 JSON：[/today.json](https://bainian.today/today.json)

### 关注我们（多平台同步更新）

<div align="center">

[![X @bainianToday](https://img.shields.io/badge/X-@bainianToday-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/bainianToday)

<table>
  <tr>
    <td align="center">
      <img src="src/site/public/assets/qr-channels.png" alt="百年前的今天 微信视频号二维码" width="176" />
    </td>
    <td align="center">
      <img src="src/site/public/assets/qr-xiaohongshu.png" alt="百年前的今天 小红书二维码" width="176" />
    </td>
    <td align="center">
      <img src="src/site/public/assets/qr-douyin.png" alt="百年前的今天 抖音二维码" width="176" />
    </td>
  </tr>
</table>

</div>

---

## 这个项目能做什么

| 能力 | 说明 |
| --- | --- |
| 📰 **双源高清采集** | 《申报》《大公报》《益世报》《顺天时报》等 12 种民国报纸；中国国家图书馆 `read.nlc.cn` 与抗日战争与近代中日关系文献数据平台 `modernhistory.org.cn` 双源路由，自动解析 IIIF Manifest 抓取 12–50 MP 原版扫描图 |
| 🔍 **本地 OCR 全版转录** | 本地 PaddleOCR-VL 1.8（PP-DocLayoutV4 + MLX 8bit）逐版识别竖排繁体，单版约 6,000 字，同时落盘四点多边形与阅读顺序坐标；本地环境缺失时自动回退云端 VLM |
| ✂️ **AI 视觉双框切片** | OCR-Layout 坐标优先定位，干净命中零视觉调用直出；粘连块、跨栏块走局部上下文精修，并以「绿框 FINAL_CROP + 蓝框 CORE」双框可视化终审，确保标题与正文完整居中 |
| 🗄️ **结构化史料库** | 全版归并为 7 类文章（新闻 / 专电 / 社论 / 启事 / 广告 / 商情 / 副刊），OpenCC 繁转简归一，本地 SQLite 与云端 Cloudflare D1 双端 CJK bigram FTS5 毫秒级全文检索；按事件发生日 `event_date` 跨日召回滞后电讯 |
| 🗺️ **民国历史交互舆图** | 1911–1949 年省域、军阀势力消长与军事行动线路：派系着色、根据地县域轮廓、时间轴播放，地图与当日要闻联动（「左图右史」） |
| 🚀 **Workers + D1 混合发布** | Cloudflare Workers Static Assets 静态边缘分发 + D1 结构化全报 SSR：单条 SEO 永久页、版面图文红框双向联动阅读器、跨日检索 `/search` 与动态 Sitemap Index，不暴露任何管理接口 |

---

## 全链路一览

```text
双源高清原报扫描图（12–50 MP 竖排繁体）
        │
        ▼
[阶段一] 本地 PaddleOCR-VL 1.8（PP-DocLayoutV4 版面检测 + MLX 8bit 识别，可回退云端 VLM）
        ├──► output/<date>_版面文字.json        全版繁体原文（单版均值 ~6,000 字）
        └──► public-cache/ocr-layout/<date>/*.json  四点多边形 + bbox_1000 + 阅读顺序
                      │
          ┌───────────┴───────────────────────────────┐
          ▼                                           ▼
[阶段三] 全版结构化文章编目 + SQLite 索引       [阶段 2.5] v3 原报精准切片定位
  • 按 block_ids 归并 7 类文章（不改写原文）      • 纯文本块匹配优先，干净命中 0 视觉调用
  • OpenCC 繁转简归一实体 + CJK bigram FTS5      • 仅粘连/超大/高重叠块走局部视觉精修
  • 每版 JSON 真源 + archive.sqlite              • 无 layout 缓存时回退 2200px + 2×2 瓦片
          │                                           │
          ▼                                           ▼
[阶段二] 按事件发生日（event_date）跨日汇稿 ◄──── 居中安全裁切 + 双框可视化终审
  • T~T+2 前瞻抓取 + 跨日查库召回滞后电讯
  • 历史年表防漏核验 + 14 天语义去重
          │
          ▼
[发布层] Cloudflare Workers + Static Assets + D1 (bainian.today)
  • Static Assets：静态日页、全报内链、交互舆图与 480w/1280w WebP 边缘直出
  • D1 (bainian-archive) + FTS5：/article/<short_id>/<title_slug>/、/day/<date>/<paper>/<ed>/、/search、动态 /sitemap*.xml
```

---

## 四大工程亮点

### 1. 双源 IIIF / 国图抓取，自动挑正版

- 《申报》《大公报》《中央日报》《晨报》等走 `modernhistory.org.cn`，解析 IIIF Manifest 与 `info.json` 的 `maxArea` 取最高清且不被 403 的尺寸；《益世报》《华北日报》《新华日报》等优先国图 `read.nlc.cn`。
- 自动过滤 `Z01.jpg` 等横版副刊与广告附页，按纯数字页次排序取正版；断点续传，支持 `--date` / `--from --to` / `--today-100` 任意区间抓取。

### 2. 扫描增强 + OCR-Layout 零视觉切片 + 双框终审

- **自适应扫描增强**（`scripts/enhance-scan.py`）：按直方图分位自动判别淡印、灰底、低对比度并做 γ 平衡与 USM 锐化，已达标原图直接跳过。示例版面灰度标准差 34 → 86。
- **OCR-Layout 坐标复用**：阶段一落盘的版面块坐标让切片定位无需再「看整版图」——纯文本模型一页一次把条目映射到 `block_ids`，干净命中直接块并集 → 居中安全裁切（`v3_ocr_layout`），**0 视觉模型调用**。
- **疑难块局部精修**：多条粘连、超大跨栏或同版高重叠块，以块并集为初框，交给视觉模型做局部上下文精修（`v3_layout_refined`）；无 layout 缓存的老日期回退 2×2 瓦片检索。
- **双框可视化终审**：把最终裁切框（绿框 `FINAL_CROP`）与主体框（蓝框 `CORE`）同画在高清上下文图上，由视觉模型验收「目标无误 / 标题正文不切字 / 主体居中」，不通过则给出修正框重裁。
- **实测**：199 条切片中 OCR-Layout 命中率 **96.5%**，其中 **67.3% 零视觉调用直出**。

### 3. 本地 OCR + 结构化史料库 + 跨日汇稿

- 本地 **PaddleOCR-VL 1.8**（`PP-DocLayoutV4` + MLX 8bit）：双 venv 隔离、批处理时临时拉起 `mlx_vlm.server` 并在结束后按进程组回收，平时零常驻内存。同版面转录字数比旧版缩略图 VLM 方案提升约 **10 倍**。
- **SQLite 史料库**（`src/archive/archive-db.js`，内置 `node:sqlite`）：全版 7 类结构化文章、OpenCC 繁转简归一实体，自定义 CJK bigram FTS5 分词，单日事件检索与中文关键词检索均为毫秒级。
- **事件发生日归档**（`src/archive/knowledge.js`）：民国电讯常见 1–7 天见报滞后，按 `event_date` 跨日查库召回滞后报道，配合历史年表锚定防漏与 14 天语义去重，再按当日要闻生成正式新闻体摘要。

### 4. Cloudflare Workers + Static Assets + D1 全报上站与交互舆图

- **静态 + D1 混合边缘架构**：`npm run build:public` 产出静态日页、交互舆图、480w/1280w WebP 与静态资源（`/media/*` 一年不可变缓存直出免费边缘 CDN）；`npm run d1:sync:remote` 按公开日期窗口增量幂等同步本地 `archive.sqlite` 至 Cloudflare D1（`bainian-archive`，按日期批次内容指纹跳过未变化日期，避免整窗重写撞上 D1 每日 10 万行写入上限），由边缘 Worker 结合 Cloudflare Edge Cache 提供毫秒级 SSR：
  - **单条 SEO 永久页**（`/article/<short_id>/<title_slug>/`）：短 ID + 语义标题 slug（旧短链自动 301 至规范路径），展示结构化摘要、完整 OCR 原文、人物/机构/地点实体标签、相邻条目与原报入口，并注入 `NewsArticle` JSON-LD；
  - **版面图文双向联动阅读器**（`/day/<date>/<paper_slug>/<edition_no>/`）：在高清原报扫描图上基于 `bbox_1000` 坐标叠加红框热区，点击报面自动定位左侧条目，点击条目高亮并聚焦原报对应区域；
  - **中文 bigram FTS5 跨日全文检索**（`/search`）：基于 OpenCC 繁转简与 bigram 分词，支持跨日搜索人名、地名、物价、老广告，并可按报纸与 7 类体裁筛选；
  - **动态 Sitemap Index 与日页全报内链**：`/sitemap.xml` 动态汇总 `sitemap-core.xml` 与分页 `sitemap-articles-*.xml`，同时静态日页 `/day/<date>/` 自动挂载当日全报版面与精选条目内链；
  - **安全隔离**：仅放行只读 `/api/catalog/day/<date>`，其余 `/api/*` 路径一律由 Worker 返回 `404`。
- **民国历史交互舆图 `/map/`**：省域底图、军阀派系势力消长、军事线路、根据地精细县域轮廓，支持时间轴播放与事件筛选，与当日要闻同屏联动。

---

## 历史补库、Colab OCR 与开放数据集

长期目标是将能获取到的 **1911–1949 年主流报纸逐步文本化**。目前持续补库，并非已经完整收齐全部年份与报刊。首页继续展示「百年前的今天」，已经整理好的其他日期也可从归档与回溯入口浏览。

- **[报海回溯](https://bainian.today/backfill/)**：历史整版 OCR 全文，保留报刊、日期、版次与原报来源。
- **[百年舆图城志](https://bainian.today/city/)**：首批覆盖北京、上海、沈阳及辽宁、杭州、南京、广州的历史地图与影像，支持来源追溯及可用 IIIF 图像深度缩放。
- **[Hugging Face 数据集](https://huggingface.co/datasets/mengxyHF/minguo-newspapers-bainian)**：`daily_articles`（结构化文章）、`backfill_ocr_pages`（整版 OCR）、`historical_atlas`（舆图与影像元数据）。数量以数据卡的最新导出快照为准。
- **[机器可读目录](https://bainian.today/llms.txt)**：文章、回溯版面、城市及舆图页面提供 `/index.md` 或 Markdown 内容协商入口。

抓取与 OCR 采用独立队列，原图归档后由识别任务分批处理，支持断点续跑。`scripts/backfill-inventory.mjs` 盘点目录，`src/gazetteer/collectors/newspaper-mh.js` 提供全版抓取，`scripts/backfill-ocr-colab.mjs` 在 Colab 上运行 CUDA/vLLM PaddleOCR-VL，回传文字和版面坐标。Colab 批次默认 50 页，支持模型热会话复用、上传重试、断连探活、超时和余额保护。GPU 分配具有不确定性，不保证固定吞吐或完工时间。

**OCR 结果未经全量人工校对。** 制作图文、视频时，对实际使用的资料回看原报并精校；通过 `npm run ocr:verify` 保存独立校正记录、回写文章与全文索引，重新编目时保留校正结果。HF 导出提供 `ocr_verified` 和 `verified_by` 字段。引用人名、金额和具体史实时，请核对影印原件。

```python
from datasets import load_dataset

articles = load_dataset("mengxyHF/minguo-newspapers-bainian", "daily_articles", split="train")
pages = load_dataset("mengxyHF/minguo-newspapers-bainian", "backfill_ocr_pages", split="train")
atlas = load_dataset("mengxyHF/minguo-newspapers-bainian", "historical_atlas", split="train")
```

```bash
# 导出 JSONL；仅在明确要上传时使用 hf:publish（需先配置自己的 HF CLI 登录）
npm run hf:export
npm run hf:publish

# Colab CLI 需独立安装并完成自己的账号授权；先检查参数，再运行批次
node scripts/backfill-ocr-colab.mjs --help
```

存储路径通过 `GAZETTEER_WORKSPACE`、`GAZETTEER_DB_PATH`、`BACKFILL_DB_PATH`、`BACKFILL_SCANS_DIR`、`BACKFILL_OCR_DIR`、`OCR_TMP_DIR` 配置。分布式节点需自行设置协调器地址、认证令牌和 `GAZETTEER_NAS_HOST`，仓库不包含生产部署配置。HF 发布前将 `HF_DATASET_REPO` 设置为自己的数据集仓库。

---

## 快速开始

### 1. 环境要求

- **Node.js ≥ 22.5**（`src/archive/archive-db.js` 使用内置 `node:sqlite`；不需要 SQLite 索引时可降低版本要求）
- 推荐安装 `cwebp`（`brew install webp`）以获得最佳 WebP 压缩率
- 如需本地 PaddleOCR-VL 1.8（Apple Silicon Mac），准备独立的 Paddle Python 环境与 MLX Python 环境并在 `.env` 指定路径；未配置时自动回退云端 VLM

```bash
npm install
npx playwright install chromium
cp .env.example .env
```

### 2. 配置 `.env`

`.env.example` 内附完整注释，常用配置：

```env
# 文本模型（OpenAI 兼容接口 / Google Gemini / 任意网关）
LLM_PROVIDER=openai
LLM_BASE_URL=https://your-llm-gateway/v1
LLM_API_KEY=your_api_key
LLM_MODEL=auto/deepseek-flash
KNOWLEDGE_MODEL=auto/deepseek-v4-pro

# 阶段一本地 OCR（可选：PaddleOCR-VL 1.8 = PP-DocLayoutV4 + MLX 8bit）
OCR_ENGINE=auto
# OCR_PADDLE_PYTHON=/path/to/paddle-venv/bin/python
# OCR_MLX_PYTHON=/path/to/mlx-venv/bin/python
# OCR_PADDLE_MODEL=mlx-community/PaddleOCR-VL-1.8-8bit

# 阶段 2.5 切片定位（默认 OCR-layout 优先，干净命中零视觉调用）
NEWS_CLIP_LAYOUT_FIRST=1
NEWS_CLIP_LAYOUT_SKIP_SANITY=1

# 阶段三 SQLite 史料库与跨日 event_date 查库
KNOWLEDGE_USE_ARCHIVE_DB=1
ARCHIVE_EVENT_MAX_LAG_DAYS=10

# 公网发布规则（站点公开展示的起始日期；可按需调整）
PUBLIC_SITE_URL=https://bainian.today
PUBLIC_SINCE_DATE=1926-11-29
PUBLIC_UNTIL_TODAY_100=true
```

### 3. 登录史料平台（可选）

两处公开馆藏通常可免登录直采（`REQUIRE_AUTH=false`）。需要保存登录态时：

```bash
npm run auth                            # 中国国家图书馆 (sso1.nlc.cn)
npm run auth -- --source modernhistory  # 抗日战争与近代中日关系文献数据平台
```

---

## 常用命令

```bash
# 抓取「百年前的今天」（默认取当天减 100 年）
node src/archive/index.js --today-100
node src/archive/index.js --today-100 --days 7          # 预抓未来 7 天

# 指定日期、报纸、版次与数据源
node src/archive/index.js --date 1926-12-15 --paper 申报,大公报,益世报 --editions 1-4
node src/archive/index.js --date 1919-05-05 --paper 益世报 --source nlc

# 阶段一：单日版面 OCR 转录（优先本地 PaddleOCR-VL，落盘 ocr-layout 坐标）
node src/archive/summarizer.js --ocr 1926-12-15

# 阶段三：全版文章结构化编目 + SQLite / FTS5 索引
npm run catalog -- --date 1926-12-15
npm run catalog -- --from 1926-12-15 --to 1926-12-31
npm run catalog -- --rebuild-db                 # 从每版 JSON 真源重建 archive.sqlite
npm run catalog -- --search "孙传芳"             # CJK bigram FTS5 全文检索

# 阶段二 & 2.5：拆条、v3 切片定位与汇稿
node src/archive/summarizer.js --parse-items 1926-12-15
node src/archive/summarizer.js --clip-items 1926-12-15 --only-selected
node src/archive/summarizer.js --digest 1926-12-15 --style x

# 每日全链路（仅本地跑完抓报 / 编目 / 汇稿 / 切片 / 静态构建，不部署）
npm run daily -- --no-deploy

# 构建静态站、同步 D1 结构化档案并部署到 Cloudflare
npm run build:public        # 产出 dist-public/
npm run d1:sync:local       # 同步公开窗口 archive.sqlite + FTS5 到本地 D1
npm run d1:sync:remote      # 增量同步到远程 Cloudflare D1（已接入 npm run daily，只重写内容变化的日期批次）
#   --dry-run 只生成 SQL 不写入；--force 忽略增量状态整窗重写
#   --mark-synced 仅记录批次指纹（远端已与本地一致时引导增量状态，不发写请求）
#   增量状态文件：output/.d1-sync-state.json（不入 Git）
npm run test:archive-site   # 运行 D1 档案路由、URL 规范化与 FTS5 查询单测
npm run cf:dev              # 本地模拟 Workers + D1 预览
npm run cf:deploy           # 构建静态资源并部署 Worker 到 Cloudflare
```

> 自部署提示：首次部署到自己的 Cloudflare 账号前，请执行 `npx wrangler d1 create bainian-archive` 并将生成的 `database_id` 替换到 [wrangler.jsonc](wrangler.jsonc) 中，再运行 `npm run d1:sync:remote` 与 `npm run cf:deploy`。

公网只读接口：

- 当日最新汇总：`https://bainian.today/today.json`
- 单日归档汇总：`https://bainian.today/day/1926-12-17/digest.json`
- 单日全报编目：`https://bainian.today/api/catalog/day/1926-12-17`
- 跨日全文检索：`https://bainian.today/search?q=孙传芳`

---

## 目录结构

```text
src/shared/           共用工具、日期窗口与文字归一化
src/archive/          抓取、OCR、文章编目、检索及精校回流
src/site/public/      静态建站、D1 同步与媒体处理
src/site/cloudflare/  Workers 路由、全文搜索、图文阅读器与舆图页面
src/gazetteer/        历史资料采集、分布式队列与资料索引
scripts/              Colab OCR、历史补库、HF 导出及图像处理
config/               数据源配置
migrations/           D1 数据库迁移
data/                历史节点与地图数据
```

---

## 数据来源与开源边界

- **史料影像来源**：[中国国家图书馆](http://read.nlc.cn/) 与[抗日战争与近代中日关系文献数据平台](https://www.modernhistory.org.cn/) 的公开馆藏影印。代码以 MIT 协议开源；报纸影像与原文史料的版权归原馆藏机构及权利人所有，本项目仅作历史研究与学习用途，请勿商用或批量转载影像。
- **公网站点范围**：代码支持 1911–1949 全区间抓取与建站；首页按「百年前的今天」日更，归档与回溯栏目同时开放已整理好的其他日期；具体日期范围可通过 `PUBLIC_SINCE_DATE`、`PUBLIC_UNTIL_TODAY_100` 配置。
- **内外隔离**：本项目仓库只包含报纸采集、OCR、编目、切片与静态建站核心代码，不含任何个人账号凭证、运营自动化脚本或私有配置；站点构建产物中不包含管理接口与密钥。

---

## 参与贡献

欢迎 Issue 与 PR：新增报纸源、改进切片定位与 OCR 提示词、补充舆图历史数据、修复渲染问题都非常有价值。提交前请先开 Issue 描述场景，PR 中附上你验证过的日期与版次。

如果这个项目对你有帮助，欢迎点一个 ⭐ Star 让更多人看到百年前的报纸。

## License

[MIT](LICENSE) © 2026 mengxy
