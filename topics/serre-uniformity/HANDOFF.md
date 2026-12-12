# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：dc5f7d22c0c4f88153c0a079478ccc549d367557。

## 近期已证明

- [**R2119-a-growing-matching-on-completely-split-primes-beyond-height-five-fourths**](results/R2119-a-growing-matching-on-completely-split-primes-beyond-height-five-fourths.md) 已证明。对任意固定 ε>0，若 H≥p^{5/4+ε}，原自由比值强制在同一个双切域完全分裂的不同素数与不同极化间存在幂规模匹配。设 t=liminf(log_p H−1)>1/4，匹配数指数下限至少 min(1/2,2t/3,2t−1/2)，故 t≥3/4 即有半次幂。无整性或极点数限制。

- [**R2119-many-even-minima-and-long-free-theta-depths-in-the-actual-negative-genus**](results/R2119-many-even-minima-and-long-free-theta-depths-in-the-actual-negative-genus.md) 已证明。固定 1/4<u<1/2，实际原三维簇有 p^{u+o(1)} 个不同主极化，二元最小值为 2m、p^u<m≤2p^u，并且原自由比值在共同位置的首项深度 A 与 p^{1−u} 同阶。以 Burgess 和固定模八特征的卷积在指定的负属中数原始理想，无小分裂素数假设。

- [**R2119-a-uniform-logarithmic-mass-bound-for-all-nonsplit-product-primes**](results/R2119-a-uniform-logarithmic-mass-bound-for-all-nonsplit-product-primes.md) 已证明。每个原自由交换比值在 q>7、q≠p 的超奇异可分解处满足 |v_q(R)| log q≤32 log(p/2)，且 q³>p/2 时只有 0、±16、±32。连同普通结果，全部非全分裂处的绝对对数赋值总量为 O(p)，不依赖原高度。

- [**R2119-boundedly-many-actual-fields-per-logarithmic-scale-above-the-quarter-power**](results/R2119-boundedly-many-actual-fields-per-logarithmic-scale-above-the-quarter-power.md) 已证明。对每个固定 ξ,c>0，在 X^c≤D≤X 上至多 O_{ξ,c}(1) 个实际虚二次判别式可有增强乘积 ≥D^{1/4+ξ}，截至 X 总数 O_ξ(1+log log X)。用长区间素数上的 Selberg 权正交与理想卷积的整函数极限证明任意固定对数区间上大二次素数偏差的有界例外数。

- [**R2119-the-free-valuation-matrix-at-a-supersingular-product**](results/R2119-the-free-valuation-matrix-at-a-supersingular-product.md) 已证明。惰性超奇异乘积的六个自由赋值由换位反对称性确定为三个数 P,Q,H。椭圆乘曲面时仅 P 或 Q 一项非零。三因子全固定时仅 Q 非零。交换两因子时 Q=0，P 非零，H 非零等价于 q≡1 mod4。故 q≡3 mod4 时只有同一行或同一列非零。

- [**R2119-uniform-small-height-of-every-horizontal-elliptic-parameter**](results/R2119-uniform-small-height-of-every-horizontal-elliptic-parameter.md) 已证明。所有水平 theta 零点的椭圆 j 值在 p 外整，每个 p 进赋值至少 −8p/(p−1)。高度一致为 O(p/log p)，对密度一的极化为 O_ε(p^{3/4+ε})，包括全部光滑超椭圆零点。其高度相对于原异常点均趋于零。

- [**R2119-half-power-matching-after-removing-all-nonsplit-ordinary-products**](results/R2119-half-power-matching-after-removing-all-nonsplit-ordinary-products.md) 已证明。原双切域中至少 p^{1/2−o(1)} 个不同极化的新商匹配同样多不同素数，非全分裂处只有一个换位乘交换的分解群，完全没有非全分裂普通可分解纤维。非全分裂普通匹配必须超椭圆且 q≥p²/4。无穷处占固定高度比例时模 p 次幂秩亦保留。整与非整、极点任意多均有整数秩及素数匹配。

- [**R2119-the-first-transverse-slot-in-a-quotient-of-four-marked-theta-values**](results/R2119-the-first-transverse-slot-in-a-quotient-of-four-marked-theta-values.md) 已证明。在环面二挠标签 c 的位置，四个标记构成的 W_{b,a,c}/R_{a,c} 共用短方向的整段椭圆级数。消去后，首项深度按上特征第三位为零或一分别恰为 l₂/2 或 l₁/2。有限极点和无穷处都成立，后者允许模长固定。

## 当前缺口和工作文件

只控制匹配位置和个数。高度可小至 p 的常数倍，完全分裂素数还可支撑单个任意深的超椭圆零值。须找出这些深度之间的实际算术联系。

由整化单个标记按 j 取范数，直接控制两个不同标记之商的平面方程高度，定量估计高原高度下完全分裂处的总质量。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
