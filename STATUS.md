# 现状

更新日期：2026-12-06

## 主线

种群进化系统已搭建并跑了两轮。样本内最优 IC 从经典库 0.0313 升至第 1 轮 0.0403、第 2 轮 0.0422；样本外（2017–2019）第 2 轮 30 条全部算完，样本内最强的几条全部反转，无一条同时通过样本外双线（IC ≥ 0.02 且 ICIR ≥ 0.2）。

## 已完成

- 经典库 158 条全部完成样本内回测，7 条双过线；因子池 pool.json 已建成。
- 种群进化系统：初始种群 50 条、编排器 loop.py、材料包组装、账本 ledger.jsonl；第 1 轮入池 6 条，第 2 轮入池 17 条。
- 第 2 轮 30 条样本外回测全部完成，汇总见实验区 round2_oos_summary.csv。
- README、SKILL、架构图已按新系统改写；14 种修改方法详细版已补入 SKILL.md 与材料包组装脚本。
- 因子挖掘经验文档 docs/factor-mining-experience.md（11 条）。

## 未定事项

- 复杂度上限：现行 24 为建议值，调低数值未定。
- 滚动范围：滚动验证到 2019 还是 2026，未定。
- 是否跑第 3 轮、是否实施回测并行改造，未定。
- opencode 尚未真正接进来跑过；holdout（2020–2026）仍封存。
- 三个待梳理的问题（2026-12-06 提出，分开处理）：①系统设计——种群只看公式和分数，缺语义解释层；② agent 设计——角色扁、决策无依据、无检查；③前端展示——结果散落在文件里，无法直观查看系统状态。

## 文件位置

- 本目录为仓库工作副本（2026-12-06 自 GitHub 恢复，见下）。数据 data/ 为指向 ~/workspace/professor-data/processed/ 的符号链接。
- 运行实验区：~/workspace/classic-screen-20261128/（population.json、ledger.jsonl、loop.py 及各轮次脚本与结果；已完成轮次的中间文件、日志与备份收于 archive/）。
- 仓库：github.com/sun97956/Alpha-Mining-Harness，分支 main。

## 恢复说明

2026-12-06 删除全部目标与跟进记录时，本地工作副本目录（原 goals/agentic-factor-mining-with-rd-agent/files/）一并被移除。已从 GitHub 恢复全部 53 个已推送文件至本目录，并与实验区逐项核对一致。未推送文件无法恢复，唯一确认丢失的是经典库可算性审计明细（hidden_files/classic-computability-audit-20261128.csv）；其核心结论（98 条原样可算、62 条差转写可算、40 条放弃）与逐条分数仍保留在实验区 summary_is_all.csv 中。
