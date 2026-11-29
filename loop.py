# 种群进化编排器（骨架版）：管一轮的完整流程——组装材料 → 生成 → 护栏 → 回测 → 选择 → 写回种群 → 记账
# 本版生成器是假的：用程序按 14 方法的模板机械套亲本，目的是先把整轮流程跑通
# 运行顺序就是文件从上到下的顺序
import ast, gc, json, os, sys, time

RUN = os.path.dirname(os.path.abspath(__file__))
BASE = RUN  # 仓库根目录：数据、pool.json 都在本目录下
sys.path.insert(0, RUN)

import numpy as np
import engine_ext as engine
import bt_ext as bt

# ============================================================
# 配置：一轮的参数（数值均为已定版计划里的建议值）
# ============================================================
POP_PATH = os.path.join(RUN, "population.json")
LEDGER_PATH = os.path.join(RUN, "ledger.jsonl")
CORR_LINE = 0.95      # 与池内因子相关性 ≥ 此值判重复
POP_CAP = 60          # 在池上限
MIN_FRAC = 0.3        # 候选因子有值比例低于此值判不合格
OP_CAP = 24           # 候选公式总算子数上限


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
# 假生成器：按模板套方法，产出本轮 12 条候选
# 每个模板对应 14 方法里的一个动作；窗口变异用语法树改第一个窗口数
# ============================================================
def mutate_window(formula):
    tree = ast.parse(formula, mode="eval")
    for node in ast.walk(tree):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                and node.func.id in engine.WINDOW_OPS and node.args
                and isinstance(node.args[-1], ast.Constant)
                and isinstance(node.args[-1].value, int)):
            w = node.args[-1].value
            node.args[-1].value = w * 2 if w <= 60 else w // 2
            return ast.unparse(tree)
    return None


def fake_generate(by_classic):
    F = {cid: e["公式"] for cid, e in by_classic.items()}
    cands = [
        (["C87"], "3 施加平滑", f"ts_mean({F['C87']}, 20)"),
        (["C87"], "5 中性化处理（行业）", f"{F['C87']} - sector_mean({F['C87']})"),
        (["C47"], "14 正交处理（对个股波动）", f"resid({F['C47']}, ivol20)"),
        (["C11"], "8 条件化处理（流动性门槛）", f"zscore({F['C11']}) * gt(rank(ts_mean(close * volume, 20)), 0.2)"),
        (["C110"], "1 调整窗口长度", mutate_window(F["C110"])),
        (["C81"], "1 调整窗口长度", mutate_window(F["C81"])),
        (["C15", "C64"], "11 加权合成", f"rank({F['C15']}) + rank({F['C64']})"),
        (["C109", "C110"], "11 加权合成", f"rank({F['C109']}) + rank({F['C110']})"),
        (["C87", "C47"], "12 乘积合成", f"rank({F['C87']}) * rank({F['C47']})"),
        (["C109", "C47"], "13 条件合成", f"zscore({F['C109']}) * gt(rank({F['C47']}), 0.5)"),
        (["C183"], "7 反转符号", f"neg({F['C183']})"),
        (["C151"], "6 截尾处理", f"winsorize({F['C151']})"),
    ]
    out = []
    for parents_c, method, formula in cands:
        if not formula:
            continue
        out.append({"亲本": [by_classic[c]["种群编号"] for c in parents_c],
                    "方法": method, "公式": formula, "预期符号": None, "依据": "骨架模板"})
    return out


# ============================================================
# 真生成器候选：从 JSON 文件读（字段：亲本种群编号、方法、公式、预期符号、依据）
# ============================================================
def load_candidates(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# ============================================================
# 相关性：两条因子的数值相关（全样本展平后算）
# ============================================================
def flat_corr(a, b):
    x, y = a.to_numpy(dtype=float).ravel(), b.to_numpy(dtype=float).ravel()
    m = np.isfinite(x) & np.isfinite(y)
    if m.sum() < 100:
        return 0.0
    return float(np.corrcoef(x[m], y[m])[0, 1])


# ============================================================
# 主流程：一轮从头走到尾
# ============================================================
def main():
    pop, active = load_population()
    round_no = 1 + max(e["代数"] for e in pop["因子"])
    by_classic = {e["经典编号"]: e for e in active if e["经典编号"]}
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

    # 在池因子的数值先算好，选择时查重用
    pool_frames = {}
    for e in active:
        f = engine.eval_formula(e["公式"], wide)
        pool_frames[e["种群编号"]] = f[(f.index >= bt.SEG_START) & (f.index <= bt.SEG_END)]
    log("在池因子数值算完")

    if len(sys.argv) > 2 and sys.argv[1] == "--candidates":
        cands = load_candidates(sys.argv[2])
        log(f"读入真生成器候选 {len(cands)} 条")
    else:
        cands = fake_generate(by_classic)
        log(f"生成候选 {len(cands)} 条")
    ledger = []
    admitted = []   # 本轮新入池条目
    admitted_frames = {}   # 本轮已入池者的因子数值，查重用
    seq = 0

    for cand in cands:
        seq += 1
        cid = f"G{round_no}-{seq:02d}"
        parents = cand["亲本"]
        method, formula = cand["方法"], cand["公式"]
        parents_c = [by_pid[p]["经典编号"] for p in parents]
        row = {"轮次": round_no, "编号": cid, "亲本": parents, "亲本经典编号": parents_c,
               "方法": method, "公式": formula, "预期符号": cand.get("预期符号"),
               "依据": cand.get("依据"), "判定": None, "原因": None}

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
        # 护栏三：与种群公式字符串查重
        if any(e["公式"] == formula for e in pop["因子"]):
            row["判定"], row["原因"] = "不合格", "公式与种群已有条目完全相同"
            ledger.append(row); log(f"{cid} 不合格：公式重复"); continue
        # 护栏四：能算且有值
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

        # 选择：先过成绩关（单亲本比亲本；双亲本比更高的亲本）
        p_cards = [by_pid[p]["成绩单_IS"] for p in parents]
        bar = max(p_cards, key=lambda c: c["IC均值"])
        if not (ic > bar["IC均值"] and icir >= bar["ICIR"]):
            row["判定"], row["原因"] = "淘汰", f"未优于亲本（亲本 IC {bar['IC均值']:.4f} / ICIR {bar['ICIR']:.3f}）"
            ledger.append(row); log(f"{cid} 淘汰：IC {ic:.4f} 未优于亲本 {bar['IC均值']:.4f}"); continue
        # 选择：再过相关关（不查亲本本身，改法本来就和亲本像；查其余在池因子与本轮已入池者）
        refs = {pid: fr for pid, fr in pool_frames.items() if pid not in parents}
        refs.update(admitted_frames)
        worst, worst_pid = 0.0, None
        for pid, fr in refs.items():
            c = abs(flat_corr(fac, fr))
            if c > worst:
                worst, worst_pid = c, pid
        if worst >= CORR_LINE:
            row["判定"], row["原因"] = "淘汰", f"与 {worst_pid} 重复（相关 {worst:.2f}）"
            ledger.append(row); log(f"{cid} 淘汰：与 {worst_pid} 相关 {worst:.2f}"); continue

        # 入池
        entry = {"种群编号": cid, "经典编号": None, "家族": "生成",
                 "公式": formula, "亲本": parents, "方法": method,
                 "代数": round_no, "成绩单_IS": card, "状态": "在池",
                 "池内最高相关": round(worst, 3)}
        admitted.append(entry)
        admitted_frames[cid] = fac
        row["判定"] = "入池"
        ledger.append(row)
        log(f"{cid} 入池：IC {ic:.4f} ICIR {icir:.3f}（亲本 {bar['IC均值']:.4f}）")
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
