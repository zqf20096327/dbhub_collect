<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/brand/tableflow-dark.svg">
    <img src="docs/images/brand/tableflow-light.svg" width="308" alt="TableFlow">
  </picture>
</p>

<p align="center"><strong>Ideas flow. Agents flow. TableFlow.</strong></p>
<p align="center">一个人，三个 AI Agent，一张开源研发看板。</p>

<p align="center">
  <a href="https://github.com/logan0116/tableflow/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/logan0116/tableflow/actions/workflows/ci.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-21843B.svg"></a>
</p>

<p align="center">
  <a href="#快速开始">快速开始</a> ·
  <a href="examples/todo-cli/README.md">跑通第一个版本</a> ·
  <a href="docs/three-agent-playbook.md">三个 Agent 怎么配合</a> ·
  <a href="#本地开发">本地开发</a>
</p>

[![播放 53 秒演示。AI 说改好了，一按 F5 又白了？三个 Agent 接手修复深色模式。](docs/video/tableflow-f5-cover.png)](https://www.bilibili.com/video/BV1PN27zdEce/)

<p align="center"><a href="https://www.bilibili.com/video/BV1PN27zdEce/"><strong>▶ 在 B 站看 53 秒演示</strong></a> · <a href="docs/video/README.md">全部演示</a></p>

## 谁按过那次 F5？

开发 Agent 说深色模式改好了，截图里也是黑的。你一刷新，页面又白了。

**TableFlow 是一张可以自己部署的研发看板。** 你确认「刷新后记住深色模式」这条需求。领队让开发登记、排进版本，再让测试提前写好验收场景。开发交付后，测试在独立会话里打开浏览器、按下 F5，留下刷新前后的证据。

第二天换个会话，打开版本详情，就能查到这条需求进了哪一版、谁测过、结果如何，还有什么挡着发布。

## 三个 Agent 怎么交接

你定需求，也决定何时发布。**领队**只读看板，每次派单前先核对上一步的结果。开发和测试各用自己的项目凭据，按顺序点亮六盏灯。

| 版本节点 | 领队派给谁 | 交接时要看什么 |
| --- | --- | --- |
| ① 版本需求设计 | 开发 | 写清刷新后应保留所选主题，以及首次打开时的默认行为 |
| ② 测试设计 | 测试 | 把切换、刷新、重新打开页面等场景列入本版用例清单 |
| ③ 开发 | 开发 | 实现主题保存与恢复，提交代码和单测结果 |
| ④ 开发验收 | 开发 | 对照规格逐项检查，确定测试版本，冻结用例清单 |
| ⑤ 测试 | 测试 | 从实际页面操作，逐条记录结果和证据 |
| ⑥ 测试验收 | 测试 | 检查遗漏和失败，给出验收结论 |

例如，领队看到「已设计 5 条 · 已执行 0 条」，就知道测试还没跑。即使已执行 5/5，也要看每条结果。**六灯全绿后，发布仍由你决定。**

![todo-cli 的版本管理页。v0.1.0 六灯全绿，5 条用例全部执行，发布状态仍为计划中。](docs/images/todo-cli/01-final-board.png)

上图来自 [todo-cli 实操示例](examples/todo-cli/README.md)。回到项目概览，还能看到进行中的版本、待处理需求和缺陷。打开历史版本，可以从当时的范围一路查到每条用例的执行记录。

## 快速开始

### 先在本机打开看板

准备 Git、Docker、Bash 和 curl。克隆仓库后，在同一个终端里构建镜像。按提示输入自己保存的随机管理口令，至少 8 位。

```bash
git clone https://github.com/logan0116/tableflow.git
cd tableflow
docker build --build-arg GIT_SHA="$(git rev-parse --short HEAD)" -t tableflow:local .

read -rsp 'TableFlow 管理口令：' TABLEFLOW_ADMIN_TOKEN && echo
export TABLEFLOW_ADMIN_TOKEN
docker run --detach --name tableflow \
  --publish 127.0.0.1:8090:8090 \
  --volume tableflow-data:/data \
  --env TABLEFLOW_AUTH_MODE=enforced \
  --env TABLEFLOW_ADMIN_TOKEN \
  tableflow:local
unset TABLEFLOW_ADMIN_TOKEN
curl -fsS --retry 10 --retry-all-errors --retry-delay 1 http://127.0.0.1:8090/api/health
```

健康检查返回 `"status":"ok"` 后，打开 [本机看板](http://127.0.0.1:8090/)。首次使用空数据卷时，容器会载入示例数据。重启用 `docker start tableflow`，数据保存在 `tableflow-data` 卷中。

> 默认业务读接口无需登录。上面的端口只对本机开放。跨机器使用时，先配置受信网络、HTTPS 和访问控制，再让各会话连接。[安全部署说明](SECURITY.md)

### 再让三个 Agent 接手一条需求

用 Python 3.11+ 和支持技能的三个独立会话即可。教程以 DSH 为例。TableFlow 保存协作记录，模型和会话由你提供。你可以手动转发领队的派单，也可以给领队接入终端调度工具。

**[跟着 todo-cli 教程跑完六个节点 →](examples/todo-cli/README.md)**　给 `list` 加一个 `--json` 参数，并验证原来的纯文本输出照常工作。教程包含初始化命令、三段开场提示词、每次交接的看板截图和实测示例。

已有项目可以从这条领队提示词开始，先把已初始化的项目环境配好，再换成自己的需求。

```text
你是领队，请加载 tf-two-agent-lead，只读核对当前项目、在途版本和未解决缺陷。
我切到深色模式后，一按 F5，页面又变白了。请先查有没有登记过这个问题。
给我下一条发给开发的消息，再告诉我准备让测试怎么证明它修好了。
每次交接都回读看板。有阻塞就告诉我缺什么，等我决定是否发布。
```

## 项目接入

- **代码与 CI**　继续使用现有的 Git 仓库、Issues 和 CI。把实测文件路径或 CI 产物链接记入对应的用例执行记录。部署沿用自己的流程。
- **身份与权限**　[领队](skills/tf-two-agent-lead/SKILL.md)只读，开发与测试分别持有自己的 Key。人通过页面查看业务记录，由各角色的[技能](skills/)执行受管写入。
- **验收与历史**　新项目使用 [board@8](docs/rules/contracts/board@8.yaml) 和 [protocol@5](docs/rules/contracts/protocol@5.md)。需求对象不再设测试状态，开发完成看 `done`，测试结论查用例记录和缺陷。[tf-test-check](skills/tf-test-check/SKILL.md) 负责测试验收。旧契约保留只读兼容，升级需显式迁移。

## 本地开发

后端使用 Python 3.11+、FastAPI 和 SQLite WAL，前端使用 React、TypeScript、Vite 和 TanStack Table。准备 Bash、uv、Node.js 24、npm 和 curl，在仓库根目录运行以下命令。

```bash
uv sync --frozen --directory backend
npm --prefix frontend ci
if [ ! -e data/tableflow.db ]; then
  cp data/demo-seed.db data/tableflow.db
fi
TABLEFLOW_AUTH_MODE=enforced bash scripts/dev.sh --no-seed
```

打开 [前端](http://127.0.0.1:5173/) 或 [API 文档](http://127.0.0.1:8000/docs)。需要初始化项目时，在启动前设置 `TABLEFLOW_ADMIN_TOKEN`，并把技能的 `TF_BASE` 指向 `http://127.0.0.1:8000`。

<details>
<summary>本地检查命令</summary>

```bash
(cd backend && .venv/bin/python -m pytest -q)
(cd backend && .venv/bin/ruff check .)
(cd frontend && npx tsc --noEmit && npm test && npm run build)
python3 scripts/contrast_check.py
```

完整检查见 [CI 工作流](.github/workflows/ci.yml) 和 [AGENTS.md](AGENTS.md)。

</details>

正式支持 Docker 和源码运行。Node 启动器与 DSH 插件尚未提供，[wheel 独立安装的支持范围](specs/150-wheel-template-resources/delivery-review.md)仍待确认。

## 更多文档

[协作手册](docs/three-agent-playbook.md) · [配置与常见问题](examples/todo-cli/README.md#配置与常见问题) · [文档索引](docs/README.md) · [现行规则](docs/RULES.md) · [项目宪法](.specify/memory/constitution.md) · [发布规程](docs/release-process.md) · [变更记录](CHANGELOG.md) · [贡献指南](CONTRIBUTING.md) · [MIT 许可](LICENSE)
