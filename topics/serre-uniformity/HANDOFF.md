# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：3f06701cc10c4011cfbfe4ca7c9352a1224bddae。

## 近期已证明

- [**R2119-a-corrected-shallow-symbol-on-the-original-nonsplit-normalizer-curve**](results/R2119-a-corrected-shallow-symbol-on-the-original-nonsplit-normalizer-curve.md) 已证明。将零数字行列式的一级正号抛物类显式单射到原非裂正规化子曲线的负号抛物类。给出 Dickson 项的三分之一校正，且好素数 Hecke 特征值恰多乘该素数。

- [**R2119-the-exact-parabolic-symbol-of-the-shallow-hilbert-determinants**](results/R2119-the-exact-parabolic-symbol-of-the-shallow-hilbert-determinants.md) 已证明。将原局部配对多项式明确变为权 p−1 的一级限制偶周期多项式，Dickson 误差随变换消去。形式解空间恰是抛物上同调正部分，维数 ⌊p/12⌋。另证同权尖点形式可在超奇异特殊纤维上插值。

- [**R2119-norms-and-transfer-on-the-maximal-split-quotients-at-all-point-levels**](results/R2119-norms-and-transfer-on-the-maximal-split-quotients-at-all-point-levels.md) 已证明。在原曲线无限分点塔内，相邻单点域最大 p 全分裂未分歧商的范数均为自然约化，理想延拓为乘 p²。逆极限保留一个 Z_p 因子和一个由极点最小深度决定的有限因子，延拓正极限为零，含任意分母。

- [**R2119-an-absolute-polynomial-bound-for-all-nontrivial-reflection-indices**](results/R2119-an-absolute-polynomial-bound-for-all-nontrivial-reflection-indices.md) 已证明。每个 d∣N、d∤p−1 的原始角单位指数几何均值至多常数乘 p²d⁵ log(2d)log(2p)，无需限制高度和导子。任一该纯分量的非扭单位高度至少为常数乘 H/(p d⁴ log(2d)log(2p))。得到全部这些类数因子的双边界。

- [**R2119-the-maximal-split-class-fields-of-one-point-in-the-infinite-torsion-tower**](results/R2119-the-maximal-split-class-fields-of-one-point-in-the-infinite-torsion-tower.md) 已证明。在完整无穷分点塔中精确求出 K(P_n)、Q(P_n) 及单横坐标域的最大处处未分歧且 p 全分裂阿贝尔商，含任意极点。整点时后两域每层均有阶 p^n 的循环商，前者另有阶 p^{min(n,h)} 的因子。

- [**R2119-the-period-polynomial-space-of-all-three-term-coordinate-symbol-identities**](results/R2119-the-period-polynomial-space-of-all-three-term-coordinate-symbol-identities.md) 已证明。坐标差的全部三项 Steinberg 关系，等价于浅层配对反对称多项式的三项和落在一条 Dickson 直线上。精确解空间维数为 ⌊(p+3)/4⌋−⌊(p+1)/6⌋−1，不能仅凭这些关系推出全消失。

- [**R2119-height-free-upper-bounds-for-the-three-small-primitive-angular-indices**](results/R2119-height-free-upper-bounds-for-the-three-small-primitive-angular-indices.md) 已证明。对 d=3,4,6 整除 p+1 的各层，实际精确阶角单位指数至多 O(p⁴ log²p)，常数不依赖高度、符号域及导子。反射负方向的基本单位高度至少为常数乘 H/(p log p)。

- [**R2119-the-rational-point-and-single-coordinate-fields-at-every-torsion-depth**](results/R2119-the-rational-point-and-single-coordinate-fields-at-every-torsion-depth.md) 已证明。在 Q(P_n)、Q(x(P_n)) 上，H_n 内 p 全分裂最大商均为阶 p^{max(0,n−h)} 的实圆分扩张，任意分母都处处未分歧。两域的最大绝对阿贝尔子域精确为 (K Q(μ_{p^{min(n,h)}}))⁺，且 K(P_n) 对 Q(P_n) 有限位未分歧。

## 当前缺口和工作文件

这实现了一个有限域上同调子空间，尚未给出哪些特殊纤维的实际类非零。

将此映射同特殊纤维的同源迹及实算零集比较，分辨形式空间与实际像。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
