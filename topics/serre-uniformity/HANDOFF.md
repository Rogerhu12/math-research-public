# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：3460bc6bca6368f817c42bf995efa43f37a41061。

## 近期已证明

- [**R2119-boundedly-many-actual-fields-per-logarithmic-scale-above-the-quarter-power**](results/R2119-boundedly-many-actual-fields-per-logarithmic-scale-above-the-quarter-power.md) 已证明。对每个固定 ξ,c>0，在 X^c≤D≤X 上至多 O_{ξ,c}(1) 个实际虚二次判别式可有增强乘积 ≥D^{1/4+ξ}，截至 X 总数 O_ξ(1+log log X)。用长区间素数上的 Selberg 权正交与理想卷积的整函数极限证明任意固定对数区间上大二次素数偏差的有界例外数。

- [**R2119-the-free-valuation-matrix-at-a-supersingular-product**](results/R2119-the-free-valuation-matrix-at-a-supersingular-product.md) 已证明。惰性超奇异乘积的六个自由赋值由换位反对称性确定为三个数 P,Q,H。椭圆乘曲面时仅 P 或 Q 一项非零。三因子全固定时仅 Q 非零。交换两因子时 Q=0，P 非零，H 非零等价于 q≡1 mod4。故 q≡3 mod4 时只有同一行或同一列非零。

- [**R2119-uniform-small-height-of-every-horizontal-elliptic-parameter**](results/R2119-uniform-small-height-of-every-horizontal-elliptic-parameter.md) 已证明。所有水平 theta 零点的椭圆 j 值在 p 外整，每个 p 进赋值至少 −8p/(p−1)。高度一致为 O(p/log p)，对密度一的极化为 O_ε(p^{3/4+ε})，包括全部光滑超椭圆零点。其高度相对于原异常点均趋于零。

- [**R2119-half-power-matching-after-removing-all-nonsplit-ordinary-products**](results/R2119-half-power-matching-after-removing-all-nonsplit-ordinary-products.md) 已证明。原双切域中至少 p^{1/2−o(1)} 个不同极化的新商匹配同样多不同素数，非全分裂处只有一个换位乘交换的分解群，完全没有非全分裂普通可分解纤维。非全分裂普通匹配必须超椭圆且 q≥p²/4。无穷处占固定高度比例时模 p 次幂秩亦保留。整与非整、极点任意多均有整数秩及素数匹配。

- [**R2119-the-first-transverse-slot-in-a-quotient-of-four-marked-theta-values**](results/R2119-the-first-transverse-slot-in-a-quotient-of-four-marked-theta-values.md) 已证明。在环面二挠标签 c 的位置，四个标记构成的 W_{b,a,c}/R_{a,c} 共用短方向的整段椭圆级数。消去后，首项深度按上特征第三位为零或一分别恰为 l₂/2 或 l₁/2。有限极点和无穷处都成立，后者允许模长固定。

- [**R2119-an-elliptic-two-by-two-theta-determinant-at-the-quarter-period**](results/R2119-an-elliptic-two-by-two-theta-determinant-at-the-quarter-period.md) 已证明。模长可固定时，两个上特征相反的椭圆 theta 函数在相差原始 p 阶实位移、虚部为负四分之一周期的点上组成二阶行列式，任取两项之间正负号均不消失。其绝对值及倒数至多 exp(O(L+log p))。两个零点分别位于实轴和半虚周期线上。

- [**R2119-a-common-burgess-dilation-and-the-total-mass-of-large-discriminant-factors**](results/R2119-a-common-burgess-dilation-and-the-total-mass-of-large-discriminant-factors.md) 已证明。对任意实际增强乘积指数极限 θ>1/4，按降序取判别式各奇素因子指数极限 λᵢ，则 Σλᵢ>8θ−2。每个 j 还给出 2θ−1/2<max(λ_{j+1},(Σ_{i≤j}λᵢ)/4+λ_{j+1}/2)。每步模数差分都保持同一个 Burgess 伸缩参数和末端带符号平均。

- [**R2119-a-corrected-row-ratio-supported-on-complete-splitting-or-a-single-involution**](results/R2119-a-corrected-row-ratio-supported-on-complete-splitting-or-a-single-involution.md) 已证明。在双切域中取同行自由比值之商，再乘两个全异标记的交换比值。新商在所有真极点为单位。在 q>7、q≠p 的任何非全分裂非零赋值处，分解群必恰由二挠换位与末槽交换的乘积生成。若三维簇可分解则 E 必超奇异，若 E 普通则只能超椭圆且 q≥p²/4。原自由比值的超奇异乘积匹配也排除了三阶惯性。

## 当前缺口和工作文件

这限制真实反序列的判别式间距但不排除一列极稀疏的实际域，也不排除增强乘积小于四分之一次方的曲线。须利用同一原点的多个相关特征或无需分裂素数供应的全局输入。

尝试让实际二挠、三挠和 Cartan 特征联合实施上述正交界。几何侧估计惰性超奇异乘积的全部不等赋值。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
