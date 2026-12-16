# 水务运维工具集

给水务行业运维岗用的一套东西：三库（MySQL / PostgreSQL / 达梦）巡检备份、Prometheus + ELK 可观测、容器网络 IP 冲突防控、老旧系统接手 SOP、台风应急预案。五个模块，里面有能直接跑的脚本，也有沉淀成文档的排查方法。

这个仓库的目标读者是运维工程师和面试水务高级运维岗的人。`INTERVIEW_GUIDE.md` 把 JD 的六项要求逐条拆开，标出"要会什么、面试怎么问、本仓库哪个模块能证明"——这不是一份脚本集合，而是一套可讲述的运维方法论。

## 五个模块

| 模块 | 内容 | 可演示点 |
| --- | --- | --- |
| `01-db-ops-toolkit` | 三库巡检/备份脚本 + 调优、故障处理手册 | 跨 MySQL/PG/达梦的巡检脚本 |
| `02-observability-stack` | Prometheus + Alertmanager 分级告警 + ELK + 降噪方案 | 告警规则、降噪文档、compose 编排 |
| `03-container-network` | IP 冲突检测工具 + 网段规划 + docker 网络审计脚本 | `ip_conflict_checker.py`，可现场跑 |
| `04-legacy-system-takeover` | 老系统接手清单与标准化 SOP | 接手 checklist、日常 SOP |
| `05-emergency-response` | 台风应急预案、故障复盘模板 | playbook、复盘模板 |

## 一个真实 bug，以及怎么验证修好了

`03-container-network/ip_conflict_checker.py` 里 `run_cmd()` 原来用 `subprocess.run(text=True)` 抓命令输出。中文 Windows 下 `arp -a` 返回的是 **GBK** 编码，默认 UTF-8 解码直接抛 `UnicodeDecodeError`——异常发生在子进程读取线程里，主流程只是"查不到 MAC"，**ARP 同 IP 多 MAC 冲突检测这一项等于完全失效**，而且不会报错，很容易被忽略。

我没有只改一行就宣称"修好了"，而是写了对照实验（`tests/arp_decode_ablation.py`）：

- 构造 20 个 IP（GBK 编码），其中 5 个 IP 各对应 2 个 MAC；
- baseline = 旧的 UTF-8 解码；v2 = UTF-8 优先、GBK 回退的 `_decode_output()`；
- 指标：能否解析 + 检出几个冲突。

| 实现 | 结果 |
| --- | --- |
| baseline（text=True / UTF-8） | `UnicodeDecodeError` 崩溃 → **0 个冲突** |
| v2（回退 GBK） | 解析成功 → **5 个冲突全部检出** |

修复是把 `run_cmd` 改成抓 bytes，按 UTF-8 → GBK → cp1252 顺序解码，最后 `errors="replace"` 兜底；Linux 行为不变。回归测试在 `tests/test_ip_conflict.py`，覆盖解码、网段重叠误报/漏报、资产 IP 落入判定，`python -m pytest -q` **6 个测试全绿**。

## 跑起来

```bash
# IP 冲突检测（基础：docker 网段两两重叠 + 与宿主机网段冲突）
python3 03-container-network/ip_conflict_checker.py

# 附加静态资产表比对
python3 03-container-network/ip_conflict_checker.py --asset 03-container-network/assets.csv

# JSON 输出（对接监控/告警）
python3 03-container-network/ip_conflict_checker.py --json

# 测试
python3 -m pytest -q
python3 tests/arp_decode_ablation.py   # 解码修复对照实验
```

脚本无第三方依赖（仅标准库）；测试需要 `pip install pytest`。无 Docker 环境时会自动跳过 docker 检测项，不影响其他检测。

## 边界

- 部分巡检/备份流程依赖内网环境和真实数据库，公网无法复现——脚本以 `--dry-run` 和人工核对为主，生产执行前请在测试环境验证。
- IP 冲突工具依赖本机 `docker` / `ip` / `arp` 命令的可用性；命令不存在时该项跳过，不会报错。
- 应急预案和 SOP 是方法论模板，需结合现场实际环境裁剪，不是即插即用。

## 许可

未声明许可，默认保留所有权利。
