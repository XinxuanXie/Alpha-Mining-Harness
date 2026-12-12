# 第 13 轮 · 线二（隔夜段累积）候选与判弃记录

线：隔夜段累积——隔夜段收益（前收→今开）单独累积对 60 日总收益的预测力；可分变量＝隔夜段收益水平/持续性。
分配文献：8 号 Lou, Polk & Skouras（LPS，2015 FMG WP / 2019 JFE）全文·WP 版；参考 12 号 Nagel 2012、15 号 opening reversal（仅机制背景）。
本文件只含本线内容。决策见 §0；文献与原文照录见 §1；结构事实见 §2；判弃候选（完整四问/公式/合同/五维/零期望/近邻）见 §3–§4；未成形方向见 §5；落点表见 §6；不可修论证与重启条件见 §8。

---

## 0. 结论（先给决策）

**本线交 0 对。**

- **本次实读全文 2 篇**：
  1. Lou, Polk & Skouras (2015 WP / 2019 JFE)「A Tug of War: Overnight Versus Intraday Expected Returns」——**全文·已读 30,000/110,047 字符**（覆盖 Abstract、§1、§2、§3、§4.1、§4.2 开头、Table I–III 的叙述）。CORE id 406246689；刊出版 DOI 10.1016/j.jfineco.2019.03.011（本次读 WP 版）。
  2. Berkman, Koch, Tuttle & Zhang (2012)「Paying Attention: Overnight Returns and the Hidden Cost of Buying at the Open」——**全文·已读 30,000/90,096 字符**（覆盖 Abstract、§I、§II、§III.A、Table 1 Panel A）。CORE id 44702662；DOI 10.1017/S0022109012000270。
- **摘要级补齐 2 篇**（用于刻画方向与矛盾，不承重符号）：Akbas, Boehmer, Jiang & Koch（2021/2022 JFE，拉锯强度）、Aboody, Even-Tov, Lehavy & Trueman（2018 JFQA，隔夜收益＝个股情绪度量）。
- **分析结论一句话**：隔夜段在**段内**有强持续（LPS：滞后隔夜对下月隔夜 alpha +3.47%，对日内 −3.02%，对**总收益**只剩 +0.45%），而隔夜膨胀在**段内当日**被日内反转抹平（Berkman：隔夜 +9.8bp、日内 −6.6bp、close-to-close 均值 0.031%、t=1.1 不显著）；两个事实合起来意味着「隔夜段累积水平」对**总收益**的符号不是由客户群机制唯一决定的，而是两条近乎相消的腿的净值——不可写成对子。
- **证据缺位**：LPS 的 §4.5/Table V–XI 本次未读（`core.py` 单次截断 30k）；Table XI 的 +0.45/+0.64/−3.02/−1.77 四个数取自常驻库笔记 8（前序 agent 读 LSE PDF 的记录），标注为**笔记 8·全文前序已读段（本次未复核）**；Akbas、Aboody 两篇只有摘要（CORE/Unpaywall 均无全文，SSRN 未取到）。

三条**互相独立**的致命项（D1–D3；D4 为补充、不单独成立）：

- **D1｜符号二难（符号级、不可修）**：LPS 全文 §1 明确「这些特征的隔夜溢价与众所周知的总效应**反号**；beta、IVOL、换手、权益发行、应计、投资、低 ROE 这些「风险更高的一侧」在隔夜**为正溢价**」，且「1 个月过去收益的负溢价**全部在隔夜实现**，且比 close-to-close 更负」。⇒ **要拿到 60 日总收益的正号，只能继承总收益/动量轴**（LPS 的 +0.45%/月 = +3.47 与 −3.02 的净差，且随特征反号、随形成窗翻转）；**要让符号来自客户群机制，则机制只给「段内可预测 + close-to-close 大部分对冲」，给不出 60 日净号**。两端都不满足「符号由机制唯一推出」。
- **D2｜恒等分解（构造级、不可修）**：同一窗口 w 上，对数收益满足 `O_w = T_w − I_w`，故 `O_w = ½(T_w + S_w)`（S＝隔夜减日内价差）。**任何**隔夜腿的水平构造都落在 {窗口总收益, 隔夜−日内价差} 的 2 维张成内，而这两个轴在本库与本轮都已占（C03/C18/C19/C01；C13/C14；线一）。
- **D3｜窗频二难（锚点级、不可修）**：LPS 的承重证据只有**1 个月形成期**（滞后隔夜收益 → 次月收益）。保持锚点窗频 ⇒ 构造逐字等于 **C13**（`ts_sum(open/delay(close,1)-1,20)`）；改窗 ⇒ 无锚点（LPS 全篇无 231/126 日形成期证据）。这正是本轮硬约束 2 与前置一（窗频维）的交点。
- **D4｜可检出性的窄边际（补充，非独立致命）**：Berkman 全文 Table 1 Panel A 显示 close-to-close 均值 0.031%（t 1.1）、「任何子样本的 24 小时收益都不显著异于 0」，LPS 的净总效应只有 +0.45%/月——即便机制成立，判定量也只是两条大额反号腿的差额。

**前置检查逐条落点（供审查复核）**：前置一 **不通过**（窗频维不可修，见 §3.5；样本维亦不可修但方向一致）；前置二 **通过**（零期望 = 0，见 §3.6）；前置三 **带保留通过**（LPS Table XI 是个股截面、1 个月，1M→60 日属只改量级；被预测对象「总收益 vs 隔夜段」的差异见 §3.2 第四问）；前置四 **通过**（隔夜累积是**个股**特征，进截面排序，不是共同标量择时）；前置五 **通过**（四问可独立成段，但第四问的结论是「推不出唯一符号」，见 §3.2）。标准一 **不通过**（机制表述完整，但符号两端均不成立，见 D1）；标准二/加强一 **不通过**（D2 + D1）；标准三/加强三 **未跑**（未交，无数字；D2 已先于数字给出代数理由）。

**失败分类**：符号不可行（D1）+ 构造不可行（D2：任何线性/单调水平构造都在 2 维张成内）+ 锚点不可行（D3：窗频与 C13 二难）。
**出口规则**：本轮研究者未预授权构造检验出口，**未跑任何 IS/诊断**；本文件全部结论来自文献原文、字段口径与代数推演，不含任何自算数据统计量（唯一引用的样本内读数是登记表中的既有结果 H015，见 §6）。

---

## 1. 文献

### 1.1 检索与读取记录（可复核）

| 步骤 | 工具与参数 | 结果 |
|---|---|---|
| 1 | `core.py fulltext 406246689` | LPS WP 全文 `fulltext_chars=110047`，返回前 30,000 字符（Abstract–§4.2 开头） |
| 2 | webfetch `eprints.lse.ac.uk/119010/1/DP744.pdf` | 返回 PDF 原始字节流，工具不抽文本，**不可用**；§4.3–§5 本次未读 |
| 3 | `core.py search "overnight returns firm-specific investor sentiment"` | 命中 Aboody et al. 2018（CORE 98957324，`has_fulltext=false`，摘要前 500 字符可读） |
| 4 | `core.py fulltext 98957324` | 「CORE 无全文，Unpaywall 找到免费全文地址」（`10.2139/ssrn.2554010`）；SSRN 未取到正文 |
| 5 | S2 graph API `DOI:10.1017/s0022109017000989` | 摘要被出版商屏蔽（abstract=null），只得到题录 ⇒ Aboody 停在**摘要级（半条）** |
| 6 | `openalex.py search "overnight returns daytime reversals future stock returns"` | 命中 **Akbas, Boehmer, Jiang & Koch（JFE，2021，DOI 10.1016/j.jfineco.2021.09.019，被引 109）**；OpenAlex abstract 为空 |
| 7 | S2 graph API 同一 DOI | 取到**完整摘要**（正文仍未取到）⇒ Akbas 停在**摘要级（完整摘要）** |
| 8 | `core.py search "paying attention overnight returns hidden cost of buying at the open"` | 命中 **Berkman, Koch, Tuttle & Zhang 2012**（CORE 44702662，`has_fulltext=true`，90,096 字符） |
| 9 | `core.py fulltext 44702662` | 读到 Abstract、§I（含全部假设与主要结果）、§II、§III.A、Table 1 Panel A ⇒ **全文·已读 30,000/90,096** |
| 10 | `core.py search "overnight returns daytime reversals future stock returns"` | 命中韩国复制（首尔大学 2023 硕士论文，摘要级）：**「两段反转频率对未来收益无预测力」**——与 Akbas 方向相反 |
| 11 | `core.py search "…reversals feedback trading"` | 命中 "From dusk till dawn (and vice versa)"（IRFA 2023，全文可得，但对象是 **S&P 500 ETF 指数层**）⇒ 只作背景，不承重（层级不匹配） |

### 1.2 LPS 原文照录（承重段，全部落在已读 30k 内）

> "…a portfolio that buys the value-weight overnight winner decile and sells the value-weight overnight loser decile has a three-factor overnight alpha of 3.473 per month with an associated t-statistic of 16.83 and a three-factor intraday alpha of -3.023 per month (t-statistic of -9.74)."
>
> "Similarly, stocks with relatively-high lagged intraday returns have relatively-high average intraday returns over the next month coupled with relatively-low average overnight returns. A portfolio that buys the … intraday winner decile and sells the … intraday loser decile has a three-factor intraday alpha of 2.413 per month (7.70) and a three-factor overnight alpha of -1.773 per month (-7.89)."
>
> "We also include the one-month past return in our analysis. Interestingly, we find that the negative premium that previous research has documented from close to close turns out to be realized entirely overnight. Thus, momentum and short-term reversal are alike in this regard. We also find that the overnight premium for short-term reversal is more negative than the corresponding close-to-close estimate, and thus there is, on average, a partially offsetting positive premium intraday."
>
> "…by splitting abnormal returns into their intraday and overnight components, we find that the intraday premiums associated with these characteristics are significantly stronger than that from close to close. Thus, these results imply, which we then confirm, the striking finding that these characteristics have overnight premiums that are opposite in sign to their well-known and often-studied total effects."
>
> "In particular, firms with low return-on-equity, or firms with high investment, market beta, idiosyncratic volatility, equity issuance, discretionary accruals, or share turnover all earn a positive premium overnight."
>
> "Figure 1 shows that overnight returns are strongly positive for up to 12 months. Then, starting around month 18, these returns begin to revert… In stark contrast, intraday returns are strongly negative for the first two years."
>
> 另有：三大因子 alpha 的动量分解（隔夜 0.953，t=3.65；日内 0.113，t=0.27；合计 1.053，t=2.22）；机构持仓「对日内收益增加、对隔夜收益不增加（部分分位甚至减少）」；「roughly 60% of the equity premium is earned overnight」；样本 1993–2013、剔微盘与 <$5、VW 与 NYSE 断点、开盘价主口径为开盘后前半小时 VWAP、稳健性含报价中点。

**承重含义（本线要用的三件）**：
1. 隔夜腿自身有强持续（+3.47%/月），但同一次排序的日内腿反向（−3.02%/月），**总收益只剩 +0.45%/月**；
2. 「1 个月过去收益」的负溢价**完全在隔夜实现**，且隔夜端的负号比 close-to-close 更大 ⇒ **形成窗的长短决定隔夜端的符号**；
3. 隔夜溢价与总效应**逐特征反号**（beta/IVOL/换手/应计/发行/低 ROE/高投资 隔夜为正、总效应为负）⇒ 隔夜累积水平对不同「隔夜收益来源」的股票，净号相反。

### 1.3 Berkman et al. 原文照录（承重段，全部落在已读 30k 内）

> "We find a strong tendency for positive returns during the overnight period followed by reversals during the trading day. This behavior is driven by an opening price that is high relative to intraday prices. It is concentrated among stocks that have recently attracted the attention of retail investors, it is more pronounced for stocks that are difficult to value and costly to arbitrage, and it is greater during periods of high overall retail investor sentiment."
>
> Table 1 Panel A（全样本、报价中点、1996–2008、3,000 大美股票）：CTO（隔夜）均值 **0.098%**，t=5.2；OTC（日内）**−0.066%**，t=−3.3；DIFF **0.165%**，t=6.1；**CTC（close-to-close）0.031%，t=1.1（不显著）**；OTO 0.028%，t=1.2。
>
> 「…the average 24-hour (close-to-close) return is never significantly different from 0 for any subsample examined. Together, these results support our 2nd hypothesis, indicating a significant price impact of attention-triggered retail buying pressure at the open, which is only a short-term intraday phenomenon.」
>
> 「Our tests are predictive and thus indicate that postponing purchases of these stocks from the open until later in the day can avoid these hidden costs.」
>
> 高关注 vs 低关注：+13/−13bp vs +3/−3bp（日）；高关注×低机构持股 +17/−17bp；再叠加高波动/高成本/高卖空余额 +43/−45bp。

**承重含义**：隔夜价格膨胀的**可预测内容在段内**（开盘→当日更晚），且 close-to-close 不显著异于 0；开盘价口径是 TAQ 报价中点（本数据的 `open` 是官方开盘价，口径缺口）。

### 1.4 Akbas et al. 摘要照录（摘要级）

> "A higher frequency of positive overnight returns followed by negative trading day reversals during a month suggests a more intense daily tug of war between opposing investor clienteles, who are likely composed of noise traders overnight and arbitrageurs during the day. We show that a more intense daily tug of war predicts higher future returns in the cross section. Additional tests support the conclusion that, in a more intense tug of war, daytime arbitrageurs are more likely to discount the possibility that positive news arrives overnight and thus overcorrect the persistent upward overnight price pressure."

（样本期/市场/持有期/层级：摘要未给，未核；正文不可得。）

### 1.5 Aboody et al. 摘要（半条，摘要级）

> "We examine the suitability of using overnight returns to measure firm-specific investor sentiment … We document short-term overnight-return persistence, consistent with existing evidence of short-term persistence in the share demand of sentiment-influenced investors. We find that short-term persistence is stronger for harder-to-value firms…"

（摘要被截断；**没有**任何关于「隔夜收益→未来收益方向」的陈述被读到 ⇒ 不能承重符号。）

### 1.6 证据等级

| 文献 | 等级 |
|---|---|
| 8 号 LPS | **全文·已读 30,000/110,047 字符（覆盖 Abstract、§1、§2、§3、§4.1、§4.2 开头）**；§4.3 起（含 Table V–XI 的持续性/跨期反转小节）未读，Table XI 四数按「笔记 8 前序已读段」记 |
| Berkman et al. 2012 | **全文·已读 30,000/90,096 字符（覆盖 Abstract、§I、§II、§III.A、Table 1 Panel A）**；§III.B 起未读 |
| Akbas et al. 2021 | **摘要**（完整摘要；正文不可得） |
| Aboody et al. 2018 | **摘要（半条，被截断）** |
| 韩国复制（2023 硕论） | **摘要**（零结果，只作矛盾登记） |
| From dusk till dawn（IRFA 2023） | 检索到、未读；**指数/ETF 层**，不承重 |

### 1.7 文献笔记登记条目（交主 agent 落盘，编号由主 agent 定）

**33. Overnight Returns, Daytime Reversals, and Future Stock Returns**
- 作者/年份：Akbas, F.; Boehmer, E.; Jiang, C.; Koch, P.（JFE，2021；OpenAlex W3202424625，被引 109）
- DOI/稳定链接：`10.1016/j.jfineco.2021.09.019`（S2 提供完整摘要；CORE 290065429 无全文，Unpaywall 指向 SSRN 3324880）
- 样本市场：美国（摘要未给样本期、市值带、频率细节）
- 预测期限：摘要表述为「一个月内」的拉锯频率 →「future returns」；具体持有期未给
- 原文依据位置：完整摘要（唯一可读段）
- 支持的具体环节：**日内对隔夜的反向频率＝客户群拉锯强度**；拉锯越强 → 未来截面收益越高（日内套利者低估「隔夜可能有好消息」而**过度修正**了持续上行的隔夜价格压力）
- 外推限制：组合/截面层级、持有期、样本期、开盘价口径全部未核；只到摘要；「过度修正」是原文的解释而非可识别结论；与韩国复制（§1.8）冲突未裁决
- 证据等级：**摘要**

**34. Overnight Returns and Firm-Specific Investor Sentiment**
- 作者/年份：Aboody, D.; Even-Tov, O.; Lehavy, R.; Trueman, B.（JFQA 53(2)，2018）
- DOI/稳定链接：`10.1017/S0022109017000989`（CORE 98957324，无全文；SSRN 2554010 未取到）
- 样本市场：美国（摘要未给样本期/频率）
- 预测期限：未给（该文是「度量适用性」检验，不是收益预测检验）
- 原文依据位置：CORE 摘要前 500 字符
- 支持的具体环节：隔夜收益具备**个股情绪度量**的特征（短期持续；难估值公司更强；与卖空约束/交易成本相关）
- 外推限制：**不提供任何「隔夜收益→未来收益」的符号或期限**；摘要被截断；「情绪」通常指向反转，与 LPS 的持续指向矛盾，本线无法用该文解符号
- 证据等级：**摘要（半条）**；不承重

**35. Paying Attention: Overnight Returns and the Hidden Cost of Buying at the Open**
- 作者/年份：Berkman, H.; Koch, P. D.; Tuttle, L.; Zhang, Y. J.（JFQA 47(4):715–741，2012）
- DOI/稳定链接：`10.1017/S0022109012000270`；CORE 44702662（全文 90,096，PDF `core.ac.uk/download/213400926.pdf`）
- 样本市场：美国 3,000 大市值股；1996–2008；TAQ 报价中点（开/收盘）
- 预测期限：**段内**（开盘 → 当日更晚），非多日；close-to-close 均值不显著（0.031%，t=1.1）
- 原文依据位置：Abstract、§I（假设 1–3 与主要结果）、§II（变量）、§III.A、Table 1 Panel A
- 支持的具体环节：隔夜正收益＋日内反转（+9.8/−6.6bp）；由「开盘价相对日内价格偏高」驱动；集中于**高零售关注、难估值、高交易成本、高卖空约束**股；高情绪期更大；是「short-term intraday phenomenon」
- 外推限制：样本 1996–2008 大美股票、报价中点、**结论只到段内**；需要的关注/机构持股/卖空余额/零售订单流字段本数据全无；不能承重 60 日方向
- 证据等级：**全文·已读 30,000/90,096 字符（覆盖 Abstract、§I、§II、§III.A、Table 1 Panel A）**

**36. Overnight returns, daytime reversals, and future stock returns in Korea**（首尔大学 2023 硕士论文，CORE 157759749，无全文）
- 只登记为**矛盾/反向证据（摘要级）**：同构造（两段反转频率）在韩国市场**无预测力**；学位论文、非同行评审、样本期未核。

### 1.8 分析结论：这个方向上文献证明了什么、没证明什么、哪些互相矛盾

**证明了（全文级）**
1. 隔夜段的**段内**收益有强横截面持续（LPS 滞后隔夜 → 下月隔夜 alpha +3.47%，t=16.83；日内 −3.02%，t=−9.74）。
2. 同一排序的**总收益**只剩 +0.45%/月 ⇒ 两腿近乎相消；且隔夜腿的正收益在组合形成后可持续约 12 个月（Figure 1 叙述），日内腿从第 1 个月起强负。
3. 机构在日内交易、且**逆着动量特征**交易（LPS 机构持仓与日内收益同向、与隔夜收益不同向）。
4. **隔夜溢价与总效应逐特征反号**（beta/IVOL/换手/应计/发行/低 ROE/高投资：隔夜正、总效应负）；1 个月过去收益的负溢价**全部落在隔夜**且比 close-to-close 更负。
5. 隔夜价格膨胀的微观来源是**零售关注驱动的开盘买压**，且**当日反转抹平**（Berkman：CTC 0.031%，t=1.1，任何子样本均不显著），集中于难估值/高成本/高卖空约束股。
6. 约 60% 的股权溢价在隔夜实现（LPS）。

**没证明**
1. 没有任何一篇给出「**累计隔夜收益（水平）→ 未来 60 日个股截面总收益**」的同层（个股、月度/季度、无条件非零显著）证据；LPS 最近的是 1 个月形成期、1 个月持有、十分位组合的 +0.45%/月。
2. 没有一篇证明「隔夜段累积」的信息**独立于**窗口总收益：任何水平构造都可写成 `½(总收益 + 隔夜减日内价差)`（§2），两轴都已占。
3. 没有一篇能在本数据可用的字段下**分离**「瞬时开盘膨胀（Berkman）」与「持续隔夜漂移（LPS）」——Berkman 用零售订单流、13F 机构持股、卖空余额、交易成本；LPS 用 Thompson 机构持仓。**本数据这四项全无**（只有 open/high/low/close/volume/mktcap）。
4. 没有日频个股证据说明「哪一类客户群制造了当日隔夜变动、其多周期后果的符号是什么」——LPS 是月度、Akbas 是月度且只有摘要。

**互相矛盾（并列记录，未裁决）**
- **LPS（隔夜持续、正的截面预测）vs Berkman（隔夜膨胀当日内完全反转、close-to-close 不显著）**：可调和的说法是隔夜收益含「瞬时成分 + 持续成分」，但分离需要本数据没有的字段；不可调和的部分是「隔夜累积水平是否可以代表持续成分」。
- **Akbas（拉锯强度→未来收益更高）vs 韩国复制（同构造无预测力）**：市场/样本期差异未核，只登记。
- **Aboody（隔夜＝情绪，通常指向反转）vs LPS（隔夜持续→延续）**：Aboody 只有半条摘要，不承重。
- **Nagel 2012（12 号）**：其承重期限是 1–5 日形成、1 日持有；把「流动性供给撤出→反转」搬到 60 日属对象改变（笔记 12 已记），本线只作机制背景，不作期限承重。

---

## 2. 结构事实：隔夜腿与总收益/价差的恒等分解（D2 的代数部分）

对任一股票、任一连续窗口 w（交易日集合），对数收益可加：

```
Σ_{τ∈w} log(1+CTC_τ) = Σ log(1+CTO_τ) + Σ log(1+OTC_τ)
⇒  O_w = T_w − I_w ,  且  O_w = ½ ( T_w + S_w )，其中 S_w := O_w − I_w（隔夜减日内价差）
```

记 `gap = open/delay(close,1)−1`、`day = close/open−1`，则任意隔夜腿的**水平**构造 F = f(O_w)（f 单调，如 `rank(ts_sum(gap,w))`）都满足：

```
F = f( ½·T_w + ½·S_w )
```

**后果（三条）**
1. **线性层面无增量**：`O_w` 落在 {`T_w`, `S_w`} 的 2 维张成内。`T_w` 在 w=231（跳 21 日）时就是 **C03**（对数版）；`S_w` 在 w=21 时 = `C13 − C14`（因为 `C14 = −Σ day`），在 w=231 时就是**线一**的变量。故「隔夜段累积水平」在两个已占轴之间取等权中点。
2. **只有非线性才能破张成**：正部求和、按日计数、比值、条件化。这些恰好各撞一条已占轴或无锚（§5）。
3. **跨线同源**：`S = 2O − T`，`T = O + I` ⇒ 线一（价差）、线二（隔夜腿）、线三（日内腿）的**线性**构造落在同一个 2 维空间；三条线若各交线性构造，彼此互为线性组合。**这一条须由主 agent 转给审查做跨线去重**（rank 层面非线性，但机制上是同一分解）。

**注意 D2 的适用边界（不自夸）**：该恒等式只对「同一窗口、对数收益、水平/单调变换」成立。它**不**否定：不同窗口、比值、条件构造、以及「把判定量换成隔夜段收益 IC」的协议改动（后者见 §8 重启条件 3）。

---

## 3. 判弃候选 L2-A（主形式）：12-1M 隔夜累积（跳最近月）

### 3.1 公式与校验

```
F = rank(delay(ts_sum(open / delay(close, 1) - 1, 231), 21))
```

```
python3 tools/check_formula.py "rank(delay(ts_sum(open / delay(close, 1) - 1, 231), 21))"
→ 算子调用总数：4；delay×2，rank×1，ts_sum×1；结论：合格
```

- 构造：窗口 = 过去 252 日中除去最近 21 日的 231 日，逐日隔夜简单收益求和（与 LPS 的「把隔夜收益累加成月」同口径），再取全截面秩。
- 满窗要求 252 日；IS 2010 起基本面不参与，覆盖≈成分覆盖率（无低覆盖字段），预估有效覆盖 ≈0.95（加强四不构成障碍）。

### 3.2 经济含义（四问，不带文献引用，独立成段）

**什么摩擦/错价在起作用。** 一天的交易被分成互不相通的两段：收盘到开盘这段交易所闭市，只有集合竞价与盘前通道，深度极薄；开盘到收盘则是深度最厚的连续竞价。愿意在薄市里下单的人，付的是「时间便利」的对价——他们没有耐心等到开盘后深度充足时再交易。于是隔夜价格变动里混着两类东西：一类是闭市期间到达的信息（永久），一类是薄市里被成交的**需求**（临时）。同一条公开信息，如果在薄市被定价，价格会越过新均衡，再在厚市里被做市与套利资金拉回；而在厚市里被定价的信息则不会。

**谁在交易、为什么机会存在。** 薄市里下单的是「现在就要成交」的人：把组合调整留到晚上的个人投资者、按规则在开盘执行的被动资金、以及需要在开盘前完成再平衡的账户。厚市里做对手盘的是有库存与信息优势的专业资金。两边不是同一批人、不在同一时段、看到的也不是同一张订单簿，所以**没有任何一个套利者能同时吃到两段**：他能纠正开盘价，但他不能在开盘前替客户下单。这个时段分割本身就是摩擦，不是信息不对称。

**为什么持续、没被套利掉。** 因为纠正发生在**同一日的另一段**里：开盘被抬高的部分会在当天被卖回，所以「隔夜段赚的钱」与「日内段亏的钱」在 close-to-close 上大部分对冲。套利者的容量正好被这个对冲限制住——他赚的是段内的价差，而不是 close-to-close 的漂移；当交易成本（买卖价差、冲击）接近段内价差时，这条套利就不再值得做。市场因此长期停留在「隔夜正、日内负、close-to-close 近零」的状态，而不是被抹平成零。

**为什么预测 60 日收益、符号与期限是什么。** 这一问是本候选的要害，必须诚实：上面三段只推出「**段内**可预测」与「**close-to-close 大部分对冲**」，**推不出** 60 日 close-to-close 的符号。要得到符号，需要额外假设「持续成分（信息/客户群需求的延续）大于临时成分（薄市需求）」，而这个相对大小不是时段分割机制给的常数——它取决于该股隔夜收益的**来源构成**：若主要来自薄市需求（临时），60 日总收益应为零或负；若主要来自闭市信息与稳定客户群流（持续），应为正。**符号由未观测的来源构成决定 ⇒ 不由机制唯一推出。** 期限上，能说的是：若持续成分存在，它在 2 个月内不应反转（形成后前 12 个月为正的证据），故 60 日是「持续窗内的量级截断」；但这一条只对「持续成分」成立，对混合水平不成立。

**结论（自评）**：经济含义四问的第四问**答不上唯一符号**——这不是表述问题，是「水平＝两成分混合、而两成分的 60 日符号相反」这一结构决定的。按规则「推不出唯一符号的，不写成对子」。

### 3.3 假设（若要交，会这样写——但 §3.2 已否掉符号唯一性）

在标普 500 成分股中，过去 12 个月（跳最近 1 个月）累积的隔夜段收益越高，该股随后 60 个交易日的收益越高；因为隔夜段由「薄市/个人客户群」主导，其需求流是慢变量、逐月延续，而日内段的机构再平衡压力会在当日部分回吐。（符号 +，期限 60 日）——**该命题的符号来自「持续成分占优」这一未观测假设，不是机制推论。**

### 3.4 出处与承重环节的证据等级

| 环节 | 依据 | 等级 |
|---|---|---|
| 隔夜段有段内持续、滞后隔夜对下月隔夜 +3.47% | LPS §1 | **全文·已读 30,000/110,047（Abstract–§4.2 开头）** |
| 同排序日内 −3.02%、总收益仅 +0.45% | LPS §1 | 同上 |
| 隔夜腿形成后前 12 个月为正、日内腿前两年为负 | LPS §1 + Figure 1 叙述 | 同上（图内数字未读） |
| 机构日内交易、逆动量特征 | LPS §1 | 同上 |
| 1 个月形成期、1 个月持有、十分位组合 | LPS §1/§4.1 | 同上 |
| 隔夜溢价逐特征反号（beta/IVOL/换手/应计/发行/ROE/投资） | LPS §1 | 同上（**本候选的致命证据**） |
| 开盘膨胀当日反转、CTC≈0 | Berkman §I、Table 1A | **全文·已读 30,000/90,096** |
| 60 日总收益的个股截面证据 | **无** | **证据缺位** |

### 3.5 锚点五维同一性表（前置一）

| 维 | 锚点（LPS 2015 WP） | L2-A | 同/不同 | 构造内可否修 |
|---|---|---|---|---|
| 模型/识别 | 个股「滞后隔夜收益」特征排序 → 次月隔夜/日内/总收益；识别＝客户群（个人隔夜 / 机构日内） | 个股连续秩 → 60 日总收益；同识别 | **同** | — |
| 窗频 | 形成期 **1 个月**（21 日累加）、持有 1 个月 | 形成期 **231 日**（跳 21）、持有 60 日 | **不同** | **不可修**：改回 21 日形成期 → 逐字等于 **C13**；不改 → 锚点全篇无 231/126 日形成期证据 |
| 层级 | 个股特征排序（十分位组合读数） | 个股连续截面 | 同（粒度见下） | — |
| 粒度 | 十分位组合价差 / alpha | 连续秩 IC | 不同（常规外推：组合层→连续秩） | 部分可修（改十分位即改判定量，不在生成阶段改） |
| 样本 | US CRSP+TAQ 1993–2013；剔微盘与 <$5；VW；NYSE 断点；开盘＝前半小时 VWAP | 标普 500 2010–2016；官方 `open` | 不同 | 不可修（样本与 open 口径均不可改）；方向一致（LPS 自述大盘/高价更强） |

**判定**：**窗频维不同且不可修**，且它与硬约束 2 重合（保持锚点窗频就是 C13）；**开盘价口径缺口**（前半小时 VWAP vs 官方 open）另记（LPS 自述稳健性只口头声明、无表内数字；Berkman 用报价中点）。**前置一不通过**。持有期 1M→60 日本身可过（属只改量级，落在 12 个月非反转窗内），但窗频不过则整体不过。

### 3.6 零假设期望值（前置二）

谓词为「隔夜累积越高 → 未来 60 日收益越高」（**水平/延续型**，非「价差更大」型）。

- H0（隔夜累积与未来 60 日收益无关，E[r_i | F_i] = E[r_i]）：秩均匀 ⇒ 逐日截面秩相关的期望 **E[IC(F)] = 0**。
- 检查一阶混淆：F 是过去收益的函数；在 H0 下过去收益与未来收益无关，故不产生非零期望。
- 检查共同标量：F 是**个股**特征，不是「w_t·S_it」形式的市场共同权重 ⇒ **前置四通过**。

**判定**：**零期望 = 0，干净，前置二通过**。本候选的死因不在零期望（这一点与第 12 轮线二 K3 不同，须在复盘时区分）。

### 3.7 与经典库/池内的代数近邻说明

| 近邻 | 公式 | 与本候选的关系 |
|---|---|---|
| **C13 隔夜累积** | `ts_sum(open/delay(close,1)-1, 20)` | **同一统计量**，仅窗长与滞后不同。锚点窗频下逐字为 C13 ⇒ D3 二难 |
| **C14 日内累积取负** | `neg(ts_sum(close/open-1,20))` | 无直接代数关系；但由 §2，w=21 时 `C13 − C14 = S_21`，本候选 = `f(½T + ½S)` ⇒ **间接同源** |
| **C03 中期动量** | `delay(close,21)/delay(close,252)-1` | **同窗口**（231 日、跳 21）。对数下 `T_231 = C03`，本候选 = `f(½·C03_log + ½·S_231)` ⇒ **恒等分解：仿射关系（对两项）** |
| C19 / C18 | 6-1M、3-1M 总收益 | 不同窗口；同轴（总收益） |
| C01 短期反转 | `-(close/delay(close,20)-1)` | 21 日窗口；与 C13/C14 同族；本候选 231 日版不直接相关，但 LPS「1 月过去收益的隔夜端更负」说明**短窗隔夜累积的符号是负的** ⇒ 与 C01 同号通道 |
| **C83** 开盘对前日三价差 | `(-rank(open−delay(high,1)))·rank(open−delay(close,1))·rank(open−delay(low,1))` | 同为「隔夜跳空」的秩变换；C83 是**单日**跳空相对三价的乘积，本候选是**多日**累积 ⇒ 同机制族、不同统计量 |
| C131/C132/C134/C141/C92 | 日内实体/区间位置/开收比 | 全在**日内腿**（`day`）；本候选不含 `day` ⇒ 无直接关系（但经 §2 间接） |
| **H015（FIP-NT）** | `resid(delay(ts_sum(where(|returns|<median,returns,0),231),21), 12-1M PRET)` | **同窗口家族**（231 日、跳 21、路径分解 + 对 12-1M 总收益残差化）。差异：H015 取「小日总收益」，本候选取「隔夜腿」。H015 的 60 日 IS = **0.0028**（登记成绩单，非自算）⇒ 该窗口家族的最接近经验先例是近零 |
| H005 | 残差动量（`resid_ret` 231 日 / 自身 std） | 不同分子（CAPM 残差 vs 隔夜段）；同 231-21 窗口 |
| H001–H003、H011–H014、H016–H017 | 换手/基本面/内部人 | 与 open 无关，无近邻 |
| **线一（同轮）** | 隔夜 − 日内价差 | 由 §2：`S = 2O − T` ⇒ **互为线性组合**；审查须按同源处理 |
| 线三（同轮） | 日内腿条件化 | `T = O + I` ⇒ 同一张成 |

**判定**：与 C13 是**同统计量**、与 C03 是**同窗口的恒等分解**、与线一是**线性同源**；加强一（逐项对应）与加强三（新颖性数字）在 D2/D3 已经失败的条件下不必再跑。

### 3.8 判弃理由（汇总）

1. **D1 符号二难**：机制只给「段内可预测 + close-to-close 大部分对冲」，60 日总收益符号取决于未观测的「瞬时 vs 持续」构成；LPS 又证明同一条隔夜腿对不同特征反号、对 1 个月过去收益为负 ⇒ 符号要么继承总收益/动量轴、要么无解。
2. **D2 恒等分解**：`F = f(½T + ½S)`，两轴已占。
3. **D3 窗频二难**：保持锚点窗频 = C13；改窗 = 无锚。
4. **D4 窄边际**：即便机制成立，判定量是两条大额反号腿的差额（+0.45%/月 vs +3.47/−3.02），在 60 日重叠 IC 与 0.0211 门下的功率被结构性压缩。

---

## 4. 判弃候选 L2-B（同源版本，不独立计对子）：21 日隔夜累积

```
F = rank(delay(ts_sum(open / delay(close, 1) - 1, 21), 21))
```

- 用途：把形成窗改回锚点窗频（21 日、再跳 1 个月以避开短期反转）以示 D3 的另一端。
- 校验：`python3 tools/check_formula.py "rank(delay(ts_sum(open / delay(close, 1) - 1, 21), 21))"` → 4 算子，合格。
- 结果：**与 C13 同一统计量、仅时间平移 21 日**；时间平移不是新假设，且平移后的 21 日隔夜累积与 C13 在经验上高度相关（未跑数字，属审查加强三的工作）。
- 零期望：同为 0（干净）。
- 五维：窗频**通过**（21 日＝锚点 1 个月），但构造与 C13 只差一个 `delay` ⇒ 触「恒等/仿射即重复」的反面：**差一个平移的子样本窗口**。
- **判定**：不交（同源版本、非独立对子）。它与 L2-A 一起构成 D3 的二难：一端是 C13、另一端是无锚。

---

## 5. 未成形方向（写不出唯一符号/无字段/无锚，故不成对）

**U1｜隔夜累积 × 日内确认（"held gaps"：只累积日内没有回吐的隔夜跳空）**
- 机制想法：厚市（日内）是对薄市定价的检验；被连续竞价**保留**的跳空是信息，被**回吐**的跳空是需求压力。
- 卡点：**条件方向在两篇锚点相反**。LPS：机构在日内**逆着**动量特征交易（日内回吐＝再平衡/套利力量，回吐越多说明日内反向压力越大）；Akbas：日内回吐＝套利者**过度修正**，拉锯越强 ⇒ 未来收益**更高**。同一条件「日内回吐多」在两篇里分别指向「无持续」与「未来更高」。⇒ 条件化的符号不唯一。
- 第二个卡点：两篇都只有**月度**证据（Akbas 摘要、LPS 月度），没有「日频个股、同日确认」的同层证据。

**U2｜隔夜累积的持续性结构（steady vs lumpy：同样总幅度的隔夜收益，来自「很多小正跳空」还是「少数大跳空」）**
- 机制想法：稳定的小额隔夜买压＝慢变动客户群流；一次性大跳空＝闭市信息已一次性定价。
- 卡点：统计量族撞 **C161–C163（涨跌日占比/差）** 与 **C05（趋势一致性）**；且与 **H015（FIP）同族**，H015 的 60 日 IS 只有 0.0028（登记值）。无日频个股锚点：LPS 只有「隔夜段月度持续」陈述，Aboody 只有半条摘要。

**U3｜隔夜累积 × 零售关注/难估值（Berkman 的横截面条件）**
- 机制想法：开盘膨胀只在「高关注 + 难估值 + 高卖空约束」股上显著，故隔夜累积对该类股票应**反向**（负号）。
- 卡点：(i) 关键字段全无——13F 机构持股、卖空余额、交易成本、零售订单流、关注代理，本数据都没有；(ii) 用 `ivol20`/`mktcap` 替代会撞 C08/C41/C42/C15，且是 H006 的「门×信号」模板族（已淘汰）；(iii) Berkman 自己的结论是**段内反转、close-to-close 不显著**，不支持任何 60 日方向。

**U4｜隔夜风险溢价（隔夜 CAPM）**
- 机制想法：LPS 称「隔夜 CAPM 解释了隔夜平均收益的大部分截面差异」「约 60% 股权溢价在隔夜实现」⇒ 高隔夜 beta 应有更高预期收益。
- 卡点：需要**市场层隔夜收益**（市场开/收盘拆分），本数据 `mktret` 是 close-to-close 总收益，**无法构造隔夜 beta**；且 beta/IVOL 轴已被 C10/C08/C41/C42 占，第 7 轮已证「下行 beta 的 β 之外成分无信息」。

---

## 6. 落点表（逐条展开比对，含池内 H001–H017）

| 编号 | 是/否 | 关系 |
|---|---|---|
| C13 | **是** | 同统计量（隔夜累积），仅窗长/滞后不同；锚点窗频下逐字相同 |
| C14 | 否（间接） | `S_21 = C13 − C14`，本候选 = `f(½T+½S)` |
| C03 | **是（恒等分解）** | 同窗口 231-21；`T_231 = C03_log` |
| C18 / C19 / C01 | 否（同轴） | 总收益/反转轴；不同窗口；D1 说明短窗隔夜累积与 C01 同号 |
| C83 | 否（同族） | 单日跳空秩乘积 vs 多日累积 |
| C92 / C132 / C141 | 否 | 日内腿 1 日量 |
| C131 / C134 / C140 | 否 | 日内位置/实体 |
| H005 / H015 | 否（同窗） | 分子不同；H015 为最近经验先例（60 日 IS 0.0028，登记值） |
| H001–H003、H011–H014、H016、H017 | 否 | 字段不相交 |
| 线一 / 线三（同轮） | **是（线性同源）** | `S = 2O − T`、`T = O + I`；三条线线性构造同处 2 维张成 |

规模/流动性/价格水平退化核对：F 无 `mktcap`/`volume`/`close` 直接项；但隔夜收益在低价/高波动股上幅度更大（Berkman 自述小盘/高波动更强）⇒ 与 C08/C41/C42/C58 **经验相关风险**（未跑数字，不主张）。

---

## 7. 强弱排序与判弃汇总

| 序 | 形式 | 零期望 | 五维 | 符号 | 结论 |
|---|---|---|---|---|---|
| 1 | L2-A（231-21 隔夜累积） | 0（干净） | 窗频不可修→不过 | **二难（D1）** | 弃 |
| 2 | L2-B（21-21 隔夜累积） | 0（干净） | 窗频过、构造=C13 平移 | 不唯一（短窗端更负） | 弃（重复） |
| — | U1/U2/U3/U4 | — | — | 条件方向相反 / 无字段 / 无锚 | 未成形 |

**本线交 0 对。** 最接近可交的是 L2-A：它的零期望最干净、覆盖最好、锚点最全（两篇全文），但**符号二难**是机制层的、**窗频二难**是锚点层的，两者都不可修。

---

## 8. 不可修论证与重启条件（0 对留档三项）

**致命项与不可修论证**
1. **D1 符号（机制级）**：要让符号唯一，必须把「持续成分 vs 瞬时成分」的相对大小写进机制；但相对大小是**股票特征依赖**的（LPS：动量 → 净正；beta/IVOL/换手/应计/发行/低 ROE/高投资 → 净负；1 个月过去收益 → 隔夜端更负），不是时段分割机制给出的常数。若从锚点的 +0.45%/月继承正号，则该号来自总收益/动量轴而非客户群机制（机制与符号来源错配）。改构造只能改截面非线性，改不了这一点。
2. **D2 构造（代数级）**：`O_w = ½(T_w + S_w)` 是恒等式。任何「水平/单调变换」的隔夜腿构造都落在两轴张成内，两轴已占。唯一出路是非线性，而可用非线性各撞已占族或无字段（§5）。
3. **D3 锚点（窗频级）**：锚点证据只有 1 个月形成期。保持它 ⇒ C13；改它 ⇒ 无锚。构造内不可修。
4. **口径缺口（不可修、非致命）**：LPS 开盘＝前半小时 VWAP，Berkman＝报价中点，本数据是官方 `open`；稳健性只有口头声明，无表内数字。

**重启条件（须同时满足，缺一不可）**
1. **新字段（任一即可打破张成）**：市场层隔夜/日内收益拆分（可构造隔夜 beta → U4）；机构持股（13F）或卖空余额（可做 Berkman 条件的个股层版本 → U3）；零售订单流/关注代理；逐笔或开盘后 30 分钟 VWAP（消口径缺口）。
2. **新锚点**：给出「累计隔夜收益 → **60 日个股截面总收益**」的同层（个股、月度/季度、无条件非零显著）**全文**证据，并且能**解出符号来源**（区分瞬时开盘膨胀与持续漂移）。
3. **新协议（须在选题阶段定，不在生成时改）**：把判定量改为「**隔夜段收益**的截面 IC」或「段内 IC」。此时 §2 的恒等式不再构成问题（预测对象就是 `O` 本身），L2-A 的公式在算子集内可**精确实现**（4 算子，已校验）；这是本线唯一在现有字段下能让「隔夜持续性」这条机制有可判定对象的路径。**改判定层须同步改判定脚本、OOS 规则与去重基准（研究者定）。**
4. **构造可行性的补充论证（供重启时直接引用）**：若协议改为段内 IC，`rank(delay(ts_sum(open/delay(close,1)-1,W),L))` 对任意正整数 W/L 都可在算子集内精确求值（`ts_sum` 满窗、`delay` 无前视），所需历史 = W+L 日；IS 2010 起（数据自 2000）无暖机缺口，覆盖≈成分覆盖率。该论证只证明**可算**，不证明有信号。

**可行性判断是否改变**：**改变**。本轮之前，这条线的预期形态是「C13 换个窗口/加个条件」（第 2 轮线二只做到「识别出是仿射组合」这一步，未给出一般性论证）。本轮的增量结论是**一般性的**：隔夜腿的**任何水平构造**都是 `f(½·总收益 + ½·价差)`，且符号随特征/窗口翻转 ⇒ 在「60 日总收益 IC」这一判定层下，本线的可探索空间只剩「换判定对象（段内 IC）」或「换字段（隔夜 beta / 机构持股 / 零售流）」。此结论应回写共享记忆，供审查与后续任何「隔夜/日内分解」线直接引用，也用于**跨线去重**（线一与线二线性同源）。

---

## 9. 未闭合风险（随判弃一并记档）

- **R1｜LPS 未读段**：§4.3 起的持续性/跨期反转小节与 Table V–XI 本次未读；Table XI 四数来自笔记 8。若 Table XI 用的是「个股 Fama-MacBeth + 1 个月」口径，则本线五维表的窗频结论不变；若其中另含更长形成期，D3 须重核。
- **R2｜Akbas/Aboody 只有摘要**：两篇都不承重符号；韩国复制与 Akbas 的矛盾未裁决。
- **R3｜open 口径**：官方 `open` vs 前半小时 VWAP/报价中点；隔夜收益的噪声结构不同（官方开盘价可能含竞价不平衡的离散跳跃），可能放大或衰减 L2-A 的信号，本轮无法评估。
- **R4｜跨线同源**：线一/线二/线三的线性构造同处 2 维张成（§2）；若审查各自放行线性构造，须用 `factor_corr.py` 给出两两秩相关并说明机制区别，否则按同源处理。
- **R5｜本文件未跑任何 IS/诊断**：出口禁用，全部判定不依赖回测数字。本结论只读作「在现有字段、现锚点、60 日总收益 IC 判定层下不可写成对子」，**不得**读作「隔夜段客户群机制被证伪」。
