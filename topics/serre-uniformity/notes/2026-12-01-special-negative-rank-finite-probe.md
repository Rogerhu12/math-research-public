# 原 special 负 Abel 与真实负周期：三个新输入的完整有限回执

本次请求见 [原请求与全 r_M 周期秩证明](2026-12-01-special-negative-rank-probe-request.md)。实际公开 Actions [run 46725783977](https://github.com/Rogerhu12/math-research-public/actions/runs/46725783977)、job 142923237671 于 2026-12-01 19:26:48 UTC 成功完成。源为 `99257bc1727239e61889655b0bb81ce526009870`，仅 `p=47,59,83`，未扩扫或重跑既有问题。

| p | 原 special 维数 | 全负周期三行秩 | special 周期三行秩 | 非零最大子式数 | 全部子式 gcd | 原点阶 |
|---:|---:|---:|---:|---:|---|---:|
| 47 | 4 | 3 | 3 | 4 | 1 | 0 |
| 59 | 5 | 3 | 3 | 10 | 1 | 0 |
| 83 | 7 | 3 | 3 | 35 | 1 | 0 |

每个 p 的前两份非零子式已有实际 Bézout 合并证书给一，其余子式亦完整输出。保存的是原多项式、完整基、Q² 矩阵及三层像，不以 rank/gcd 摘要替代数据。

## 可以消费的结论

原完整负臂的三条真实常周期 $L_-,L_-Q^2,L_-Q^4$ 在这三个素数全线性独立。请求 §2 已用 R1233、R1268 的原完美配对以及 $(y_PR+pI)/pI\twoheadrightarrow\bar y_P\bar R$ 证明其秩不超过 $d_+$；不需要 $r_M=n$，也不假 $I/pI\to R/pR$ 单射。因此这三个素数的全部 $d_+\le2$ 支排除。special 版本亦给同样的 $d_{+,s}$ 下界。

Abel 三行最大子式的 gcd 为一给另一项实际几何证书：除共同 $y$ 后，全代数闭包内没有共同秩≤2的点。它仍按 R1780 的原活跃商/满秩假设消费，不能擅扩到不同 quotient。两个证书对全部素数没有作非零断言；一般 p、其余真实 whole/下一位仍开放。

## 原输出与身份

- [完整三行结果](../ci/results/r1780-special-negative-rank-20261201/results.json) 为 Actions 输出的原排序紧凑 JSON 数组，末尾不加换行，SHA256 与工作流对同一数组报告的值相同。
- [源与两个依赖身份](../ci/results/r1780-special-negative-rank-20261201/source.json)、[完成汇总](../ci/results/r1780-special-negative-rank-20261201/summary.json)、[完整原始 job 日志](../ci/results/r1780-special-negative-rank-20261201/job.log) 同时保存。
- root 读完三条全部数组、每个 Bézout 链、完整源/参数及成功日志；数学计算仅发生在公开工作流，本地未复算。

| 项目 | Actions 报告的 SHA256 |
|---|---|
| 脚本 | `e92942f5d5e2ce0f66484393424735911d138bdb616a5866b3905b8294b72cc1` |
| 参数 | `372817e95aa0521021ee890181b7255134421622ecd98b1fef2a9225ee278b09` |
| r1223 依赖 | `bbe1f1ebd43018eddf7175628990d812002c41c52c919078c7ac2e885d926ca0` |
| r1233 依赖 | `54f0ddfe59be5caf43a0bea243854486b6bc36c52e774f88da99af6975f213c2` |
| 完整结果数组 | `78d393cfa11b4410d3fe11228d86638943f652cc956d677beddd70c2546a7a4d` |

本有限问题 DONE，以后不重跑这三个原输入。数学完成标准仍是课题 README 的全体非 CM 统一界或完整无界反例族。
