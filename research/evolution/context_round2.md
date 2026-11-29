# 第 2 轮生成材料包

## 任务

产出 30 条候选因子。一半利用：改进当前最强的亲本；一半探索：中等亲本、跨家族组合、未试过的方法。
每条候选给出：亲本种群编号（1 或 2 个）、方法编号、完整公式、预期符号、一句机制依据。

## 在池因子（按 IC 降序）

编号 | IC | ICIR | 池内最高相关 | 公式
G1-09 | +0.0403 | +0.367 | 0.54 | rank(where((1 - gt(delta(ts_mean(close, 100), 100) / delay(close, 100), 0.05)), -(close - ts_min(close, 100)), -delta(close, 3))) * rank(neg(log(ts_mean(delay(close * volume, 42), 21))))
G1-01 | +0.0339 | +0.323 | 0.29 | ts_mean(where((1 - gt(delta(ts_mean(close, 100), 100) / delay(close, 100), 0.05)), -(close - ts_min(close, 100)), -delta(close, 3)), 20)
G0-01 | +0.0313 | +0.299 | 0.50 | where((1 - gt(delta(ts_mean(close, 100), 100) / delay(close, 100), 0.05)), -(close - ts_min(close, 100)), -delta(close, 3))
G1-08 | +0.0277 | +0.340 | 0.31 | rank(where(gt(rank(ts_corr(((high + low + close) / 3), ts_mean(volume, 180), 18)), rank(((high + low + close) / 3) - ts_min(((high + low + close) / 3), 16))), 1, 0)) + rank(where(gt(rank(open - ts_min(open, 14)), rank(ts_corr(open * 0.008 + ((high + low + close) / 3) * 0.992, ts_sum(ts_mean(volume, 60), 9), 6))), -1, 0))
G0-03 | +0.0262 | +0.231 | 0.82 | neg(log(ts_mean(delay(close * volume, 42), 21)))
G0-04 | +0.0254 | +0.208 | 0.47 | ts_mean(abs(close / delay(close, 1) - 1) / (close * volume), 20)
G1-07 | +0.0254 | +0.240 | 0.55 | rank(neg(log(mktcap))) + rank(neg(winsorize(delta(log(mktcap / close), 250))))
G1-06 | +0.0251 | +0.249 | 0.60 | -1 * rank(ts_std(abs(close - open), 5) + (close - open) + ts_corr(close, open, 20))
G0-05 | +0.0246 | +0.200 | 0.82 | neg(log(mktcap))
G0-06 | +0.0230 | +0.290 | 0.49 | where(gt(rank(ts_corr(((high + low + close) / 3), ts_mean(volume, 180), 18)), rank(((high + low + close) / 3) - ts_min(((high + low + close) / 3), 16))), 1, 0)
G0-07 | +0.0221 | +0.299 | 0.26 | where(gt(rank(open - ts_min(open, 14)), rank(ts_corr(open * 0.008 + ((high + low + close) / 3) * 0.992, ts_sum(ts_mean(volume, 60), 9), 6))), -1, 0)
G0-08 | +0.0214 | +0.215 | 0.54 | -1 * rank(ts_std(abs(close - open), 5) + (close - open) + ts_corr(close, open, 10))
G1-11 | +0.0184 | +0.133 | 0.71 | neg(close - delay(ts_mean(close, 20), 11))
G0-10 | +0.0184 | +0.131 | 0.64 | ts_min(low, 20) / close
G0-12 | +0.0178 | +0.158 | 0.00 | signed_power(ts_rank(((high + low + close) / 3) - ts_max(((high + low + close) / 3), 15), 21), delta(close, 5))
G0-14 | +0.0173 | +0.172 | 0.50 | neg(delta(log(mktcap / close), 1260))
G0-16 | +0.0167 | +0.218 | 0.31 | min(rank(decay_linear(((high + low) / 2 + high) - (((high + low + close) / 3) + high), 20)), rank(decay_linear(ts_corr((high + low) / 2, ts_mean(volume, 40), 3), 6)))
G0-17 | +0.0165 | +0.118 | 0.89 | ts_quantile(close, 20, 0.2) / close
G0-20 | +0.0152 | +0.119 | 0.88 | (ts_argmax(high, 20) - ts_argmin(low, 20)) / 20
G0-21 | +0.0151 | +0.223 | 0.25 | power(rank(((high + low + close) / 3) - ts_min(((high + low + close) / 3), 12)), ts_rank(ts_corr(ts_rank(((high + low + close) / 3), 20), ts_rank(ts_mean(volume, 60), 4), 18), 3)) * -1
G0-22 | +0.0147 | +0.143 | 0.63 | ts_rank(volume, 32) * (1 - ts_rank(close + high - low, 16)) * (1 - ts_rank((close / delay(close, 1) - 1), 32))
G0-24 | +0.0140 | +0.083 | 0.71 | delay(close, 147) / delay(close, 252) - 1
G0-26 | +0.0134 | +0.204 | 0.49 | where(gt(ts_rank(power(rank(ts_corr(ts_sum((high + low) / 2, 19), ts_sum(ts_mean(volume, 40), 19), 13)), 5), 12), rank(open - ts_min(open, 12))), 1, 0)
G0-29 | +0.0130 | +0.127 | 0.50 | neg(winsorize(delta(log(mktcap / close), 250)))
G0-30 | +0.0130 | +0.102 | 0.74 | (-1 * sign((close - delay(close, 7)) + delta(close, 7))) * (1 + rank(1 + ts_sum((close / delay(close, 1) - 1), 250)))
G0-31 | +0.0128 | +0.096 | 0.43 | low / close
G0-32 | +0.0126 | +0.103 | 0.49 | -1 * ts_rank(rank(low), 9)
G0-33 | +0.0124 | +0.102 | 0.91 | ts_sum(power(min((close / delay(close, 1) - 1), 0), 2), 20) / ts_sum(power((close / delay(close, 1) - 1), 2), 20)
G0-35 | +0.0123 | +0.081 | 0.90 | ts_mean(close, 20) / close
G0-37 | +0.0119 | +0.104 | 0.88 | ts_argmax(high, 20) / 20
G0-38 | +0.0115 | +0.075 | 0.82 | -(close / delay(close, 20) - 1)
G0-39 | +0.0115 | +0.075 | 0.90 | delay(close, 20) / close
G0-40 | +0.0114 | +0.092 | 0.67 | (-1 * rank(ts_rank(close, 10))) * rank(close / open)
G0-41 | +0.0114 | +0.067 | 0.75 | (delay(close, 21) / delay(close, 252) - 1) * (1 - rank(ts_mean(volume * close / mktcap, 60)))
G0-42 | +0.0106 | +0.104 | 0.67 | -(2 * scale(rank(((close - low) - (high - close)) / (high - low) * volume)) - scale(rank(ts_argmax(close, 10))))
G0-45 | +0.0103 | +0.189 | 0.27 | -1 * ts_corr(rank((close - ts_min(low, 12)) / (ts_max(high, 12) - ts_min(low, 12))), rank(volume), 6)
G0-46 | +0.0102 | +0.074 | 0.47 | (delay(close, 21) / delay(close, 147) - 1) * gt(rank(ts_mean(volume * close / mktcap, 60)), 0.67)
G0-49 | +0.0100 | +0.119 | 0.51 | (-1 * rank(ts_std(high, 10))) * ts_corr(high, volume, 10)
G0-50 | +0.0099 | +0.047 | 0.75 | delay(close, 21) / delay(close, 252) - 1
G0-48 | -0.0100 | -0.115 | 0.65 | ts_corr(close / delay(close, 1), log(volume / delay(volume, 1) + 1), 20)
G0-47 | -0.0101 | -0.065 | 0.22 | -(delay(close, 252) / delay(close, 756) - 1)
G0-44 | -0.0104 | -0.120 | 0.57 | ts_corr(close, log(volume + 1), 20)
G0-43 | -0.0105 | -0.094 | 0.67 | ts_sum(((close - low) - (high - close)) / (high - low) * volume, 20) / ts_sum(volume, 20)
G0-36 | -0.0122 | -0.093 | 0.85 | (close - delay(close, 10)) / ts_sum(abs(delta(close, 1)), 10)
G0-34 | -0.0123 | -0.095 | 0.17 | delay(close, 252) / delay(close, 273) - 1
G0-28 | -0.0131 | -0.093 | 0.91 | ts_sum(max(delta(close, 1), 0), 20) / ts_sum(abs(delta(close, 1)), 20)
G0-27 | -0.0133 | -0.068 | 0.69 | ts_std(close, 20) / close
G0-25 | -0.0138 | -0.118 | 0.04 | (delay(close, 504) / delay(close, 525) - 1 + delay(close, 756) / delay(close, 777) - 1 + delay(close, 1008) / delay(close, 1029) - 1 + delay(close, 1260) / delay(close, 1281) - 1) / 4
G0-23 | -0.0146 | -0.126 | 0.87 | ts_argmin(low, 20) / 20
G0-19 | -0.0153 | -0.113 | 0.94 | (close - ts_min(low, 20)) / (ts_max(high, 20) - ts_min(low, 20))
G0-18 | -0.0157 | -0.058 | 0.23 | ts_beta(close / delay(close, 1) - 1, mktret, 1260)
G0-15 | -0.0168 | -0.130 | 0.22 | ts_mean(((close / delay(close, 1) - 1) - ts_mean((close / delay(close, 1) - 1), 252)) * power(mktret - ts_mean(mktret, 252), 2), 252) / (ts_std((close / delay(close, 1) - 1), 252) * power(ts_std(mktret, 252), 2))
G0-13 | -0.0176 | -0.110 | 0.71 | ema(ema(ema(close, 15), 15), 15) / delay(ema(ema(ema(close, 15), 15), 15), 1) - 1
G0-11 | -0.0182 | -0.140 | 0.94 | ts_rank(close, 20)
G0-02 | -0.0272 | -0.216 | 0.71 | high - ema(close, 13)

## 上一轮结果

G1-01 亲本 ['C87'] 方法 3 施加平滑 → 入池 | IC +0.0339
G1-02 亲本 ['C87'] 方法 5 中性化处理（行业） → 淘汰（未优于亲本（亲本 IC 0.0313 / ICIR 0.299）） | IC +0.0142
G1-03 亲本 ['C47'] 方法 14 正交处理（对个股波动） → 淘汰（未优于亲本（亲本 IC 0.0262 / ICIR 0.231）） | IC +0.0223
G1-04 亲本 ['C11'] 方法 8 条件化处理（流动性门槛） → 淘汰（未优于亲本（亲本 IC 0.0254 / ICIR 0.208）） | IC +0.0237
G1-05 亲本 ['C110'] 方法 1 调整窗口长度 → 淘汰（未优于亲本（亲本 IC 0.0221 / ICIR 0.299）） | IC +0.0223
G1-06 亲本 ['C81'] 方法 1 调整窗口长度 → 入池 | IC +0.0251
G1-07 亲本 ['C15', 'C64'] 方法 11 加权合成 → 入池 | IC +0.0254
G1-08 亲本 ['C109', 'C110'] 方法 11 加权合成 → 入池 | IC +0.0277
G1-09 亲本 ['C87', 'C47'] 方法 12 乘积合成 → 入池 | IC +0.0403
G1-10 亲本 ['C109', 'C47'] 方法 13 条件合成 → 淘汰（未优于亲本（亲本 IC 0.0262 / ICIR 0.231）） | IC +0.0142
G1-11 亲本 ['C183'] 方法 7 反转符号 → 入池 | IC +0.0184
G1-12 亲本 ['C151'] 方法 6 截尾处理 → 淘汰（未优于亲本（亲本 IC 0.0184 / ICIR 0.131）） | IC +0.0184
第 1 轮汇总：生成 12、入池 6、当前最优 G1-09 IC 0.0403

## 方法清单（14 个动作）

1 调整窗口长度 / 2 更换窗口统计量 / 3 施加平滑 / 4 更换归一化方式 / 5 中性化处理 /
6 截尾处理 / 7 反转符号 / 8 条件化处理 / 9 非线性变换 / 10 比率化处理 /
11 加权合成 / 12 乘积合成 / 13 条件合成 / 14 正交合成

## 约束

- 公式只能用白名单算子与字段：字段 open/high/low/close/volume/mktcap/mktret/ivol20/resid_ret；算子以亲本公式中出现的为准，外加 rank/zscore/winsorize/neg/ts_mean/ts_rank/sector_mean/resid/where/gt/delay/delta/ts_std/signed_power/power/log/abs/sign/sqrt/inverse/ts_sum/ts_min/ts_max/ts_median/ts_skew/ts_kurt/ts_decay/ts_count/ts_corr/ts_beta/ts_argmax/ts_argmin/rank_sector
- 亲本公式可整体嵌进新公式（如 ts_mean(亲本公式, 20)），也可取两个亲本做合成
- 禁止按价格水平直接排序的构造（裸 log(close)、裸 close 参与排序）
- 公式总算子数不超过 24
- 每条候选只用一个主要方法；双亲本候选的方法限 11/12/13/14