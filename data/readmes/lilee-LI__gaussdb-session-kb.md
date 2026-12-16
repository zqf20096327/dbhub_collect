# GaussDB 会话经验共享工具

开发者从当前会话提炼有证据的经验，发布到知识仓的独立分支。团队沿用已有 MR 审核。另一名开发者同步后，能在 codeagent 中按源码路径、C++ 符号和数据库版本查询。工具在本机运行，无需新增中心服务。

- [Linux 安装、试用和故障恢复](docs/QUICKSTART.md)
- [工程设计](docs/DESIGN.md) · [验收条件](docs/PHASE1-ACCEPTANCE.md) · [验证记录](docs/VERIFICATION.md)
- [读取规则](rules/kb-guide.md) · [session-learn 技能](skills/session-learn/SKILL.md) · [卡片模板](lessons/_template.md)

## 先在临时仓试用

在已准备 Python 3.10+、Git、构建与运行依赖的 Linux 虚拟环境中，从工程根目录执行下面三条命令。

```bash
python -m pip wheel --no-deps --no-build-isolation --wheel-dir dist .
python -m pip install dist/gauss_kb-0.1.1-py3-none-any.whl
python examples/verify_installed.py
```

验证脚本只在临时目录创建本地 bare 仓和两份克隆，模拟审核合入。预期结果为 `hits: [0, 1]`、`wrong_version_hits: 0` 和 `developer_worktrees: unchanged`。演示卡片单独存放在 `examples/`，不会进入正式检索。

## 工程范围

提交中断后，先用 `gauss-kb recover` 查看恢复计划。核对后执行 `gauss-kb recover --id <卡片ID> --apply`。恢复只操作本地回执和经验证的临时工作树及分支，详情见[操作说明](docs/QUICKSTART.md#恢复中断的提交)。

工具代码和公司的知识数据独立发布。工具只读取显式同步的基准快照。团队需要在 Git 平台保护基准分支并执行审核，Git 提交本身无法证明评审已经发生。MCP 提供检索、内容校验和提交预览。开发者在终端确认后才会写入或推送。实际 codeagent 配置、内网分支权限及 MR 平台需要在公司环境验证。

本地开发运行 `python -m pytest -q`。测试依赖 pytest、pip、wheel 和 setuptools，并需要 Git 支持 worktree 与 `fetch --no-write-fetch-head`。测试使用独立仓库和合成数据。
