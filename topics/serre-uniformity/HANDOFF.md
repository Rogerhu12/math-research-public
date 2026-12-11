# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：6cc71688f5d0b49e1f74b1a57a1e03309d029b87。

## 近期已证明

- [**R2119-a-power-saving-for-the-number-of-exceptional-primes-in-the-seven-pell-neighbourhoods**](results/R2119-a-power-saving-for-the-number-of-exceptional-primes-in-the-seven-pell-neighbourhoods.md) 已证明。七个 Pell 分支合计 p≤X 的实际 (J,p) 对数 ≪X^{15/16} log⁴X，曲线也允许变化。利用有公共余因子的素周期与真实旋转符号的局部超奇异条件，先将区间内指数数目降到 M^{5/8} log²M，再以共同二次域上的图像同源控制同一指数的素数重数。

- [**R2119-arbitrary-selmer-heights-for-every-exceptional-pair-via-the-different-of-a-single-cyclic-path**](results/R2119-arbitrary-selmer-heights-for-every-exceptional-pair-via-the-different-of-a-single-cyclic-path.md) 已证明。对所有充分大的实际异常对，沿一条循环路径计算不同理想，使同一剩余 Selmer 子空间在 j≥8m+2l+6 时提升至任意 p^{l+1}。若原射影域均无 p 位分裂的无限不分歧 pro-p 塔，则秩与高阶 Sha 重数之和至少为 (p−3)[K_m:K₁]−O_t(p^{2m−2})。

- [**R2119-the-same-residual-classes-lift-to-arbitrarily-high-selmer-levels-after-restriction**](results/R2119-the-same-residual-classes-lift-to-arbitrarily-high-selmer-levels-after-restriction.md) 已证明。在好约化至二次扭曲情形，原塔同一个剩余 Selmer 子空间限制到 j≥2m+2l+6 后能对任意 l 提升到 p^{l+1}。其加性部分维数 ≥(p−3)[K_m:K₁]−h₀(m)−O_t(p^{2m−2})，h₀ 为 p 位分裂类秩。证明以局部范数和有限模 Cassels–Tate 配对投影合并各高度。

- [**R2119-a-polynomial-upper-bound-for-all-seven-original-pell-neighbourhoods-by-mixed-siegel-units**](results/R2119-a-polynomial-upper-bound-for-all-seven-original-pell-neighbourhoods-by-mixed-siegel-units.md) 已证明。在七行 Pell 邻域用实际三、四挠标记和 p 层的混合 Siegel 单位，取得实二次调节子与 Pell 单位的非零二对数式。全部七行均得 1+|n|≍1+H≪p R_{cp} log p≪p^{3/2} log²p，有效且 c 有界。

- [**R2119-the-fourth-power-of-the-fundamental-binary-unit-is-excluded-on-both-aligned-integral-families**](results/R2119-the-fourth-power-of-the-fundamental-binary-unit-is-excluded-on-both-aligned-integral-families.md) 已证明。在复三次二挠域仅有一个二进位的整点支，固定 J−1728 平方类或固定 J 立方类各自已使基本单位四次幂情况有限。两个对齐族均排除该指数。

- [**R2119-the-complete-linear-image-at-every-fixed-finite-set-of-auxiliary-towers-on-the-integral-three-and-four-marking**](results/R2119-the-complete-linear-image-at-every-fixed-finite-set-of-auxiliary-towers-on-the-integral-three-and-four-marking.md) 已证明。整立方 J 且模四保持非分裂 Cartan 时，任一固定有限组辅助素数的完整线性塔联合像除有限个 j 外达到允许的全像，唯一可能的额外关系是二挠符号与三挠旋转符号之积等于行列式的固定二次特征。对全部二次扭曲同时成立。

- [**R2119-every-projective-hyperplane-on-all-three-fibers-and-every-projective-line-at-zero**](results/R2119-every-projective-hyperplane-on-all-three-fibers-and-every-projective-line-at-zero.md) 已证明。双零分支三纤维中任意一个射影超平面的总权重均 ≪H/p，无须线性关系的系数有短提升。零纤维中任意一条射影直线的总权重 ≪ H/min(p²,(p³H/log p)^{3/7}/p)，尤其 ≪H/p^{9/7}。

- [**R2119-nondivisible-classes-modulo-the-sum-from-all-subfields-of-index-divisible-by-the-exceptional-prime**](results/R2119-nondivisible-classes-modulo-the-sum-from-all-subfields-of-index-divisible-by-the-exceptional-prime.md) 已证明。在好约化至二次扭曲的单接收下极限中，同时模去所有指数被 p 整除的子域的固定类之和，仍保留至少 ((1−p⁻²)/6−4/p−o(1))[K_m:K₁] 维。所有单路径域的损失改为 (p+1)(3p−1)/(4p³) 加 4/p+o(1)。

## 当前缺口和工作文件

零密度仍未排除单独出现的任大异常素数，也没有处理无界的域差异。

把指数筛改到变化的 Pell 域，研究实际旋转域的差异能增长到什么程度。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
