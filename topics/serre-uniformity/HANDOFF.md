# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：e1e918b06147b8c910e378d3bbceaa8318e3b8cc。

## 近期已证明

- [**R2119-the-actual-rotation-field-determines-the-large-pell-invariant-and-has-a-quadratic-discriminant-lower-bound**](results/R2119-the-actual-rotation-field-determines-the-large-pell-invariant-and-has-a-quadratic-discriminant-lower-bound.md) 已证明。在七行中，充分大 |s| 时，实际旋转域 K 唯一确定 s 及 J，允许 p 改变，且 |disc K|≫H²/log²(2+H)。由 1728−J 得到的实二次域的一个显式单位即基本单位。一般 d 下还有 H≪R_F R_d log(2+R_d)。

- [**R2119-a-uniform-sieve-for-varying-pell-fields-and-varying-ramification**](results/R2119-a-uniform-sieve-for-varying-pell-fields-and-varying-ramification.md) 已证明。整立方且模四非分裂正规化子时，允许三域分歧差异素数积 V≤p^{3/200} 随 p 无界增长。在 P≤p<2P 内实际 (J,p) 对数 ≪ P^{99/100}。对 q−χ_d(q) 的大素因子作统一估计，并在分裂与惰性两种范数环面上同时筛指数。

- [**R2119-a-square-of-the-binary-unit-is-impossible-at-fixed-negative-binary-sign**](results/R2119-a-square-of-the-binary-unit-is-impossible-at-fixed-negative-binary-sign.md) 已证明。在 J=−64(a−3)(a+1)³、a 整且二挠符号域为虚二次域的分支，以单层 Siegel 单位和 CM 周期比较得 d |disc K|^{1+e} ≫ p/log^{12}p，d 为 1728−J 的无平方因子部分，e 在 p≡1、3 模四时分别为 0、1。故固定负符号平方类时排除二次幂。

- [**R2119-a-faithful-action-by-left-and-right-multiplication-and-simultaneous-escape-from-any-finite-number-of-laurent-terms**](results/R2119-a-faithful-action-by-left-and-right-multiplication-and-simultaneous-escape-from-any-finite-number-of-laurent-terms.md) 已证明。证明双边完备群代数对原投射塔的群代数忠实作用。任意固定非零行对的反对称 Haar 配对避开任意有限个局部 Laurent 级数空间之和的闭包。因此在好约化至扭曲时，每一预先指定的正则行对均有 (1−4/p−o(1))[K_m:K₁] 的秩下界。

- [**R2119-two-regulator-tests-and-uniqueness-at-large-pell-height-for-primes-one-modulo-four**](results/R2119-two-regulator-tests-and-uniqueness-at-large-pell-height-for-primes-one-modulo-four.md) 已证明。将 Siegel 乘积按循环子群取整层次根，得到两条调节子检验。固定 p≡1 mod 4 时，七行中 H≥Cp log²p 的候选只有至多一组 (d,|2n+1|)。固定 p≡3 mod 4 时，H≥Cp log p 的 d=3 与另两种 d 互斥，每个齐次比值均唯一。

- [**R2119-a-power-saving-for-the-number-of-exceptional-primes-in-the-seven-pell-neighbourhoods**](results/R2119-a-power-saving-for-the-number-of-exceptional-primes-in-the-seven-pell-neighbourhoods.md) 已证明。七个 Pell 分支合计 p≤X 的实际 (J,p) 对数 ≪X^{15/16} log⁴X，曲线也允许变化。利用有公共余因子的素周期与真实旋转符号的局部超奇异条件，先将区间内指数数目降到 M^{5/8} log²M，再以共同二次域上的图像同源控制同一指数的素数重数。

- [**R2119-arbitrary-selmer-heights-for-every-exceptional-pair-via-the-different-of-a-single-cyclic-path**](results/R2119-arbitrary-selmer-heights-for-every-exceptional-pair-via-the-different-of-a-single-cyclic-path.md) 已证明。对所有充分大的实际异常对，沿一条循环路径计算不同理想，使同一剩余 Selmer 子空间在 j≥8m+2l+6 时提升至任意 p^{l+1}。若原射影域均无 p 位分裂的无限不分歧 pro-p 塔，则秩与高阶 Sha 重数之和至少为 (p−3)[K_m:K₁]−O_t(p^{2m−2})。

- [**R2119-the-same-residual-classes-lift-to-arbitrarily-high-selmer-levels-after-restriction**](results/R2119-the-same-residual-classes-lift-to-arbitrarily-high-selmer-levels-after-restriction.md) 已证明。在好约化至二次扭曲情形，原塔同一个剩余 Selmer 子空间限制到 j≥2m+2l+6 后能对任意 l 提升到 p^{l+1}。其加性部分维数 ≥(p−3)[K_m:K₁]−h₀(m)−O_t(p^{2m−2})，h₀ 为 p 位分裂类秩。证明以局部范数和有限模 Cassels–Tate 配对投影合并各高度。

## 当前缺口和工作文件

还须排除判别式很大且基本单位高度与 H 同阶的域。

比较同一曲线给出的实二次基本单位、混合层调节子和 p 处分歧。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
