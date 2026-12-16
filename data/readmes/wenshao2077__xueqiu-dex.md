# 雪球股神图鉴 · 宝可梦投研雷达 (`xueqiu-dex` v0.5)

> 复古 16-bit 宝可梦像素图鉴机 × 雪球防踩坑与投研能力圈雷达 —— 为 **WorkBuddy、Antigravity、Cursor、Cherry Studio、Claude Desktop** 等 AI 客户端打造，基于用户本人 Chrome/Edge 扫码登录，按需单人分析雪球博主含金量。

---

## 核心特性

1. **复古 16-bit 宝可梦像素图鉴机工作台**
   - 赤红 / 黑曜双机壳、灰白嵌框（bezel）、可点十字方向键（D-pad）、CRT 扫描线右屏、8-bit WebAudio 音效、大师球像素标签页图标。
   - **18 只 16×16 原创像素神兽 × 6 大像素栖息地 × 6 件像素圣物 × 25% 异色闪光**（UID 确定性铸造；触及含水预警自动切换为「泡沫水史莱姆」）。
   - **标准 `63:88` 3D 全息实体闪卡**：8 种实体闪膜折射（斜碎冰闪、菱格碎钻、星云漩涡等）+ 零重绘 CSS 变量跟手倾斜 + 180° 翻背查看六维能力雷达、进化履历与 24h 发帖生物钟。
2. **跨年度深挖验身 + 0–100 严格金字塔防踩坑评级**
   - 近期连续 4 页 + 跨年度分层锚点跳页采样（最高穿透历史第 200 页）+ 2 页原创专栏 + 最多 6 只跨年提及标的 `800` 日线客观走势对照。
   - 严苛扣分反水军：纯观点无实盘组合标注「纯观点·未验盘」，高粉搬运水号触发警告并降维；真实 SP/ZH 组合拉取日度净值重算**真实最大回撤**（`UR ≥90 / SSR ≥80 / SR ≥65 / R ≥45 / N <45`）。
3. **1:1 实体闪卡晒卡工坊（2× 高清 PNG）**
   - 默认第一优先级导出 **「纯享实体闪卡」**（支持 `正面单卡 63:88` 与 `正+背双面收藏卡`），另附 `体检长图` 与 `双人 PK 卡`，支持一键复制剪贴板或下载 PNG。
4. **独立常驻本地后台引擎 + 单人草丛偶遇 + 8 流派拆卡包 + PK 擂台**
   - 通过 `xueqiu-dex serve` 启动独立常驻 `127.0.0.1` 工作台守护进程（随机端口 + CSRF Token + Host 校验），脱离 AI 对话生命周期限制，点「大师球定向验身」永不断连。
   - 所有卡片与缓存仅保存在本地 `~/.xueqiu-dex/`（可设 `XUEQIU_DEX_HOME`）。

---

## 零门槛安装与接入（支持 WorkBuddy 与主流 MCP 客户端）

已预先打包完整的单文件前端 `app.html` 在 Python Wheel 内，**安装与使用无需 Node.js 环境**。前置仅需：Python/uv 工具链（`uvx`）+ 本机 Google Chrome 或 Microsoft Edge。

### 方式 A：WorkBuddy 技能包一键导入（推荐新手与内测朋友）

1. 在 [Releases 页面](https://github.com/wenshao2077/xueqiu-dex/releases) 下载 `xueqiu-dex-skill-v0.5.0.zip`（或在 WorkBuddy 公共技能市场搜索 **「雪球股神图鉴 / xueqiu-dex」** 一键安装）。
2. 导入 WorkBuddy 技能后，对 WorkBuddy 说一句 **「帮我启用并打开雪球股神图鉴」**，技能内的 [setup_mcp.py](skills/xueqiu-dex/scripts/setup_mcp.py) 会自动检查 `uvx` 并把本仓库 MCP 配好，随后调用 `open_web_workbench` 打开图鉴工作台。

### 方式 B：免克隆 `uvx` 直连 MCP（极简一行配置）

如果还没安装 `uv`，先安装（Windows PowerShell：`irm https://astral.sh/uv/install.ps1 | iex`；macOS/Linux：`brew install uv`）。

直接在 **WorkBuddy / Antigravity / Cursor / Cherry Studio** 的 MCP 配置（如 `~/.workbuddy/mcp.json`）中加入：

```json
{
  "mcpServers": {
    "xueqiu-dex": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/wenshao2077/xueqiu-dex.git",
        "xueqiu-dex"
      ]
    }
  }
}
```

### 方式 C：直接复制发给 WorkBuddy / AI 的一句话安装咒语

> 请帮我安装并开启开源 MCP「雪球股神图鉴」（`https://github.com/wenshao2077/xueqiu-dex`）：
> 1. 检查本机是否已安装 `uv` / `uvx`；如果没有，指导我安装 `uv`；
> 2. 将 `{"xueqiu-dex": {"command": "uvx", "args": ["--from", "git+https://github.com/wenshao2077/xueqiu-dex.git", "xueqiu-dex"]}}` 合并写入 `~/.workbuddy/mcp.json`（保留我原有其他 MCP）；
> 3. 同时把仓库 `skills/xueqiu-dex/` 安装到我的 WorkBuddy 本地技能目录，提示我刷新或重开会话；
> 4. 加载工具后调用 `open_web_workbench` 在浏览器打开图鉴机；如果未登录雪球，调 `login_xueqiu` 弹窗让我扫码。

### 本机开发环境（开发者）

```bash
git clone https://github.com/wenshao2077/xueqiu-dex.git
cd xueqiu-dex
uv sync --extra dev
uv run pytest -v
```

如需修改前端 UI（React 18 + Tailwind v4 + Vite 6）：

```bash
cd web
npm install
npm run build
```

---

## 日常使用与升级

1. **打开工作台**：对 WorkBuddy 说「打开雪球股神图鉴」（内部调用 `open_web_workbench`）。支持 SEP-1865 的宿主可直接用 `open_xueqiu_dex` 原地弹出面板。
2. **扫码登录一次，长期保存**：点右上角「扫码登录雪球」弹起独立 Chrome/Edge 窗口扫码，会话保存在 `~/.xueqiu-dex/browser-profile/`，不会触碰你日常浏览器的密码库。
3. **版本升级**：
   - 使用 `uvx`：在参数前加入 `"--refresh"` 运行一次（或执行 `python skills/xueqiu-dex/scripts/setup_mcp.py --refresh`）；
   - 使用本地克隆：`git pull && uv sync`；
   - 下次调用 `open_web_workbench` 时，旧版本守护进程会自动检测到代码版本或前端构建时间戳变化并平滑重启到新版，不丢失 `~/.xueqiu-dex/dex.db` 内已收集的所有真实卡片。

---

## 合规与防风控边界

- **严格单人按需探测**：每次仅针对用户明确输入的 1 位博主请求公开信息，内置 `2.0–3.1s` 随机抖动 + 每 5 次请求强制冷却 `3.2s` + 触发风控后完整保留已采集部分样本，绝不批量扫全站。
- **不破解任何验证或盗取凭据**：绝不绕过验证码/滑块，绝不读取系统日常 Chrome 密码库，所有数据与图鉴仅保留在本机。
- **投研学习边界**：所有评分、净值回撤与历史标的对照仅用于个人阅读筛选与防踩坑交叉校验，不构成任何投资建议。
