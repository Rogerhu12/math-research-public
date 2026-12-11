# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：d453520866032d09e2fc5b8ef34eb6db1ee01ffb。

## 近期已证明

- [**R2119-a-polynomial-upper-bound-for-all-seven-original-pell-neighbourhoods-by-mixed-siegel-units**](results/R2119-a-polynomial-upper-bound-for-all-seven-original-pell-neighbourhoods-by-mixed-siegel-units.md) 已证明。在七行 Pell 邻域用实际三、四挠标记和 p 层的混合 Siegel 单位，取得实二次调节子与 Pell 单位的非零二对数式。全部七行均得 1+|n|≍1+H≪p R_{cp} log p≪p^{3/2} log²p，有效且 c 有界。

- [**R2119-the-fourth-power-of-the-fundamental-binary-unit-is-excluded-on-both-aligned-integral-families**](results/R2119-the-fourth-power-of-the-fundamental-binary-unit-is-excluded-on-both-aligned-integral-families.md) 已证明。在复三次二挠域仅有一个二进位的整点支，固定 J−1728 平方类或固定 J 立方类各自已使基本单位四次幂情况有限。两个对齐族均排除该指数。

- [**R2119-the-complete-linear-image-at-every-fixed-finite-set-of-auxiliary-towers-on-the-integral-three-and-four-marking**](results/R2119-the-complete-linear-image-at-every-fixed-finite-set-of-auxiliary-towers-on-the-integral-three-and-four-marking.md) 已证明。整立方 J 且模四保持非分裂 Cartan 时，任一固定有限组辅助素数的完整线性塔联合像除有限个 j 外达到允许的全像，唯一可能的额外关系是二挠符号与三挠旋转符号之积等于行列式的固定二次特征。对全部二次扭曲同时成立。

- [**R2119-every-projective-hyperplane-on-all-three-fibers-and-every-projective-line-at-zero**](results/R2119-every-projective-hyperplane-on-all-three-fibers-and-every-projective-line-at-zero.md) 已证明。双零分支三纤维中任意一个射影超平面的总权重均 ≪H/p，无须线性关系的系数有短提升。零纤维中任意一条射影直线的总权重 ≪ H/min(p²,(p³H/log p)^{3/7}/p)，尤其 ≪H/p^{9/7}。

- [**R2119-nondivisible-classes-modulo-the-sum-from-all-subfields-of-index-divisible-by-the-exceptional-prime**](results/R2119-nondivisible-classes-modulo-the-sum-from-all-subfields-of-index-divisible-by-the-exceptional-prime.md) 已证明。在好约化至二次扭曲的单接收下极限中，同时模去所有指数被 p 整除的子域的固定类之和，仍保留至少 ((1−p⁻²)/6−4/p−o(1))[K_m:K₁] 维。所有单路径域的损失改为 (p+1)(3p−1)/(4p³) 加 4/p+o(1)。

- [**R2119-a-positive-lower-limit-for-a-single-receiver-in-the-good-supersingular-case**](results/R2119-a-positive-lower-limit-for-a-single-receiver-in-the-good-supersingular-case.md) 已证明。在 p 处二次扭曲可得好约化时，对全部可用接收素数中相对自然密度一的固定 t，原塔不可除 Sha 维数除以域次数的下极限至少 (1−4/p)/(2(p+1))。以固定整体配对和两个局部 Laurent 级数项分开绝对障碍。

- [**R2119-seven-residue-classes-from-the-primes-where-the-three-quadratic-ramification-sets-differ**](results/R2119-seven-residue-classes-from-the-primes-where-the-three-quadratic-ramification-sets-differ.md) 已证明。整立方 J 与模四非分裂正规化子条件下，若 2、3 外三个二次域分歧指标不全相同的素数之积 ≤100000，则该积只可能为 1 或 11，且至少两域相等。273416 组筛余七行 Pell 同余与对应 p 惰性条件。

- [**R2119-the-actual-cubic-unit-class-and-the-exact-two-part-of-the-reduction-order-at-its-detecting-primes**](results/R2119-the-actual-cubic-unit-class-and-the-exact-two-part-of-the-reduction-order-at-its-detecting-primes.md) 已证明。在整 B2 的奇 c 线上，原二挠三次域中 u=c+∛(1−c³) 的平方根给非平凡普通二次类域。全部 cD 与两条 −27 接触素位分裂，小分裂素上由约化自同态环导子的二部给出探测充要条件。

## 当前缺口和工作文件

还需要把随 p 增长的 Pell 指数范围压到绝对有界，或另外排除这些实际参数。

研究两个调节子和高位实近似的联合限制以及其余二次域的额外整性。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
