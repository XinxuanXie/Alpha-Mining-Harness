"""因子秩相关诊断：两个因子逐日截面 Spearman 秩相关的均值/中位/高相关天数占比，
用于经验去重（新因子是否与已有因子排同一批股票）。只读诊断：不写登记表、不写 results/。
用法：
  python tools/backtest/factor_corr.py --formula-a "<公式1>" --formula-b "<公式2>" [--segment is]
  python tools/backtest/factor_corr.py --formula "<公式>" --against C10 [--segment is]
  python tools/backtest/factor_corr.py --formula "<公式>" --against-all [--segment is] [--top 5]
判定：日秩相关均值 |mean| >= 0.90 判 likely duplicate（与初筛去重阈值 |rank corr| >= 0.90 一致），
否则 distinct；同时报告两因子各自 60 日 IC 序列的相关系数（IC 是否同向波动）。
三种模式须且只能选一种；--against-all 全库比对较慢（约数分钟），逐条试算、失败跳过并计数。
"""

import argparse
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import engine
import backtest as bt

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
FORMULAS_JSON = os.path.join(ROOT, "classic_library", "formulas.json")

DUP_THRESHOLD = 0.90  # 日秩相关均值 |mean| 达到此值判 likely duplicate，与初筛去重阈值一致
MIN_IC_DAYS = 30  # IC 序列相关系数至少需要的共同有效天数


def load_segment(segment):
    """按段加载宽表；返回 (wide, 段起日, 段止日, 段中文名)。"""
    load_end, seg_start, seg_end, seg_name = bt.SEGMENTS[segment]
    engine.LOAD_END = load_end
    wide = engine.load_wide()
    return wide, seg_start, seg_end, seg_name


def eval_in_segment(formula, wide, seg_start, seg_end):
    """白名单校验 + 求值 + 切段；失败返回 (None, 原因)，成功返回 (因子宽表, None)。"""
    ok, bad = engine.check_whitelist(formula)
    if not ok:
        return None, f"公式错误：{'、'.join(bad)} 不在清单内"
    try:
        fac = engine.eval_formula(formula, wide)
    except Exception as e:
        return None, f"计算失败：{e}"
    return fac[(fac.index >= seg_start) & (fac.index <= seg_end)], None


def rank_corr_series(fac_a, fac_b):
    """逐日截面 Spearman 秩相关序列（只取两因子皆非空的股票；复用回测的日 IC 算法）。"""
    return bt._ic_series(fac_a, fac_b)


def summarize_corr(series):
    """秩相关序列的摘要：有效天数、均值、中位、|corr|>=0.90 天数占比、判定。"""
    s = series.dropna()
    n = len(s)
    if n == 0:
        return {"n_days": 0, "mean": None, "median": None, "frac_ge_090": None, "verdict": "no data"}
    mean = float(s.mean())
    frac = float((s.abs() >= DUP_THRESHOLD).mean())
    verdict = "likely duplicate" if abs(mean) >= DUP_THRESHOLD else "distinct"
    return {"n_days": n, "mean": mean, "median": float(s.median()),
            "frac_ge_090": frac, "verdict": verdict}


def ic_series_corr(fac_a, fac_b, wide):
    """两因子各自 60 日 IC 序列的 Pearson 相关系数；共同有效天数不足返回 (None, 天数)。"""
    ic_a = bt.daily_ic_series(fac_a, wide)
    ic_b = bt.daily_ic_series(fac_b, wide)
    both = pd.DataFrame({"a": ic_a, "b": ic_b}).dropna()
    if len(both) < MIN_IC_DAYS:
        return None, len(both)
    return float(both["a"].corr(both["b"])), len(both)


def print_pair(name_a, name_b, fac_a, fac_b, wide, seg_name, seg_start, seg_end):
    """打印一对因子的秩相关诊断。"""
    series = rank_corr_series(fac_a, fac_b)
    s = summarize_corr(series)
    ic_corr, ic_n = ic_series_corr(fac_a, fac_b, wide)
    print(f"因子 A：{name_a}")
    print(f"因子 B：{name_b}")
    print(f"段：{seg_name}（{seg_start}–{seg_end}）")
    print(f"有效天数：{s['n_days']}")
    if s["mean"] is None:
        print("日秩相关：无有效天数")
        return s
    print(f"日秩相关均值：{s['mean']:.4f}")
    print(f"日秩相关中位：{s['median']:.4f}")
    print(f"|corr| >= 0.90 天数占比：{s['frac_ge_090']:.3f}")
    print(f"判定：{s['verdict']}（均值 |corr| {abs(s['mean']):.4f} {'≥' if abs(s['mean']) >= DUP_THRESHOLD else '<'} 0.90）")
    if ic_corr is None:
        print(f"60 日 IC 序列相关系数：不足（共同有效天数 {ic_n} < {MIN_IC_DAYS}）")
    else:
        print(f"60 日 IC 序列相关系数：{ic_corr:.4f}（共同有效天数 {ic_n}）")
    return s


def main():
    ap = argparse.ArgumentParser(description="因子秩相关诊断：两个因子逐日截面 Spearman 秩相关，用于经验去重（只读，不写登记表与 results/）。")
    ap.add_argument("--formula-a", default=None, help="因子 A 的公式；与 --formula-b 配对使用")
    ap.add_argument("--formula-b", default=None, help="因子 B 的公式；与 --formula-a 配对使用")
    ap.add_argument("--formula", default=None, help="待查因子公式；与 --against 或 --against-all 配对使用")
    ap.add_argument("--against", default=None, help="经典库条目编号，如 C10；与 --formula 配对使用")
    ap.add_argument("--against-all", action="store_true", help="与全库可跑条目逐条比对；与 --formula 配对使用")
    ap.add_argument("--top", type=int, default=5, help="--against-all 时列出 |均值秩相关| 最高的条数，默认 5")
    ap.add_argument("--segment", choices=list(bt.SEGMENTS), default="is",
                    help="数据段：is（2010–2016）、oos（2017–2019）、holdout（2020–2026，须加 --allow-holdout）；默认 is")
    ap.add_argument("--allow-holdout", action="store_true", help="授权访问 holdout 段（须同时写 --holdout-reason）")
    ap.add_argument("--holdout-reason", default=None, help="访问 holdout 段的原因")
    args = ap.parse_args()

    if args.segment == "holdout" and not args.allow_holdout:
        print("holdout 段封存：须加 --allow-holdout 并用 --holdout-reason 写明原因")
        return 2
    if args.segment == "holdout" and not (args.holdout_reason or "").strip():
        print("holdout 段封存：须用 --holdout-reason 写明原因")
        return 2

    mode_pair = bool(args.formula_a) or bool(args.formula_b)
    mode_against = bool(args.against)
    mode_all = bool(args.against_all)
    if sum([mode_pair, mode_against, mode_all]) != 1:
        print("须且只能选一种模式：--formula-a/--formula-b 配对，或 --formula + --against，或 --formula + --against-all")
        return 2
    if mode_pair and not (args.formula_a and args.formula_b):
        print("--formula-a 与 --formula-b 须同时给")
        return 2
    if (mode_against or mode_all) and not args.formula:
        print("--against / --against-all 须与 --formula 配对使用")
        return 2
    if args.top < 1:
        print("--top 至少为 1")
        return 2

    try:
        wide, seg_start, seg_end, seg_name = load_segment(args.segment)
    except Exception as e:
        print(f"数据加载失败：{e}")
        return 1

    if mode_pair:
        fac_a, err = eval_in_segment(args.formula_a, wide, seg_start, seg_end)
        if err:
            print(f"因子 A {err}")
            return 1
        fac_b, err = eval_in_segment(args.formula_b, wide, seg_start, seg_end)
        if err:
            print(f"因子 B {err}")
            return 1
        print_pair(args.formula_a, args.formula_b, fac_a, fac_b, wide, seg_name, seg_start, seg_end)
        return 0

    # --against / --against-all：先算待查因子
    fac, err = eval_in_segment(args.formula, wide, seg_start, seg_end)
    if err:
        print(err)
        return 1

    with open(FORMULAS_JSON, encoding="utf-8") as f:
        lib = json.load(f)
    items = {it["id"]: it for it in lib["items"]}

    if mode_against:
        it = items.get(args.against)
        if it is None:
            print(f"经典库无此编号：{args.against}")
            return 1
        if it["status"] != "runnable":
            print(f"{args.against} 不可跑（{it['reason']}），无法比对")
            return 1
        fac_b, err = eval_in_segment(it["formula"], wide, seg_start, seg_end)
        if err:
            print(f"{args.against} {err}")
            return 1
        print_pair(args.formula, f"{args.against} {it['name']}（{it['family']}）", fac, fac_b,
                   wide, seg_name, seg_start, seg_end)
        return 0

    # --against-all：与全库可跑条目逐条比对，按 |均值秩相关| 排序
    runnable = [it for it in lib["items"] if it["status"] == "runnable"]
    rows, failed = [], []
    for i, it in enumerate(runnable, 1):
        if i % 25 == 0 or i == len(runnable):
            print(f"比对进度：{i}/{len(runnable)}", flush=True)
        fac_b, err = eval_in_segment(it["formula"], wide, seg_start, seg_end)
        if err:
            failed.append((it["id"], err))
            continue
        s = summarize_corr(rank_corr_series(fac, fac_b))
        if s["mean"] is None:
            failed.append((it["id"], "无有效天数"))
            continue
        rows.append({"id": it["id"], "family": it["family"], "name": it["name"],
                     "mean": s["mean"], "median": s["median"],
                     "frac_ge_090": s["frac_ge_090"], "verdict": s["verdict"]})
    rows.sort(key=lambda r: abs(r["mean"]), reverse=True)
    print(f"待查因子：{args.formula}")
    print(f"段：{seg_name}（{seg_start}–{seg_end}）；比对 {len(rows)} 条，跳过 {len(failed)} 条")
    print(f"top {min(args.top, len(rows))}（按 |均值秩相关| 排序）：")
    for j, r in enumerate(rows[:args.top], 1):
        print(f"  {j}. {r['id']} {r['name']}（{r['family']}）：均值 {r['mean']:.4f}，中位 {r['median']:.4f}，"
              f"|corr|>=0.90 天数占比 {r['frac_ge_090']:.3f} → {r['verdict']}")
    if failed:
        print("跳过的条目：" + "、".join(f"{i}（{e}）" for i, e in failed[:10])
              + ("…" if len(failed) > 10 else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
