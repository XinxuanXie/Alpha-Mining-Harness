# 现状

更新日期：2026-12-06

## 主线

种群进化系统：RD 循环骨架（想假设 → 写公式 → 回测 → 看结果再想），加一层因子解释（原始种群 50 条全部含经济意义），主 agent、子 agent、审核 agent 三角色分工；基础框架为 opencode。

## 已完成

- 经典库 158 条附成绩单，因子池 pool.json 已建成；初始种群 50 条，全部含经济意义。
- 种群进化系统：编排器 loop.py、材料包组装、账本记账（ledger.jsonl 每轮写回）。
- README、SKILL、架构图已按新架构改写；14 种修改方法详细版已补入 SKILL.md 与材料包组装脚本。
- 因子挖掘经验文档 docs/factor-mining-experience.md（11 条）。
- 材料包：种群表含经济意义列，复杂度上限 12；种群为原始 50 条。

## 未定事项

- 筛选规则：暂时不管，未定。
- 滚动范围：滚动验证到 2019 还是 2026，未定。
- 是否跑下一轮、是否实施回测并行改造，未定。
- opencode 尚未真正接进来跑过；holdout（2020–2026）仍封存。
- 前端展示：结果散落在文件里，无法直观查看系统状态，尚未开始。

## 文件位置

- 本目录为仓库工作副本。数据 data/ 为指向 ~/workspace/professor-data/processed/ 的符号链接。
- 运行实验区：~/workspace/classic-screen-20261128/（population.json、loop.py 及各轮次脚本与结果）。
- 仓库：github.com/sun97956/Alpha-Mining-Harness，分支 main。
