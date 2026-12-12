# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：ae517a2242b272540cb457739a0be2a30f9f8bc2。

## 近期已证明

- [**R2119-a-common-burgess-dilation-and-the-total-mass-of-large-discriminant-factors**](results/R2119-a-common-burgess-dilation-and-the-total-mass-of-large-discriminant-factors.md) 已证明。对任意实际增强乘积指数极限 θ>1/4，按降序取判别式各奇素因子指数极限 λᵢ，则 Σλᵢ>8θ−2。每个 j 还给出 2θ−1/2<max(λ_{j+1},(Σ_{i≤j}λᵢ)/4+λ_{j+1}/2)。每步模数差分都保持同一个 Burgess 伸缩参数和末端带符号平均。

- [**R2119-a-corrected-row-ratio-supported-on-complete-splitting-or-a-single-involution**](results/R2119-a-corrected-row-ratio-supported-on-complete-splitting-or-a-single-involution.md) 已证明。在双切域中取同行自由比值之商，再乘两个全异标记的交换比值。新商在所有真极点为单位。在 q>7、q≠p 的任何非全分裂非零赋值处，分解群必恰由二挠换位与末槽交换的乘积生成。若三维簇可分解则 E 必超奇异，若 E 普通则只能超椭圆且 q≥p²/4。原自由比值的超奇异乘积匹配也排除了三阶惯性。

- [**R2119-a-moving-split-prime-interval-with-the-class-number-factor-retained**](results/R2119-a-moving-split-prime-interval-with-the-class-number-factor-retained.md) 已证明。平滑判别式满足 Q₁≤D^{2a−u}、Q₂≤D^{a−u}、a→0 且 a/4≥u≥10⁵/log log D 时，在 √D·D^{a/2} 至 √D·D^{5a} 内某二倍区间有至少常数倍 L(1,χ)T/log²D 个分裂素数。保留 L 因子使每类平均仍足以在变化尺度选出共同迹平面。无需比较短特征和节省与 Siegel 常数。

- [**R2119-uniform-theta-contact-and-the-horizontal-hyperelliptic-divisor**](results/R2119-uniform-theta-contact-and-the-horizontal-hyperelliptic-divisor.md) 已证明。在带八级的定向模曲线上，每个保留的二元型与单个偶标记的 theta 十六次幂在非尖点处的相交重数有绝对上界。总次数为 j 映射次数的两倍，可分解部分为 o(p²)，r 与 √p 同阶时仅 O(p^{5/4+o(1)})。每个标记至少有常数倍 p² 个不同光滑超椭圆点。

- [**R2119-no-positive-sign-supersingular-product-supports-a-swapped-free-ratio**](results/R2119-no-positive-sign-supersingular-product-supports-a-swapped-free-ratio.md) 已证明。在所有 q>3、q≠p 的超奇异可分解匹配，实际 Cartan 域必不分歧且惰性，每个 Frobenius 提升在二挠上都是换位，且都有二元行有理独立的固定椭圆投影。新论证用两条二元轴的次数模四，再比较第一处乘积分解提升失败的混合障碍，排除所有正号。

- [**R2119-two-largest-prime-factors-of-the-actual-discriminant-and-the-quarter-power-bound**](results/R2119-two-largest-prime-factors-of-the-actual-discriminant-and-the-quarter-power-bound.md) 已证明。设实际虚二次域判别式绝对值 D 的最大和次大奇素因子指数极限为 λ₁、λ₂，b=min(1/4,max(λ₁/2,λ₂))。b>0 时实际增强乘积的指数严格小于 1/4+b/2，b=0 时至多 1/4+o(1)。给出允许差分次数增长的特征和界。无需对早期分裂素数作稀疏假设。

- [**R2119-exact-ordinary-swapped-valuation-away-from-complete-splitting**](results/R2119-exact-ordinary-swapped-valuation-away-from-complete-splitting.md) 已证明。对 q>7、q∤p 的普通潜在好处，若双切域分解群非平凡且自由交换比值赋值不为零，则必为三椭圆因子。精确绝对赋值为 16 min(v_q(L/2),u)，其中 u 为原椭圆 Serre–Tate 参数减一的赋值。此处所有非零比值都属于重复标签为 N 的同一行，同一方向的两个相等。即使提升任意接近典范提升，绝对赋值也至多 16 log_q p。

- [**R2119-two-theta-nulls-generate-the-mixed-product-ideal-at-a-triple**](results/R2119-two-theta-nulls-generate-the-mixed-product-ideal-at-a-triple.md) 已证明。三个椭圆因子的乘积处，取在第一、二因子奇、在第三因子偶的任意两个不同 theta 零值。取幂前，它们在标记形变环中恰生成 (s₁₂,s₁₃s₂₃)，s 为同时适配三个乘积分支的局部坐标。两个零值的最小赋值因而是两个单项式赋值的最小值。适用于所有奇特征。

## 当前缺口和工作文件

此式限制判别式大因子的总对数质量，尚允许近素数判别式和高度任意大的原点。需要利用实际标记之外的乘性数据或独立几何输入。

对含大素因子的判别式继续寻找短迹样本。几何侧完成带全异标记的同行商在全体极点和无穷处的首项。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
