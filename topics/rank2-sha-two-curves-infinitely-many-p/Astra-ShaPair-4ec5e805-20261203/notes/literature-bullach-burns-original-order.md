# Bullach–Burns 2509.13894v2：原整群环与增广接口范围

核对时间：2026-12-03 08:50 UTC。只作全局适用性核对，不登记本题新增非消失结论。

## 原文与实际已读范围

Dominik Bullach–David Burns, *On Euler systems and Nekovář–Selmer complexes*, arXiv:2509.13894v2，2026-04-01，148 页。原文：
https://arxiv.org/abs/2509.13894
https://arxiv.org/html/2509.13894v2

已读 §10.2.2 的整段主结果与证明、§9.2 的 analytic-rank-zero 系数定义、Prop. 3.46(iii)、Prop. 8.20(i) 的原文。此次未核完全文所有前置证明；按照本题来源规则，不能因预印本自称 theorem 就直接导入未审的全链结论。

## 源文给出的接口

10.15 对 CM Weil restriction 的解析秩零情形给出原整系数上的 TNC；10.16(i) 将结论限制到解析秩零分量。此处保留的是原群环投影阶，不是字符值组成的最大整环。3.46(iii) 对导出的 Nekovář 局部结构给出 derived base change；8.20(i)(b) 保留 determinant basis。安全应用范围取 p>3，因证明调用的 10.5 明列此限制。没有 ordinary 假设。

## 与本题已登记 R2032 的对象对齐

来源为私库：
`topics/bsd-selmer-to-analytic-rank/results/R2032-all-prime-cyclotomic-norm-defect-and-rank-zero-higher-Fitting-certificate.md`，
提交 `51018e1aef9339ad3a08ab6c79f0cc9a56f03f58`。R2032 已登记原迹因子及其整表示、完整通常 Sha 模 X_h 和增广 Fitting 判据。

为检查 BB 的范围，可在论文中直接取 F=k=Q(i)、B=E_d（d=137 或 219），再令 K=kQ_{m+h}。这样无需借用一般 Weil restriction 的整自同态环识别。记 G=Gal(K/k)，H=Gal(K/kQ_m)，|H|=p^h，N_H=Σ_{g∈H}g，并令 e=1−p^(−h)N_H。R2032 的原阶为 R_h=Z_p[G]/(N_H)。

以下仅是两个已知对象的对接，不是新的非消失定理：

- 选 m 超过解析异常字符的最后一层后，e 所支持的字符均解析秩零，故 e≤e₀。不能因整个 E_d/K 含正秩平凡分量就排除 10.16(i)。
- 原阶识别为 e O_p[G]≅O_p⊗_{Z_p}R_h。R2032 的原 Tate 格以 (1−τ)Z_p[G]（τ 为 H 生成元）实现，与商 R_h 对应；这不是任意同源替换。
- σ↦1 的增广仍落在 O_p/p^h O_p。它不落在特征零的 O_p，因为 N_H 的增广是 p^h。这个模 p^h 的粘合信息不能由分别计算每个非平凡字符后自行恢复。

因此，“BB 只给最大整环，因此必然丢失本题增广”不是准确的排除理由。它具有保留原整粘合的正确类型。

## 尚未补上的部分

论文的 base change 保留的是其构造的 Nekovář 局部结构。将此接口用于本题，仍要明确写出该具体复形、S/Σ 的局部 Euler 因子、原迹因子格，以及通常 Kummer 局部条件之间的整比较，才能把输出称为 R2032 中同一个 X_h 的 Fitting reader。不能只用有理同构或“同源不影响有限性”代替这一整层比较。

即使以上比较全部完成，determinant line 的 basis 及其增广像非零，仍不等于
aug(Fitt^2_{R_h}(X_h))≠0。
前者是自由秩一行列式线的生成元；后者是从指定复形经指定阶数的上同调／小行列式读出的理想。该 reader 可以为零。解析秩零字符值非零也未给其模 p^h 增广的二阶小行列式非零。

因此，本轮修正的是可用接口的对象与系数范围；节点 (b) 仍精确为：为无穷多个 p，在原 R2032 的 X_h 上找到某个满足预算 h>u_h+e_h 的层 h，使实际 aug Fitt² 非零。没有新增满足预算的非零 witness。

## 索引校正

Sano 两份既有私库 scope 文件的 blob 映射已按实际 fetch_file 核实：

- `global-arithmetic-input-scope-continuation.md`：`8f08f8e2fd5b49a91d2e95778ca3ee2f5879a38d`（提交 `074c73936658197b0637bad9b996cb796756e387`）。
- `global-integral-theta-and-refined-heegner-scope.md`：`c89cee6eba333be2bb96719cd755684603f23be4`（提交 `862a0faa370a27b43d6b0daddddea274236cf99c`）。

两文件均位于私库 `topics/bsd-rank-two-sha-finite/Astra-Sha2-834295e7-20261202/notes/`。
