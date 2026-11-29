# 经典库可跑性缺口报告

由 `tools/backtest/extract_library.py` 生成；白名单校验，不接触数据。

共 200 条：白名单通过 190 条，排除 10 条。
其中 31 条靠本次 engine 修补解锁（`returns` 字段、`ts_quantile`/`ts_cov`/`min`/`max` 算子）。
白名单通过只代表公式写得合法，真正可跑与否以 `run_null.py` 在有数据的机器上的试算为准；
试算失败的条目会记进 `benchmarks/is_null.json` 的 excluded 栏。

## 排除条目（需重写，不硬凑）

| 编号 | 家族 | 公式原文 | 原因 |
|---|---|---|---|
| C34 | 三、季节性 | `-mean(月收益, 过去第 2–5 年的非同月月份)` | 语法错误：invalid character '–' (U+2013) |
| C35 | 三、季节性 | `-mean(月收益, 过去第 6–10 年的非同月月份)` | 语法错误：invalid character '–' (U+2013) |
| C36 | 三、季节性 | `-mean(月收益, 过去第 11–15 年的非同月月份)` | 语法错误：invalid character '–' (U+2013) |
| C37 | 三、季节性 | `-mean(月收益, 过去第 16–20 年的非同月月份)` | 语法错误：invalid character '–' (U+2013) |
| C40 | 四、波动与风险 | `ts_beta(returns, 尾部冲击序列, 252)` | 字段 尾部冲击序列 |
| C60 | 八、信息扩散与行业领先滞后 | `1 - R²(受限模型) / R²(完整模型)` | 语法错误：invalid character '²' (U+00B2) |
| C61 | 八、信息扩散与行业领先滞后 | `(1*\|β1\| + 2*\|β2\| + 3*\|β3\| + 4*\|β4\|) / (\|β0\| + \|β1\| + \|β2\| + \|β3\| + \|β4\|)` | 语法错误：invalid syntax |
| C62 | 八、信息扩散与行业领先滞后 | `(1*\|t1\| + 2*\|t2\| + 3*\|t3\| + 4*\|t4\|) / (\|t0\| + \|t1\| + \|t2\| + \|t3\| + \|t4\|)` | 语法错误：invalid syntax |
| C63 | 八、信息扩散与行业领先滞后 | `赋给行业内其余股票的同业市值前 30% 股票上期平均收益 = sector_big_mean(delay(returns, 1))` | 语法错误：invalid syntax |
| C196 | 四、波动与风险 | `sqrt(σ²_隔夜 + k * σ²_开收 + (1 - k) * σ²_RS)` | 语法错误：invalid character '²' (U+00B2) |

## 靠 engine 修补解锁的条目

以下条目在旧 engine 下跑不了（缺 `returns` 字段或新算子），本次修补后白名单通过：

- C44 协偏度·日频（uses returns）
- C67 WQ#1 条件波动峰值时点（uses returns）
- C73 WQ#8 开盘收益乘积动量（uses returns）
- C76 WQ#13 价量秩协方差（uses ts_cov）
- C77 WQ#14 跌幅与价量相关（uses returns）
- C79 WQ#16 高价量协方差（uses ts_cov）
- C82 WQ#19 周反转×年动量（uses returns）
- C93 WQ#34 波动比×日跌（uses returns）
- C94 WQ#35 量秩×区间秩×收益秩（uses returns）
- C103 WQ#52 低点抬升×长动量×量秩（uses returns）
- C111 WQ#71 量价秩相关衰减（uses max）
- C115 WQ#77 中价偏离与中价量相关取小（uses min）
- C122 WQ#88 四价秩差与量相关取小（uses min）
- C124 WQ#92 均线形态与低价量相关取小（uses min）
- C127 WQ#96 量价秩相关与收盘量峰值相关取大（uses max）
- C135 上影 KUP（uses max）
- C136 上影占比 KUP2（uses max）
- C137 下影 KLOW（uses min）
- C138 下影占比 KLOW2（uses min）
- C152 上分位 QTLU（uses ts_quantile）
- C153 下分位 QTLD（uses ts_quantile）
- C164 上涨幅度占比 SUMP（uses max）
- C165 下跌幅度占比 SUMN（uses max）
- C166 净变动占比 SUMD（uses max）
- C169 量加权波动比 WVMA（uses returns）
- C170 放量占比 VSUMP（uses max）
- C171 缩量占比 VSUMN（uses max）
- C172 净量变占比 VSUMD（uses max）
- C179 平均真实波幅比 ATR（uses max）
- C197 Roll 隐含价差（uses returns, uses ts_cov, uses max）
- C198 下行半方差占比（uses returns, uses min）

## 排除原因统计

同一条目有多个原因时各计一次；数量最大的几组是下一批修库时最值得先动的：

- 4 条：语法错误：invalid character '–' (U+2013)
- 3 条：语法错误：invalid syntax
- 2 条：语法错误：invalid character '²' (U+00B2)
- 1 条：字段 尾部冲击序列

## 已知库内容错误（待修，与可跑性无关）

- C140：库中 `C140 = 2·C134−1` 的关系式是错的。第 4 轮复核的正确关系：close>open 时 `C140 = 2(C134+C138)−1`，且 `C135−C137 = −C139`。
- C41：库原文原为文字描述，已在经典库补丁中改写为可算公式 `neg(ts_std(resid_ret, 252))`（252 日残差标准差取负），与基线集所用近似一致。
