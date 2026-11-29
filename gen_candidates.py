# 第 2 轮候选生成（生成器产出）：亲本与方法由生成决策给定，公式从种群文件取亲本原文拼装，避免转写错误
# 利用组 15 条：改进最强亲本；探索组 15 条：中等亲本、翻转、跨信息组合、未试方法
import json, os

RUN = os.path.dirname(os.path.abspath(__file__))
pop = json.load(open(os.path.join(RUN, "population.json"), encoding="utf-8"))
F = {e["种群编号"]: e["公式"] for e in pop["因子"] if e["状态"] == "在池"}

CANDS = [
    # ---------- 利用组 ----------
    (["G1-09"], "3 施加平滑", lambda a: f"ts_mean({a[0]}, 10)", 1,
     "平滑在 C87 上已验有效，乘积因子噪声更大，先平滑"),
    (["G1-01", "G0-03"], "12 乘积合成", lambda a: f"rank({a[0]}) * rank({a[1]})", 1,
     "把第一轮两个成功改进叠加：平滑版 C87 与成交额因子乘积"),
    (["G1-09", "G1-01"], "11 加权合成", lambda a: f"rank({a[0]}) + rank({a[1]})", 1,
     "当前最强的两条同源改进合成，噪声互抵"),
    (["G1-09", "G0-05"], "11 加权合成", lambda a: f"rank({a[0]}) + rank({a[1]})", 1,
     "最强因子与规模因子合成，信息来源不同"),
    (["G1-09", "G0-12"], "11 加权合成", lambda a: f"rank({a[0]}) + rank({a[1]})", 1,
     "最强因子与全池最独立因子（池内相关 0.00）合成，互补潜力最大"),
    (["G1-08"], "3 施加平滑", lambda a: f"ts_mean({a[0]}, 20)", 1,
     "合成因子 G1-08 的 ICIR 已高，平滑进一步压噪声"),
    (["G0-06"], "1 调整窗口长度", lambda a: a[0].replace("ts_mean(volume, 180)", "ts_mean(volume, 90)"), 1,
     "C109 的量均线窗口减半，信号更新鲜"),
    (["G0-07"], "3 施加平滑", lambda a: f"ts_mean({a[0]}, 20)", 1,
     "C110 换窗口败在 ICIR，改用平滑保 IC 升 ICIR"),
    (["G1-09"], "14 正交处理（对个股波动）", lambda a: f"resid({a[0]}, ivol20)", 1,
     "乘积因子剥掉个股波动成分，看剩余是否更纯"),
    (["G0-01", "G0-04"], "12 乘积合成", lambda a: f"rank({a[0]}) * rank({a[1]})", 1,
     "C87 与 Amihud 乘积，换一种流动性口径与 C47 版对照"),
    (["G1-08", "G0-05"], "11 加权合成", lambda a: f"rank({a[0]}) + rank({a[1]})", 1,
     "第一轮入池者 G1-08 与规模因子合成（原 G1-01+G1-08 组合算子数超上限，换亲本）"),
    (["G0-03"], "1 调整窗口长度", lambda a: a[0].replace("delay(close * volume, 42)", "delay(close * volume, 21)"), 1,
     "C47 的成交额延迟减半，信息更新鲜"),
    (["G1-09"], "8 条件化处理（流动性门槛）", lambda a: f"zscore({a[0]}) * gt(rank(ts_mean(close * volume, 20)), 0.2)", 1,
     "流动性门槛在 C11 上失败，但乘积因子的信号构造不同，值得在最强亲本上再验一次"),
    (["G0-02"], "7 反转符号", lambda a: f"neg({a[0]})", 1,
     "全池最强负向因子（−0.0272）尚未翻转"),
    (["G1-09"], "6 截尾处理", lambda a: f"winsorize({a[0]})", 1,
     "乘积因子分布偏斜，截尾压极端值"),
    # ---------- 探索组 ----------
    (["G0-11"], "7 反转符号", lambda a: f"neg({a[0]})", 1,
     "时序相对位置因子翻转，−0.0182 的镜像"),
    (["G0-13"], "7 反转符号", lambda a: f"neg({a[0]})", 1,
     "三重 EMA 趋势因子翻转，−0.0176 的镜像"),
    (["G0-05", "G0-29"], "12 乘积合成", lambda a: f"rank({a[0]}) * rank({a[1]})", 1,
     "规模与净增发的乘积版，与 M3 的加法版对照"),
    (["G0-03"], "5 中性化处理（对市值）", lambda a: f"resid({a[0]}, log(mktcap))", 1,
     "成交额因子与规模纠缠，剥掉规模看纯流动性"),
    (["G0-04"], "5 中性化处理（行业）", lambda a: f"{a[0]} - sector_mean({a[0]})", 1,
     "Amihud 做行业中性，看流动性效应是否行业内独立"),
    (["G0-01"], "4 更换归一化方式（时序相对位置）", lambda a: f"ts_rank({a[0]}, 60)", 1,
     "C87 换成时序相对位置版，与截面版对照"),
    (["G0-29"], "1 调整窗口长度", lambda a: a[0].replace("delta(log(mktcap / close), 250)", "delta(log(mktcap / close), 125)"), 1,
     "净增发窗口减半，看短窗口是否更灵"),
    (["G1-06", "G0-03"], "11 加权合成", lambda a: f"rank({a[0]}) + rank({a[1]})", 1,
     "换窗口版 C81 与成交额因子合成"),
    (["G0-21"], "3 施加平滑", lambda a: f"ts_mean({a[0]}, 20)", 1,
     "中等亲本 G0-21 的 ICIR 已有 0.223，平滑试其上限"),
    (["G0-45", "G0-05"], "11 加权合成", lambda a: f"rank({a[0]}) + rank({a[1]})", 1,
     "弱而稳的 G0-45（ICIR 0.189）与规模合成"),
    (["G0-16"], "1 调整窗口长度", lambda a: a[0].replace("decay_linear(((high + low) / 2 + high) - (((high + low + close) / 3) + high), 20)",
                                                          "decay_linear(((high + low) / 2 + high) - (((high + low + close) / 3) + high), 40)"), 1,
     "衰减窗口加倍，信号更慢更稳"),
    (["G0-06", "G0-05"], "13 条件合成", lambda a: f"zscore({a[0]}) * gt(rank({a[1]}), 0.5)", 1,
     "C109 只在小盘一半股票里启用，换规模当开关（与上轮流动性开关对照）"),
    (["G0-19"], "7 反转符号", lambda a: f"neg({a[0]})", 1,
     "区间位置因子翻转，−0.0153 的镜像"),
    (["G0-10", "G0-03"], "11 加权合成", lambda a: f"rank({a[0]}) + rank({a[1]})", 1,
     "低点比率因子与成交额因子合成"),
    (["G1-07", "G0-01"], "12 乘积合成", lambda a: f"rank({a[0]}) * rank({a[1]})", 1,
     "M3 与 C87 乘积，两个已验改进的组合"),
]

def main():
    out = []
    for parents, method, build, sign, why in CANDS:
        formulas = [F[p] for p in parents]
        new = build(formulas)
        assert new != formulas[0] or len(parents) > 1, f"{parents} {method} 公式未发生变化"
        out.append({"亲本": parents, "方法": method, "公式": new, "预期符号": sign, "依据": why})
    path = os.path.join(RUN, "candidates_round2.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"已写 {path}：{len(out)} 条候选")

if __name__ == "__main__":
    main()
