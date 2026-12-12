# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：0fc1d261948ac58c8622dab7f44e39058d9dfb62。

## 近期已证明

- [**R2119-uniform-small-height-of-every-horizontal-elliptic-parameter**](results/R2119-uniform-small-height-of-every-horizontal-elliptic-parameter.md) 已证明。所有水平 theta 零点的椭圆 j 值在 p 外整，每个 p 进赋值至少 −8p/(p−1)。高度一致为 O(p/log p)，对密度一的极化为 O_ε(p^{3/4+ε})，包括全部光滑超椭圆零点。其高度相对于原异常点均趋于零。

- [**R2119-half-power-matching-after-removing-all-nonsplit-ordinary-products**](results/R2119-half-power-matching-after-removing-all-nonsplit-ordinary-products.md) 已证明。原双切域中至少 p^{1/2−o(1)} 个不同极化的新商匹配同样多不同素数，非全分裂处只有一个换位乘交换的分解群，完全没有非全分裂普通可分解纤维。非全分裂普通匹配必须超椭圆且 q≥p²/4。无穷处占固定高度比例时模 p 次幂秩亦保留。整与非整、极点任意多均有整数秩及素数匹配。

- [**R2119-the-first-transverse-slot-in-a-quotient-of-four-marked-theta-values**](results/R2119-the-first-transverse-slot-in-a-quotient-of-four-marked-theta-values.md) 已证明。在环面二挠标签 c 的位置，四个标记构成的 W_{b,a,c}/R_{a,c} 共用短方向的整段椭圆级数。消去后，首项深度按上特征第三位为零或一分别恰为 l₂/2 或 l₁/2。有限极点和无穷处都成立，后者允许模长固定。

- [**R2119-an-elliptic-two-by-two-theta-determinant-at-the-quarter-period**](results/R2119-an-elliptic-two-by-two-theta-determinant-at-the-quarter-period.md) 已证明。模长可固定时，两个上特征相反的椭圆 theta 函数在相差原始 p 阶实位移、虚部为负四分之一周期的点上组成二阶行列式，任取两项之间正负号均不消失。其绝对值及倒数至多 exp(O(L+log p))。两个零点分别位于实轴和半虚周期线上。

- [**R2119-a-common-burgess-dilation-and-the-total-mass-of-large-discriminant-factors**](results/R2119-a-common-burgess-dilation-and-the-total-mass-of-large-discriminant-factors.md) 已证明。对任意实际增强乘积指数极限 θ>1/4，按降序取判别式各奇素因子指数极限 λᵢ，则 Σλᵢ>8θ−2。每个 j 还给出 2θ−1/2<max(λ_{j+1},(Σ_{i≤j}λᵢ)/4+λ_{j+1}/2)。每步模数差分都保持同一个 Burgess 伸缩参数和末端带符号平均。

- [**R2119-a-corrected-row-ratio-supported-on-complete-splitting-or-a-single-involution**](results/R2119-a-corrected-row-ratio-supported-on-complete-splitting-or-a-single-involution.md) 已证明。在双切域中取同行自由比值之商，再乘两个全异标记的交换比值。新商在所有真极点为单位。在 q>7、q≠p 的任何非全分裂非零赋值处，分解群必恰由二挠换位与末槽交换的乘积生成。若三维簇可分解则 E 必超奇异，若 E 普通则只能超椭圆且 q≥p²/4。原自由比值的超奇异乘积匹配也排除了三阶惯性。

- [**R2119-a-moving-split-prime-interval-with-the-class-number-factor-retained**](results/R2119-a-moving-split-prime-interval-with-the-class-number-factor-retained.md) 已证明。平滑判别式满足 Q₁≤D^{2a−u}、Q₂≤D^{a−u}、a→0 且 a/4≥u≥10⁵/log log D 时，在 √D·D^{a/2} 至 √D·D^{5a} 内某二倍区间有至少常数倍 L(1,χ)T/log²D 个分裂素数。保留 L 因子使每类平均仍足以在变化尺度选出共同迹平面。无需比较短特征和节省与 Siegel 常数。

- [**R2119-uniform-theta-contact-and-the-horizontal-hyperelliptic-divisor**](results/R2119-uniform-theta-contact-and-the-horizontal-hyperelliptic-divisor.md) 已证明。在带八级的定向模曲线上，每个保留的二元型与单个偶标记的 theta 十六次幂在非尖点处的相交重数有绝对上界。总次数为 j 映射次数的两倍，可分解部分为 o(p²)，r 与 √p 同阶时仅 O(p^{5/4+o(1)})。每个标记至少有常数倍 p² 个不同光滑超椭圆点。

## 当前缺口和工作文件

每个水平目标小于原高度，但目标个数为 p² 量级。不同共轭根与同一原点在不同位分别接近，单个目标的高度上界尚未给出总矛盾。

对两个标记的水平公共零因子建立多项式余项的高度估计，控制特殊纤维中碰撞导致的同时深交。再看剩余超奇异二挠矩阵。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
