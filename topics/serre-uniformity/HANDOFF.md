# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：0e604552b2448032079d2fe879ce1765e3479d64。

## 近期已证明

- [**R2119-the-entire-adelic-congruence-subgroup-forced-by-the-gcd-of-true-pole-orders**](results/R2119-the-entire-adelic-congruence-subgroup-forced-by-the-gcd-of-true-pole-orders.md) 已证明。若一枚异常素数充分大且 j 非整，令 d 为全部极点阶的最大公约数。原阿贝尔闭包像包含特殊线性群模 2d 的整个主同余核，二处首层还含全部转向差。若 d 奇且每个素幂都达到非裂层，给出整个原有理 adelic 像及精确指数。

- [**R2119-fixed-small-signs-and-the-shared-ternary-quotient**](results/R2119-fixed-small-signs-and-the-shared-ternary-quotient.md) 已证明。存在一枚充分大异常素数时，二挠域不可能是满三挠射影像的 S₄/V₄ 商。若二挠符号仅在小素数分歧，它与任意小非裂素数 t≡3 mod4 的实二次号乘积均不能满足正中心根数的奇偶条件。允许任意分母。

- [**R2119-both-conductors-and-all-heights-at-a-ramified-binary-prime**](results/R2119-both-conductors-and-all-heights-at-a-ramified-binary-prime.md) 已证明。若大异常素数 p 在二挠符号 δ 中分歧，剥去 p 的 δ 或 δε 导子 D₀≤c p²/log⁴p 均迫使 j 整且高度 ≪_η p^{1+η} min(p,1+D₀)。因此 cond(δ)/p ≫_η p^{1−η}。Cartan 域类数大于一时该导子必超出近二次范围，若 δε 的剥后导子在范围内，更有 cond(δ)/p ≫ D₀ p^{(16/3+c′)h}。

- [**R2119-near-quadratic-twists-for-every-prescribed-regular-type-at-squarefree-level**](results/R2119-near-quadratic-twists-for-every-prescribed-regular-type-at-squarefree-level.md) 已证明。任意无平方 n 上逐处指定正则主系或深度零尖系，允许二处符号型和任意二进二次扭。当除二外互素的二次扭导子 D≤c n²/(C^{ω(n)} log⁴ n) 且扭后根数正时，必有该型的扭后中心非零权二新形式。关键为固定尖系矩阵系数的全部加性 Fourier 和一致有界。

- [**R2119-automatic-isotropy-of-all-transverse-normalized-coordinate-differences**](results/R2119-automatic-isotropy-of-all-transverse-normalized-coordinate-differences.md) 已证明。任意好超奇异有理局部提升及二次扭，每层 ZP+E[p] 上全部坐标差比值与归一化判别式函数间的 p-Hilbert 符号自动平凡。由精确 θ 常数去平滑，在模 p² 提升上取得次数特征系，再由 CM 互反消去常数。

- [**R2119-a-single-exceptional-prime-with-ramified-binary-sign-and-either-parity**](results/R2119-a-single-exceptional-prime-with-ramified-binary-sign-and-either-parity.md) 已证明。单个大异常素数 p 若在二挠符号 δ 中分歧，δ 或 δε 的导子剥去 p 后不超过 c√p 即迫使 j 整。包括任意二进导子和两种奇偶。关键是 p 处正则主系和尖系经同一二次行列式扭后的根数相反。

- [**R2119-only-constants-have-the-degree-system-on-all-supersingular-lifts-modulo-p-squared**](results/R2119-only-constants-have-the-degree-system-on-all-supersingular-lifts-modulo-p-squared.md) 已证明。在所有几何超奇异曲线的模 p² 提升上，计入每个循环同源的实际仿射平移后，共同特征值 ℓ+1 的函数只有常数，允许删去任意有限多个素数。最高次数由权过滤约束到 p+1 的倍数，再由 Hasse 导数和精确质量消去。

- [**R2119-all-large-division-towers-are-independent-of-the-complete-complement-over-the-abelian-closure**](results/R2119-all-large-division-towers-are-independent-of-the-complete-complement-over-the-abelian-closure.md) 已证明。存在绝对 B。任一非 CM 有理曲线只要有一枚超过 B 的非满素数，其所有大于 37 的完整分点塔在阿贝尔闭包上同时独立，并且独立于全部小素数完整分点塔的合成。无整性或共同域假设。关键是两个固定域支撑上的复合层高度矛盾。

## 当前缺口和工作文件

此同余界只切去非整分支的额外有限像限制，仍需排除 d 只有一个大素因子、深度一的最小情形，以及完全无极点的整 j。

将小素层的独立性推进到共同导群商，再用实际分歧号处理单一大素数。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
