# 种群进化编排器：读审核通过的候选文件，护栏 → 回测 → 选择 → 写回种群 → 记账
# 生成由子 agent 完成（见 SKILL.md），本文件不生成候选；必须带 --candidates 运行
# 运行顺序就是文件从上到下的顺序
import ast, gc, json, os, sys, time

import numpy as np

RUN = os.path.dirname(os.path.abspath(__file__))
BASE = RUN  # 仓库根目录：数据、pool.json 都在本目录下
sys.path.insert(0, RUN)

import engine_ext as engine
import bt_ext as bt

# 运行环境检查：回测一律用实验区 venv 的 python（带 pyarrow），缺失直接退出
try:
    import pyarrow  # noqa: F401
except ImportError:
    print("缺少 pyarrow，请用实验区 venv 的 python 运行：~/workspace/classic-screen-20261128/venv/bin/python")
    sys.exit(2)

# ============================================================
# 配置：一轮的参数（数值均为已定版计划里的建议值）
# ============================================================
POP_PATH = os.path.join(RUN, "population.json")
LEDGER_PATH = os.path.join(RUN, "ledger.jsonl")
POP_CAP = 60          # 在池上限
MIN_FRAC = 0.3        # 候选因子有值比例低于此值判不合格
OP_CAP = 12           # 候选公式总算子数上限
ROLL_WINDOW_MAX = 252  # 滚动窗口算子窗口上限（日）；delay/delta 移位不限
ROLL_WINDOW_OPS = {"ts_mean", "ts_sum", "ts_std", "ts_min", "ts_max", "ts_rank", "ts_corr",
                   "ts_median", "ts_skew", "ts_kurt", "ts_decay", "ts_count", "ts_argmax", "ts_argmin",
                   "ts_beta", "ema", "decay_linear", "ts_slope", "ts_product", "ts_quantile"}


def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


# ============================================================
# 读种群：拿到在池因子和它们的成绩
# ============================================================
def load_population():
    with open(POP_PATH, encoding="utf-8") as f:
        pop = json.load(f)
    active = [e for e in pop["因子"] if e["状态"] == "在池"]
    return pop, active


# ============================================================
# 审核通过的候选：从 JSON 文件读（字段：亲本种群编号、方法、公式、预期符号、机制假设）
# ============================================================
def load_candidates(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# ============================================================
# 主流程：一轮从头走到尾
# ============================================================
def main():
    if len(sys.argv) < 3 or sys.argv[1] != "--candidates":
        print("用法：python loop.py --candidates <候选文件>")
        sys.exit(2)
    pop, active = load_population()
    round_no = 1 + max(e["代数"] for e in pop["因子"])
    by_pid = {e["种群编号"]: e for e in pop["因子"]}
    log(f"第 {round_no} 轮开始：在池 {len(active)} 条")

    # 数据只加载一次，全轮共用
    engine.LOAD_END = bt.LOAD_END
    engine.BASE = BASE
    for attr in dir(engine):
        if attr.endswith("_PATH"):
            setattr(engine, attr, os.path.join(BASE, "data", os.path.basename(getattr(engine, attr))))
    wide = engine.load_wide()
    log(f"wide 加载完成 {wide['close'].shape}")

    cands = load_candidates(sys.argv[2])
    log(f"读入候选 {len(cands)} 条")
    ledger = []
    parent_fac_cache = {}  # 亲本因子值缓存：只为入池候选算与亲本的相关性
    admitted = []   # 本轮新入池条目
    seq = 0

    for cand in cands:
        seq += 1
        cid = f"G{round_no}-{seq:02d}"
        parents = cand["亲本"]
        method, formula = cand["方法"], cand["公式"]
        parents_c = [by_pid[p]["经典编号"] for p in parents]
        row = {"轮次": round_no, "编号": cid, "亲本": parents, "亲本经典编号": parents_c,
               "方法": method, "公式": formula, "预期符号": cand.get("预期符号"),
               "机制假设": cand.get("机制假设", cand.get("依据")), "判定": None, "原因": None}

        # 护栏一：白名单
        ok, bad = engine.check_whitelist(formula)
        if not ok:
            row["判定"], row["原因"] = "不合格", f"超白名单 {bad}"
            ledger.append(row); log(f"{cid} 不合格：超白名单"); continue
        # 护栏二：复杂度（总算子数）
        n_ops = sum(1 for n in ast.walk(ast.parse(formula, mode="eval")) if isinstance(n, ast.Call))
        if n_ops > OP_CAP:
            row["判定"], row["原因"] = "不合格", f"算子数 {n_ops} 超上限 {OP_CAP}"
            ledger.append(row); log(f"{cid} 不合格：算子数 {n_ops}"); continue
        # 护栏三：滚动窗口上限（只查静态公式，不算数据）
        bad_window = None
        try:
            tree = ast.parse(formula, mode="eval")
        except Exception:
            tree = None
        if tree is not None:
            for node in ast.walk(tree):
                if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                        and node.func.id in ROLL_WINDOW_OPS and len(node.args) >= 2
                        and isinstance(node.args[1], ast.Constant) and isinstance(node.args[1].value, int)
                        and node.args[1].value > ROLL_WINDOW_MAX):
                    bad_window = (node.func.id, node.args[1].value)
                    break
        if bad_window is not None:
            row["判定"], row["原因"] = "不合格", f"滚动窗口超上限 {bad_window[0]}({bad_window[1]} 日 > {ROLL_WINDOW_MAX} 日)"
            ledger.append(row); log(f"{cid} 不合格：滚动窗口超上限"); continue
        # 护栏四：与种群公式字符串查重
        if any(e["公式"] == formula for e in pop["因子"]):
            row["判定"], row["原因"] = "不合格", "公式与种群已有条目完全相同"
            ledger.append(row); log(f"{cid} 不合格：公式重复"); continue
        # 护栏五：能算且有值
        try:
            fac = engine.eval_formula(formula, wide)
        except Exception as ex:
            row["判定"], row["原因"] = "不合格", f"求值失败 {type(ex).__name__}"
            ledger.append(row); log(f"{cid} 不合格：求值失败"); continue
        fac = fac[(fac.index >= bt.SEG_START) & (fac.index <= bt.SEG_END)]
        if float(fac.notna().mean().mean()) < MIN_FRAC:
            row["判定"], row["原因"] = "不合格", "有值比例过低"
            ledger.append(row); log(f"{cid} 不合格：有值比例过低"); continue

        # 回测：只算不判
        card = bt.scorecard(fac, wide)
        ic, icir = card["IC均值"], card["ICIR"]
        row["成绩单_IS"] = card
        if ic is None:
            row["判定"], row["原因"] = "淘汰", "成绩单无值"
            ledger.append(row); log(f"{cid} 淘汰：无值"); continue

        # 选择：按方向 IC 比较（方向 IC = IC × 预期符号；负向因子越负越好，不能拿裸 IC 比）
        sign = cand.get("预期符号", 1) or 1
        dic = ic * sign
        dicir = icir * sign if icir is not None else None

        def _dir(c):
            v, w = c.get("IC均值"), c.get("ICIR")
            return (v * sign if v is not None else float("-inf"),
                    w * sign if w is not None else float("-inf"))
        p_cards = [by_pid[p]["成绩单_IS"] for p in parents]
        bar = max(p_cards, key=lambda c: _dir(c)[0])
        bar_dic, bar_dicir = _dir(bar)
        if dicir is None or not (dic > bar_dic and dicir >= bar_dicir):
            row["判定"], row["原因"] = "淘汰", f"未优于亲本（亲本方向 IC {bar_dic:.4f} / 方向 ICIR {bar_dicir:.3f}，预期符号 {sign:+d}）"
            ledger.append(row); log(f"{cid} 淘汰：方向 IC {dic:.4f} 未优于亲本 {bar_dic:.4f}"); continue
        # 入池
        entry = {"种群编号": cid, "经典编号": None, "家族": "生成",
                 "公式": formula, "亲本": parents, "方法": method,
                 "代数": round_no, "成绩单_IS": card, "状态": "在池",
                 "池内最高相关": None}
        # 池内最高相关：与亲本的最大 |相关|（展平因子值 Pearson，与 build_population 同口径；亲本因子值 run 内缓存）
        max_corr = None
        for p in parents:
            if p not in parent_fac_cache:
                try:
                    pf = engine.eval_formula(by_pid[p]["公式"], wide)
                    parent_fac_cache[p] = pf[(pf.index >= bt.SEG_START) & (pf.index <= bt.SEG_END)]
                except Exception:
                    parent_fac_cache[p] = None
            pf = parent_fac_cache[p]
            if pf is None:
                continue
            x = fac.to_numpy(dtype=float).ravel()
            y = pf.to_numpy(dtype=float).ravel()
            m = np.isfinite(x) & np.isfinite(y)
            if m.sum() >= 100 and np.std(x[m]) > 0 and np.std(y[m]) > 0:
                c = float(np.corrcoef(x[m], y[m])[0, 1])
                if max_corr is None or abs(c) > abs(max_corr):
                    max_corr = c
        entry["池内最高相关"] = round(max_corr, 3) if max_corr is not None else None
        admitted.append(entry)
        row["判定"] = "入池"
        ledger.append(row)
        log(f"{cid} 入池：方向 IC {dic:.4f} 方向 ICIR {dicir:.3f}（亲本方向 IC {bar_dic:.4f}）")
        gc.collect()

    # 反转替换：入池者若是某亲本的纯反转，被反转的亲本退出（同一信息只留正向版）
    for a in admitted:
        if a["方法"].startswith("7 ") and len(a["亲本"]) == 1:
            p = by_pid[a["亲本"][0]]
            if p["状态"] == "在池":
                p["状态"] = "淘汰"
                pop.setdefault("淘汰记录", []).append(
                    {"编号": p["种群编号"], "轮次": round_no, "原因": f"被反转版 {a['种群编号']} 替代"})
                log(f"{p['种群编号']} 被反转版 {a['种群编号']} 替代，退出")

    # 种群上限：超限时按 IC 淘汰末位
    for a in admitted:
        pop["因子"].append(a)
    now_active = [e for e in pop["因子"] if e["状态"] == "在池"]
    while len(now_active) > POP_CAP:
        worst_e = min(now_active, key=lambda e: e["成绩单_IS"]["IC均值"])
        worst_e["状态"] = "淘汰"
        pop.setdefault("淘汰记录", []).append(
            {"编号": worst_e["种群编号"], "轮次": round_no, "原因": "种群超上限，按 IC 淘汰末位"})
        now_active.remove(worst_e)
        log(f"{worst_e['种群编号']} 超上限淘汰")

    # 写回种群与记账
    with open(POP_PATH, "w", encoding="utf-8") as f:
        json.dump(pop, f, ensure_ascii=False, indent=2, default=float)
    with open(LEDGER_PATH, "a", encoding="utf-8") as f:
        for row in ledger:
            f.write(json.dumps(row, ensure_ascii=False, default=float) + "\n")
        best = max(now_active, key=lambda e: e["成绩单_IS"]["IC均值"])
        summary = {"轮次": round_no, "汇总": True, "生成": len(cands),
                   "入池": sum(1 for r in ledger if r["判定"] == "入池"),
                   "在池总数": len(now_active),
                   "当前最优": {"编号": best["种群编号"], "IC": best["成绩单_IS"]["IC均值"]},
                   "累计回测": sum(1 for r in ledger if r.get("成绩单_IS"))}
        f.write(json.dumps(summary, ensure_ascii=False, default=float) + "\n")
    log(f"第 {round_no} 轮结束：入池 {summary['入池']} 条，在池 {len(now_active)} 条，"
        f"当前最优 {best['种群编号']} IC {best['成绩单_IS']['IC均值']:.4f}")


if __name__ == "__main__":
    main()
