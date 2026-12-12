# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：527600d238a7f9558384087b25191ab9899bd807。

## 近期已证明

- [**R2119-one-local-hyperelliptic-target-for-each-deep-excess-of-a-free-mark**](results/R2119-one-local-hyperelliptic-target-for-each-deep-excess-of-a-free-mark.md) 已证明。对每个自由标记，除总质量 O(δ_p H+p²√(H log p)+p⁴log p) 及二处外，其 2H 正质量由全分裂处的单个光滑超椭圆水平目标承担。每处目标的 Legendre 参数及 j 都在 Q_q 内。若约化是乘积，q 还必须属于预先固定的总对数 O(p² log p) 的集合。非最近目标及所有并列项用全体目标的两两高度控制。

- [**R2119-the-exact-legendre-disk-factorization-and-a-common-vertical-bound**](results/R2119-the-exact-legendre-disk-factorization-and-a-common-vertical-bound.md) 已证明。在每个 q∤2p 的潜在好位置，按有序二挠 Legendre 坐标把单个归一化 theta 值的赋值精确分解为竖直重数与同圆盘各水平零点距离之和。最大竖直重数的总对数质量 O(p² log p)，用避开水平零点的二幂阶单位根控制。除去总 log q 为 O(p² log p) 的固定集合，乘积处任意两个正赋值相差至多绝对倍数。

- [**R2119-a-small-total-height-and-a-uniform-collision-set-for-all-horizontal-theta-targets**](results/R2119-a-small-total-height-and-a-uniform-collision-set-for-all-horizontal-theta-targets.md) 已证明。固定 p 与任一保留极化，全部三十六标记在定向模曲线上的内部水平零点，按重数计的椭圆 j 总高度只有 O(p² log p)。对所有水平零点，若某个原本非零的标记约化后新消失，所有这类 q∤2p 的 log q 之和也仅 O(p² log p)，不依赖原曲线。特别包括光滑超椭圆目标约化到乘积的所有素数。

- [**R2119-pairwise-gcd-heights-and-completely-split-finite-mass-for-all-free-marks**](results/R2119-pairwise-gcd-heights-and-completely-split-finite-mass-for-all-free-marks.md) 已证明。任意两不同偶标记的共同正赋值与共同无穷小量之和至多 δ_p H+O(p²√(H log p))，δ_p 一致趋零。若 H/(p⁴ log p)→∞，每个自由交换比值在整个双切域全分裂素数上的正质量为 (2+o(1))H，允许非整 j。对标记线性组合沿 j 取范数，再在单位根上作有限傅里叶反演得到平面方程高度界。

- [**R2119-a-growing-matching-on-completely-split-primes-beyond-height-five-fourths**](results/R2119-a-growing-matching-on-completely-split-primes-beyond-height-five-fourths.md) 已证明。对任意固定 ε>0，若 H≥p^{5/4+ε}，原自由比值强制在同一个双切域完全分裂的不同素数与不同极化间存在幂规模匹配。设 t=liminf(log_p H−1)>1/4，匹配数指数下限至少 min(1/2,2t/3,2t−1/2)，故 t≥3/4 即有半次幂。无整性或极点数限制。

- [**R2119-many-even-minima-and-long-free-theta-depths-in-the-actual-negative-genus**](results/R2119-many-even-minima-and-long-free-theta-depths-in-the-actual-negative-genus.md) 已证明。固定 1/4<u<1/2，实际原三维簇有 p^{u+o(1)} 个不同主极化，二元最小值为 2m、p^u<m≤2p^u，并且原自由比值在共同位置的首项深度 A 与 p^{1−u} 同阶。以 Burgess 和固定模八特征的卷积在指定的负属中数原始理想，无小分裂素数假设。

- [**R2119-a-uniform-logarithmic-mass-bound-for-all-nonsplit-product-primes**](results/R2119-a-uniform-logarithmic-mass-bound-for-all-nonsplit-product-primes.md) 已证明。每个原自由交换比值在 q>7、q≠p 的超奇异可分解处满足 |v_q(R)| log q≤32 log(p/2)，且 q³>p/2 时只有 0、±16、±32。连同普通结果，全部非全分裂处的绝对对数赋值总量为 O(p)，不依赖原高度。

- [**R2119-boundedly-many-actual-fields-per-logarithmic-scale-above-the-quarter-power**](results/R2119-boundedly-many-actual-fields-per-logarithmic-scale-above-the-quarter-power.md) 已证明。对每个固定 ξ,c>0，在 X^c≤D≤X 上至多 O_{ξ,c}(1) 个实际虚二次判别式可有增强乘积 ≥D^{1/4+ξ}，截至 X 总数 O_ξ(1+log log X)。用长区间素数上的 Selberg 权正交与理想卷积的整函数极限证明任意固定对数区间上大二次素数偏差的有界例外数。

## 当前缺口和工作文件

还需要限制单个原点在许多不同 q 处接近各自唯一最近目标的总量，并处理二进主质量。目标的局部有理性未给出全局有理性。低高度时总误差可超过主项。

把同一原点的所有共轭有序二挠标记及二进范数也纳入最近目标估计。另用实际三挠分点符号控制大判别式缺口。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
