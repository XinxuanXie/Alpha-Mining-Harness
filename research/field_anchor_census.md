# 基本面方向：字段可构造 + 20 日锚点可得性普查

- 日期：2026-11-27
- 范围：第 6 轮准备；只普查，不生成假设、不辩论、不跑回测。
- 方法：每条候选机制同时过两关——① 字段可构造（只用现有 10 个 EDGAR 基本面字段 + 价格/成交量/市值/行业，按 SKILL.md 口径；不做代理对象替换）；② 20 日锚点可得（20 日个股截面全文锚点，或月度个股截面证据映射到 20 日；承重引用标全文/摘要与阅读范围）。
- 已排除重复：第 5 轮的价值 B/M、经营 ROA、资产增速三条线（含其规模/长期反转、COGS 代理、FF49→GICS、7 条未闭合缺口与 OOS 反向）不再作为候选。

## 结论先行

- **严格意义（无任何 caveat）两关全过：0 条。**
- **可带明确 caveat 推进：2 条。**
  1. **资产周转（revenue / total_assets）**：锚点最强（Novy-Marx §5，全文，月度个股 Fama-MacBeth + 组合），但 `revenue` 是季度字段，严格年度资产周转缺 TTM/年度聚合；金融业无法在公式内剔除。
  2. **现金持有（cash / total_assets）**：字段干净、月度个股 Fama-MacBeth 全文锚点存在，但强发表版锚点是 **excess cash**（需 normal-cash 模型），原始 cash/assets 的全文锚点是 2015 年博士论文（非同行评审，raw high−low 不显著，风险调整后显著）；证据质量弱于资产周转。
- **被挡下：杠杆/融资、净债务发行、营收增速、营业利润率、应计、R&D、股本发行、现金流、无形资本等**（详见下文）。
- **建议**：若研究者接受「TTM 年化代理 + 非金融/金融业诊断 caveat」，第 6 轮只开**资产周转**一条线（不要同时开 2–3 条）；若要求严格无代理的年度周转，则当前数据缺 TTM，严格答案为 0，应换家族或先补字段/评价协议。现金持有仅在研究者接受「博士论文 raw cash + 风险调整后显著」这一证据等级时再考虑；杠杆与营收增速不要在没有新全文锚点/字段前重启。

## 总表

| 排序 | 候选机制 | 构造（现有字段） | 字段关 | 锚点关 | 判定 |
|---|---|---|---|---|---|
| 1 | **资产周转** | `revenue / total_assets`；年化代理 `ts_mean(revenue,252)*4 / total_assets` | 条件过：季度 revenue，缺 TTM/年度聚合；金融业不可剔 | **强**：Novy-Marx §5/Table 12–13，全文，月度个股 FM + 组合；正号 | **条件通过（首选）** |
| 2 | **现金持有** | `cash / total_assets`；`excess cash` 需 normal-cash 模型（当前非干净） | 过：cash/TA 干净；excess cash 不干净 | **中弱**：Simutin 2010 摘要（excess cash，5%/年、6% 三因子）；Bian 2015 博士论文全文（raw cash，FF4 alpha 0.40%/月 t=3.00；raw high−low 0.15%/月不显著；§1.4.3 未读） | **条件通过（次选，证据弱）** |
| 3 | 杠杆 | `total_assets / book_equity - 1`（总负债/权益）；`lt_debt/book_equity` 仅长期债务 | 过：总负债/权益干净；`lt_debt` 仅长期 | **弱**：Bhandari 1988 摘要（月度个股，正号）；全文不可得；FF1992 称 leverage 被 size/B/M 吸收；Debt Refinancing 需短期杠杆，数据只有长期债务 | **被挡下（全文/字段）** |
| 4 | 净债务发行 | `delta(lt_debt,252) / total_assets` | 部分：仅长期债务；短期债务/到期结构缺失 | **不匹配**：Hirshleifer & Jiang 2010 全文是 UMO loadings/外部融资复合变量，不是直接净债务发行特征 | **被挡下（锚点对象）** |
| 5 | 营收增速 | `delta(log(revenue),252)` | 条件差：季度 revenue；252 日 as-of 可跨 3–5 季度，缺 TTM | **缺**：LSV 1994 是年度组合 sales growth；无美国月度个股全文锚点 | **被挡下（锚点/期限）** |
| 6 | 营业利润率 | `op_income / revenue` | 过：干净 | **不匹配/重叠**：Novy-Marx 的 gross margin 需 COGS；营业利润率是 SG&A/R&D 后的不同对象；与已淘汰的盈利线重叠 | **被挡下（COGS/重叠）** |
| 7 | 应计 | 需 CFO/营运资本（应收、存货、应付） | **缺字段** | 无 | **被挡下（字段）** |
| 8 | R&D 强度 | `rnd / revenue`、`rnd / total_assets` | 条件差：`rnd` 约 13% 季度是全年总数；缺 TTM | Chan et al. 2001 为年度组合、3 年 buy-and-hold；20 日属对象改变 | **被挡下（期限/数据）** |
| 9 | 股本发行/回购 | `delta(log(shares_out),252)` | 部分：`shares_out` 109 家含库存股口径 | 经典库 C64/C65/C66 已占（`mktcap/close` ≈ 隐含股本） | **被挡下（重复/数据）** |
| 10 | 现金流/自由现金流 | 需 CFO；`op_income - capex` 只是代理 | **缺字段** | 无直接 20 日个股全文锚点 | **被挡下（字段）** |
| 11 | 无形资本 | `rnd` 资本化（5 年累计，20% 折旧） | 条件差：`rnd` 全年总数/覆盖率 44% | Bian 2015 第二章（博士论文）；非同行评审 | **被挡下（数据/证据）** |
| 12 | 劳动杠杆/债务期限/股利/税收/治理 | 需员工数、短期债务、股利、税、治理数据 | **缺字段** | 不适用 | **被挡下（字段）** |

## 一、条件通过（按优先级）

### 1. 资产周转（asset turnover，sales-to-assets）

**经济量/机制（锚点原意）**：资产周转 = 每单位账面资产能产生多少销售，是资产“效率”维度；与毛利率（每美元销售留下多少）共同分解毛利率/资产（Du Pont）。Novy-Marx 的结论是：高资产周转与更高平均收益直接相关；高毛利更多对应“good growth”。资产周转不是毛利率/盈利能力的替代，而是同一分解中的另一维。

**构造（现有字段）**：
- 直接季度口径：`revenue / total_assets`。`revenue`、`total_assets` 都是季度字段，按 filed 日填充；这是**季度**资产周转，不是锚点的年度 REVT/AT。
- 年化代理：`ts_mean(revenue, 252) * 4 / total_assets`。`ts_mean` 在日频阶梯上取过去 252 日均值，近似四个季度的平均季度收入 ×4，得到年化收入；**不是精确 TTM**，但对象仍是“年化销售/资产”。
- **不要**用 `ts_sum(revenue,252)`：季度值在日频前向填充，`ts_sum` 会把同一季度值重复计约 63 次，制造伪年度流量。
- 截面处理：`rank` 或 `rank_sector`；`rank_sector` 会引入行业中性步，锚点不是行业中性（§5 未做行业中性；§6 才讨论行业调整），若用须标外推。

**锚点**：
- Novy-Marx (2010 NBER WP 15940；2013 JFE)，§5 “Margins or turnover?” + Table 12（Fama-MacBeth 回归）+ Table 13（组合排序）。
- 样本：美国非金融（SIC 一位 ≠ 6），1963-07 至 2009-12，月度；个股 Fama-MacBeth，控制 `log(BM)`、`log(ME)`、`r1;0`、`r12;2`；另做 NYSE 断点的五组组合。
- 关键结果（全文已读）：
  - Table 12：单独资产周转系数 0.10（t=2.28）；与毛利率/毛利盈利能力同时放入时，资产周转仍有正系数（0.13，t=2.96；具体 spec 见原文表）。
  - Table 13 Panel A：高−低资产周转组合月均 0.36%（t=2.66）；FF3 alpha 0.30%（t=2.18）；组合的毛利率随周转上升（高周转组 GPA 0.48 vs 低组 0.13），但 FF3 载荷变化不大。
  - 原文明确：资产周转与毛利率都预测收益，但被毛利盈利能力吸收；高周转更直接对应高收益，高毛利更对应“good growth”。
- 证据等级：**全文·已读 30,000/136,371（CORE 2693307，覆盖 §1–§4.1）+ NBER PDF §5/Table 12–13（全文 136,371 字符；§6–§8 未逐页读）**。
- 20 日匹配：月度个股 Fama-MacBeth/组合；20 个交易日 ≈ 1 个月，期限/层级/粒度同构。样本为美股全市场非金融 vs 标普 500 大盘，属覆盖/量级差异；原文自示大盘/流动股仍有关系（§4）。

**缺口/风险**：
1. **TTM/年度聚合缺口**：`revenue` 是季度字段；锚点是年度 REVT/AT。季度周转与年度周转可能因季节性/财年差异而排序不同；年化代理是测量近似，不是精确年度值。这是本候选唯一的硬字段缺口。
2. **金融业不可剔**：锚点剔 SIC 6；数据只有 GICS 分组，没有行业过滤算子/行业哑变量；银行/保险的 revenue/total_assets 与其他行业不可比。只能用 `rank_sector` 做行业内比较，但 GICS 约 11 个板块，粒度远粗于原文的非金融全市场；或保留全局 `rank` 并把金融业作为诊断。
3. **混淆**：资产周转与毛利盈利能力截面相关（原文 Spearman 0.67）、与规模/BM 相关；单独 rank IC 可能混入盈利/规模/价值。锚点的 FM 已控制 log(BM)/log(ME)/r1;0/r12;2；本项目的单因子若不做控制，辩论会首攻这一点。
4. **样本期/发表后衰减**：2010–2016 全在原文样本期后；note 22 的数据挖掘警告适用。
5. **季报时点/PEAD**：季度 filed 即期 vs 原文年度会计、滞后 6 个月；20 日 forward 可能与公告窗重叠；这是与第 5 轮相同的时点问题，需在合同里记档。

**判定**：**条件通过，排第 1**。若研究者接受「年化代理 + 金融业诊断」caveat，这是第 6 轮唯一值得开的强锚点线；若要求严格年度周转，当前数据缺 TTM，判 0 条（见结论）。

### 2. 现金持有（cash holdings，cash-to-assets）

**经济量/机制（锚点原意）**：现金/总资产不只是“安全/低收益”的直觉；在外部融资成本与预防性储蓄下，高现金持有可能反映更高的条件 beta/系统性风险，因而与更高预期收益正相关；关系是条件性的（在融资约束/小公司/低 R&D 资本中更强）。发表版更强的是 **excess cash**（超额现金），即扣除“正常现金”后的残差。

**构造（现有字段）**：
- 原始口径：`cash / total_assets`。`cash` 现金及等价物、`total_assets` 总资产，均为季度字段；比率干净，无 TTM 问题。
- 超额现金：需要 normal-cash 模型（Opler et al. 1999 一类：规模、现金流、投资机会、杠杆、股利等），当前数据缺 CFO/股利/市值账面等部分变量；用 `resid(cash/total_assets, log(total_assets) + ...)` 只能做线性近似，**不是干净的 excess cash**。若研究者接受“原始 cash/TA”，可不用 excess cash；但发表版锚点是 excess cash。

**锚点**：
- 发表版（强）：Simutin (2010) “Excess Cash and Stock Returns”，Financial Management 39(3)，DOI 10.1111/j.1755-053x.2010.01109.x。摘要：excess cash 与未来收益正相关；高−低 excess cash 组合 5%/年，三因子调整后 6%；高 excess cash 公司 beta 更高、市场下行时收益更低；未来投资更多但盈利未更强。**全文不可得，仅摘要**；构造对象是 excess cash，不是 raw cash/TA。
- 全文版（弱）：Bian, Chao (2015) “Two Essays on Asset Pricing”，UT Austin 博士论文，CORE 36773802，全文 179,051 字符。第一章：US public firms，月度组合排序 + Fama-MacBeth；raw cash-to-assets 高−低 0.15%/月（不显著），Carhart 四因子 alpha 0.40%/月（t=3.00）；FM 回归在控制已知预测变量后仍为正；关系条件性（小公司/低 R&D 资本/融资约束更强）。**全文·已读 30,000/179,051（覆盖摘要、Ch.1 引言、模型开头；§1.4.3/Table 1.5 未读）**；博士论文，非同行评审；raw spread 不显著，强结果是风险调整后。
- 20 日匹配：月度个股 FM/组合；20 日 ≈ 1 个月；层级/粒度同构。样本 US public firms vs 标普 500 大盘，属覆盖/量级差异；原文条件性包含小公司，标普 500 大盘可能更弱。

**缺口/风险**：
1. **发表版对象是 excess cash**：raw cash/TA 不是同一对象；构造 excess cash 需 normal-cash 模型/CFO/股利等，当前字段不全。若用 raw cash/TA，必须把「excess cash → raw cash」的代理降级写进合同，辩论首攻。
2. **证据质量**：raw cash 的全文锚点是博士论文，非同行评审；raw high−low 不显著；FM 系数/控制集在未读 §1.4.3；发表版仅摘要。
3. **金融业**：银行/保险的 cash/TA 与工商企业不可比；锚点未在已读段说明是否剔金融；数据无行业过滤。
4. **混淆**：cash/TA 与规模、盈利能力、投资机会、杠杆相关；excess cash 的控制集正是为剥离这些；raw cash 容易被这些特征重述。
5. **时点/衰减**：季度 filed 即期；2010–2016 在原文样本期后。

**判定**：**条件通过，排第 2，但证据弱于资产周转**。只有当研究者接受“raw cash/TA + 博士论文全文 + 风险调整后显著”这一证据等级，或愿意先补 normal-cash 模型字段时，才建议开线；否则不优先。

## 二、被挡下的机制与原因

### 3. 杠杆（leverage）

- **构造**：`total_assets / book_equity - 1` = 总负债/权益（总资产 = 负债 + 权益；`book_equity` 为股东权益）；这是干净的 Bhandari 式债务/权益。`lt_debt / book_equity` 是长期债务/权益，只覆盖长期债务；`lt_debt / total_assets` 是长期债务/资产。
- **锚点**：Bhandari (1988) “Debt/Equity Ratio and Expected Common Stock Returns: Empirical Evidence”，Journal of Finance；CORE 2995093，**仅摘要，全文不可得**。摘要：债务/权益与预期收益正相关，控制 beta/规模，含/不含 January 均成立；样本期/市场细节摘要未给，需全文核对。FF 1992 摘要称 leverage 被 size/B/M 吸收；Debt Refinancing and Equity Returns（JFE）发现短期杠杆有正溢价、长期杠杆没有，但数据只有 `lt_debt`（长期），无短期债务/流动负债拆分。
- **挡下原因**：全文锚点不可得（摘要级）；总负债/权益构造虽干净，但无法核对 Bhandari 的样本/控制/期限；若按短期/长期杠杆文献，数据缺短期债务字段。**不建议在没有全文或短期债务字段前开线。**
- **重启条件**：取得 Bhandari 全文并确认 20 日/月度个股截面 + 总债务/权益口径；或补短期债务/流动负债字段后改用 Debt Refinancing 的短期杠杆锚点。

### 4. 净债务发行（net debt issuance）

- **构造**：`delta(lt_debt,252) / total_assets`；`lt_debt` 仅长期债务，净发行还含短期债务、到期/再融资、汇率等；不是干净的“净债务发行”。
- **锚点**：Hirshleifer & Jiang (2010) “A Financing-Based Misvaluation Factor and the Cross Section of Expected Returns”，全文 145,329；US 1970–2008，月度；用外部股权/债务融资构造 UMO 因子，检验 **UMO loadings** 对个股/组合截面的预测，不是直接检验“净债务发行特征”。其外部融资变量是 Bradshaw, Richardson & Sloan (2006) 的复合变量，不是单一净债务发行。
- **挡下原因**：锚点对象不匹配（loadings/复合外部融资 vs 净债务发行特征）；字段只有长期债务。**不建议用 UMO 论文冒充净债务发行锚点。**

### 5. 营收增速（revenue growth）

- **构造**：`delta(log(revenue),252)`；`revenue` 季度，252 日 as-of 可能跨 3–5 个季度；缺 TTM/年度同比。
- **锚点**：LSV 1994 的销售增长是**年度组合**、价值/ contrarian 框架（低过去销售增长 → 高收益），不是月度个股“营收增长溢价”；CORE 全文·已读 30,531/110,987，但期限/层级不匹配。检索到的 Athens 销售增长论文是希腊市场、非 20 日个股截面；未找到美国月度个股全文锚点。
- **挡下原因**：锚点期限/层级不匹配 + 缺 TTM；不建议。

### 6. 营业利润率（operating margin）

- **构造**：`op_income / revenue`；干净（不需要 COGS）。
- **锚点**：Novy-Marx §5 的 gross margin 是 `(REVT − COGS)/REVT`，需要 COGS；营业利润率是扣除 SG&A/R&D 后的不同对象；原文没有把 `op_income/revenue` 作为独立预测变量。第 5 轮经营 ROA 已因毛利→经营利润代理对象改变被淘汰；营业利润率与盈利线重叠。
- **挡下原因**：COGS 缺件 + 与已淘汰盈利线重叠；不建议。

### 7. 应计（accruals）

- **构造**：标准应计需要 CFO 或营运资本（应收、存货、应付）；数据只有 `net_income`、`cash`、`total_assets` 等，`net_income − Δcash` 不是 CFO（Δcash 含融资/投资），不能干净构造。
- **挡下原因**：字段缺件（CFO/营运资本）；不建议。

### 8. R&D 强度

- **构造**：`rnd/revenue`、`rnd/total_assets`；`rnd` 覆盖率约 44%，约 13% 季度是全年总数，作季度流量慎用。
- **锚点**：Chan, Lakonishok & Sougiannis (2001) 全文 107,701，但年度组合形成、3 年 buy-and-hold；20 日属对象改变（第 5 轮 Step 0 已判）。
- **挡下原因**：期限/数据；不建议在 20 日协议下重启，除非研究者批准年频/季度持有协议。

### 9. 股本发行/回购

- **构造**：`delta(log(shares_out),252)`；`shares_out` 有 109 家含库存股口径。
- **锚点/重复**：经典库 C64/C65/C66 已用 `mktcap/close`（≈ 隐含股本）覆盖净增发/权益发行；`shares_out` 变化与 C64/C66 同族，缺独立增量。
- **挡下原因**：重复 + 数据口径；不建议。

### 10. 现金流/自由现金流

- **构造**：无 CFO；`op_income − capex` 是自由现金流代理，但不是 CFO（税、营运资本、利息未处理）；`cash` 是存量不是流量。
- **挡下原因**：字段缺件；不建议。

### 11. 无形资本

- **构造**：R&D 资本化（5 年累计、20% 折旧）等；`rnd` 全年总数/覆盖率 44%。
- **锚点**：Bian 2015 第二章（UT Austin 博士论文，全文 179,051，已读 30k）；非同行评审；与 R&D 数据问题叠加。
- **挡下原因**：数据/证据；不建议。

### 12. 其他

- **劳动杠杆**（JFE 2018）需员工数/劳动成本；**债务期限**需短期债务；**股利/ payout** 需股利字段；**税收**需税项；**治理**需治理评分。当前 10 字段均不覆盖。
- **价值/盈利/资产增速**：第 5 轮已定论，不在本轮普查重复。

## 三、字段缺口汇总（决定第 6 轮能否做）

| 缺口 | 影响的候选 | 说明 |
|---|---|---|
| **TTM/年度聚合** | 资产周转、营收增速 | `revenue` 是季度字段；日频前向填充使 `ts_sum` 重复计数；只能 `ts_mean(revenue,252)*4` 近似年化，或接受季度周转。 |
| **COGS** | 毛利率、毛利盈利能力 | 无 COGS，不能构造 `(REVT−COGS)/REVT` 或 gross profits/assets。 |
| **CFO/营运资本** | 应计、现金流 | 无经营现金流、应收、存货、应付；`net_income−Δcash` 不是 CFO。 |
| **总负债/短期债务拆分** | 杠杆、净债务发行、债务期限 | `total_assets−book_equity` 可得总负债，但只有 `lt_debt`（长期）；无短期债务/流动负债。 |
| **FF49/PIT 行业/金融过滤** | 全部 | 只有 GICS 约 11 板块的 `rank_sector`/`sector_mean`；无行业哑变量/过滤、无 point-in-time 细分行业。 |
| **股利/税收/治理/员工数** | payout、税收、治理、劳动杠杆 | 字段缺件。 |
| **filed 日/财年期** | 全部（信息年龄/PEAD） | 只有 filed 对齐后的日频值，无原始 filed 日/财年结束月；季度阶梯 + 20 日重叠。 |
| **年度/TTM 聚合算子** | 资产周转、营收增速、R&D | 算子集无按季度聚合的 TTM；`ts_sum` 在阶梯面板上不可用。 |

## 四、建议（只给普查结论，不生成假设）

1. **严格口径**：两关全过 0 条。若研究者要求“无代理的年度周转 + 非金融口径”，当前数据不满足，**建议换家族或先补字段/评价协议**（N18/N21 的结论仍成立）。
2. **可带 caveat 的唯一强线**：**资产周转**。建议第 6 轮只开这一条，预登记三件事：
   - 用 `ts_mean(revenue,252)*4 / total_assets` 还是 `revenue/total_assets`（季度）作为主构造；前者是年化代理，后者是季度周转，二者都需在辩论中对照；
   - 金融业不可剔：用全局 `rank` + 金融/非金融分解诊断，还是 `rank_sector`（GICS 粒度外推）；
   - 控制/诊断：规模、B/M、毛利盈利能力、滞后收益（锚点 FM 的控制集），否则正 IC 可能被这些特征重述。
3. **现金持有**：只有在研究者接受“raw cash/TA + 博士论文全文 + 风险调整后显著”的证据等级时才考虑；发表版锚点是 excess cash，需 normal-cash 模型，当前字段不全。不要把它当作与资产周转同等级的强线。
4. **杠杆/融资**：构造干净但全文锚点不可得（Bhandari 摘要；短期杠杆需短期债务字段）。在拿到 Bhandari 全文或补短期债务前，**不要开线**。
5. **营收增速/营业利润率/应计/R&D/股本发行/现金流/无形资本**：均因锚点期限/对象、COGS/TTM/CFO 字段或重复被挡下；不要硬凑。
6. **不要在同一轮同时开 2–3 条基本面线**：第 5 轮的教训是三条线在同一组字段缺件上撞墙；本轮若做，只做资产周转一条，把 TTM、金融业、控制集三个 caveat 写死在任务书与合同里。

## 五、证据登记（本普查新增/引用）

- Novy-Marx (2010 NBER WP 15940 / 2013 JFE)，§5 + Table 12–13：**全文·已读 30,000/136,371（CORE 2693307，§1–§4.1）+ NBER PDF §5/Table 12–13（全文 136,371；§6–§8 未逐页读）**。美国非金融 1963-07–2009-12，月度个股 FM + 组合；资产周转单独 0.10 [2.28]；高−低 0.36%/月 [2.66]，FF3 alpha 0.30% [2.18]；正号。
- Simutin (2010) “Excess Cash and Stock Returns”，Financial Management 39(3)，DOI 10.1111/j.1755-053x.2010.01109.x：**摘要**。excess cash 与未来收益正相关；5%/年、6% 三因子；excess cash 非 raw cash/TA。
- Bian (2015) “Two Essays on Asset Pricing”，UT Austin 博士论文，CORE 36773802：**全文·已读 30,000/179,051（摘要、Ch.1 引言、模型开头；§1.4.3/Table 1.5 未读）**。US public firms，月度组合 + FM；raw cash/TA 高−低 0.15%/月（不显著），FF4 alpha 0.40%/月（t=3.00）；条件性（小公司/低 R&D/融资约束）。
- Bhandari (1988) “Debt/Equity Ratio and Expected Common Stock Returns: Empirical Evidence”，JF，CORE 2995093：**摘要**。债务/权益与预期收益正相关，控制 beta/规模；全文不可得。
- Hirshleifer & Jiang (2010) “A Financing-Based Misvaluation Factor and the Cross Section of Expected Returns”，CORE 2910990：**全文·已读 30,000/145,329（摘要、§1–§2 开头）**。US 1970–2008，月度；UMO loadings/外部融资复合变量，不是直接净债务发行特征。
- LSV (1994) “Contrarian Investment, Extrapolation, and Risk”，CORE 2789543：**全文·已读 30,531/110,987（摘要、§I–§III）**。年度组合、sales growth；不承重 20 日营收增速。
- Chan, Lakonishok & Sougiannis (2001) “The Stock Market Valuation of Research and Development Expenditures”，CORE 2677188：**全文·已读 30,000/107,701（摘要、§1–§2.1）**。年度组合、3 年持有；20 日不匹配。
- 经典库 C64/C65/C66：股本发行/权益发行，已占 `mktcap/close` 模板；`shares_out` 变化同族。
- 负面证据：Linnainmaa & Roberts (2018) “The History of the Cross-Section of Stock Returns”，NBER w22894 / RFS 2018：**摘要/工作论文**。多数会计类异象（含投资）长期样本外衰减；资产周转/现金持有也须把“发表后衰减”写进失效条件。
