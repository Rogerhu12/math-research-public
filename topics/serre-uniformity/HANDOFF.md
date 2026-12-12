# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：b6f6af16a7f60bed4d41fe970c10486f63610eaa。

## 近期已证明

- [**R2119-an-exact-criterion-for-every-ordinary-product-in-the-marked-threefold**](results/R2119-an-exact-criterion-for-every-ordinary-product-in-the-marked-threefold.md) 已证明。任意普通潜在好约化 q∤2p，极化可分解当且仅当 CM 阶模 p 等于实际标记 Cartan 代数，且有原始表示 L 和正奇数 d 满足 d(2p−dL)=|Δ|t²。CM 共轭与第三坐标变号合成的对合保持整端环并固定至少一个椭圆因子，消去独立行例外。无二挠 Frobenius 条件。

- [**R2119-a-dependent-elliptic-projection-at-any-good-fibre-and-the-odd-degree-condition**](results/R2119-a-dependent-elliptic-projection-at-any-good-fibre-and-the-odd-degree-condition.md) 已证明。在任意几何潜在好纤维 q∤2p，只要主极化椭圆投影的前两映射有理相关，其原始公因子次数 d 必为奇数，且存在迹零自同态 β，β²=−dm，m=2p−dL。其二进合同迫使判别式恰为 −dm 的阶嵌入原纤维，dm≤p²/r，模 p 作用给出实际 Cartan。反过来这样的带标记迹零自同态足以构造投影。无需普通或 Frobenius 假设。

- [**R2119-a-half-power-matching-of-distinct-primes-on-the-free-theta-orbit-at-every-actual-curve**](results/R2119-a-half-power-matching-of-distinct-primes-on-the-free-theta-orbit-at-every-actual-curve.md) 已证明。任意整或非整 j 原异常曲线，在同一个次数 ≤12 的双切域中，自由轨道上指定交换比值的乘法秩至少 p^{1/2−o(1)}。存在这么多两两不同的潜在好素数 q 不整除 2p，与同样多不同的极化一一配对。每对要么几何可分解，要么 q 在整个双切域全分裂且超椭圆。允许事先指定任意幂规模极化子族并保留其指数。

- [**R2119-a-swapped-even-theta-ratio-at-every-true-pole-and-at-infinity**](results/R2119-a-swapped-even-theta-ratio-at-every-true-pole-and-at-infinity.md) 已证明。交换自由轨道中最后两槽所得的偶 theta 比值在每个真极点都是单位。给定 E 的二挠环面直线时，四个匹配标记满足 v_q(R−1)=(n+1+l₁)(−v_q(j))/(2p)。无穷处高度至少 cp 时同样得到精确首项，允许短方向的模长不趋零。所有比值在原双切域内。

- [**R2119-the-inertia-orbits-of-the-thirty-six-even-divisors**](results/R2119-the-inertia-orbits-of-the-thirty-six-even-divisors.md) 已证明。实际偶 theta 标记中 12 个稳定子平凡。整 j 时它们强制 (24+o(1))H 的总正质量只能来自 2、p、可分解纤维或在整个双切域全分裂的素数。另有 12 个同时排除 q>3 的 Cartan 分歧不可分解纤维。按六种标记写出分解群限制。上一条第四节统一为权八归一化，二进微分修正上界为 24。

- [**R2119-thirty-six-individual-finite-theta-null-masses-over-the-original-bitangent-field**](results/R2119-thirty-six-individual-finite-theta-null-masses-over-the-original-bitangent-field.md) 已证明。整 j 时每个保留的极化都有 36 个独立计量的偶 theta 常数值，定义在同一个次数 ≤12 的原双切域内。取十六次幂并除去椭圆判别式平方后，每个数的有限正赋值总量为 2H+O(H/r+log p)，分母只含有界二次幂。奇数好特征处四类几何纤维分别有 0、1、6、9 个消失。用乘子线丛的四次平凡化降到单个特征的定义域。

- [**R2119-the-total-saturation-index-and-a-uniform-depth-for-the-contact-class-group-quotients**](results/R2119-the-total-saturation-index-and-a-uniform-depth-for-the-contact-class-group-quotients.md) 已证明。m=p^{1/2+o(1)} 个独立垂直接触点在各自有理扭曲中饱和的 Smith 指数 b_i 满足平均值 ≤1/2+(1/4)log_p(m(m+s+1))+O((1+log_p(s+1))/√log p)，s 为极点数。在 s≤p^{4k−5/2−ε} 时，第 k 层已强制 p^{1/2−o(1)} 个非零类群方向，k 固定。对任意 s 给出过渡深度。

- [**R2119-a-half-power-tate-module-quotient-of-split-class-groups-at-every-actual-curve**](results/R2119-a-half-power-tate-module-quotient-of-split-class-groups-at-every-actual-curve.md) 已证明。全部整及非整原点都强制类群范数逆极限有至少 p^{1/2−o(1)} 秩的指定 Tate 模商，在 p 和所有真极点全分裂。每层基域次数 ≤32(p²−1)p^{12k−4} 后按字符至多取二次扩张。用同扭曲内形式点的 Smith 基底，至多四个固定除点塔处理 p 处，模 p 亏损仅平移有限层。无需更高 Cartan 层或极点个数限制。

## 当前缺口和工作文件

充要条件仍容许实际普通约化在许多不同的 CM 阶上分解。匹配中的两个交换标记还须有不同赋值，单是分解不够。

在特殊纤维区分两个标记的消失与赋值。另在超奇异约化利用 Frobenius 置换确定剩余投影类型和短阶。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
