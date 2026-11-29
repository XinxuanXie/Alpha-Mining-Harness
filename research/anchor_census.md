# 第 7 轮方向：新家族「20 日个股截面全文锚点」可得性普查

**一句话回答：没有家族能同时过「20 日个股截面全文锚点 + 非重复 + 可构造」；按锚点可得性季节性和波动与风险最强，但前者被 C28–C32 占满、后者主效应被 C08/C09/C41/C42 占满。唯一可检查的非重复子轴是波动与风险的 downside beta，且需先做构造可行性论证；否则应改评价协议或补字段。**

- 日期：2026-11-28
- 范围：只普查，不生成假设、不辩论、不跑回测；时间盒约 1 小时。
- 依据：`research/status.md`、`research/shared_memory.md`（第 2/3/4/5/6 轮与 N15/N18/N21）、`classic_library.md` 与 13 个家族文件、`research/literature_notes.md`。
- 已定论、不重复：动量（第 2 轮）、反转（第 3 轮）、隔夜与日内（第 2 轮线二、第 4 轮）、K 线与日内形态（第 4 轮）；基本面四条线（价值 B/M、经营 ROA、资产增速、资产周转）。资产周转只记构造级负面，不再开基本面第三条线。流动性第 1 轮在旧版下探过（H001–H003 待验证），本次按现行锚点口径重查。
- 排序口径：按「20 日个股截面全文锚点」可得性排序，不按字段闲置/条目多少排序；「值得开线」另加三关——20 日个股截面同构、不与经典库/池内重复、现有 20 字段可构造（或至少可做精确代数实现）。

## 结论先行

**按锚点可得性排序：季节性 ≈ 波动与风险 > 公司行为 > 流动性 > 信息扩散 > 趋势与均线 > 规模与价格 > 量价相关 > 摆动。**

**按「值得开线」四关（锚点可得 + 20 日个股截面同构 + 非重复 + 可构造）：0 个家族干净通过。**

- **季节性**：锚点最强（Heston & Sadka 2007 JFE；Keloharju, Linnainmaa & Nyberg 2016 JF），全文可获取，月度个股截面、20 日同构。但经典库 C28–C32 已逐字实现「同月历史收益」，C33–C37 已占非同月；没有再找到「非 C28–C32」且同等级的 20 日个股全文锚点。**锚点强，构造空间已被占满，不值得按原样开线。**
- **波动与风险**：锚点强（Ang, Hodrick, Xing & Zhang 2006 JF；Bali, Cakici & Whitelaw 2011 JFE 全文已读 30,000/108,210），月度个股截面、20 日同构。但 C08/C09/C41/C42 已占低波动/MAX/IVol/已实现波动；H006 也已用 IVol 条件化并失败。非重复子轴中，**vol-of-vol 的全文锚点（Baltussen, van Bekkum & van der Grient 2018 JFQA）需要 OptionMetrics 个股期权隐含波动率（1996–2014），本数据没有期权字段**；**downside beta 的全文锚点（Ang, Chen & Xing 2006 RFS）可用日收益/市场收益，但 37 算子没有条件回归，只能用 `where`/`ts_beta` 近似，构造不精确**。**只有接受「downside beta 近似」才值得做可行性检查；否则不值得开线。**
- **公司行为**：Pontiff & Woodgate (2008 JF) 全文可得，月度个股截面、20 日同构；但 C64–C66 已占股本/权益发行，`shares_out` 还有 109 家含库存股口径。**锚点强，重复，不值得。**
- **流动性**：Amihud (2002 JFM) 全文·已读 30,000/92,499（CORE 13538427；NYSE 1963–1997、月度个股 FM），20 日同构；但 C11 已逐字实现 Amihud，H001–H003 已覆盖换手偏度/峰值/干涸。Liquidity risk（Pastor–Stambaugh 2003）需要市场流动性因子，37 算子无市场截面均值/因子构造入口。**锚点强，重复或构造不可行，不值得。**
- **信息扩散**：Hou (2007 RFS) 全文可得，但摘要未写频率；该文设计是行业内大/小企业 lead-lag，通常为周频，且 C63/C60–C62 已占价格延迟/行业大票收益。**频率/层级不同构，不能按 20 日个股截面承重。**
- **趋势与均线**：Han, Yang & Zhou (2013 JFQA) 全文可得，但设计是「按波动分组组合的择时」，不是个股截面；MA distance（Marshall et al. 2018）若为月度个股，则构造是 C145（`ts_mean(close,20)/close`）的单调变换。**锚点层级/构造重复，不值得。**
- **规模与价格**：Banz (1981) 全文不可得（摘要/二手）；C15 已占规模，C58 价格水平因拆股调整价不可用。**锚点弱/重复，不值得。**
- **量价相关**：Llorente, Michaely, Saar & Wang (2002 RFS) 全文·已读 30,000/100,363（CORE 25016612；NYSE/AMEX 日频个股、日频收益自相关），不是 20 日个股截面；C159/C160 及家族十的 33 条已占。**频率不同构，不值得。**
- **摆动与超买超卖**：未找到「20 日个股截面 + 全文」的强学术锚点；多为指数/组合/日频技术规则或 practitioner 文献；C155/C173/C175/C176 等已占。**无合格锚点。**

**建议**：在现行「20 日个股截面 + 全文锚点 + 非重复」协议下，**没有家族值得开线**。下一步按研究者已选的「改评价协议」推进（条件 IC / 组合层判定 / 季度或年度持有），或补字段（个股期权 IV、customer-supplier/news、短期债务/CFO 等）。若研究者坚持在 20 日协议内再试一家，唯一可做的是**波动与风险的 downside beta 子轴**，但必须先证明条件 beta 能在 37 算子内精确或可接受地实现；论证不出则按 F16 不开线。

> 口径说明：本表的「经典库重叠」按条目语义与公式展开判断，不要求库内条目都能在当前 37 算子内逐字实现。库内部分条目使用程序自算量或未列出的算子（如 C50/C60–C63/C174/C180 等），它们不能直接作为本版公式；但同轴/同对象的构造空间已被这些条目占住，仍按重叠处理。

## 总表

| 排序 | 家族 | 最佳 20 日个股截面锚点 | 全文/阅读范围 | 20 日个股截面同构 | 经典库/池内重叠 | 判定 |
|---|---|---|---|---|---|---|
| 1 | 季节性 | Heston & Sadka (2007, JFE)「Seasonality in the cross-section of stock returns」；Keloharju, Linnainmaa & Nyberg (2016, JF)「Return Seasonalities」 | 全文可得（SSRN 687022 / SSRN 2224246），本次未逐页读；摘要/设计核对 | 是：美国个股、月度收益、同日历月历史收益→当月收益；20 日≈月度 | C28–C32 同月收益逐字覆盖；C33–C37 非同月 | **锚点最强，构造已占满；不值得按原样开线** |
| 2 | 波动与风险 | Ang, Hodrick, Xing & Zhang (2006, JF)「The Cross-Section of Volatility and Expected Returns」；Bali, Cakici & Whitelaw (2011, JFE)「Maxing Out」 | Ang 全文可得（NBER w10852），未逐页读；MAX **全文·已读 30,000/108,210（CORE 2762016；摘要、§I–§II.A）** | 是：美国个股、月度收益、1 个月滞后 IVol/MAX→下月收益；20 日≈月度 | C08/C09/C41/C42 已占低波动/MAX/IVol/已实现波动；H006 已试 IVol 条件化 | **锚点强，主效应重复；只有非重复子轴值得检查** |
| 3 | 公司行为 | Pontiff & Woodgate (2008, JF)「Share Issuance and Cross-sectional Returns」 | 全文可得（SSRN 679143），本次未逐页读；摘要/设计核对 | 是：美国个股、月度收益、股本发行→下月收益 | C64–C66 已占净增发/综合权益发行；`shares_out` 109 家含库存股 | **锚点强，重复；不值得** |
| 4 | 流动性 | Amihud (2002, JFM)「Illiquidity and stock returns」 | **全文·已读 30,000/92,499（CORE 13538427；摘要、§1–§2.4 开头）** | 是：NYSE 1963–1997、月度个股 FM；ILLIQ 年度估计→月度收益 | C11 已逐字实现 Amihud；H001–H003 已覆盖换手偏度/峰值/干涸 | **锚点强，重复；不值得** |
| 5 | 信息扩散 | Hou (2007, RFS)「Industry Information Diffusion and the Lead-lag Effect in Stock Returns」 | 全文可得（SSRN 463005），未逐页读；摘要未写频率 | **存疑**：行业内大/小企业 lead-lag，通常为周频；C63/C60–C62 已占 | C63 行业大票收益、C60–C62 价格延迟 | **频率/层级不同构；不值得** |
| 6 | 趋势与均线 | Marshall, Nguyen & Visaltanachoti (2018, RFE)「Moving average distance as a predictor of equity returns」；Han, Yang & Zhou (2013, JFQA) | 全文可得（SSRN 3111334 / SSRN 1656460），未逐页读 | MA distance 若为月度个股则同构；Han et al. 是波动分组组合择时，不是个股截面 | C145 均线比是 MA distance 的单调变换；C147–C149/C156–C158 已占 | **层级/构造重复；不值得** |
| 7 | 规模与价格 | Banz (1981, JFE)「The relationship between return and market value of common stocks」 | 全文不可得（摘要/二手）；C15 已占 | 月度个股，但 C15 已逐字实现；价格水平因拆股调整价不可用 | C15 规模、C58 价格水平（不可用） | **锚点弱/重复；不值得** |
| 8 | 量价相关 | Llorente, Michaely, Saar & Wang (2002, RFS)「Dynamic Volume-Return Relation of Individual Stocks」 | **全文·已读 30,000/100,363（CORE 25016612；摘要、§1）** | **否**：NYSE/AMEX 日频个股、日频收益一阶自相关；不是 20 日截面 | C159/C160 + 家族十 33 条已占 | **频率不同构；不值得** |
| 9 | 摆动与超买超卖 | 未找到合格的 20 日个股截面全文锚点 | — | — | C155/C173/C175/C176 等已占 | **无合格锚点；不值得** |

## 逐家族证据与判断

### 1. 季节性（anchor availability #1；但重复）

**锚点 A：Heston & Sadka (2007, JFE 87(2):209–240)**
- DOI/链接：`https://doi.org/10.1016/j.jfineco.2007.02.003`；全文可得：SSRN 687022（Unpaywall 返回）。
- 设计（摘要/已知文献）：美国个股，月度收益；同一日历月过去 5 年的收益预测当月收益；个股截面组合/FM。
- 20 日映射：月度持有 ≈ 20 个交易日；同构。
- 证据等级：**全文可得（SSRN），本次未逐页读；摘要/设计核对**。
- 重叠：C28–C32 就是「去年/2–5/6–10/11–15/16–20 年同月收益」；C33–C37 是非同月。构造层没有非重复空间。

**锚点 B：Keloharju, Linnainmaa & Nyberg (2016, JF 71(4):1557–1590)**
- DOI：`https://doi.org/10.1111/jofi.12398`；全文可得：SSRN 2224246。
- 设计：美国个股，月度；同日历月历史收益策略年化约 13%；20 日≈月度。
- 证据等级：**全文可得（SSRN），本次未逐页读；摘要级**。
- 重叠：同 C28–C32；另含 anomaly/commodity/index 季节性与日频，均不是本项目 20 日个股截面的新构造。

**判断**：锚点可得性最高、20 日同构最好；但「同月收益」已被 C28–C32 逐字覆盖，且 C33–C37 已占非同月。若没有新的可分变量（例如季节性与另一特征的交互）且有独立全文锚点，不建议开线。**当前看不到这样的锚点。**

### 2. 波动与风险（anchor availability #2；主效应重复，子轴需条件）

**锚点 A：Ang, Hodrick, Xing & Zhang (2006, JF 61(1):259–299)**
- DOI：`https://doi.org/10.1111/j.1540-6261.2006.00836.x`；全文可得：NBER w10852（Unpaywall 返回）。
- 设计（摘要/已知文献）：美国个股，月度收益；1 个月滞后的特质波动/总量波动敏感度→下月收益；IVol 负向。
- 20 日映射：月度→20 日；同构。
- 证据等级：**全文可得（NBER），本次未逐页读；摘要级**。
- 重叠：C08（60 日低波动）、C41（1 年 CAPM 残差波动）、C42（21 日已实现波动）；H006 已用 IVol 条件化，辩论淘汰。

**锚点 B：Bali, Cakici & Whitelaw (2011, JFE 99(2):427–446)「Maxing Out」**
- DOI：`https://doi.org/10.1016/j.jfineco.2010.09.003`；CORE 2762016。
- **全文·已读 30,000/108,210（覆盖摘要、§I–§II.A）**：NYSE/AMEX/NASDAQ 个股，1962-07–2005-12；月度组合与 firm-level FM；MAX = 过去一个月最大日收益；高 MAX 组合月收益低约 1.03%，四因子 alpha −1.18%；20 日≈月度。
- 重叠：C09（`neg(ts_max(returns,20))`）逐字覆盖 MAX；C08/C41/C42 覆盖波动水平。**主效应重复。**

**子轴 1：vol-of-vol（不确定性的不确定性）**
- 锚点：Baltussen, van Bekkum & van der Grient (2018, JFQA)「Unknown Unknowns: Uncertainty About Risk and Stock Returns」，DOI `10.1017/S0022109018000480`；Cambridge OA PDF。
- **全文·已读约 43,366 字符（摘要、§II 数据与 §III 开头）**：vol-of-vol 由 **OptionMetrics 个股期权隐含波动率**（1996-01–2014-09）构造；高 vol-of-vol 股票年化跑输约 8%；美国 + 欧洲；月度。
- 20 日映射：月度→20 日，同构；但 **本数据没有期权/隐含波动率字段**，`ivol20` 是 20 日历史残差波动，不是期权 IV。**字段不可构造**；用历史波动的波动替代不是同一对象（锚点明确用 IV 的波动）。**不建议开线。**

**子轴 2：downside beta（下行风险）**
- 锚点：Ang, Chen & Xing (2006, RFS 19(4):1191–1239)「Downside Risk」，DOI `10.1093/rfs/hhj035`；全文可得 SSRN 641843（Unpaywall 返回）。
- 设计（摘要/已知文献）：美国个股，日收益/月度截面；下行 beta = 市场下行日的协方差/下行方差；高下行 beta 要求更高收益；20 日≈月度。
- 证据等级：**全文可得（SSRN），本次未逐页读；摘要/设计核对**。
- 重叠：C198 是下行半方差占比（不是下行 beta）、C44 是协偏度、C10/C38 是市场 beta；**下行 beta 未被逐字覆盖**。
- 构造缺口：37 算子没有「按市场下跌日子样本回归」的条件 beta；`ts_beta(returns, where(gt(0, mktret), 0, mktret), 252)` 之类只能用 0 填充近似，分母/协方差的均值口径不是条件矩，**不是精确下行 beta**。若不能用代数论证近似可接受，按 F16 不给重启条件。**只有研究者接受近似并先做构造可行性论证，才值得试。**

**判断**：波动与风险是唯一「锚点强 + 20 日同构 + 仍有非重复子轴」的家族；但主效应 C08/C09/C41/C42 已占，vol-of-vol 字段缺件，downside beta 构造只能近似。**若不开子轴，不值得；若开，先做 downside beta 的构造可行性检查。**

### 3. 公司行为（anchor availability #3；重复）

**锚点：Pontiff & Woodgate (2008, JF 63(2):921–945)「Share Issuance and Cross-sectional Returns」**
- DOI：`https://doi.org/10.1111/j.1540-6261.2008.01335.x`；全文可得 SSRN 679143。
- 设计（摘要）：美国个股，post-1970，月度截面；股本发行强预测未来收益；比 size/B/M/momentum 更显著；20 日≈月度。
- 证据等级：**全文可得（SSRN），本次未逐页读；摘要级**。
- 重叠：C64（一年净增发）、C65（五年净增发）、C66（综合权益发行）已逐字覆盖；`shares_out` 109 家含库存股口径。**重复 + 数据口径风险。**

**判断**：锚点强，但构造已占；除非有「股票分拆/回购公告」等新事件字段与独立锚点，否则不值得。

### 4. 流动性（anchor availability #4；重复或构造不可行）

**锚点：Amihud (2002, JFM 5(1):31–56)「Illiquidity and stock returns」**
- DOI：`https://doi.org/10.1016/S1386-4181(01)00024-6`；CORE 13538427。
- **全文·已读 30,000/92,499（覆盖摘要、§1–§2.4 开头）**：NYSE 1963–1997；ILLIQ = 日绝对收益/美元成交额的年度均值；月度个股 Fama-MacBeth；ILLIQ 系数 0.163（t=6.90），非 January 0.131（t=5.73）；20 日≈月度。
- 重叠：C11 逐字实现 Amihud（20 日窗口版本）；H001–H003 已覆盖换手偏度、行业内峰值放量、地量事件；第 1 轮旧版下探，IS 未达线但未锁定。
- 其他锚点：Pastor & Stambaugh (2003, JPE) 流动性风险；需要市场流动性因子/个股流动性 beta，37 算子无市场截面均值或因子构造入口；**构造不可行**。
- 证据等级：Amihud **全文·已读 30,000/92,499**；Pastor–Stambaugh 未核全文。

**判断**：Amihud 锚点强但重复；流动性风险锚点存在但构造不可行。**不值得按 20 日协议开线。**

### 5. 信息扩散与行业领先滞后（anchor availability #5；频率/层级不同构）

**锚点：Hou (2007, RFS 20(4):1113–1138)「Industry Information Diffusion and the Lead-lag Effect in Stock Returns」**
- DOI：`https://doi.org/10.1093/revfin/hhm003`；全文可得 SSRN 463005。
- 设计（摘要）：行业内大企业收益领先小企业；lead-lag 主要是行业内现象；对负面信息更慢；小/竞争弱/被忽视行业更强。
- 频率：摘要未写；该文常用周频收益，非 20 日个股截面；需读全文确认，但即使月度，C63（行业大票收益）/C60–C62（价格延迟）已占。
- 证据等级：**全文可得（SSRN），本次未逐页读；摘要级**。
- 其他锚点：Cohen & Frazzini (2008) 经济链接/客户-供应商，需要链接数据；R&D spillover 需要 `rnd`（44% 覆盖、13% 全年总数）。**字段/频率缺口。**

**判断**：锚点存在但 20 日个股截面同构未确认，且重叠高；**不值得。**

### 6. 趋势与均线（anchor availability #6；层级/构造重复）

**锚点 A：Han, Yang & Zhou (2013, JFQA 48(5):1433–1461)「A New Anomaly: The Cross-Sectional Profitability of Technical Analysis」**
- DOI：`https://doi.org/10.1017/S0022109013000586`；全文可得 SSRN 1656460。
- 设计（摘要）：把移动平均择时应用到「按波动分组的组合」，得到投资时序组合；高波动组合的异常收益显著；**是组合层择时，不是个股截面**。
- 20 日映射：不适用；层级不同构。

**锚点 B：Marshall, Nguyen & Visaltanachoti (2018, Review of Financial Economics)「Moving average distance as a predictor of equity returns」**
- DOI：`https://doi.org/10.1002/rfe.1118`；全文可得 SSRN 3111334。
- 设计：若为美国个股月度截面，MA distance = 价格相对均线距离；20 日≈月度；但构造是 C145 `ts_mean(close,20)/close` 的单调变换（或倒数），C147–C149/C156–C158 已占趋势。
- 证据等级：**全文可得（SSRN），本次未逐页读；摘要级**。

**判断**：Han et al. 层级不匹配；MA distance 构造重复。**不值得。**

### 7. 规模与价格水平（anchor availability #7；弱/重复）

**锚点：Banz (1981, JFE 9(1):3–18)「The relationship between return and market value of common stocks」**
- 全文不可得（ScienceDirect/JSTOR 付费；本次未取得 OA 全文）；只能摘要/二手。
- 设计：美国 NYSE 个股，月度；小市值溢价；20 日≈月度。
- 重叠：C15 `neg(log(mktcap))` 已逐字覆盖；C58 价格水平因 close 为拆股调整价不可用；S&P 500 内规模变异小。

**判断**：锚点弱且重复；**不值得。**

### 8. 量价相关（anchor availability #8；频率不同构）

**锚点：Llorente, Michaely, Saar & Wang (2002, RFS 15(4):1005–1047)「Dynamic Volume-Return Relation of Individual Stocks」**
- DOI：`https://doi.org/10.1093/rfs/15.4.1005`；CORE 25016612。
- **全文·已读 30,000/100,363（覆盖摘要、§1）**：NYSE/AMEX 个股；**日频**成交量与日收益一阶自相关；按信息不对称分组；不是 20 日个股截面。
- 重叠：C159（价量相关）、C160（价量变化相关）及家族十 33 条已占；20 日映射会把日频自相关对象换掉。

**判断**：锚点频率不同构；**不值得。**

### 9. 摆动与超买超卖（anchor availability #9；无合格锚点）

- 检索到的技术分析文献多为指数/组合/日频规则或 practitioner 文章，未找到「美国个股、月度/20 日、截面、全文」的强学术锚点。
- 经典库 C155（RSV）、C173（RSI）、C175（%B）、C176（CCI）、C177（MFI）、C188/C189 等已占主要摆动指标。
- **无合格锚点；不值得。**

## 对研究者决策的含义

1. **若坚持现行 20 日个股截面协议**：没有家族能同时过「锚点可得 + 20 日同构 + 非重复 + 可构造」。最接近的是**波动与风险的 downside beta 子轴**，但必须先做构造可行性论证（条件 beta 在 37 算子内只能近似）；做不出精确/可接受实现，就不开线。
2. **若按研究者已选的「改评价协议」**：这是当前证据支持的方向。可选项：
   - 条件 IC（允许控制/条件化进入评价层）——但要注意 R31：`resid` 线性正交≠条件独立；
   - 组合层判定（按行业/波动/规模分组组合的时序或价差）——需新判定脚本与 OOS 规则；
   - 季度或年度持有（匹配会计/年度锚点）——需改持有期与去重基准。
3. **若补字段/工具**：优先级为个股期权 IV（vol-of-vol）、customer-supplier/news（信息扩散）、短期债务/CFO（杠杆/应计）、TTM/filed/COGS（基本面）；工具优先补 D0/D6/log TA/pairwise 诊断入口。
4. **不要**在没有新字段/新协议/新全文锚点的情况下，继续在季节性 C28–C32、波动 C08/C09/C41/C42、公司行为 C64–C66、流动性 C11 上换锚或换构造；这些是已占满的轴。

## 证据登记（本次新增/引用）

- Heston & Sadka (2007), JFE 87(2):209–240, DOI 10.1016/j.jfineco.2007.02.003；全文可得 SSRN 687022；本次未逐页读（摘要/设计核对）。
- Keloharju, Linnainmaa & Nyberg (2016), JF 71(4):1557–1590, DOI 10.1111/jofi.12398；全文可得 SSRN 2224246；本次未逐页读（摘要级）。
- Ang, Hodrick, Xing & Zhang (2006), JF 61(1):259–299, DOI 10.1111/j.1540-6261.2006.00836.x；全文可得 NBER w10852；本次未逐页读（摘要级）。
- Bali, Cakici & Whitelaw (2011), JFE 99(2):427–446；CORE 2762016；**全文·已读 30,000/108,210（摘要、§I–§II.A）**。
- Baltussen, van Bekkum & van der Grient (2018), JFQA, DOI 10.1017/S0022109018000480；Cambridge OA PDF；**全文·已读约 43,366 字符（摘要、§II 数据、§III 开头）**；vol-of-vol 需 OptionMetrics 个股期权 IV。
- Ang, Chen & Xing (2006), RFS 19(4):1191–1239, DOI 10.1093/rfs/hhj035；全文可得 SSRN 641843；本次未逐页读（摘要/设计核对）。
- Pontiff & Woodgate (2008), JF 63(2):921–945, DOI 10.1111/j.1540-6261.2008.01335.x；全文可得 SSRN 679143；本次未逐页读（摘要级）。
- Amihud (2002), JFM 5(1):31–56, DOI 10.1016/S1386-4181(01)00024-6；CORE 13538427；**全文·已读 30,000/92,499（摘要、§1–§2.4 开头）**。
- Hou (2007), RFS 20(4):1113–1138, DOI 10.1093/revfin/hhm003；全文可得 SSRN 463005；本次未逐页读（摘要级；频率未核）。
- Han, Yang & Zhou (2013), JFQA 48(5):1433–1461, DOI 10.1017/S0022109013000586；全文可得 SSRN 1656460；本次未逐页读（摘要级）。
- Marshall, Nguyen & Visaltanachoti (2018), Review of Financial Economics, DOI 10.1002/rfe.1118；全文可得 SSRN 3111334；本次未逐页读（摘要级）。
- Llorente, Michaely, Saar & Wang (2002), RFS 15(4):1005–1047, DOI 10.1093/rfs/15.4.1005；CORE 25016612；**全文·已读 30,000/100,363（摘要、§1）**。
- Banz (1981), JFE 9(1):3–18；全文不可得（摘要/二手）；本次未取得 OA 全文。
- 经典库：C08/C09/C11/C15/C28–C37/C41/C42/C58/C60–C66/C145/C147–C149/C155–C158/C159/C160/C173/C175–C177/C188/C189/C198。
