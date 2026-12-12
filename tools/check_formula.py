"""公式校验：输入一条因子公式，检查结构、字段与算子是否合法，不接触数据。
用法：python tools/check_formula.py "neg(close / delay(close, 20) - 1)"
检查口径与 engine.py 的求值规则一致：只允许 + - * / ** 与比较运算、清单内算子。
算子调用总数只报告作参考，不设上限。输出只有检查结果，不做判定之外的事。"""

import argparse
import ast
import sys
from collections import Counter

# ============================================================
# 清单：与主说明书环境一节一致
# ============================================================
FIELDS = {"open", "high", "low", "close", "volume", "mktcap", "mktret", "ivol20", "resid_ret", "returns",
          "revenue", "net_income", "total_assets", "book_equity", "rnd",
          "op_income", "capex", "cash", "lt_debt", "shares_out",
          "st_debt", "cfo", "current_assets", "current_liabilities", "cogs",
          "insider_net_buy_90d", "insider_net_buy_180d", "insider_buy_share_90d",
          "insider_cluster_buy_90d", "insider_sell_intensity_90d",
          "insider_buy_count_90d", "insider_sell_count_90d",
          "adv5", "adv10", "adv15", "adv20", "adv30", "adv40", "adv50", "adv60", "adv180",
          "月成交量", "vw", "典型价", "月收益", "去年同月月收益", "市场三日收益",
          "上涨日涨幅", "下跌日跌幅", "上涨幅", "下跌幅",
          "典型价上涨日资金流", "典型价下跌日资金流",
          "真实波幅", "振幅", "OBV", "已实现方差", "双幂变差", "DX", "α", "买压",
          "时间序号", "个股在面板中首次出现以来的月数", "换手率"}

OPS_1 = {"neg", "abs", "log", "sign", "sqrt", "inverse",
         "rank", "rank_sector", "sector_mean", "zscore", "winsorize",
         "exp", "scale", "IndNeutralize"}                                        # 一元算子
OPS_3 = {"where", "ts_corr", "ts_beta", "ts_downbeta", "ts_quantile", "ts_cov", "ts_fitted"}     # 三元算子
OPS_2 = {"delay", "delta", "ts_mean", "ts_sum", "ts_std", "ts_min", "ts_max", "ts_rank",
         "ts_median", "ts_skew", "ts_kurt", "ts_decay", "ts_count", "ts_argmax", "ts_argmin",
         "gt", "resid", "power", "signed_power", "min", "max",
         "EMA", "decay_linear", "ts_slope", "ts_product"}                      # 二元算子（其余默认二元；min/max 例外，接 2 个及以上）
WINDOW_OPS = {"delay", "delta", "ts_mean", "ts_sum", "ts_std", "ts_min", "ts_max", "ts_rank",
              "ts_corr", "ts_median", "ts_skew", "ts_kurt", "ts_decay", "ts_count",
              "ts_argmax", "ts_argmin", "ts_beta", "ts_downbeta", "ts_quantile", "ts_cov",
              "EMA", "decay_linear", "ts_slope", "ts_fitted", "ts_product"}     # 末位参数是窗口 d（ts_quantile 除外：窗口是第 2 个参数）


def arity(name):
    if name in OPS_1:
        return 1
    if name in OPS_3:
        return 3
    return 2


# ============================================================
# 检查：遍历语法树，收集问题与算子计数
# ============================================================
def check(expr):
    problems = []
    counts = Counter()
    try:
        tree = ast.parse(expr, mode="eval")
    except SyntaxError as e:
        return [f"语法错误：{e.msg}"], counts

    func_nodes = {id(n.func) for n in ast.walk(tree) if isinstance(n, ast.Call)}
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name):
                problems.append("存在非简单调用（属性调用等）")
                continue
            name = node.func.id
            if name not in OPS_1 | OPS_2 | OPS_3:
                problems.append(f"算子不在清单内：{name}")
                continue
            counts[name] += 1
            if node.keywords:
                problems.append(f"算子 {name} 用了关键字参数，不支持")
            if name in ("min", "max"):
                if len(node.args) < 2:
                    problems.append(f"算子 {name} 至少需要 2 个参数，给了 {len(node.args)} 个")
            elif len(node.args) != arity(name):
                problems.append(f"算子 {name} 需要 {arity(name)} 个参数，给了 {len(node.args)} 个")
            elif name in WINDOW_OPS:
                if name == "ts_quantile":
                    # ts_quantile(x, d, q)：窗口是第 2 个参数，分位是第 3 个参数
                    w = node.args[1]
                    ok_w = (isinstance(w, ast.Constant) and isinstance(w.value, (int, float))
                            and not isinstance(w.value, bool)
                            and float(w.value) >= 1 and float(w.value) == int(float(w.value)))
                    if not ok_w:
                        problems.append("算子 ts_quantile 的窗口参数必须是正整数常量")
                    q = node.args[2]
                    ok_q = (isinstance(q, ast.Constant) and isinstance(q.value, (int, float))
                            and not isinstance(q.value, bool) and 0 <= float(q.value) <= 1)
                    if not ok_q:
                        problems.append("算子 ts_quantile 的分位参数必须在 [0, 1] 内")
                else:
                    last = node.args[-1]
                    ok = (isinstance(last, ast.Constant) and isinstance(last.value, (int, float))
                          and not isinstance(last.value, bool)
                          and float(last.value) >= 1 and float(last.value) == int(float(last.value)))
                    if not ok:
                        problems.append(f"算子 {name} 的窗口参数必须是正整数常量")
        elif isinstance(node, ast.Name):
            if id(node) not in func_nodes and node.id not in FIELDS and node.id != "nan":
                problems.append(f"字段不在清单内：{node.id}")
        elif isinstance(node, ast.Constant):
            if not isinstance(node.value, (int, float)) or isinstance(node.value, bool):
                problems.append(f"不支持的常数：{node.value!r}")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow)):
                problems.append("只允许 + - * / ** 五种运算")
        elif isinstance(node, ast.Compare):
            if len(node.ops) != 1 or len(node.comparators) != 1:
                problems.append("只支持单个比较，不支持链式比较")
            elif not isinstance(node.ops[0], (ast.Lt, ast.Gt, ast.LtE, ast.GtE, ast.Eq, ast.NotEq)):
                problems.append(f"不支持的比较运算符：{type(node.ops[0]).__name__}")
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, ast.USub):
                problems.append("只允许一元负号")
        elif isinstance(node, (ast.Expression, ast.Load,
                               ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow, ast.USub,
                               ast.Lt, ast.Gt, ast.LtE, ast.GtE, ast.Eq, ast.NotEq)):
            pass  # 结构节点与运算符节点本身，已在父节点处校验
        else:
            problems.append(f"不支持的表达式结构：{type(node).__name__}")
    return problems, counts


# ============================================================
# 主程序：打印结果
# ============================================================
if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="公式校验：检查一条因子公式的结构、字段与算子是否合法，不接触数据。")
    ap.add_argument("formula", help='要校验的因子公式，例如 "neg(close / delay(close, 20) - 1)"')
    args = ap.parse_args()
    expr = args.formula
    problems, counts = check(expr)
    total = sum(counts.values())
    print(f"算子调用总数：{total}")
    if counts:
        print("各算子计数：" + "，".join(f"{k}×{v}" for k, v in sorted(counts.items())))
    if problems:
        print("问题：")
        for p in problems:
            print(f"- {p}")
        print("结论：不合格")
        sys.exit(1)
    print("结论：合格")
