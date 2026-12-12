# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：74d2be3019c9a6231b2c98fba7e2a59d896b60f9。

## 近期已证明

- [**R2119-linear-finite-common-mass-including-two-and-the-original-coefficient-prime**](results/R2119-linear-finite-common-mass-including-two-and-the-original-coefficient-prime.md) 已证明。两个自由标记的重复和单独标签分别不同时，在二和 p 处的共同正赋值各自乘 log q 至多 O(log p)，因而全部有限处总量 O(p)，不依赖 H。在带辅助三阶刚性标架的 Siegel 模空间上同时记录投影与原二挠作用，用定幂理想包含处理二进标记退化。

- [**R2119-transporting-a-deep-elliptic-projector-to-a-complex-graph-at-the-degree-primes**](results/R2119-transporting-a-deep-elliptic-projector-to-a-complex-graph-at-the-degree-primes.md) 已证明。在 q=2 或 p 处，原图主极化若在绝对深度 N>200(1+log_q(2p)) 上有椭圆投影，则它在原几何二挠上读出的平面必在同型复图中出现，标架和 p 算子均保留。先通过形式群把截断同态读到原 q 幂挠点，再用判别式校正二次代数在该处的格。特别该平面不能让不同行且不同列的两个自由标记同时为奇。

- [**R2119-a-linear-common-mass-bound-for-free-marks-with-different-repeated-and-singleton-labels**](results/R2119-a-linear-common-mass-bound-for-free-marks-with-different-repeated-and-singleton-labels.md) 已证明。两个自由标记的重复标签不同且单独标签也不同，则在全部奇素数 q≠p 上共同正赋值总质量 O(p)，与 H 无关。共同消失只能在 q<2p 的超奇异乘积处，逐处乘 log q 至多 32 log(64p⁴)。深共同消失迫使一个椭圆投影的拉回矩阵各项在四元数代数内交换，从而两个标记不可能同时在该平面为奇。

- [**R2119-two-independent-oriented-functions-supported-only-at-non-cm-hyperelliptic-points**](results/R2119-two-independent-oriented-functions-supported-only-at-non-cm-hyperelliptic-points.md) 已证明。取两组偶标记在所有二阶标架上的交换比值之积，得到原定向曲线上两个乘法独立的有理函数。它们在每个 CM 点及尖点均为单位，两除子的支集互不相交，各有约 p² 次且全为非 CM 光滑超椭圆目标。原有理点处取值在 K 内范数一，非单位处必在 K 分裂。

- [**R2119-a-quarter-power-witness-from-an-auxiliary-cartan-normalizer-of-either-type**](results/R2119-a-quarter-power-witness-from-an-auxiliary-cartan-normalizer-of-either-type.md) 已证明。同一实际 K 的原层乘积 P₀ 含 p≡1 mod4 时，任一辅助奇素数 ℓ=D^{o(1)} 的 Cartan 正规化子，除三种明确符号关系外，强制 P₀≤D^{1/4+o(1)}。特别 j=t³ 且 P₀≥D^{1/4+ξ} 时，原三挠必有商特征恰等于 ε 的正规化子。两组相对特征的导子积各自至多 D^{2+o(1)}，允许任意多真极点。

- [**R2119-large-degrees-and-cm-reflections-on-the-actual-horizontal-theta-divisor**](results/R2119-large-degrees-and-cm-reflections-on-the-actual-horizontal-theta-divisor.md) 已证明。二十四个标记的光滑超椭圆水平零点完全无 CM。每个自由光滑目标在正规化子曲线上的剩余域全虚，已经包含全部二挠和定向标记，次数至少常数倍 log p，除 O(p²/log p) 个几何点外至少 p/log²p。所有非 CM 目标只有 O(p log p) 个闭轨道。每个非零最近目标项要求相应全虚域在该素数有一次素位，含二进。

- [**R2119-a-uniform-dyadic-disk-and-local-descent-for-every-deep-free-theta-contribution**](results/R2119-a-uniform-dyadic-disk-and-local-descent-for-every-deep-free-theta-contribution.md) 已证明。在双切域全分裂的二进处，存在绝对固定深度的 Legendre 小圆盘，给出三十六标记的精确水平分解。常数项一致 O(p² log p)。由此每个自由标记的 2H 主质量在所有素数上都来自各处唯一最近且 Legendre 坐标局部有理的光滑超椭圆目标，误差与奇素数定理相同。

- [**R2119-two-complementary-ramification-sets-from-the-actual-ternary-division-polynomial**](results/R2119-two-complementary-ramification-sets-from-the-actual-ternary-division-polynomial.md) 已证明。在实际 p≡1 mod4、p=D^{θ+o(1)}、θ>1/4 且 j=t³ 的单素数分支，三挠分割符号 R=[t²+12t+144] 与 U=εR 在 2、3 外将判别式素因子分成两个不交支集。除 R 平凡或 U=[−3] 外，两边各自的大素因子指数极限之和至少 4θ−1。每一对数尺度上 R,U 各仅有有界多种可能。给出两例外分支的精确限制。

## 当前缺口和工作文件

线性界在 H 与 p 同阶时仍不能保证正比例的互异素数质量。相同行或列的消失可有普通乘积支集。还要控制无穷处逼近。

对短最小值约 p^{8/25} 的同族，在 q 与 p 接近时计数独立椭圆投影的出现次数，以期把 O(p) 降为 o(p)。在无穷处将周期降到 Siegel 基本域。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
