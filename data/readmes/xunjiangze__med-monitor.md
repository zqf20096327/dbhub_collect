# med-monitor — 智慧医疗数据监控与告警系统

> Web 安全课程大作业：自建一套可运行的 Web 应用，复现并修复一个真实 CVE 漏洞。
> 仓库当前处于**初始化阶段**，功能代码按《任务分工手册》D1–D8 依门禁逐步合入。

## 项目简介

面向病区医护人员的体征监控与告警平台：患者管理、体征数据模拟上报、实时监控看板、告警规则与通知模板、告警处置、用户管理与操作日志。
安全实验部分在通知模板预览功能上复现 **CVE-2019-8341（Jinja2 模板注入）**，随后修复并回归验证。

## 技术栈

| 层 | 选型 |
|---|---|
| 后端 | Python 3 + Flask 3.0.3（服务端渲染 + JSON API） |
| 数据库 | SQLite（`data/medical.db`） |
| 前端 | 原生 HTML/CSS/JS + Vue 3.4.38 + Chart.js 4.4.1（全部本地文件，不引用 CDN） |
| 部署 | Nginx 反向代理，同时开放 HTTP 80 与 HTTPS 443（自签证书） |
| 测试 | pytest |

## 快速开始

> G1（`g1-contract`）交付后以下命令即可跑通，详细步骤见 `docs/任务说明手册.md` §3。

```bash
python -m venv .venv
# Windows Git Bash: source .venv/Scripts/activate ｜ PowerShell: .\.venv\Scripts\Activate.ps1
source .venv/Scripts/activate
python -m pip install -r requirements.txt

python -m app.seed          # 首次运行：建库、建表、写入种子数据（幂等）
python run.py               # 启动，默认 http://127.0.0.1:5000
python simulator/simulator.py   # 另开终端：模拟体征上报（每 3 秒一次）
pytest -q                   # 运行测试
```

- 默认账号、端口、设备令牌等以仓库根目录 `README` 后续更新及 `config.py` 为准（初始默认账号见手册 §6.3）。
- 正式演示通过 Nginx 的 80/443 访问，部署说明见 `deploy/DEPLOY.md`（由 E 编写）。

## 目录结构

```text
app/          后端：蓝图、数据库、公共函数、通知模板（漏洞基线）
templates/    页面模板
static/       样式、脚本、本地前端库
simulator/    体征数据模拟器
tests/        pytest 测试
deploy/       Nginx 配置、自签证书脚本、部署说明
docs/         手册、接口表、安全实验证据
report/       实验报告草稿与截图
data/         运行时数据库（不入库）
```

## 文档

| 文档 | 说明 |
|---|---|
| [docs/任务说明手册.md](docs/任务说明手册.md) | 唯一技术契约：环境、目录、错误码、接口、页面、漏洞、部署、验收 |
| [docs/任务分工手册.md](docs/任务分工手册.md) | A–E 分工、G1–G8 门禁、D1–D8 计划、各角色子 Agent 启动指令 |
| [docs/API接口表.md](docs/API接口表.md) | 接口总表（G1 起维护） |
| [docs/security/](docs/security/) | CVE-2019-8341 的 PoC、请求响应、修复说明 |

## 小组分工

| 角色 | 负责内容 |
|---|---|
| A | 组长 / 架构与契约 / 认证与基础后端（用户、日志、规则、通知模板）/ 报告统稿 |
| B | 核心业务后端（患者、体征、看板汇总、告警引擎、模拟器） |
| C | 前端基础与核心页面（公共布局、登录注册、监控看板、患者管理） |
| D | 业务前端页面与走查（规则模板、告警中心、用户管理、操作日志） |
| E | 安全攻防与部署（漏洞复现与修复、Nginx/HTTPS、最终验收） |

## 说明

- 所有患者数据均为虚构，仅用于课程实验。
- 安全漏洞代码仅存在于实验分支与 `v1.0-vuln` 标签，修复后由 `v1.1-fixed` 起不再包含可利用入口。
