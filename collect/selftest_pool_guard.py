# -*- coding: utf-8 -*-
"""write_live 缩水守卫自测（2026-12-16 空返回事故防线）。

零 API 纯本地沙箱：LIVE_DIR 重定向临时目录，红黑盒各半——
拒写保池 / 增长放行 / 小池豁免 / POOL_ALLOW_SHRINK 人工放行 / 拒写后原池完好。
CI 绿门跑法：python collect/selftest_pool_guard.py（非零退出=红）。
"""
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
import pool_store  # noqa: E402


def rows(n, prefix="x/y"):
    return [{"full_name": f"{prefix}{i}", "stars": 1} for i in range(n)]


def main() -> None:
    n_ok = 0
    with tempfile.TemporaryDirectory() as td:
        pool_store.LIVE_DIR = Path(td)          # 沙箱：活文件全部写进临时目录
        os.environ.pop("POOL_ALLOW_SHRINK", None)

        # ① 首写无旧池：不受守卫
        pool_store.write_live(rows(3), "pool_intl")
        n_ok += 1; print("PASS ① 首写无守卫")

        # ② 正常增长放行（小池 <SHRINK_MIN_ROWS 不拦）
        pool_store.write_live(rows(900), "pool_intl")
        n_ok += 1; print("PASS ② 小池增长放行")

        # ③ 现池过 SHRINK_MIN_ROWS 后缩水 >50% 拒写（12-16 场景：34k→442）
        pool_store.write_live(rows(3000), "pool_intl")
        try:
            pool_store.write_live(rows(442), "pool_intl")
            raise AssertionError("缩水 442/3000 应当拒写，却放行了")
        except pool_store.PoolShrinkError:
            n_ok += 1; print("PASS ③ 缩水拒写（3000→442）")

        # ④ 拒写后原池逐行完好（昨池未被部分写入污染）
        got = pool_store.read_ndjson(pool_store.live_path("pool_intl"))
        assert len(got) == 3000, f"原池应 3000 行，实为 {len(got)}"
        n_ok += 1; print("PASS ④ 拒写后原池完好 3000 行")

        # ⑤ 半衰线内（≥50%）放行——正常新鲜度衰减不误伤
        pool_store.write_live(rows(1500), "pool_intl")
        got = pool_store.read_ndjson(pool_store.live_path("pool_intl"))
        assert len(got) == 1500
        n_ok += 1; print("PASS ⑤ 恰好 50% 放行（1500/3000）")

        # ⑥ POOL_ALLOW_SHRINK=1 人工放行（确认要缩水的场景：清池等）
        pool_store.write_live(rows(3000), "pool_intl")
        os.environ["POOL_ALLOW_SHRINK"] = "1"
        try:
            pool_store.write_live(rows(10), "pool_intl")
        finally:
            del os.environ["POOL_ALLOW_SHRINK"]
        got = pool_store.read_ndjson(pool_store.live_path("pool_intl"))
        assert len(got) == 10, f"人工放行后应 10 行，实为 {len(got)}"
        n_ok += 1; print("PASS ⑥ POOL_ALLOW_SHRINK=1 人工放行")

    print(f"POOL GUARD SELFTEST OK（{n_ok} 断言全绿）")


if __name__ == "__main__":
    main()
