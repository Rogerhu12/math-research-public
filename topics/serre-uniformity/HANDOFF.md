# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：45bd64734956f87f19360af5ef711899677254d8。

## 近期已证明

- [**R2119-a-full-precision-hilbert-measure-condition-already-at-cartan-depth-one**](results/R2119-a-full-precision-hilbert-measure-condition-already-at-cartan-depth-one.md) 已证明。原曲线在 p 二次扭后好超奇异时，归一化坐标差函数的 p^d 阶 Hilbert 符号组成整数值测度。整 j 在每个非实剩余方向上的加权积分精确为零，即使原非裂深度仅一也有无限精度。给出单条同源商及任意分母的真实修正。

- [**R2119-exact-rational-adelic-image-and-the-intersections-of-any-two-division-levels**](results/R2119-exact-rational-adelic-image-and-the-intersections-of-any-two-division-levels.md) 已证明。一枚充分大异常素数下，整个有理 adelic 像相对于实际各局部像直积，仅受二挠符号与每个奇非裂外号的行列式关系限制。给出任意两层分点域的精确交。大异常 p 的整塔与全部补塔恰交于 K_p，缺陷四时恰交于 K_p(√−p)。二次扭的整个像不变。

- [**R2119-all-division-towers-are-simultaneously-independent-over-the-abelian-closure**](results/R2119-all-division-towers-are-simultaneously-independent-over-the-abelian-closure.md) 已证明。存在绝对 B。只要非 CM 有理曲线有一个超过 B 的非满素数，它在阿贝尔闭包上的全部分点像就是各个素数塔像的直积，二、三及所有小素数均无例外。最后用三处局部分歧区别二挠三次域和九挠切线三次域。

- [**R2119-simultaneous-separation-of-the-complete-dyadic-tower-and-every-odd-residual-level**](results/R2119-simultaneous-separation-of-the-complete-dyadic-tower-and-every-odd-residual-level.md) 已证明。存在一枚充分大异常素数时，在阿贝尔闭包上，完整二进塔、各奇素数剩余层以及大于 37 的全部完整塔同时独立。通过实际配对及小级曲线的亏格，去掉共同二商和剩余的三次关系。

- [**R2119-the-entire-adelic-congruence-subgroup-forced-by-the-gcd-of-true-pole-orders**](results/R2119-the-entire-adelic-congruence-subgroup-forced-by-the-gcd-of-true-pole-orders.md) 已证明。若一枚异常素数充分大且 j 非整，令 d 为全部极点阶的最大公约数。原阿贝尔闭包像包含特殊线性群模 2d 的整个主同余核，二处首层还含全部转向差。若 d 奇且每个素幂都达到非裂层，给出整个原有理 adelic 像及精确指数。

- [**R2119-fixed-small-signs-and-the-shared-ternary-quotient**](results/R2119-fixed-small-signs-and-the-shared-ternary-quotient.md) 已证明。存在一枚充分大异常素数时，二挠域不可能是满三挠射影像的 S₄/V₄ 商。若二挠符号仅在小素数分歧，它与任意小非裂素数 t≡3 mod4 的实二次号乘积均不能满足正中心根数的奇偶条件。允许任意分母。

- [**R2119-both-conductors-and-all-heights-at-a-ramified-binary-prime**](results/R2119-both-conductors-and-all-heights-at-a-ramified-binary-prime.md) 已证明。若大异常素数 p 在二挠符号 δ 中分歧，剥去 p 的 δ 或 δε 导子 D₀≤c p²/log⁴p 均迫使 j 整且高度 ≪_η p^{1+η} min(p,1+D₀)。因此 cond(δ)/p ≫_η p^{1−η}。Cartan 域类数大于一时该导子必超出近二次范围，若 δε 的剥后导子在范围内，更有 cond(δ)/p ≫ D₀ p^{(16/3+c′)h}。

- [**R2119-near-quadratic-twists-for-every-prescribed-regular-type-at-squarefree-level**](results/R2119-near-quadratic-twists-for-every-prescribed-regular-type-at-squarefree-level.md) 已证明。任意无平方 n 上逐处指定正则主系或深度零尖系，允许二处符号型和任意二进二次扭。当除二外互素的二次扭导子 D≤c n²/(C^{ω(n)} log⁴ n) 且扭后根数正时，必有该型的扭后中心非零权二新形式。关键为固定尖系矩阵系数的全部加性 Fourier 和一致有界。

## 当前缺口和工作文件

需确定权重后的高阶和是否仍自动为零。首层和仅沿一个本原方向带 p 挠偏移的模 p 符号已知自动消失，但这并未计算双高阶方向的 p^d 值。

扩大到任意接近有理方向的圆盘，并在 Iwasawa 代数中分析约束。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
