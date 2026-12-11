# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：ed82144238b0306316eaaa096622a169f9b70b9d。

## 近期已证明

- [**R2119-a-square-root-lower-bound-for-the-binary-sign-discriminant-at-every-integral-four-marking**](results/R2119-a-square-root-lower-bound-for-the-binary-sign-discriminant-at-every-integral-four-marking.md) 已证明。对所有具有模四非分裂 Cartan 正规化子标记的整 J，二挠符号域为虚二次域，判别式绝对值 ≫√p/log⁶p。p≡3 模四时，由互补分歧与 4p 层单位把对数幂次改为五，且在 d<p 时 R_d√d≫√p/log⁴p。

- [**R2119-the-split-class-group-controls-nondivisibility-under-restriction-through-the-entire-projective-tower**](results/R2119-the-split-class-group-controls-nondivisibility-under-restriction-through-the-entire-projective-tower.md) 已证明。原射影塔中 p 位分裂类秩有整数主系数 f₀。对相对密度一的固定接收素数，限制到无穷塔后仍不可除的分裂类像维数为 f₀[K_m:K₁]+O_t(p^{2m−2})，其直接极限满射到 f₀ 份连续函数正则模。若 f₀=0，则任意高度提升的秩与 Sha 重数下界无条件成立。

- [**R2119-the-actual-rotation-field-determines-the-large-pell-invariant-and-has-a-quadratic-discriminant-lower-bound**](results/R2119-the-actual-rotation-field-determines-the-large-pell-invariant-and-has-a-quadratic-discriminant-lower-bound.md) 已证明。在七行中，充分大 |s| 时，实际旋转域 K 唯一确定 s 及 J，允许 p 改变，且 |disc K|≫H²/log²(2+H)。由 1728−J 得到的实二次域的一个显式单位即基本单位。一般 d 下还有 H≪R_F R_d log(2+R_d)。

- [**R2119-a-uniform-sieve-for-varying-pell-fields-and-varying-ramification**](results/R2119-a-uniform-sieve-for-varying-pell-fields-and-varying-ramification.md) 已证明。整立方且模四非分裂正规化子时，允许三域分歧差异素数积 V≤p^{3/200} 随 p 无界增长。在 P≤p<2P 内实际 (J,p) 对数 ≪ P^{99/100}。对 q−χ_d(q) 的大素因子作统一估计，并在分裂与惰性两种范数环面上同时筛指数。

- [**R2119-a-square-of-the-binary-unit-is-impossible-at-fixed-negative-binary-sign**](results/R2119-a-square-of-the-binary-unit-is-impossible-at-fixed-negative-binary-sign.md) 已证明。在 J=−64(a−3)(a+1)³、a 整且二挠符号域为虚二次域的分支，以单层 Siegel 单位和 CM 周期比较得 d |disc K|^{1+e} ≫ p/log^{12}p，d 为 1728−J 的无平方因子部分，e 在 p≡1、3 模四时分别为 0、1。故固定负符号平方类时排除二次幂。

- [**R2119-a-faithful-action-by-left-and-right-multiplication-and-simultaneous-escape-from-any-finite-number-of-laurent-terms**](results/R2119-a-faithful-action-by-left-and-right-multiplication-and-simultaneous-escape-from-any-finite-number-of-laurent-terms.md) 已证明。证明双边完备群代数对原投射塔的群代数忠实作用。任意固定非零行对的反对称 Haar 配对避开任意有限个局部 Laurent 级数空间之和的闭包。因此在好约化至扭曲时，每一预先指定的正则行对均有 (1−4/p−o(1))[K_m:K₁] 的秩下界。

- [**R2119-two-regulator-tests-and-uniqueness-at-large-pell-height-for-primes-one-modulo-four**](results/R2119-two-regulator-tests-and-uniqueness-at-large-pell-height-for-primes-one-modulo-four.md) 已证明。将 Siegel 乘积按循环子群取整层次根，得到两条调节子检验。固定 p≡1 mod 4 时，七行中 H≥Cp log²p 的候选只有至多一组 (d,|2n+1|)。固定 p≡3 mod 4 时，H≥Cp log p 的 d=3 与另两种 d 互斥，每个齐次比值均唯一。

- [**R2119-a-power-saving-for-the-number-of-exceptional-primes-in-the-seven-pell-neighbourhoods**](results/R2119-a-power-saving-for-the-number-of-exceptional-primes-in-the-seven-pell-neighbourhoods.md) 已证明。七个 Pell 分支合计 p≤X 的实际 (J,p) 对数 ≪X^{15/16} log⁴X，曲线也允许变化。利用有公共余因子的素周期与真实旋转符号的局部超奇异条件，先将区间内指数数目降到 M^{5/8} log²M，再以共同二次域上的图像同源控制同一指数的素数重数。

## 当前缺口和工作文件

还需在无界 d 时排除实际域和异常素数的同步增长。

研究 p 层的高阶范数特征与实嵌入给出的独立对数关系。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
