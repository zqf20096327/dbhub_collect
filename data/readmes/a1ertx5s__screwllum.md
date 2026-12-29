# ![Screwllum · 面向授权安全测试的本地优先 AI 工作区](docs/assets/banner.png)

<p align="center">
  <strong>简体中文</strong> · <a href="README.en.md">English</a>
  &nbsp; | &nbsp;
  <a href="#快速开始">快速开始</a> · <a href="docs/deployment.md">部署指南</a> · <a href="docs/architecture.md">架构</a> · <a href="https://github.com/a1ertx5s/screwllum/releases">版本发布</a>
</p>

**Screwllum** 让你在一个会话里跟进多项授权安全测试。你可以向 Pi Engine 询问整体进度，也可以进入某个任务，查看 Planner 的分工、各个 Worker 的执行记录，以及哪些操作还在等你审批。每个任务都有独立的预算、证据和报告版本。

![任务详情演示。两名 Worker 正在执行，Worker 03 等待写入审批，右侧会话显示对应申请。](docs/assets/task-detail.png)

<p align="center">
  演示数据 &nbsp; · &nbsp; <a href="docs/assets/dashboard.png">工作台</a> &nbsp; · &nbsp; <a href="docs/assets/sessions.png">多任务会话</a> &nbsp; · &nbsp; <a href="docs/assets/reports.png">报告中心</a>
</p>

## 快速开始

先获取源码。下面三种方式任选一种，命令均在仓库根目录执行。

```bash
git clone https://github.com/a1ertx5s/screwllum.git
cd screwllum
```

| 我想要 | 运行环境 | 默认地址 |
| --- | --- | --- |
| [用示例数据体验界面](#本地演示) | Node.js ≥ 22.19、pnpm 10.32.1 | [127.0.0.1:5173](http://127.0.0.1:5173) |
| [部署完整工作区](#docker-compose) | Docker Engine、Docker Compose v2 | [127.0.0.1:3840](http://127.0.0.1:3840) |
| [从源码运行](#本机运行) | macOS 或 Linux、Node.js ≥ 22.19、pnpm 10.32.1 | [127.0.0.1:3840](http://127.0.0.1:3840) |

### 本地演示

```bash
pnpm --dir screwllum-ui install --frozen-lockfile
pnpm --dir screwllum-ui dev
```

演示版在浏览器中用 MSW 模拟接口，无需后端或 API Key。端口被占用时，请使用 Vite 输出的地址。

1. 打开[双任务会话](http://127.0.0.1:5173/#/sessions/nebula)，在「星云商城安全评估」和「开放平台 API 复核」之间切换，查看同一会话中的不同任务。
2. 进入[任务详情](http://127.0.0.1:5173/#/tasks/TSK-2026-048)，点击 Planner 或 Worker 查看只读记录。图中 Worker 03 的申请也能在审批中心找到。
3. 在[安全发现](http://127.0.0.1:5173/#/issues?status=candidate)中回查证据并提交复核，再到[报告中心](http://127.0.0.1:5173/#/reports/TSK-2026-048)查看历史版本，下载 Markdown 或 JSON。

还可以单独体验[首次初始化](http://127.0.0.1:5173/?setup=1#/setup)。演示环境请使用虚构数据，勿填写真实密钥。

> [!WARNING]
> 完整工作区仅供单人本机使用。Web 服务没有登录鉴权、用户隔离或 TLS，Pi Bash 工具没有操作系统级沙箱。请保留回环地址绑定，只在明确授权、可信且隔离的实验环境中运行任务。使用前请阅读[安全边界](#安全边界)。

### Docker Compose

```bash
docker compose up -d --build
docker compose ps
```

容器健康后打开 <http://127.0.0.1:3840>，按[首次初始化](#首次初始化)配置模型。网页和 API 由同一个容器提供，宿主机无需安装 Node.js。

- 停止服务用 `docker compose down`，再次启动用 `docker compose up -d`。默认命名卷 `screwllum-data` 挂载到 `/data`。**停止时加 `-v` 会删除数据卷。**
- 端口冲突时可用 `SCREWLLUM_PORT=3910 docker compose up -d --build`，然后打开 <http://127.0.0.1:3910>。更多选项见 [Compose 部署指南](docs/deployment.md#2-docker-compose-部署)。

### 本机运行

后端和前端分别维护依赖和锁文件。请使用 `build:live` 构建连接真实 API 的页面，默认的前端 `build` 会打包演示版。

```bash
pnpm install --frozen-lockfile
pnpm --dir screwllum-ui install --frozen-lockfile
pnpm build
pnpm --dir screwllum-ui build:live
node apps/server/dist/src/index.js --home "$HOME/.screwllum" --port 3840
```

打开 <http://127.0.0.1:3840>。服务默认从当前目录下的 `screwllum-ui/dist` 加载页面。在其他目录启动时，用 `--static-dir` 指定构建产物的绝对路径。

## 首次初始化

1. 填写服务商名称、协议和可信的接口地址。支持 OpenAI 兼容协议、OpenAI Responses、Anthropic Messages 和 Ollama。无需认证的本地网关可以留空 API Key。
2. 点击**获取模型列表**。服务端会把填写的密钥发往该地址。若服务商不支持列出模型，可手动添加模型编号。
3. 统一使用一个模型，或分别为 Pi Engine、Planner 和 Worker 分配模型。核对每个新任务的默认预算（`workers=3`、`turns=15`、`calls=70`）后完成初始化。

以后可在**系统设置**中更换密钥、调整模型分配和任务默认值。遇到连接问题可查阅[初始化指南](docs/deployment.md#5-首次初始化)和[常见问题](docs/deployment.md#10-常见问题)。

## 会话自动续跑

在独立的 **AI 会话** 页面，发送按钮左侧有一个 **自动续跑** 开关。它默认关闭，按会话保存。开启时，如果没有任务正在运行或收尾，Pi 会排队回复一次。之后，当引擎暂停任务或任务结束，且会话里已没有运行或收尾中的任务时，Pi 会再次跟进。手动暂停任务不会触发回复。

自动续跑没有轮数上限，等待任务状态变化时不会反复调用模型。**停止回复** 只停止本轮。关闭开关会取消排队中和正在生成的自动回复，手动发起的回复和后台任务会继续。详见[自动续跑说明](docs/plans/frontend/api/auto-continue-integration.md)。

## 数据与备份

默认数据目录为 `~/.screwllum`，可用 `--home` 或 `SCREWLLUM_HOME` 指定。容器内对应 `/data`。

| 路径 | 内容 |
| --- | --- |
| `screwllum.db` | SQLite 数据库，保存会话、任务、授权、审批、发现、知识库与设置 |
| `pi/models.json` | 模型服务配置和**明文 API Key**，文件权限为 `0600` |
| `chat/`、`artifacts/` | 会话记录与上传附件 |
| `evidence/`、`reports/` | 按 SHA-256 存储的证据正文和各版本报告 |

备份前先停止服务，复制**整个数据目录**。单独复制运行中的 `.db` 文件可能遗漏尚未写回的数据和外部文件。请妥善保管包含密钥、对话和证据的备份，详见[数据目录](docs/deployment.md#6-数据目录与模型配置)及[备份、恢复与升级](docs/deployment.md#8-备份恢复与升级)。

## 安全边界

- **只允许本机访问。** 保留宿主机 `127.0.0.1` 绑定，不要将 Web 服务直接暴露到局域网或公网。
- **保留人工审批，隔离运行环境。** Host 检查授权范围、时间窗、风险和预算。自动审批会跳过人工确认。Pi Bash 缺少命令白名单、目标参数过滤和网络出口隔离。
- **确认哪些数据可以发送给模型。** 使用远程模型时，相关上下文会发往所选服务商。避免使用生产凭据或提交敏感材料到 Git。
- **核对授权与证据。** 运行前确认书面授权、目标和时间窗。对照原始证据复核 AI 提出的发现，再决定是否纳入报告或对外分享。详见[完整安全说明](docs/deployment.md#9-安全边界)。

## 开发与文档

[Web 服务](apps/server) 使用 Fastify，同时托管 [React 前端](screwllum-ui) 和 [Web API](packages/web-api)。[Host](packages/host) 管理任务生命周期和审批，[Pi 运行时](packages/plugin-pi) 负责模型及 Worker 调用。命令行入口见 [CLI](apps/cli) 和 [YAML 示例](examples)。

按[本机运行](#本机运行)安装两套依赖后，启动后端，再在另一个终端执行 `pnpm --dir screwllum-ui dev:live`。开发页面默认在 `5174` 端口，通过代理连接 `3840` 上的 API。

```bash
pnpm test
pnpm --dir screwllum-ui typecheck
pnpm --dir screwllum-ui test
pnpm --dir screwllum-ui api:check
```

浏览器测试需要 Chrome。`pnpm --dir screwllum-ui test:e2e` 验证演示模式，`pnpm --dir screwllum-ui test:live` 使用隔离后端和模拟模型。详见[前端开发说明](screwllum-ui/README.md)。

- [架构与运行时](docs/architecture.md) · [部署与运维](docs/deployment.md)
- [OpenAPI 契约](docs/plans/frontend/api/openapi.auto-continue.yaml) · [模型配置接口](docs/plans/frontend/api/model-setup-integration.md) · [前端变更日志](docs/plans/frontend/CHANGELOG.md)
- [TSecBench 无人值守命令行容器](docs/tsecbench/README.md)
- [Screwllum v0.1.1](https://github.com/a1ertx5s/screwllum/releases/tag/v0.1.1) 对应 Web API 草案 `0.10.0-auto-continue.1`，共 95 个操作。应用和接口契约各自维护版本号。

## 许可证

[Apache License 2.0](LICENSE)
