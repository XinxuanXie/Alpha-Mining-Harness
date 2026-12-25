# 样本外验证：种群冻结，在验证期算每条在池因子的 IC，方向 IC 小于零的淘汰
# 用法：python validate.py --window 1 --valid-start 2010-01-01 --valid-end 2012-12-31
# 方向 IC = 验证期 IC × 预期符号；方向对但弱的留着，强弱由种群上限淘汰清理
# 验证后写回 population.json、账本记验证行、种群快照存 research/evolution/population_window{窗口}.json
import json, os, sys, time
from datetime import date, timedelta
from multiprocessing import get_context

RUN = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, RUN)

import engine_ext as engine
import bt_ext as bt

try:
    import pyarrow  # noqa: F401
except ImportError:
    print("缺少 pyarrow，请用实验区 venv 的 python 运行：~/workspace/classic-screen-20261128/venv/bin/python")
    sys.exit(2)

POP_PATH = os.path.join(RUN, "population.json")
POP_CAP = 70  # 在池上限：验证淘汰后仍超限时，按样本期 |IC| 淘汰末位
LEDGER_PATH = os.path.join(RUN, "ledger.jsonl")
N_WORKERS = max(1, min(4, os.cpu_count() or 1))
_WIDE = None


def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def _init_worker(seg_start, seg_end, load_end):
    global _WIDE
    bt.SEG_START, bt.SEG_END, bt.LOAD_END = seg_start, seg_end, load_end
    if _WIDE is None:
        engine.LOAD_END = bt.LOAD_END
        engine.BASE = RUN
        for attr in dir(engine):
            if attr.endswith("_PATH"):
                setattr(engine, attr, os.path.join(RUN, "data", os.path.basename(getattr(engine, attr))))
        _WIDE = engine.load_wide()


def _score(job):
    pid, formula = job
    try:
        fac = engine.eval_formula(formula, _WIDE)
        fac = fac[(fac.index >= bt.SEG_START) & (fac.index <= bt.SEG_END)]
        return pid, bt.light_metrics(fac, _WIDE)
    except Exception as ex:
        return pid, {"IC均值": None, "ICIR": None, "覆盖率": None, "错误": type(ex).__name__}


def main():
    args = sys.argv[1:]
    def opt(name):
        return args[args.index(name) + 1] if name in args else None
    window, valid_start, valid_end = opt("--window"), opt("--valid-start"), opt("--valid-end")
    if not window or not valid_start or not valid_end:
        print("用法：python validate.py --window <窗口号> --valid-start YYYY-MM-DD --valid-end YYYY-MM-DD")
        sys.exit(2)
    bt.SEG_START, bt.SEG_END = valid_start, valid_end
    bt.LOAD_END = valid_end  # 加载截止即验证期末，段末标签自动缺失，不读下一段价格

    pop = json.load(open(POP_PATH, encoding="utf-8"))
    active = [e for e in pop["因子"] if e["状态"] == "在池"]
    log(f"窗口 {window} 样本外验证 {valid_start} 至 {valid_end}：在池 {len(active)} 条")

    global _WIDE
    _init_worker(bt.SEG_START, bt.SEG_END, bt.LOAD_END)
    jobs = [(e["种群编号"], e["公式"]) for e in active]
    if N_WORKERS <= 1:
        scores = dict(_score(j) for j in jobs)
    else:
        ctx = get_context("fork" if sys.platform != "win32" else "spawn")
        with ctx.Pool(N_WORKERS, initializer=_init_worker,
                      initargs=(bt.SEG_START, bt.SEG_END, bt.LOAD_END)) as pool:
            scores = dict(pool.map(_score, jobs))

    rows, eliminated = [], []
    for e in active:
        m = scores[e["种群编号"]]
        sign = e.get("预期符号") or 1
        dic = m["IC均值"] * sign if m["IC均值"] is not None else None
        e.setdefault("验证记录", []).append(
            {"窗口": int(window), "验证期": [valid_start, valid_end],
             "IC": m["IC均值"], "ICIR": m["ICIR"], "覆盖率": m.get("覆盖率"), "方向IC": dic})
        verdict = "保留"
        if dic is None or dic < 0:
            verdict = "淘汰"
            e["状态"] = "淘汰"
            e["淘汰原因"] = "样本外验证无值" if dic is None else f"样本外验证方向 IC {dic:.4f} 小于零，方向反转"
            eliminated.append(e["种群编号"])
            pop.setdefault("淘汰记录", []).append(
                {"编号": e["种群编号"], "窗口": int(window),
                 "原因": "样本外验证无值" if dic is None else f"样本外验证方向 IC {dic:.4f} 小于零，方向反转"})
        rows.append({"窗口": int(window), "验证期": [valid_start, valid_end],
                     "编号": e["种群编号"], "验证IC": m["IC均值"], "验证ICIR": m["ICIR"],
                     "方向IC": dic, "判定": verdict})
        log(f"{e['种群编号']} 验证 IC {m['IC均值'] if m['IC均值'] is None else round(m['IC均值'], 4)} "
            f"方向 IC {dic if dic is None else round(dic, 4)} {verdict}")

    # 上限控制在验证之后、下一窗口回测之前：仍超 70 条时按样本期 |IC| 排名淘汰末位
    remaining = [e for e in active if e["状态"] == "在池"]
    while len(remaining) > POP_CAP:
        worst_e = min(remaining, key=lambda e: abs((e.get("成绩单_IS") or {}).get("IC均值") or 0))
        worst_e["状态"] = "淘汰"
        worst_e["淘汰原因"] = "验证后仍超上限 70 条，按样本期 |IC| 淘汰末位"
        eliminated.append(worst_e["种群编号"])
        pop.setdefault("淘汰记录", []).append(
            {"编号": worst_e["种群编号"], "窗口": int(window),
             "原因": "验证后仍超上限 70 条，按样本期 |IC| 淘汰末位"})
        remaining.remove(worst_e)
        log(f"{worst_e['种群编号']} 验证后超上限淘汰")

    with open(POP_PATH, "w", encoding="utf-8") as f:
        json.dump(pop, f, ensure_ascii=False, indent=2, default=float)
    snap = os.path.join(RUN, "research", "evolution", f"population_window{window}.json")
    with open(snap, "w", encoding="utf-8") as f:
        json.dump(pop, f, ensure_ascii=False, indent=2, default=float)
    with open(LEDGER_PATH, "a", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False, default=float) + "\n")
        f.write(json.dumps({"窗口": int(window), "验证汇总": True,
                            "验证条数": len(rows), "淘汰": eliminated,
                            "在池总数": len(active) - len(eliminated)},
                           ensure_ascii=False) + "\n")
    log(f"验证结束：淘汰 {len(eliminated)} 条 {eliminated}，在池 {len(active) - len(eliminated)} 条，快照 {snap}")


if __name__ == "__main__":
    main()
