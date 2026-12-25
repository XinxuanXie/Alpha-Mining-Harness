# 材料包组装：把种群现状、约束和候选格式打包成一份给 agent 看的材料
# 含上一轮全部候选记录（因子、方法、公式、判定与表现）供子 agent 参考；agent 看不到数据本身
import json, os

RUN = os.path.dirname(os.path.abspath(__file__))

METHODS = """1. 调整窗口长度。窗口决定因子的历史覆盖范围与响应速度。窗口过短，噪声占比高，换手上升；窗口过长，信号滞后。窗口长度应与因子的可预测期限匹配。
2. 更换窗口统计量。同一窗口内，均值、标准差与斜率分别度量水平、波动与趋势。亲本预测力不足时，更换度量对象，检验另一统计特征是否含有预测信息。
3. 施加平滑。单期观测噪声较大时，以移动平均或衰减加权降低噪声占比，提高 ICIR 与因子自相关，并降低换手。
4. 更换归一化方式。将原始值转换为截面秩、标准化值或时序相对位置，使比较基于相对位置而非数值大小，消除量纲与分布形态的影响。
5. 中性化处理。对市值、行业等系统性暴露作残差化，剥离非因子自身的成分。剩余部分方为因子的独立预测力。
6. 截尾处理。极端观测对 IC 估计的影响不成比例。先行截尾，再评估其余修正，所得结果反映样本主体的关系。
7. 反转符号。因子与收益呈系统性反向关系时，整体反转符号即得有效因子，机制解释的方向相应修正。
8. 条件化处理。关系仅在特定市场状态下成立时，以条件开关限定因子的生效范围，避免全样本平均对信号的稀释。
9. 非线性变换。关系呈非线性时，以幂变换或对数变换放大有效区间、压缩无效区间，使排序与真实关系一致。
10. 比率化处理。将输入由原始量替换为比率形式，如以收益率替代价格变动、以相对均量替代成交量，消除价格水平与规模对排序的影响。
11. 加权合成。信息来源不同的两条因子，各自转换为截面秩后加权相加，噪声相互抵消，信号叠加，合成 IC 通常高于任一单条。合成以信息互补为前提，同源因子合成不产生增益。
12. 乘积合成。两条因子相乘，仅在两者同时取高值时给出高分，用于捕捉交互效应，即单条预测力弱、联合出现时预测力强的模式。
13. 条件合成。一条因子的有效性依赖于另一条因子的状态时，以后者为条件变量，前者仅在该状态下启用。
14. 正交合成。先将一条因子对另一条作残差化，剔除重复信息，再将残差部分与原因子合成，保证引入的成分为纯增量信息。"""


def main():
    pop = json.load(open(os.path.join(RUN, "population.json"), encoding="utf-8"))
    active = [e for e in pop["因子"] if e["状态"] == "在池"]
    active.sort(key=lambda e: e["种群编号"])
    round_no = 1 + max(e["代数"] for e in pop["因子"])

    lines = []
    lines.append(f"# 第 {round_no} 轮生成材料包\n")
    lines.append("## 任务\n")
    lines.append("主 agent 读本包：按在池因子条数派子 agent，每条在池因子分配一个子 agent，每人产出一条候选。派发只给分到的因子编号，不带方法倾向。每个子 agent 修改分到的因子，或再自选一条杂交，方法自选。材料包含上一轮全部候选记录。")
    lines.append("每份候选给出：亲本种群编号（1 或 2 个，实际使用的因子）、方法编号与名称、完整公式、预期符号、一句机制假设（这次修改为什么应该有效）。\n")
    lines.append("## 在池因子（按编号排序）\n")
    lines.append("编号 | 家族 | 池内最高相关 | 经济意义/机制假设 | 公式")
    for e in active:
        corr = e.get("池内最高相关")
        corr_s = f"{corr:.2f}" if corr is not None else ""
        lines.append(f"{e['种群编号']} | {e.get('家族','')} | {corr_s} | {e.get('经济意义') or e.get('机制假设','')} | {e['公式']}")
    # 上一轮全部候选记录：改的因子、方法、公式、机制假设、判定与表现
    ledger_path = os.path.join(RUN, "ledger.jsonl")
    if round_no > 1 and os.path.exists(ledger_path):
        prev, prev_valid = [], []
        for line in open(ledger_path, encoding="utf-8"):
            r = json.loads(line)
            if r.get("轮次") == round_no - 1 and r.get("判定"):
                prev.append(r)
            if r.get("窗口") == round_no - 1 and "验证IC" in r:
                prev_valid.append(r)
        if prev:
            lines.append(f"\n## 上一轮（第 {round_no - 1} 轮）全部候选记录（样本期表现）\n")
            for r in prev:
                lines.append(json.dumps(r, ensure_ascii=False))
        if prev_valid:
            lines.append(f"\n## 上一窗口（窗口 {round_no - 1}）验证记录（样本外表现）\n")
            for r in prev_valid:
                lines.append(json.dumps(r, ensure_ascii=False))
    lines.append("\n## 方法清单（14 个动作）\n")
    lines.append(METHODS)
    lines.append("\n## 约束\n")
    lines.append("- 公式只能用白名单算子与字段：字段 open/high/low/close/volume/mktcap/mktret/ivol20/resid_ret；"
                 "算子以亲本公式中出现的为准，外加 rank/zscore/winsorize/neg/ts_mean/ts_rank/sector_mean/resid/where/gt/delay/delta/ts_std/signed_power/power/log/abs/sign/sqrt/inverse/ts_sum/ts_min/ts_max/ts_median/ts_skew/ts_kurt/ts_decay/ts_count/ts_corr/ts_beta/ts_argmax/ts_argmin/rank_sector")
    lines.append("- 亲本公式可整体嵌进新公式（如 ts_mean(亲本公式, 20)），也可取两个亲本做合成")
    lines.append("- 禁止按价格水平直接排序的构造（裸 log(close)、裸 close 参与排序）")
    lines.append("- 公式总算子数不超过 15")
    lines.append("- 滚动窗口算子（ts_mean/ts_sum/ts_std/ts_min/ts_max/ts_rank/ts_corr/ts_median/ts_skew/ts_kurt/ts_decay/ts_count/ts_argmax/ts_argmin/ts_beta/ema/decay_linear/ts_slope/ts_product/ts_quantile）窗口不超过 252 日；delay/delta 移位不限")
    lines.append("- 同一条因子一轮最多被选 3 次作杂交第二条，超限候选退回重新修改")
    lines.append("- 方法数量不限：14 个方法在规则允许范围内可任意组合使用，候选里注明用过的方法编号与名称")
    out_dir = os.path.join(RUN, "research", "evolution")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, f"context_round{round_no}.md")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"已写 {out}：在池 {len(active)} 条，目标轮次 {round_no}")


if __name__ == "__main__":
    main()
