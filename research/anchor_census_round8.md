# 第 8 轮锚点普查：新 EDGAR 字段、60 日协议

> **记录状态说明（Supervisor，2026-12-06）。** 本轮开工按任务书要求读 `research/anchor_census_round8.md`，但仓库内该文件不存在（`research/` 下仅有 `anchor_census.md`、`field_anchor_census.md`）。本文件据研究者第 8 轮任务书中的普查结论重建，只转写任务书明确给出的内容；任务书未给出的细节标注为「原文未随任务书提供」，不臆补文献结论。研究者若持有原始普查，应以原始文件为准并覆盖本文件。

## §一 毛利盈利能力（本轮唯一开线）

- **锚点文献**：Novy-Marx, Robert (2013). "The Other Side of Value: The Gross Profitability Premium." *Journal of Financial Economics* 108(1), 1–28. DOI: 10.1016/j.jfineco.2013.01.003。
  - 全文：https://oldschoolvalue-files.s3.amazonaws.com/pdf/Novy-Marx_Gross-Profitability-Anomaly_JFE_2013.pdf
  - 同源前身：Novy-Marx (2010) NBER WP 15940（`literature_notes.md` 17 号为该 WP 全文·已读 30,000/134,482 字符）。
- **定义**：毛利盈利能力 =（营业收入 − 销售成本）/ 总资产（gross profits / total assets）。
- **关键结果**：最高毛利组 − 最低毛利组平均超额收益 0.31%/月（t=2.49，价值加权）；毛利盈利能力预测截面收益的能力与 B/M 大致相当。
- **样本**：NYSE 股票，1963-07 至 2010-12，月度；个股 Fama-MacBeth + 价值加权组合。
- **本轮地位**：唯一开线（单线）。应计（Sloan 1996）为备份，不并行；杠杆、营运资本/流动比率不开。

## §二 应计（Sloan 1996，备份线，本轮不开）

- 任务书：应计（Sloan 1996）是备份线；只有毛利线在生成或辩论阶段被挡下，才考虑开应计线，不并行。
- 本轮字段已含 `cfo`、`current_assets`、`current_liabilities`，但按任务书本轮不开。
- 具体锚点五维、样本期与 caveat：原文未随任务书提供。

## §三 杠杆（本轮不开）

- 任务书：杠杆不开。
- 字段含 `lt_debt`、`st_debt`，但按任务书本轮不开。
- 具体排除理由与锚点可得性：原文未随任务书提供（历史背景见 `field_anchor_census.md`：Bhandari 全文不可得；短期杠杆长期受字段限制）。

## §四 营运资本 / 流动比率（本轮不开）

- 任务书：营运资本/流动比率不开。
- 字段含 `current_assets`、`current_liabilities`，但按任务书本轮不开。
- 具体排除理由与锚点可得性：原文未随任务书提供。

## 本轮开工约束（转自任务书）

- 持有期改为 60 日（季度）；SKILL.md 中「20 日」表述本轮一律读作「60 日」，含判定期硬前置与判定参考线。
- **先重算零分布、再评判**：用 `run_null.py` 按 60 日重算零分布，在新零分布同一分位（旧 20 日线 0.02 位于 97.9% 分位）重定线；新线记入共享记忆与状态文件，再跑本轮 IS。
- **锚点标准**：锚点须支持季度期限（信号慢变量、溢价数月累积），**不要求 60 日截面 IC 证据**（该层证据对基本面因子不存在）。普查已按此标准筛过，不用旧的 20 日硬前置挡普查通过的线。
