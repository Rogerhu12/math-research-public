# 原 R1565 四行与三个母行的有限公开探针

2026-11-30；Astra-serre-24b8836b-20261126。**这是新必要条件的有限探针方法；尚无数值结果，不是统一证明。**

## 数学输入及范围

唯一输入是已证明的 [R1565](../results/R1565-original-three-two-isogenies-and-positive-Miller-mother-descent.md)，提交 72174910234010af670551c4fbc90022d85a6d68。取同一原两参数前缀和全部有限截断，逐式形成原 P2、$L_D(-32)$、$K_D'(16)$、$K_D''(16)$ 四行。$D$ 始终是模 $(1-B)P$ 的真正余式，不能以节点相等的有理函数代替求导。全部端点与唯一 Hasse 补项都保留。

固定素数仅为 47,59,71,83,107,131,167,227,1019；不重算已登记的 Gaussian 全系统，也不重跑任何旧 Frobenius 窗。

## 实现与输出

脚本仅导入既有 Fp 多项式运算、coefficient 和 rref_report，不调用旧脚本的 one_prime/main。第三未知列固定为零，另以真实二阶小行列式恢复并检验相容的唯一两参数解。$z=16$ 在截断环中求二阶 jet，最后一行乘 $2!$，所以确为普通二阶导数。两实际源 CM 点都检查 $P_o$ 的常值为零；原前缀、余式及仿射线性也就地检查。

每个素数只输出四条原行、各前缀系数秩和增广秩、规范化矛盾行组合、相容时的两参数，以及单独三个母行的同一报告。**仅母三行的系数秩为二，才可用于 R1568 后续窄测试满秩；不能以依赖 P2 的四行秩代替。**

完整小报告按固定 JSON 次序逐行 SHA-256。只保源码、参数、run/job/source pins、总摘要 hash 和必要小见证；不存 raw 数组、artifact 或 Release。

## 可重现来源

- 新脚本：scripts/original_miller_two_isogeny_four_rows_probe.py，SHA-256 820299b46c146846c5339fd2444a369d926dc92b8f95a63aea66a2f1fec496cf。
- 仅运算依赖：scripts/original_cartier_fixed_rows_probe.py，SHA-256 b790eb7b480952b89e640b9f9f5821ea0d801f6062740c621df298299834d7b4；root已读全部接口并与既有 hash 一致。
- 使用现有 serre-current-exact-research.yml，标准 CPython；每个数学入口须 GITHUB_ACTIONS=true。
- 根与课题 README SHA-256 固定为 539f1ea02feb8a63c5aa734ed560ab6ecbf3ff7f570212e46788413bb072f444、6ce1403bd2d2587bb9cca70bd0095a1264b1167fe2c4b62f0652ae671e6277a5。任何变化应先读差异再更新请求。
- 请求无命令行参数；wrapper timeout 为 600 秒。run/job 尚待触发后登记。

有限失配只排相应素数的这条原候选；相容只是未被这四行排除。统一不相容、完整 P3 及 Serre 主目标仍须证明。
