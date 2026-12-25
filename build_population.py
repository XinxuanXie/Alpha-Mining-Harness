# 初始种群构建：158 条经典因子算 2000-2009 样本期 20 日 IC，按 |IC| 排名，|相关|≥0.8 贪心去重，取 50 条
# 内存纪律：只保留每条的 IC 数字，去重时按排名一条一条现算因子值，比完即扔
import json, os, sys
from multiprocessing import Pool

RUN = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, RUN)

import numpy as np
import engine_ext as engine
import bt_ext as bt

SEG_START, SEG_END = "2000-01-01", "2009-12-31"
CORR_LINE = 0.8
TARGET = 50

engine.LOAD_END = "2010-02-01"  # 标签需样本期末之后 20 日价格
for attr in dir(engine):
    if attr.endswith("_PATH"):
        setattr(engine, attr, os.path.join(RUN, "data", os.path.basename(getattr(engine, attr))))
wide = engine.load_wide()


def work(e):
    try:
        f = engine.eval_formula(e["公式"], wide)
        f = f[(f.index >= SEG_START) & (f.index <= SEG_END)]
        return e["经典编号"], bt.light_metrics(f, wide)
    except Exception as ex:
        return e["经典编号"], {"IC均值": None, "ICIR": None, "覆盖率": None, "错误": str(ex)}


def main():
    pool = json.load(open(os.path.join(RUN, "pool.json"), encoding="utf-8"))
    entries = pool["因子"]
    by_id = {e["经典编号"]: e for e in entries}
    # 经济意义与机制假设沿用底池与现有种群里已有的文本（种群优先），重建不丢、不写空
    sem = {e["经典编号"]: e["经济意义"] for e in entries if e.get("经济意义")}
    mech = {e["经典编号"]: e["机制假设"] for e in entries if e.get("机制假设")}
    pop_path = os.path.join(RUN, "population.json")
    if os.path.exists(pop_path):
        for e in json.load(open(pop_path, encoding="utf-8"))["因子"]:
            if e.get("经典编号") and e.get("经济意义"):
                sem[e["经典编号"]] = e["经济意义"]
            if e.get("经典编号") and e.get("机制假设"):
                mech[e["经典编号"]] = e["机制假设"]

    # IC 缓存：同一样本期同一公式只算一次，重建种群直接复用
    cache_path = os.path.join(RUN, "data", "ic_cache.json")
    cache = {}
    if os.path.exists(cache_path):
        cache = json.load(open(cache_path, encoding="utf-8"))
    metrics, todo = {}, []
    for e in entries:
        key = f"{SEG_START}|{SEG_END}|{e['公式']}"
        if key in cache:
            metrics[e["经典编号"]] = cache[key]
        else:
            todo.append(e)
    print(f"wide 加载完成 {wide['close'].shape}，IC 缓存命中 {len(metrics)} 条，待算 {len(todo)} 条", flush=True)
    if todo:
        with Pool(3) as p:
            fresh = dict(p.map(work, todo, chunksize=2))
        metrics.update(fresh)
        for e in todo:
            cache[f"{SEG_START}|{SEG_END}|{e['公式']}"] = fresh[e["经典编号"]]
        with open(cache_path, "w", encoding="utf-8") as f:
            json.dump(cache, f, ensure_ascii=False, default=float)
    scored = [(cid, m) for cid, m in metrics.items() if m["IC均值"] is not None]
    scored.sort(key=lambda x: -abs(x[1]["IC均值"]))
    print(f"有 IC {len(scored)} 条，开始贪心去重", flush=True)

    kept, dropped, arrays = [], [], {}
    for cid, m in scored:
        if len(kept) >= TARGET:
            break
        f = engine.eval_formula(by_id[cid]["公式"], wide)
        f = f[(f.index >= SEG_START) & (f.index <= SEG_END)]
        arr = f.to_numpy(dtype=np.float32)[::5].ravel()
        worst, worst_with = 0.0, None
        for k in kept:
            x, y = arrays[k], arr
            mask = np.isfinite(x) & np.isfinite(y)
            c = abs(float(np.corrcoef(x[mask], y[mask])[0, 1])) if mask.sum() >= 100 else 0.0
            if c > worst:
                worst, worst_with = c, k
        if worst >= CORR_LINE:
            dropped.append({"编号": cid, "与谁重复": worst_with,
                            "相关": round(worst, 3), "IC": round(m["IC均值"], 4)})
        else:
            kept.append(cid)
            arrays[cid] = arr

    pop = []
    for i, cid in enumerate(kept, 1):
        e, m = by_id[cid], metrics[cid]
        maxc, max_with = 0.0, None
        for k in kept:
            if k != cid:
                x, y = arrays[k], arrays[cid]
                mask = np.isfinite(x) & np.isfinite(y)
                if mask.sum() >= 100:
                    c = abs(float(np.corrcoef(x[mask], y[mask])[0, 1]))
                    if c > maxc:
                        maxc, max_with = c, k
        sign = 1 if m["IC均值"] >= 0 else -1
        pop.append({
            "种群编号": f"G0-{i:02d}", "来源": "经典", "经典编号": cid, "名称": e.get("名称", ""), "家族": e["家族"],
            "公式": e["公式"], "预期符号": sign,
            "亲本": [], "亲本经典编号": [], "方法": [], "代数": 0, "入池轮次": 0,
            "经济意义": sem.get(cid, ""), "机制假设": mech.get(cid, ""),
            "成绩样本期": [SEG_START, SEG_END],
            "成绩单_IS": {"IC均值": m["IC均值"], "ICIR": m["ICIR"], "覆盖率": m["覆盖率"],
                          "方向IC": m["IC均值"] * sign,
                          "方向ICIR": m["ICIR"] * sign if m["ICIR"] is not None else None},
            "池内最高相关": round(maxc, 3),
            "最高相关因子": f"G0-{kept.index(max_with) + 1:02d}" if max_with else None,
            "验证记录": [], "状态": "在池", "淘汰原因": None,
        })

    out = {
        "说明": "walk-forward 初始种群：2000-2009 样本期 |20日IC| 排名，|相关|≥0.8 贪心去重，50条。在池上限70。",
        "样本期": [SEG_START, SEG_END], "去重线": CORR_LINE, "在池上限": 70,
        "被去重": dropped, "淘汰记录": [], "因子": pop,
    }
    with open(pop_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2, default=float)
    print(f"已写 {pop_path}，共 {len(pop)} 条，被去重 {len(dropped)} 条")
    for p in pop:
        s = p["成绩单_IS"]
        print(f"{p['种群编号']} {p['经典编号']} {p['家族']} IC {s['IC均值']:+.4f} "
              f"ICIR {s['ICIR']:+.3f} 最高相关 {p['池内最高相关']:.2f}")


if __name__ == "__main__":
    main()
