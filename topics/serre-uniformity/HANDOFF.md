# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：499f194118cee2595861635208288d111f54a6e4。

## 近期已证明

- [**R2119-prime-norm-in-any-unit-direction-anticommuting-with-frobenius**](results/R2119-prime-norm-in-any-unit-direction-anticommuting-with-frobenius.md) 已证明。对每条 F_p 上超奇异曲线，反交换 Frobenius 自同态格在任意指定的 p 进单位方向及任意精度内都有无穷多素数范数 q≡3 mod4，且 p 惰性于 Q(√−q)。可在模二同时指定 Frobenius 非标量时自同态为标量、标量时自同态非标量。

- [**R2119-odd-class-cm-traces-at-arbitrary-discriminant-in-the-frobenius-quotient**](results/R2119-odd-class-cm-traces-at-arbitrary-discriminant-in-the-frobenius-quotient.md) 已证明。固定 p 时任何奇类数惰性域的有理 CM 迹在模二 Frobenius 商中恰化为一个有理超奇异顶点，无判别式大小限制。p≡1 mod4 时每个这样的域同时非消失的解析秩一形式至少 h(−4p)/4−2 个，p≡3 mod4 且顶点非 1728 时亦有逐特征的二面体下界。

- [**R2119-the-exact-dihedral-characters-detected-by-the-gaussian-cm-orbit**](results/R2119-the-exact-dihedral-characters-detected-by-the-gaussian-cm-orbit.md) 已证明。p≡3 mod8 时有理高斯 CM 迹在每个来自导子二类群核上非平凡的二面体剩余系统上均有解析秩一提升，共 h(−p) 个；p≡7 mod8 时由二上素理想类的阶给出 (1−O(1/log p))·2^{v₂(p+1)−2}h(−p)/2 个相异提升。

- [**R2119-dihedral-residual-support-on-the-rational-supersingular-locus**](results/R2119-dihedral-residual-support-on-the-rational-supersingular-locus.md) 已证明。在模二超奇异模中除去 Frobenius 范数，直接读出每个有理约化点的虚二次类群特征。p≡1 mod4 时原单点轨道至少有 h(−4p)/4−2 个本征形式，p≡3 mod4 且 x≠1728 时至少 2^{v₂(p+1)−2}h(−p)/3 个指定二幂型。由 287496 的二同源把固定 Q(i) 的二部非消失也补上。

- [**R2119-negative-rational-p-torsion-when-r-is-not-one-modulo-p-squared**](results/R2119-negative-rational-p-torsion-when-r-is-not-one-modulo-p-squared.md) 已证明。单线负号有理 p 挠在 r 非 1 模 p² 时全部为 Z 的 p 部，故该范围内单线有理挠在 6 外两号均已完全确定。用分支范数构造和为零的环面函数代表，经满射影基上的模 p 表示与权过滤迫使额外挠要求 p²∣r−1。

- [**R2119-every-deep-single-line-over-the-solvable-two-and-three-towers**](results/R2119-every-deep-single-line-over-the-solvable-two-and-three-towers.md) 已证明。对任一固定辅助素数 r（含 2、3），所有实际非 CM 点、每条深层单线域，单个中心化靶点的整 Hecke 作用已忠实于原 Jacobian，且相对上层迹为零。每步秩增 ≥g(X)，无需辅助满像；2、3 的正规闭包均可解。

- [**R2119-the-entire-lie-algebra-from-one-primitive-division-layer**](results/R2119-the-entire-lie-algebra-from-one-primitive-division-layer.md) 已证明。任意实际非 CM 点、任意奇辅助素数 r≠p，只要 r^{k−1}>2p(p−1)，同父靶点差的 p 进对数已张成原 Jacobian 的整个 Lie 空间，无需满像或先作 Hecke 平移。由扩大 Legendre 超奇异圆盘和积分零点计数推出，故实际层包含全部特征零系统。

- [**R2119-one-cm-generator-for-a-large-rank-one-quotient-at-every-prime**](results/R2119-one-cm-generator-for-a-large-rank-one-quotient-at-every-prime.md) 已证明。每个充分大 p 上由一个 CM 迹生成的原有理商，秩等于维数；每种允许的素数幂惯性阶 d 贡献至少 ≫_ε [Q(ζ_d+ζ_d⁻¹):Q] p^{1/2−1/(8√e)−ε} 维，p≡3 mod4 时指数 1/2。任意实际有理点在该商的投影由同一 CM 迹乘唯一的系数域元给出。

## 当前缺口和工作文件

格中的同余还需转化为指定良好提升上的 CM 作用到任意精度，且要证明定义在 Q_p 上的提升唯一。

由 [−p] 的 Lubin–Tate 结构选取方向，经 Serre–Tate 与同源固定点把素数范数逼近变成 CM 模不变量逼近。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
