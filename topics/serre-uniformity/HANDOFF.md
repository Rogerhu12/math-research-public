# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：9e56c6d3e6cd80d98e2d095ad0011f96995f21b7。

## 近期已证明

- [**R2119-nearly-quadratic-compulsory-singular-multiplicity-at-every-small-three-part-level**](results/R2119-nearly-quadratic-compulsory-singular-multiplicity-at-every-small-three-part-level.md) 已证明。对两种实际配对，若剩余角指数 g≤exp(c log₃p·log₄p) 且去 6p 局部全为三次，则每个充分大惰性 p 上必须有 p^{2−o(1)} 个带主系列标号的复系统在同一模三约化中被实际素因子击中。只需指数 ≤exp(C log₂p·log₃p) 的主系列。这里 log_j 表示迭代对数。此结论对导子素因子没有预设 Frobenius 限制。

- [**R2119-a-sparse-level-exception-and-uniform-solvable-fibre-density-for-the-stacked-test**](results/R2119-a-sparse-level-exception-and-uniform-solvable-fibre-density-for-the-stacked-test.md) 已证明。K=Q(√−3) 的两种配对中，除至多 X exp(−c√(log X log log X)) 个 p≤X 外，实际去 6p 导子若全是三次素因子，必含一个扩大检验奇异素数。奇异集在二处分歧四型的任一可解 Frobenius 条件下密度均 ≪_A p^{−A}，九倍层另有密度 ≤p^{−2/3+o(1)} 的剩余类。结论包含整点和任意大导子。

- [**R2119-a-carmichael-bound-for-unbounded-conductors-by-stacking-principal-series**](results/R2119-a-carmichael-bound-for-unbounded-conductors-by-stacking-principal-series.md) 已证明。实际 K=Q(√−3) 的两种配对中，若去 6p 导子全是扩大的模三检验可逆的三次素数，则剩余角阶 d 满足 λ(d)≤(g·τ(p−1)log p)^C，其中 λ 为 Carmichael 函数，g=(p+1)/d。可有任意多个分解和惰性素数。证明用循环商的逐位子集同时隔离所有小稳定子，再将不同主系列排成同一个矩阵。无需 p+1 有大二幂。

- [**R2119-linear-rank-from-sampling-the-principal-series-exponent-on-two-angular-sets**](results/R2119-linear-rank-from-sampling-the-principal-series-exponent-on-two-angular-sets.md) 已证明。在特征三将若干主系列配对按指数和排成一个矩阵。若有一个孤立的非正规化子双陪集，两边角集合各容纳正比例短等差数列，则用与角密度倒数及角指数成正比的主系列抽样即可得线性秩。不要求角集合由小模数余类构成，且容许舍弃稀少的主系列指数。

- [**R2119-preserving-the-two-pairing-exclusions-through-nearly-linearly-many-cubic-primes-at-every-level**](results/R2119-preserving-the-two-pairing-exclusions-through-nearly-linearly-many-cubic-primes-at-every-level.md) 已证明。在全部惰性 p 上，对两种配对排除构造共同素数集，漏掉的密度小于 p 的任意负幂，九倍层另去掉 ±1。允许其中 φ(p−1)/(4 log²p) 个不同三次素因子，并可另加任意多个全可逆素因子，仍得 2^{v₂(p+1)}≪3^{2v₃(p+1)}4^{ω(p+1)}log⁷p。用初始配对子式的单项式指数分配损失，不要求各剩余系统可逆。

- [**R2119-an-all-level-concentration-bound-for-weighted-singular-principal-series**](results/R2119-an-all-level-concentration-bound-for-weighted-singular-principal-series.md) 已证明。对每个惰性 p 给各原始主系列内的剩余系统分配总量至多一的任意非负权。模三奇异系统的跨主系列总权超过 y 时，素数相对密度至多 exp(−c y log y/log p)，其中 log²p≤y≤p。可加任意可解域条件，九倍层的可约系统另去掉 ±1。证明合并惯性比的 Frobenius 轨道，轨道间由有限单群的独立性给出指数尾界。

- [**R2119-simultaneous-residual-inversion-at-almost-all-primes-outside-a-sparse-set-of-levels**](results/R2119-simultaneous-residual-inversion-at-almost-all-primes-outside-a-sparse-set-of-levels.md) 已证明。K=Q(√−3) 时，除至多 X^{o(1)} 个 p≤X 外，所有原始主系列、五种低层的模三可逆性在密度至少 1−2/(p−1)−O_A(p^{−A}) 的同一素数集上成立。二处分歧的四种低层连 2/(p−1) 也可去掉。允许任意多个分解或惰性三次素数，适用于整性判据及两种跨角配对。大像误差在任意给定可解 Frobenius 条件下仍一致。

- [**R2119-unbounded-products-in-the-hurwitz-pairing-including-the-wild-ternary-lattice**](results/R2119-unbounded-products-in-the-hurwitz-pairing-including-the-wild-ternary-lattice.md) 已证明。实际 K=Q(√−3) 时，二处未歧的二挠三次乘积和二处温三次的二挠符号乘积，均可带任意三处环导子深度；还可插入三处野分歧的三挠分划角。若去 6p 导子全为指定同一惯性类的三次素数，必要有 2^{v₂(p+1)}≪3^{2v₃(p+1)}4^{ω(p+1)}log⁷p。三处用两条特征线的整格保持配对非退化。

## 当前缺口和工作文件

必须控制同一原始点能否产生如此多的奇异系统。高三幂、非三次局部因子及变化 Cartan 域仍待处理。

用投影迹和完整的主系列族估计每个素数平均击中多少系统，处理每个 p 包括小剩余次数的特殊层。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地执行环境中断，暂以远程方式逐条提交，恢复后接回部分克隆。
