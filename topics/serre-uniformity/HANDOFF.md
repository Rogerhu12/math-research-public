# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：1321e836e5a4e2daa228250de633fc17f75f686b。

## 近期已证明

- [**R2119-a-quarter-power-witness-from-an-auxiliary-cartan-normalizer-of-either-type**](results/R2119-a-quarter-power-witness-from-an-auxiliary-cartan-normalizer-of-either-type.md) 已证明。同一实际 K 的原层乘积 P₀ 含 p≡1 mod4 时，任一辅助奇素数 ℓ=D^{o(1)} 的 Cartan 正规化子，除三种明确符号关系外，强制 P₀≤D^{1/4+o(1)}。特别 j=t³ 且 P₀≥D^{1/4+ξ} 时，原三挠必有商特征恰等于 ε 的正规化子。两组相对特征的导子积各自至多 D^{2+o(1)}，允许任意多真极点。

- [**R2119-large-degrees-and-cm-reflections-on-the-actual-horizontal-theta-divisor**](results/R2119-large-degrees-and-cm-reflections-on-the-actual-horizontal-theta-divisor.md) 已证明。二十四个标记的光滑超椭圆水平零点完全无 CM。每个自由光滑目标在正规化子曲线上的剩余域全虚，已经包含全部二挠和定向标记，次数至少常数倍 log p，除 O(p²/log p) 个几何点外至少 p/log²p。所有非 CM 目标只有 O(p log p) 个闭轨道。每个非零最近目标项要求相应全虚域在该素数有一次素位，含二进。

- [**R2119-a-uniform-dyadic-disk-and-local-descent-for-every-deep-free-theta-contribution**](results/R2119-a-uniform-dyadic-disk-and-local-descent-for-every-deep-free-theta-contribution.md) 已证明。在双切域全分裂的二进处，存在绝对固定深度的 Legendre 小圆盘，给出三十六标记的精确水平分解。常数项一致 O(p² log p)。由此每个自由标记的 2H 主质量在所有素数上都来自各处唯一最近且 Legendre 坐标局部有理的光滑超椭圆目标，误差与奇素数定理相同。

- [**R2119-two-complementary-ramification-sets-from-the-actual-ternary-division-polynomial**](results/R2119-two-complementary-ramification-sets-from-the-actual-ternary-division-polynomial.md) 已证明。在实际 p≡1 mod4、p=D^{θ+o(1)}、θ>1/4 且 j=t³ 的单素数分支，三挠分割符号 R=[t²+12t+144] 与 U=εR 在 2、3 外将判别式素因子分成两个不交支集。除 R 平凡或 U=[−3] 外，两边各自的大素因子指数极限之和至少 4θ−1。每一对数尺度上 R,U 各仅有有界多种可能。给出两例外分支的精确限制。

- [**R2119-one-local-hyperelliptic-target-for-each-deep-excess-of-a-free-mark**](results/R2119-one-local-hyperelliptic-target-for-each-deep-excess-of-a-free-mark.md) 已证明。对每个自由标记，除总质量 O(δ_p H+p²√(H log p)+p⁴log p) 及二处外，其 2H 正质量由全分裂处的单个光滑超椭圆水平目标承担。每处目标的 Legendre 参数及 j 都在 Q_q 内。若约化是乘积，q 还必须属于预先固定的总对数 O(p² log p) 的集合。非最近目标及所有并列项用全体目标的两两高度控制。

- [**R2119-the-exact-legendre-disk-factorization-and-a-common-vertical-bound**](results/R2119-the-exact-legendre-disk-factorization-and-a-common-vertical-bound.md) 已证明。在每个 q∤2p 的潜在好位置，按有序二挠 Legendre 坐标把单个归一化 theta 值的赋值精确分解为竖直重数与同圆盘各水平零点距离之和。最大竖直重数的总对数质量 O(p² log p)，用避开水平零点的二幂阶单位根控制。除去总 log q 为 O(p² log p) 的固定集合，乘积处任意两个正赋值相差至多绝对倍数。

- [**R2119-a-small-total-height-and-a-uniform-collision-set-for-all-horizontal-theta-targets**](results/R2119-a-small-total-height-and-a-uniform-collision-set-for-all-horizontal-theta-targets.md) 已证明。固定 p 与任一保留极化，全部三十六标记在定向模曲线上的内部水平零点，按重数计的椭圆 j 总高度只有 O(p² log p)。对所有水平零点，若某个原本非零的标记约化后新消失，所有这类 q∤2p 的 log q 之和也仅 O(p² log p)，不依赖原曲线。特别包括光滑超椭圆目标约化到乘积的所有素数。

- [**R2119-pairwise-gcd-heights-and-completely-split-finite-mass-for-all-free-marks**](results/R2119-pairwise-gcd-heights-and-completely-split-finite-mass-for-all-free-marks.md) 已证明。任意两不同偶标记的共同正赋值与共同无穷小量之和至多 δ_p H+O(p²√(H log p))，δ_p 一致趋零。若 H/(p⁴ log p)→∞，每个自由交换比值在整个双切域全分裂素数上的正质量为 (2+o(1))H，允许非整 j。对标记线性组合沿 j 取范数，再在单位根上作有限傅里叶反演得到平面方程高度界。

## 当前缺口和工作文件

三挠同号时迹为零不再与三挠类型冲突。j 非有理立方或所有 p≡3 mod4 时仍可能没有适用的辅助正规化子。这里只限制原层乘积，不能直接平方增强。

考察同号三挠正规化子给出的额外分裂限制。在几何方向合并所有自由标记，检查其在原二次域的高度及除子。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
