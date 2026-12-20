# -*- coding: utf-8 -*-
"""池采集共享核心：collect_intl.py / collect_cn.py 的公共实现。

按 section 参数化的差异点（策略单一事实源：db_profiles.GLOBAL["sections"] + orgs 的 class）：
  intl：topic/keyword 带 stars:>=10；超 1000 结果按星三档→年→月拆；新项目窗口
        stars:>=3 created:>=45天前（窗口结果并入同通道 parts，复用 source 枚举，
        下游无感知）；窗口最易腐烂（次晚自愈不成立），排在当晚最前
  cn  ：国产不设星——topic/keyword 查询不加星限定；超 1000 结果纯按创建年→月拆
        （绝不套星档：防止拆档路径隐性给国产加上 >=10）；无新项目窗口（主通道
        无星线，新仓从第 0 天起即被覆盖）
  org：class=dedicated（org 即产品）不设星线；class=cloud（云厂商超集 org，
        含大量非数据库 SDK）与国际 org 用 star_min 当范围噪音闸

截断修复（方案评审漏洞一）：任何检索查询 total>1000 一律拆分抓取——旧版只有
topic 有拆档、keyword 在 1000 处静默截断（实测 sqlite keyword 正好顶在 1000）。

产物（两脚本完全隔离；merge 带完成门控，不出半成品池）：
  data/snapshot_DATE/parts_{sec}/{topic,keyword,org,whitelist}.json
  data/snapshot_DATE/pool_{sec}.json —— section 完成标记（全部阶段跑完才写）
  data/snapshot_DATE/pool.json —— 两侧完成标记都在才写的并集（固定 intl→cn 顺序）；
  任一侧未跑/预算截断时 pool.json 不更新，下游 ls -t 回退昨池
状态：state/collect_state_{sec}.json（按日期断点续采；次日晚新日期全量重跑）
meta：meta/probe_{sec}.json（各查询量级曲线，国产召回验收观测点）+ run_summary_{sec}.json
"""
from __future__ import annotations

import argparse
import calendar
import json
import logging
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import sys as _sys, pathlib as _pl
ROOT = _pl.Path(__file__).resolve().parents[1]
for _d in (ROOT, ROOT / "lib", ROOT / "config"):
    _sys.path.insert(0, str(_d))
HERE = ROOT
import db_profiles as dp        # noqa: E402
import strategy                 # noqa: E402
from gh import Budget, BudgetOut, GitHubClient, atomic_write_json  # noqa: E402
import pool_store               # noqa: E402  M2b：池活文件读写层（data/live/*.ndjson）

log = logging.getLogger("collect")
CAP = dp.GLOBAL["per_page"] * dp.GLOBAL["max_pages"]      # GitHub Search 单查询 1000 硬上限
YEAR0 = 2008
YEAR1 = datetime.now(timezone.utc).year
STAGES = ("new", "topic", "keyword", "org", "whitelist", "merge")
MERGE_STAGES = ("topic", "keyword", "org", "whitelist")   # 通道优先级：whitelist > org > keyword > topic
# 仓库黑名单（GLOBAL.exclude_repos + 各库档案 exclude_repos 并集）：
# 检索查询带 -repo: 挡 search API，merge/union 过滤兜底（org 列表 API 与旧池残留）
BLACKLIST = set(dp.GLOBAL.get("exclude_repos") or []) \
    | {ex for p in dp.PROFILES for ex in (p.get("exclude_repos") or [])}
_REPO_EXCL = "".join(f" -repo:{ex}" for ex in sorted(BLACKLIST))
# 用户级黑名单（整 owner 屏蔽）：名单在 config/exclude_users.txt，一行一个 login。
# 不能拼 -user: 进查询——GitHub Search 查询 256 字符上限，大名单会让查询整条失效；
# 改为结果落地即丢：_slim_many 挡全部检索通道，merge/union 兜底挡 org/白名单/旧池残留
_USER_FILE = ROOT / "config" / "exclude_users.txt"
USER_BLACKLIST = {u.lower() for u in dp.GLOBAL.get("exclude_users") or []}
if _USER_FILE.is_file():
    # utf-8-sig：兼容 Windows 记事本 BOM（裸 utf-8 会把首行读成 \ufeffxxx 匹配不上）
    USER_BLACKLIST |= {ln.strip().lower() for ln in
                       _USER_FILE.read_text(encoding="utf-8-sig").splitlines()
                       if ln.strip() and not ln.startswith("#")}
else:
    log.warning("config/exclude_users.txt 不存在")
log.info("用户黑名单：%d 人", len(USER_BLACKLIST))

# 仓库级静默黑名单（10-07）：与 db_profiles 的 exclude_repos 不同——本名单【不】拼进
# 搜索查询（-repo: 前缀多条会撑爆 256 字符查询上限），只在落地即丢 + merge/union
# 兜底丢弃，点位镜像上面用户黑名单；interpret todo 同源跳过（400 审查仓止血）
_REPO_BL_FILE = ROOT / "config" / "exclude_repos.txt"
REPO_BLACKLIST: set[str] = set()
if _REPO_BL_FILE.is_file():
    REPO_BLACKLIST |= {ln.strip() for ln in
                       _REPO_BL_FILE.read_text(encoding="utf-8-sig").splitlines()
                       if ln.strip() and not ln.startswith("#")}
log.info("仓库黑名单：%d 个", len(REPO_BLACKLIST))


# ---------------- 条目归一 ----------------

def slim(it: dict, source: str, source_topic: str = "") -> dict:
    owner = it.get("owner") or {}
    lic = it.get("license") or {}
    return {
        "full_name": it.get("full_name") or "",
        "html_url": it.get("html_url") or "",
        "description": it.get("description") or "",
        "topics": (it.get("topics") or [])[:20],
        "language": it.get("language") or "",
        "license": lic.get("spdx_id") or "",
        "fork": bool(it.get("fork")),
        "archived": bool(it.get("archived")),
        "created_at": (it.get("created_at") or "")[:10],
        "pushed_at": (it.get("pushed_at") or "")[:10],
        "updated_at": (it.get("updated_at") or "")[:10],
        "stars": it.get("stargazers_count") or 0,
        "forks": it.get("forks_count") or 0,
        "watchers": it.get("watchers_count") or 0,
        "open_issues": it.get("open_issues_count") or 0,
        "homepage": it.get("homepage") or "",
        "owner": owner.get("login") or "",
        "owner_type": owner.get("type") or "",
        "source": source, "source_topic": source_topic,
    }


def _slim_many(items, source: str, label: str) -> dict:
    return {it["full_name"]: slim(it, source, label) for it in items
            if (it.get("full_name") or "").split("/", 1)[0].lower()
            not in USER_BLACKLIST
            and it.get("full_name") not in REPO_BLACKLIST}


# ---------------- 抓取（含截断修复 + 分 section 拆档） ----------------

def _split_by_date(client: GitHubClient, q: str, source: str, label: str) -> dict:
    """按创建年份线性拆；单年仍超限再按月拆（最细粒度）。不引入任何星限定。"""
    out: dict[str, dict] = {}
    for y in range(YEAR0, YEAR1 + 1):
        qy = f"{q} created:{y}-01-01..{y}-12-31"
        st = client.search_total(qy)
        if not st:
            continue
        if st <= CAP:
            out.update(_slim_many(client.search_all(qy), source, label))
        else:
            for m in range(1, 13):
                last = calendar.monthrange(y, m)[1]
                qm = f"{q} created:{y}-{m:02d}-01..{y}-{m:02d}-{last}"
                if client.search_total(qm):
                    out.update(_slim_many(client.search_all(qm), source, label))
    return out


def fetch_all(client: GitHubClient, q: str, source: str, label: str) -> tuple[dict, int]:
    """任意查询全量：total>1000 按创建期拆（keyword 截断修复；也用于新项目窗口）。"""
    total = client.search_total(q)
    if total == 0:
        return {}, 0
    if total <= CAP:
        return _slim_many(client.search_all(q), source, label), total
    log.info("  %s 命中 %d > %d，按创建期拆分", label, total, CAP)
    return _split_by_date(client, q, source, label), total


def fetch_topic(client: GitHubClient, base: str, star: int, label: str) -> tuple[dict, int]:
    """topic 查询：star>0 时主查询带 stars:>=star；超 CAP 时星三档拆、档内再退化日期拆；
    star=0（国产）超 CAP 直接日期拆——星档绝不落到无星线 section 上（评审漏洞二）。"""
    q = f"{base} stars:>={star}" if star else base
    total = client.search_total(q)
    if total == 0:
        return {}, 0
    if total <= CAP:
        return _slim_many(client.search_all(q), "topic", label), total
    log.info("  topic:%s 共 %d > %d，拆分抓取（星档=%s）", label, total, CAP,
             "on" if star else "off")
    if not star:                        # 无星线：直接日期拆，不重复探测总量
        return _split_by_date(client, q, "topic", label), total
    out: dict[str, dict] = {}
    for band in ("stars:>=1000", "stars:100..999", f"stars:{star}..99"):
        sub = f"{base} {band}"
        st = client.search_total(sub)
        if not st:
            continue
        if st <= CAP:
            out.update(_slim_many(client.search_all(sub), "topic", label))
        else:
            out.update(_split_by_date(client, sub, "topic", label))
    return out, total


def org_star_line(o, section: str) -> int:
    cls = strategy.org_class(o, section)
    return 0 if cls == "dedicated" else dp.GLOBAL["star_min"]


def _orgs_dedup(orgs: list) -> dict:
    """同名 org 去重（档案间重复声明，如 percona/ApsaraDB），保首个声明。"""
    out: dict = {}
    for o in orgs:
        out.setdefault(strategy.norm(o), o)
    return out


# cadence 声明 → 携带周期（天）。db_profiles 的 orgs dict 形态可带 cadence:weekly，
# 执行层此前每晚照扫（10-03 审计缺口 4）——池每夜全新重建，直接跳扫会让该 org
# 的仓当晚出池引发下游 churn，故用携带文件：周期内复用上次结果并入 parts。
CADENCE_DAYS = {"weekly": 7}
_CARRY_DIR = HERE / "state" / "org_carry"


def _carry_path(section: str, org: str) -> Path:
    return _CARRY_DIR / f"{section}__{org.replace('/', '_')}.json"


def _load_carry(section: str, org: str, cad_days: int) -> tuple[dict | None, str]:
    """周期内有效返回 (items, 扫描日)；缺失/残损/过期一律 (None, '') 走现扫自愈。"""
    if cad_days <= 0:
        return None, ""
    p = _carry_path(section, org)
    if not p.is_file():
        return None, ""
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
        age = (datetime.now(timezone.utc)
               - datetime.fromisoformat(d["scanned"])).total_seconds() / 86400
        if 0 <= age < cad_days and isinstance(d.get("items"), dict):
            return d["items"], d["scanned"][:10]
    except Exception:
        pass                     # 残损携带=无携带，宁可现扫不猜
    return None, ""


def _save_carry(section: str, org: str, items: dict) -> None:
    _CARRY_DIR.mkdir(parents=True, exist_ok=True)
    atomic_write_json(_carry_path(section, org), {
        "scanned": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "items": items})


# ---------------- 查询构造 ----------------

def discovery_base(exclude_topics: list[str]) -> str:
    excl = " ".join(f"-topic:{t}" for t in exclude_topics)
    return f"topic:{dp.GLOBAL['discovery_topics'][0]} fork:false {excl}".strip()


def _drop_lib_tagged(items: dict, lib_variants: set[str]) -> tuple[dict, int]:
    """发现桶后过滤：database+17库变体双标仓让位给库自己的 topic 通道——查询侧
    -topic: 排除只有 big_four 三个（12 个否定词会撑爆 256 字符查询上限），改在
    结果侧丢弃。防 topics 列表中字母序靠前的 database 抢注 source_topic
    （10-03 池归属审计：615 条 17 库仓被错标发现桶，sqlite 系 468 为主）。
    让位不丢数据：过滤集=两 section 全部 topic 通道并集，被丢仓必由自己的
    库通道以同星线重新捞回。局限：slim 只留 topics 前 20，超长双标仓会漏过滤。"""
    kept: dict[str, dict] = {}
    dropped = 0
    for fn, r in items.items():
        if lib_variants.intersection(r.get("topics") or []):
            dropped += 1
        else:
            kept[fn] = r
    return kept, dropped


def _unlinked_fns() -> set[str]:
    """发现桶保留口径（10-09 用户定案：只留已关联 17 库的）数据面：已解读
    （done）但 db_verdicts 空、且未被 config/overrides.json 人工签发归属的
    fn 集合——17 库外 DB 产品本体（redis/duckdb 等）与教学内容仓由此出池。
    未解读 / 缓存缺 / rejected 的不在集合（留池：解读中或等待 retry 捞回，
    被误剔的救回后自动回池）。读失败返回空集（发现桶照收——宁可多收不漏收）。
    T0 出池闸门（2026-11-01）：圈定结果逐 fn 过闸——"已侦查且真无关"才准出，
    no_evidence/draft/无台账记录一律拦下（防 sqlc 式误杀），出池走审计日志。"""
    out: set[str] = set()
    try:
        st = _load(HERE / "state" / "interp_state.json").get("items") or {}
        cache: dict = {}
        for p in (HERE / "state" / "interp_cache_shards").glob("*.json"):
            try:
                cache.update(_load(p))
            except Exception:                     # noqa: BLE001 残片不致命
                pass
        signed = set(_load(HERE / "config" / "overrides.json")) - {"_readme"}
        for fn, v in st.items():
            if v.get("status") != "done" or fn in signed:
                continue
            e = cache.get(v.get("sha"))
            if e and not (e.get("classification") or {}).get("db_verdicts"):
                out.add(fn)
    except Exception:                             # noqa: BLE001 口径数据面缺失=不过滤
        return set()
    return _apply_exit_gate(out)


# ── T0 出池闸门（ATTRIBUTION_TASKS T0）─────────────────────────────────
# 旧口径把"没证据"和"真无关"一起出池，sqlc 式误杀由此而来（卡片依据 §2.5）。
# 准出 = 台账明确判过非适配（AI 判无支持/范围外/教学）；
# HOLD = no_evidence（E1/E3 无证据≠终局，等引擎六型证据翻案）、
#        draft/recheck/gated_app_cat/desc_pending（有候选证据，等签发）、
#        无台账记录（从未侦查）。台账整体缺失=关闸全 HOLD（宁多收不漏收）。
_EXIT_OK_STATUS = {
    "judged_no_support": "AI 解读过、判非任何库支持",
    "oos": "17 库外生态本体（范围外）",
    "edu": "教程/面试/学习资料仓",
}


def _apply_exit_gate(candidates: set[str], verdicts: dict | None = None,
                     audit_path: Path | None = None) -> set[str]:
    """candidates 逐 fn 过闸：返回准出集合；HOLD 拦下留池并写审计日志。"""
    if not candidates:
        return set()
    if verdicts is None:
        try:
            verdicts = _load(HERE / "state" / "unattr_verdicts.json")
        except Exception:                         # noqa: BLE001
            verdicts = {}
    if not isinstance(verdicts, dict) or not verdicts:
        return set()                              # 台账缺失：关闸
    exits: list[dict] = []
    hold = 0
    for fn in sorted(candidates):
        st = (verdicts.get(fn) or {}).get("status")
        if st in _EXIT_OK_STATUS:
            exits.append({"fn": fn, "status": st,
                          "reason": _EXIT_OK_STATUS[st]})
        else:
            hold += 1
    if exits or hold:
        _append_exit_audit(exits, hold, audit_path
                           or HERE / "state" / "pool_exit_audit.json")
    return {e["fn"] for e in exits}


def _append_exit_audit(exits: list[dict], hold: int, path: Path) -> None:
    """审计日志：items 按 fn 记首次出池+当时证据状态（幂等覆盖），runs 记每轮
    摘要。atomic_write_json 三副本轮转（[[atomic-write-rotation]]：勿裸写）。"""
    try:
        doc = _load(path) if path.is_file() else {}
    except Exception:                             # noqa: BLE001 损坏则重建
        doc = {}
    items: dict = doc.get("items") or {}
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    new = 0
    for e in exits:
        if e["fn"] not in items:
            new += 1
        items[e["fn"]] = {"first_exit": items.get(e["fn"], {}).get(
                              "first_exit", now),
                          "last_seen": now, "status": e["status"],
                          "reason": e["reason"]}
    runs = doc.get("runs") or []
    runs.append({"date": now, "exits": len(exits), "new": new, "holds": hold})
    atomic_write_json(path, {
        "_readme": "T0 出池闸门审计（ATTRIBUTION_TASKS T0）：items=准出仓"
                   "（fn→首次出池日/当时台账 status/原因）；runs=每轮摘要"
                   "（holds=拦下留池数：no_evidence/draft/无记录等，等引擎翻案）",
        "items": items, "runs": runs})


def _drop_unlinked(items: dict, unlinked: set[str]) -> tuple[dict, int]:
    """发现桶入口过滤：已解读且无归属的仓不进 parts（省 API + 防回流）。
    新仓（未解读）照收——能否关联要解读后才知道。存量剔除由 merge 侧
    _merge_parts 同规则完成（write_live 全量替换，一晚清掉）。"""
    if not unlinked:
        return items, 0
    kept = {fn: r for fn, r in items.items() if fn not in unlinked}
    return kept, len(items) - len(kept)


def run(section: str, args) -> None:
    if section == "cn" and args.only == "new":
        print("国产无新项目窗口（主通道无星线，新仓从第 0 天起即被覆盖），--only new 无事可做")
        return
    secs = strategy.derive_sections()
    sec = secs[section]
    star = sec["star_min"]
    snap = HERE / "data" / f"snapshot_{args.date}"
    parts = snap / f"parts_{section}"
    parts.mkdir(parents=True, exist_ok=True)
    state_p = HERE / "state" / f"collect_state_{section}.json"
    state = {"date": args.date, "done": []}
    if state_p.is_file():
        imported = _load(state_p)
        if imported.get("date") == args.date:
            state = imported

    only = args.only
    disc = dp.GLOBAL["discovery_topics"][0]
    big_four_excl = [t for t in dp.GLOBAL["big_four"] if t != disc]
    # 17 库 topic 变体全集（动态取自两 section，勿手抄）：发现桶取数后过滤让位用
    lib_variants = ({t for s_ in secs.values() for t in s_["topics"]}
                    - set(dp.GLOBAL["discovery_topics"]))
    unlinked_fns = _unlinked_fns()
    if unlinked_fns:
        log.info("发现桶口径数据面：已解读无归属且过 T0 闸门（判非适配）%d 条"
                 "——no_evidence/draft/无台账记录的已拦下留池（10-09 定案+T0 闸门）",
                 len(unlinked_fns))

    if args.dry_run:
        print(f"[dry-run] section={section} star_min={star}"
              + (f"（--only {only}：仅执行该阶段，以下为该 section 全部查询预览）" if only else ""))
        for t in sec["topics"]:
            base = (discovery_base(big_four_excl) if t == disc
                    else f"topic:{t} fork:false") + _REPO_EXCL
            print(f"  topic: {base}" + (f" stars:>={star}" if star else "")
                  + ("（大topic自动分档）" if star else "（超1000按创建期拆）")
                  + ("（17库双标仓后过滤让位）" if t == disc else ""))
        for w, q in sec["queries"].items():
            print(f"  search: {q}")
        for name, o in _orgs_dedup(sec["orgs"]).items():
            cad = o.get("cadence") if isinstance(o, dict) else None
            print(f"  org: {name} (star_line={org_star_line(o, section)})"
                  + (f" [cadence={cad}·周期内携带跳扫]" if cad else ""))
        print("  whitelist:", " ".join(sec["watch"]))
        if section == "intl":
            cutoff = _cutoff(sec["new_days"])
            ns = sec["new_star_min"]
            print(f"[dry-run] 新项目窗口 stars:>={ns} created:>={cutoff}：")
            for t in sec["topics"]:
                base = (discovery_base(big_four_excl) if t == disc
                    else f"topic:{t} fork:false") + _REPO_EXCL
                print(f"  new: {base} stars:>={ns} created:>={cutoff}")
            for w in sec["queries"]:
                print(f"  new: {w} fork:false stars:>={ns} created:>={cutoff}")
        return

    client = GitHubClient(Budget(max_calls=args.max_calls, max_minutes=args.max_minutes))
    budget_stopped = None
    totals: dict[str, int] = {}
    start = time.time()

    try:
        # ① 新项目窗口（仅 intl；最易腐烂，最先跑）。结果并入同通道 parts
        if section == "intl" and only in (None, "new"):
            if "new" not in state["done"]:
                cutoff = _cutoff(sec["new_days"])
                ns = sec["new_star_min"]
                pool_t = _load_parts(parts, "topic")
                pool_k = _load_parts(parts, "keyword")
                for t in sec["topics"]:
                    base = (discovery_base(big_four_excl) if t == disc
                    else f"topic:{t} fork:false") + _REPO_EXCL
                    items, total = fetch_all(client, f"{base} stars:>={ns} created:>={cutoff}",
                                             "topic", t)
                    if t == disc:
                        items, n_yield = _drop_lib_tagged(items, lib_variants)
                        if n_yield:
                            log.info("新项目窗口·发现桶让位 %d 条（17 库双标仓交还库通道）", n_yield)
                        items, n_unlinked = _drop_unlinked(items, unlinked_fns)
                        if n_unlinked:
                            log.info("新项目窗口·发现桶口径过滤 %d 条（已解读无归属）", n_unlinked)
                    for fn, r in items.items():
                        pool_t.setdefault(fn, r)
                    totals[f"new:topic:{t}"] = total
                for w in sec["queries"]:
                    items, total = fetch_all(
                        client, f"{w} fork:false stars:>={ns} created:>={cutoff}{_REPO_EXCL}",
                        "keyword", w)
                    for fn, r in items.items():
                        pool_k.setdefault(fn, r)
                    totals[f"new:kw:{w}"] = total
                atomic_write_json(parts / "topic.json", list(pool_t.values()))
                atomic_write_json(parts / "keyword.json", list(pool_k.values()))
                state["done"].append("new")
                _save(state_p, state)
                log.info("新项目窗口完成，topic 累计 %d · keyword 累计 %d",
                         len(pool_t), len(pool_k))

        # ② topic
        if only in (None, "topic"):
            pool = _load_parts(parts, "topic")
            for t in sec["topics"]:
                if f"topic:{t}" in state["done"]:
                    continue
                base = (discovery_base(big_four_excl) if t == disc
                        else f"topic:{t} fork:false") + _REPO_EXCL
                items, total = fetch_topic(client, base, star, t)
                if t == disc:
                    items, n_yield = _drop_lib_tagged(items, lib_variants)
                    if n_yield:
                        log.info("topic:%s 让位 %d 条（17 库双标仓交还库通道）", t, n_yield)
                    items, n_unlinked = _drop_unlinked(items, unlinked_fns)
                    if n_unlinked:
                        log.info("topic:%s 口径过滤 %d 条（已解读无归属，10-09 定案）", t, n_unlinked)
                totals[f"topic:{t}"] = total
                if total == 0:
                    log.info("topic:%s = 0（known_empty 或空）", t)
                for fn, r in items.items():
                    pool.setdefault(fn, r)
                atomic_write_json(parts / "topic.json", list(pool.values()))
                state["done"].append(f"topic:{t}")
                _save(state_p, state)
                log.info("topic:%s 完成（%d 条），累计 %d", t, len(items), len(pool))

        # ③ keyword
        if only in (None, "keyword"):
            pool = _load_parts(parts, "keyword")
            for w, q in sec["queries"].items():
                if f"kw:{w}" in state["done"]:
                    continue
                items, total = fetch_all(client, q, "keyword", w)
                totals[f"kw:{w}"] = total
                for fn, r in items.items():
                    pool.setdefault(fn, r)
                atomic_write_json(parts / "keyword.json", list(pool.values()))
                state["done"].append(f"kw:{w}")
                _save(state_p, state)
                log.info("keyword:%s 完成（%d 条），累计 %d", w, len(items), len(pool))

        # ④ org（cadence 周期内的 org 跳扫携带：结果并入 parts 保持池零波动）
        if only in (None, "org"):
            pool = _load_parts(parts, "org")
            for name, o in _orgs_dedup(sec["orgs"]).items():
                if f"org:{name}" in state["done"]:
                    continue
                cad = o.get("cadence") if isinstance(o, dict) else None
                cad_days = CADENCE_DAYS.get(cad or "", 0)
                if cad_days:
                    carried, scanned = _load_carry(section, name, cad_days)
                    if carried is not None:
                        for fn, r in carried.items():
                            pool[fn] = r
                        atomic_write_json(parts / "org.json", list(pool.values()))
                        state["done"].append(f"org:{name}")
                        _save(state_p, state)
                        log.info("org:%s 周扫携带 %d 条（%s 扫描，cadence=%s 跳扫）",
                                 name, len(carried), scanned, cad)
                        continue
                line = org_star_line(o, section)
                fresh: dict[str, dict] = {}
                for it in client.org_repos(name):
                    if (it.get("stargazers_count") or 0) >= line:
                        r = slim(it, "org", name)
                        fresh[r["full_name"]] = r
                        pool[r["full_name"]] = r
                if cad_days:      # 空结果也写：org 真空仓与扫描结果的区分交给 scanned 时间戳
                    _save_carry(section, name, fresh)
                atomic_write_json(parts / "org.json", list(pool.values()))
                state["done"].append(f"org:{name}")
                _save(state_p, state)
                log.info("org:%s 完成（star_line=%d，%d 条），累计 %d",
                         name, line, len(fresh), len(pool))

        # ⑤ 白名单（不受星线约束）
        if only in (None, "whitelist"):
            if "whitelist" not in state["done"]:
                pool = {}
                for fn in sec["watch"]:
                    try:
                        r = slim(client.repo(fn), "whitelist")
                        pool[r["full_name"]] = r
                    except Exception as e:      # noqa: BLE001 白名单失败不中断
                        log.warning("白名单 %s 失败：%s", fn, e)
                atomic_write_json(parts / "whitelist.json", list(pool.values()))
                state["done"].append("whitelist")
                _save(state_p, state)

        # ⑥ merge：先校验本 section 全部阶段完成（防 --only merge 把半成品写成完成标记），
        # 再写完成标记 pool_{section}.json；另一侧标记也在时才写并集 pool.json
        if only in (None, "merge"):
            expected = ({"whitelist"}
                        | {f"topic:{t}" for t in sec["topics"]}
                        | {f"kw:{w}" for w in sec["queries"]}
                        | {f"org:{name}" for name in _orgs_dedup(sec["orgs"])})
            if section == "intl":
                expected.add("new")
            missing = expected - set(state["done"])
            if missing:
                log.warning("阶段未完成（缺 %d 项，样例 %s）——不 merge，本日不出池",
                            len(missing), sorted(missing)[:3])
            else:
                _merge_step(snap, section)
                state["done"].append("merge")
                _save(state_p, state)

    except BudgetOut as e:
        budget_stopped = str(e)
        log.warning("预算先到，优雅收尾（merge 未执行，本日不出池）：%s", budget_stopped)

    summary = {"date": args.date, "section": section, "stage": only or "full",
               "api_calls": client.stats_summary()["calls"],
               "elapsed_min": round((time.time() - start) / 60, 1),
               "budget_stopped": budget_stopped,
               "progress": state["done"]}
    atomic_write_json(snap / "meta" / f"run_summary_{section}.json", summary)
    if totals:
        probe_p = snap / "meta" / f"probe_{section}.json"
        probe = _load(probe_p) if probe_p.is_file() else {"date": args.date, "total_count": {}}
        probe["total_count"].update(totals)
        atomic_write_json(probe_p, probe)
    print("=" * 50)
    print(f"  [{section}] 完成。API {summary['api_calls']} 次 · {summary['elapsed_min']} 分钟")
    if budget_stopped:
        print(f"  预算停止：{budget_stopped}")
        print("  断点已存，同日重跑同命令自动续。")
    print("=" * 50)


def _cutoff(days: int) -> str:
    now = datetime.now(timezone.utc)
    if days <= 0:
        return now.strftime("%Y-%m-%d")
    return (now - timedelta(days=days)).strftime("%Y-%m-%d")


def _load(p: Path):
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {}


def _save(p: Path, state) -> None:
    atomic_write_json(p, state)


def _load_parts(parts: Path, stage: str) -> dict:
    p = parts / f"{stage}.json"
    if not p.is_file():
        return {}
    return {it["full_name"]: it for it in json.loads(p.read_text(encoding="utf-8"))}


def _merge_parts(parts: Path) -> dict:
    """单 section 内四通道合并去重（先 topic 后 keyword/org/whitelist，first-writer 为主记录）。"""
    merged: dict[str, dict] = {}
    dropped = 0
    unlinked = _unlinked_fns()
    for stage in MERGE_STAGES:
        for it in _load_parts(parts, stage).values():
            fn = it["full_name"]
            if fn in BLACKLIST or fn in REPO_BLACKLIST \
                    or fn.split("/", 1)[0].lower() in USER_BLACKLIST:
                dropped += 1
                continue
            if unlinked and it.get("source_topic") == "database" and fn in unlinked:
                dropped += 1                      # 发现桶口径：已解读无归属（10-09 定案）
                continue
            if fn not in merged:
                it.setdefault("all_sources", [])
                merged[fn] = it
            else:
                srcs = merged[fn].setdefault("all_sources", [])
                if it["source"] not in srcs and it["source"] != merged[fn]["source"]:
                    srcs.append(it["source"])
    if dropped:
        log.info("黑名单+发现桶口径过滤：merge 丢弃 %d 条（parts_%s）", dropped, parts.name)
    return merged


def _merge_step(snap: Path, section: str) -> None:
    """写本 section 完成标记 pool_{section}.json（轻量）+ 侧活文件；两侧标记都在才写并集到 pool 活文件+桥（M2b）。

    parts_* 不入库（gitignore）——CI/换机续跑时 git 里只有 state 和侧活文件
    （data/live/pool_{section}.ndjson），侧数据由活文件滚动承载（替代旧
    pool_{section}.json 载体）。2026-09-29 空池事故防线保留：parts 合并结果
    为空时绝不重写活文件（:424 语义）；union 为空也不写 pool（次防线）。
    """
    parts = snap / f"parts_{section}"
    own_pool = snap / f"pool_{section}.json"
    if parts.is_dir() and any(parts.glob("*.json")):
        merged_list = sorted(_merge_parts(parts).values(),
                             key=lambda x: -(x.get("stars") or 0))
        if merged_list:                                   # 空结果不覆盖既有好池
            try:
                pool_store.write_live(merged_list, f"pool_{section}")
            except pool_store.PoolShrinkError as e:      # 12-16 事故防线
                log.error("缩水守卫拦下 pool_%s 活文件写入：%s——保留昨池，"
                          "本日该 section 不写标记不进并集", section, e)
                return
        else:
            log.warning("parts_%s 合并结果为空，保留既有侧活文件", section)
        atomic_write_json(own_pool, {
            "done": bool(merged_list), "count": len(merged_list),
            "ts": datetime.now(timezone.utc).isoformat(timespec="seconds")})
    elif own_pool.is_file():
        log.warning("parts_%s 不在本机（CI/换机续跑）——侧池由活文件 data/live/pool_%s.ndjson 滚动承载",
                    section, section)
    else:
        log.warning("既无 parts_%s 也无 pool_%s.json，本 section 无产物可合并", section)
    other = "cn" if section == "intl" else "intl"
    if not (snap / f"pool_{other}.json").is_file():
        log.warning("pool_%s.json 未生成（未跑或预算截断），pool 活文件暂不更新（下游回退昨池）",
                    other)
        return
    union = _union_pools_live()
    if not union:                                         # 09-29 防线：空并集不写池
        log.warning("union 为空（两侧活文件皆缺失？），保留昨池")
        return
    try:                                                  # 12-16 事故防线：并集同样过守卫
        pool_store.write_live(list(union.values()), "pool")
    except pool_store.PoolShrinkError as e:
        log.error("缩水守卫拦下 pool 并集写入：%s——保留昨池", e)
        return
    # 旧格式桥文件（gitignored）：CI 内 enrich/readme_sweep 的唯一池接口，零改造
    atomic_write_json(HERE / "data" / "snapshot_latest" / "pool.json",
                      sorted(union.values(), key=lambda x: -(x.get("stars") or 0)))
    log.info("合并：侧活文件 → pool 活文件并集 %d 项", len(union))


def _union_pools_live() -> dict:
    """跨 section 并集：读侧活文件（load_latest 回退最新快照，切换期无缝），
    固定 intl→cn 顺序。黑名单过滤与 all_sources 合并与旧 _union_pools 同款。"""
    union: dict[str, dict] = {}
    dropped = 0
    for sec_name in ("intl", "cn"):
        try:
            items, _src = pool_store.load_latest(f"pool_{sec_name}")
        except FileNotFoundError:
            # 标记在而活文件缺=git 级事故（两者本应同 commit 进出）；宁可保留
            # 昨池也不写单侧 union（旧机制标记与数据同文件，无此分叉）
            log.error("侧活文件 data/live/pool_%s.ndjson 及快照回退均缺失——union 放弃，保留昨池",
                      sec_name)
            return {}
        for it in items:
            fn = it["full_name"]
            if fn in BLACKLIST or fn in REPO_BLACKLIST \
                    or fn.split("/", 1)[0].lower() in USER_BLACKLIST:
                dropped += 1
                continue
            if fn not in union:
                it.setdefault("all_sources", [])
                union[fn] = it
            else:
                srcs = union[fn].setdefault("all_sources", [])
                if it["source"] not in srcs and it["source"] != union[fn]["source"]:
                    srcs.append(it["source"])
    if dropped:
        log.info("黑名单过滤：union 丢弃 %d 条", dropped)
    return union


def run_main(section: str) -> None:
    ap = argparse.ArgumentParser(
        description=f"候选池采集·{'国际(stars>=10+新项目窗口)' if section == 'intl' else '国产(无星线)'}")
    ap.add_argument("--date", default=datetime.now(timezone.utc).strftime("%Y%m%d"))
    ap.add_argument("--only", choices=list(STAGES))
    ap.add_argument("--max-calls", type=int, default=4000)
    ap.add_argument("--max-minutes", type=float, default=120.0)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("-v", action="store_true")
    args = ap.parse_args()
    logging.basicConfig(level=logging.DEBUG if args.v else logging.INFO,
                        format="%(asctime)s %(levelname)-6s %(name)s | %(message)s",
                        datefmt="%H:%M:%S")
    run(section, args)
