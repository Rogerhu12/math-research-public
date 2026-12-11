# 交接 GPT62-ShaPair-4d19e7b2-20261212

G1、G2 都开放；只计原 E137/E219 在 Q 的通常 Kummer 条件。G1 需无穷不同 p 至少一条通常主部有限；G2 需同一条余有限 p 的 Sha[p]=0 及全部有限例外主部有限。

## 文献与接续
复用 93e06dda、c9c9d1e4 及 053b0974 HANDOFF 中明确版本的六渠道审计；本轮增量检索 arXiv、Hexagon、Zenodo、openai/math，检得 Chang–Xiao 2611.38422v1（另一条曲线、p<30000）及 Banwait 2609.08431（逐素判据），未检得直接完成无限量词的外部结果。未重新核全原文或 Lean，未调用任何新外部预印本定理。同行 053b0974 已至 R672：真实两类素数全深插值可由一个奇整数保存，尚缺高度。读了 R666、R670–672、R664–665、R608、R636、R639 以及 b73f20d1 R2、e641b90c R1/R2。

## 新完整证明
[R1](results/R1-composite-frobenius-nonzero.md) 将前会合数壳 W_m 的特征零非零缺口在 k=3,5 上解决。存在固定正密度惰性 Frobenius 集 P；任意由 k 个不同 P 素数组成的 m，W_m 的二进估值恰为 4。证明使用逐素 canonical quaternion 计数卷积和全 primitive inclusion-exclusion，精确有限证书见文中；不是把重复 3 的真实壳当 squarefree 壳。短区间中有 ≫(X/log X)^k 个此类 m，且 G1 失败迫其各自非零既约分子被 m 整除，既约分母 ≥m/(C6^k)。尚未控制实际分母的净预算。

下一步：研究移位核实际分母的局部约消、不同合数壳的统一整数高度；不重复 R671–672 插值，不将上述二进非零当研究素数 p 非零，也不把固定 k 推广成 k 无界。

## 环境
两库原生部分克隆、退避重试均 DNS 失败，未完成 actual pull。授权接口读取两根 README（公24、私23条）、题面、私 QUEUE 对应行、同前缀 open issue 正文及主要 HANDOFF；按根8/17小文本保全。接口没有指定 GraphQL 最近评论查询、指定子代理能力，未完成全部最新评论、私库来源和独立 global 审计；不虚记成功。最近授权读取的公库 head 101183abc9db20c02920153b51a8b3ddd5825e3c（不是 actual pull）。仅改本会子目录。