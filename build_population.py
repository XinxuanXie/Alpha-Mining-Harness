# 初始种群构建：从 pool.json 的 158 条按 |IC| 取高分候选，贪心去重（|相关|≥0.95 只留成绩好的），定格 50 条
# 注意：本脚本在 ~/workspace/classic-screen-20261128/ 实验区运行，部分经典公式需要 engine_ext 的扩展算子
import json, os, sys, time

RUN = os.path.dirname(os.path.abspath(__file__))
BASE = RUN  # 仓库根目录
sys.path.insert(0, os.path.join(BASE, "tools", "backtest"))
sys.path.insert(0, BASE)
sys.path.insert(0, RUN)

import numpy as np
import engine_ext as engine
import backtest_is as bt

CORR_LINE = 0.95
TAKE = 70
TARGET = 50

def main():
    pool = json.load(open(os.path.join(BASE, "pool.json"), encoding="utf-8"))
    entries = [e for e in pool["因子"] if e["成绩单_IS"] and e["成绩单_IS"]["IC均值"] is not None]
    entries.sort(key=lambda e: -abs(e["成绩单_IS"]["IC均值"]))
    cands = entries[:TAKE]
    print(f"候选 {len(cands)} 条（|IC| 前 {TAKE}），开始算因子值", flush=True)

    engine.LOAD_END = bt.LOAD_END
    for attr in dir(engine):
        if attr.endswith("_PATH"):
            setattr(engine, attr, os.path.join(BASE, "data", os.path.basename(getattr(engine, attr))))
    wide = engine.load_wide()
    print(f"wide 加载完成 {wide['close'].shape}", flush=True)

    frames = {}
    for e in cands:
        f = engine.eval_formula(e["公式"], wide)
        frames[e["编号"]] = f[(f.index >= bt.SEG_START) & (f.index <= bt.SEG_END)]
    print("因子值全部算完，开始贪心去重", flush=True)

    arrays = {cid: f.to_numpy(dtype=float).ravel() for cid, f in frames.items()}

    def corr(a, b):
        x, y = arrays[a], arrays[b]
        m = np.isfinite(x) & np.isfinite(y)
        if m.sum() < 100:
            return 0.0
        return float(np.corrcoef(x[m], y[m])[0, 1])

    kept, dropped = [], []
    corr_cache = {}
    for e in cands:
        if len(kept) >= TARGET:
            break
        cid = e["编号"]
        worst, worst_with = 0.0, None
        for k in kept:
            key = (k, cid)
            if key not in corr_cache:
                corr_cache[key] = corr(k, cid)
            c = abs(corr_cache[key])
            if c > worst:
                worst, worst_with = c, k
        if worst >= CORR_LINE:
            dropped.append({"编号": cid, "与谁重复": worst_with, "相关": round(worst, 3)})
        else:
            kept.append(cid)
    print(f"去重后保留 {len(kept)} 条，因重复去掉 {len(dropped)} 条", flush=True)

    by_id = {e["编号"]: e for e in entries}
    pop = []
    for i, cid in enumerate(kept, 1):
        e = by_id[cid]
        maxc = 0.0
        for k in kept:
            if k != cid:
                c = abs(corr_cache.get((k, cid), corr_cache.get((cid, k), 0.0)))
                maxc = max(maxc, c)
        pop.append({
            "种群编号": f"G0-{i:02d}",
            "经典编号": cid,
            "家族": e["家族"],
            "公式": e["公式"],
            "亲本": None,
            "方法": None,
            "代数": 0,
            "成绩单_IS": e["成绩单_IS"],
            "状态": "在池",
            "池内最高相关": round(maxc, 3),
        })

    out = {
        "说明": "初始种群（第 0 代）：自 158 条底池按 |20日IC| 取高分，|相关|≥0.95 贪心去重后定格 50 条",
        "数据段": "is",
        "去重线": CORR_LINE,
        "被去重": dropped,
        "因子": pop,
    }
    path = os.path.join(RUN, "population.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2, default=float)
    print(f"已写 {path}，共 {len(pop)} 条", flush=True)
    for p in pop:
        s = p["成绩单_IS"]
        print(f"{p['种群编号']} {p['经典编号']} IC {s['IC均值']:+.4f} ICIR {s['ICIR']:+.3f} 最高相关 {p['池内最高相关']:.2f}", flush=True)

if __name__ == "__main__":
    main()
