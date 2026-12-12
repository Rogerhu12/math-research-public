# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：07ff91aa4bb03e92fb73e279c06c69745612ccad。

## 近期已证明

- [**R2119-the-only-possible-auxiliary-twist-is-at-five-and-the-common-rotation-class-test**](results/R2119-the-only-possible-auxiliary-twist-is-at-five-and-the-common-rotation-class-test.md) 已证明。原素 p_*≡1 mod4 时，辅助正规化子的三种剩余符号中 L=λ、ℓ≡3 mod4 不可能；L=ελ、ℓ≡1 mod4 仅余 5，且 p_*≡5 mod12、5 在 K 惰性、v₅(j)≥4 且为 1 mod3。同号而 ℓ≡3 mod4 时强制相应环类群有指定的 2^{v₂(ℓ+1)} 阶循环商及分歧理想值。故有理立方 j 在原层超过四分之一次幂时只余同号三挠。

- [**R2119-nearly-full-height-for-every-distinct-row-and-column-quotient-even-at-linear-height**](results/R2119-nearly-full-height-for-every-distinct-row-and-column-quotient-even-at-linear-height.md) 已证明。固定 1/4<u≤1/3，有 p^{u+o(1)} 个短最小值极化，使十二个自由标记的单项高度，以及任意不同行且不同列的两项之商的高度，均为 2H+O(Hp^{−η})，η>0 仅依赖 u。每个地方只保留一整行或一整列后，丢弃的总正质量为 O(p^{1−η})，包括无穷和二、p。非全分裂的交换赋值在七以上且异于 p 也仅有 O(p^{1−η})。

- [**R2119-an-archimedean-common-bound-from-short-periods-and-integral-projectors**](results/R2119-an-archimedean-common-bound-from-short-periods-and-integral-projectors.md) 已证明。不同行又不同列的两个自由标记在无穷处共同小量的负对数至多 O(p/√r+log p)，r 为二元最小值。在中小椭圆模长下以最短周期限制到 Siegel 边界的距离，若仍同时过小，搬运附近乘积的整投影会给出复 CM 图上不可能的标记对。

- [**R2119-power-saving-in-supersingular-incidences-for-short-binary-minima**](results/R2119-power-saving-in-supersingular-incidences-for-short-binary-minima.md) 已证明。任意固定 1/4<u≤1/3，最小值约 p^u 的极化与超奇异乘积素数 q>7、q≠p 间，存在非零交换赋值或不同行且不同列自由标记共同消失的对数为 O_u(p^{1+u−δ})，δ=δ(u)>0。对每个 p 一致。短根加法能量和多个二维格交的体积迫使大量相交素数的二次型满足共同约束。

- [**R2119-linear-finite-common-mass-including-two-and-the-original-coefficient-prime**](results/R2119-linear-finite-common-mass-including-two-and-the-original-coefficient-prime.md) 已证明。两个自由标记的重复和单独标签分别不同时，在二和 p 处的共同正赋值各自乘 log q 至多 O(log p)，因而全部有限处总量 O(p)，不依赖 H。在带辅助三阶刚性标架的 Siegel 模空间上同时记录投影与原二挠作用，用定幂理想包含处理二进标记退化。

- [**R2119-transporting-a-deep-elliptic-projector-to-a-complex-graph-at-the-degree-primes**](results/R2119-transporting-a-deep-elliptic-projector-to-a-complex-graph-at-the-degree-primes.md) 已证明。在 q=2 或 p 处，原图主极化若在绝对深度 N>200(1+log_q(2p)) 上有椭圆投影，则它在原几何二挠上读出的平面必在同型复图中出现，标架和 p 算子均保留。先通过形式群把截断同态读到原 q 幂挠点，再用判别式校正二次代数在该处的格。特别该平面不能让不同行且不同列的两个自由标记同时为奇。

- [**R2119-a-linear-common-mass-bound-for-free-marks-with-different-repeated-and-singleton-labels**](results/R2119-a-linear-common-mass-bound-for-free-marks-with-different-repeated-and-singleton-labels.md) 已证明。两个自由标记的重复标签不同且单独标签也不同，则在全部奇素数 q≠p 上共同正赋值总质量 O(p)，与 H 无关。共同消失只能在 q<2p 的超奇异乘积处，逐处乘 log q 至多 32 log(64p⁴)。深共同消失迫使一个椭圆投影的拉回矩阵各项在四元数代数内交换，从而两个标记不可能同时在该平面为奇。

- [**R2119-two-independent-oriented-functions-supported-only-at-non-cm-hyperelliptic-points**](results/R2119-two-independent-oriented-functions-supported-only-at-non-cm-hyperelliptic-points.md) 已证明。取两组偶标记在所有二阶标架上的交换比值之积，得到原定向曲线上两个乘法独立的有理函数。它们在每个 CM 点及尖点均为单位，两除子的支集互不相交，各有约 p² 次且全为非 CM 光滑超椭圆目标。原有理点处取值在 K 内范数一，非单位处必在 K 分裂。

## 当前缺口和工作文件

尚可能没有小辅助正规化子。同号分支允许变化的高类数域，五层的局部扭曲在实际局部表示中也可能发生。所得界仍依赖判别式。

用原五层有理参数、二挠判别式和辅助符号同时限制五层扭曲。在几何方向继续处理同一行或列的局部消失。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
