# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：9b51f453042774b08e1ab7c532909d9fa7a15708。

## 近期已证明

- [**R2119-simultaneous-transitivity-on-all-cyclic-isogeny-degrees-at-large-integral-height**](results/R2119-simultaneous-transitivity-on-all-cyclic-isogeny-degrees-at-large-integral-height.md) 已证明。整 j 高度充分大的有理非 CM 曲线在每一个正整数 n 的循环子群上都传递，含任意复合次数。最小不传递次数须至少为高度平方量级，但实际惯性、独立性和 R1838 给出至多高度的 1+ε 次方。特别排除两个大异常素数共享 S₃。

- [**R2119-the-line-field-class-quotients-and-the-half-slope-at-an-actual-pole**](results/R2119-the-line-field-class-quotients-and-the-half-slope-at-an-actual-pole.md) 已证明。循环 pⁿ 子群的定义域次数仅为 (p+1)p^{n−1}，其在完整分点塔内的最大 p 全分裂未分歧阿贝尔商仍有阶 pⁿ 的循环因子（整 j）。存在极点时对数阶的最终斜率恰为一半。延拓为乘 p，整点正极限为 Q_p/Z_p，非整点为零。

- [**R2119-a-corrected-shallow-symbol-on-the-original-nonsplit-normalizer-curve**](results/R2119-a-corrected-shallow-symbol-on-the-original-nonsplit-normalizer-curve.md) 已证明。将零数字行列式的一级正号抛物类显式单射到原非裂正规化子曲线的负号抛物类。给出 Dickson 项的三分之一校正，且好素数 Hecke 特征值恰多乘该素数。

- [**R2119-the-exact-parabolic-symbol-of-the-shallow-hilbert-determinants**](results/R2119-the-exact-parabolic-symbol-of-the-shallow-hilbert-determinants.md) 已证明。将原局部配对多项式明确变为权 p−1 的一级限制偶周期多项式，Dickson 误差随变换消去。形式解空间恰是抛物上同调正部分，维数 ⌊p/12⌋。另证同权尖点形式可在超奇异特殊纤维上插值。

- [**R2119-norms-and-transfer-on-the-maximal-split-quotients-at-all-point-levels**](results/R2119-norms-and-transfer-on-the-maximal-split-quotients-at-all-point-levels.md) 已证明。在原曲线无限分点塔内，相邻单点域最大 p 全分裂未分歧商的范数均为自然约化，理想延拓为乘 p²。逆极限保留一个 Z_p 因子和一个由极点最小深度决定的有限因子，延拓正极限为零，含任意分母。

- [**R2119-an-absolute-polynomial-bound-for-all-nontrivial-reflection-indices**](results/R2119-an-absolute-polynomial-bound-for-all-nontrivial-reflection-indices.md) 已证明。每个 d∣N、d∤p−1 的原始角单位指数几何均值至多常数乘 p²d⁵ log(2d)log(2p)，无需限制高度和导子。任一该纯分量的非扭单位高度至少为常数乘 H/(p d⁴ log(2d)log(2p))。得到全部这些类数因子的双边界。

- [**R2119-the-maximal-split-class-fields-of-one-point-in-the-infinite-torsion-tower**](results/R2119-the-maximal-split-class-fields-of-one-point-in-the-infinite-torsion-tower.md) 已证明。在完整无穷分点塔中精确求出 K(P_n)、Q(P_n) 及单横坐标域的最大处处未分歧且 p 全分裂阿贝尔商，含任意极点。整点时后两域每层均有阶 p^n 的循环商，前者另有阶 p^{min(n,h)} 的因子。

- [**R2119-the-period-polynomial-space-of-all-three-term-coordinate-symbol-identities**](results/R2119-the-period-polynomial-space-of-all-three-term-coordinate-symbol-identities.md) 已证明。坐标差的全部三项 Steinberg 关系，等价于浅层配对反对称多项式的三项和落在一条 Dickson 直线上。精确解空间维数为 ⌊(p+3)/4⌋−⌊(p+1)/6⌋−1，不能仅凭这些关系推出全消失。

## 当前缺口和工作文件

原孤立的非裂正规化子已在单素层传递，全部循环次数传递尚不排除它。非整情形缺少 Siegel 积的整性上界。

考察同时标记生成元的联合轨道及非整极点质量，并使用循环子群域中固定类的延拓关系。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
