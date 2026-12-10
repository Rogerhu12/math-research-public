# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：cff8abc2229efc2a8fd7ee195cc93515cde1ef97

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- [统一的固定水平坐标](notes/2026-12-10-one-horizontal-residue-in-an-algebraic-parameter-for-all-primes-on-the-original-heegner-curve.md)。在判别式十的同一曲线上取原椭圆对数 $G=H_7Z^7+H_{13}Z^{13}+\cdots$，两首项非零。R1605–1608 已去两型同余限制。所有充分大的 $p$，$H_{1+p-\chi_{-3}(p)}$ 在原位置为单位充分给通常主部零；这等价于首个原 Hermite 比赋值一或真实点局部指数一。要证明这种单位在无穷多个 $p$ 发生；它比主目标强。
- [固定七次根坐标](notes/2026-12-10-the-seventh-root-period-the-exact-universal-denominator-and-all-its-leading-blocks-at-every-large-prime.md)。$X=(G/H_7)^{1/7},F=X^6,A=Z/X$。$p=6m+\chi$，整块分母已定。待证无穷多处 $[F^{m-1}]\log A$（分裂）或 $[F^{m-1}]A^{-2}$（惯性）模 $p$ 非零。原曲线与原微分固定。
- R1597–98、R1604、R1609。原主部有限等价于某层原 Tate 类群第三指数小于层数，亦等价于某个 $L,p-\chi\mid n$ 的两行导数比赋值小于 $2(1+v_p n)$。普通处原高度秩给斜率一的增长对数，已保证一对；待排除额外的一次或更高次增长对。
- R1603、R1606–07。普通原一导等价检验包括原固定权二 Serre–Tate 微分的对数矩、反向单射线的对数和加无穷尾、固定有理 theta 芽的中环常数。有限对数项的超越性及非平角的非零不控制完整抵消。其他未付原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

- [原第二层迹零格](results/R1617-the-wild-trace-zero-lattice-at-conductor-squared.md)。惯性 $p$ 取导子 $p^2$ 实际原对数在首驯角的投影 $A$。单位判据等价于 $v_L(A)=p+2$，也等价于野共轭生成整条迹零格。R1615 给深层有号 CM 迹的精确全局分母；要控制原行。R1611 给代数首圈多项式模 $p^2$ 的两型检验。R1612–13 私有双极不能直接给原点非零。
- R1614 的原 theta 逐项 Taylor 商有非零子式和本素整除，缺同一子式全外素分母。R1616 的几何周期商有共同高度界，缺同一个非零子式足够强的坏素整除。

- [R1621](results/R1621-all-prime-powers-and-the-alternating-heegner-scalar.md)。全素数幂实际 Heegner 导数在有理秩二群上的坐标理想为单一交替标量 $(c_p)$，非零即给原通常有限。[三轨道交叉约化](notes/2026-12-10-six-cross-reductions-of-three-heegner-orbits-detect-the-full-alternating-content-at-all-prescribed-prime-powers.md) 在有限域同时读取任意有限模数的全部理想。待证无穷多个 $c_p\ne0$；R1622 给非分裂 Cartan 上的有理 CM 除子检验。R1618 的 Cayley 固定除数给独立的通常有限素数计数等式。

## 新增数学结论

### R1620：One rational Mordell-Weil residue for all study primes of an orbit

固定辅助虚二次域，每个双惯性辅助素数的导数同时给出一枚秩二有理点剩余类，任一研究素数分量非零即给通常主部零。[完整证明](results/R1620-one-rational-mordell-weil-residue-for-all-study-primes-of-an-orbit.md)。

### R1618补证：The exact Cayley divisor and the single theta denominator

显式范一环面的固定除数提取共同一阶因子，原单个系数的分母满足强整除律，最小公倍数的对数增长指数即通常有限素数总数。[完整证明](results/R1618-integral-orbit-series-of-the-original-signed-theta-content.md)。

### R1616补证：Sharp half-factorial costs of the opposite denominators

真实水平原核有精确的全阶乘或半阶乘分母主项，常系数多项式消不去半阶乘主项。[完整证明](results/R1616-independent-horizontal-tests-and-common-minor-denominators.md)。

### R1621：All prime powers and the alternating Heegner scalar

所有导数类下降到完整素数幂的有理点。每个研究素数的单一交替标量精确控制所有深度的坐标理想，非零即给通常有限。[完整证明](results/R1621-all-prime-powers-and-the-alternating-heegner-scalar.md)。

### R1622：A connected Cartan cover testing the rational CM divisors

非分裂Cartan曲线上的连通有限étale覆盖给有理CM除子真实导数类，几何行满射但不来自有理椭圆商。[完整证明](results/R1622-a-connected-cartan-cover-testing-the-rational-cm-divisors.md)。

### R1621补证：Six cross reductions of three actual Heegner orbits

三条轨道的六次交叉约化同时恢复任意模数的交替标量理想；达到整个理想的比例有与模数无关的正下界。[完整证明](results/R1621-all-prime-powers-and-the-alternating-heegner-scalar.md)。

### R1623：Class polynomials removing first horizontal poles

真实CM类多项式消去小素首极圈，降低全窗分母，且与不同研究素数处的原位读数相容。[完整证明](results/R1623-class-polynomials-removing-first-horizontal-poles.md)。

### R1624：Integral Toda sections and inert Frobenius return

原theta Hankel截面满足Toda递推；给出整个惯性Frobenius回返及原点处特纤维Smith形。[完整证明](results/R1624-integral-toda-sections-and-inert-frobenius-return.md)。

### R1623补证：Integral correction over an entire study window

由类多项式自身构造共同整修正，在研究区间内逐位保留三条原读数。[完整证明](results/R1623-class-polynomials-removing-first-horizontal-poles.md)。

### R1623补证：Exponential windows preserving the actual horizontal residues

真实几何周期的有限逆给三核同一指数高度窗，并保持指定原系数的模p值。[完整证明](results/R1623-class-polynomials-removing-first-horizontal-poles.md)。

### R1624补证：The original principal Hankel minor at inert square size

一个逐惯性素数指定的原中央Hankel子式非零、赋值恰为q；明确五个平移块额外Smith亏的条件。[完整证明](results/R1624-integral-toda-sections-and-inert-frobenius-return.md)。

### R1622补证：The actual Cartan row through every order-p CM new quotient

Cartan行在每个精确p阶复乘新商上均有满射分解，指定CM除子剩余等价于实际次数p²同源的Kummer类。[完整证明](results/R1622-a-connected-cartan-cover-testing-the-rational-cm-divisors.md)。

### R1623补证：Sharp cost of the degree of a common horizontal multiplier

在给定次数d和指数高度下，原核共同分母最小对数的主项为cN log(N/d)，上下界同时成立。[完整证明](results/R1623-class-polynomials-removing-first-horizontal-poles.md)。

### R1624补证：A nonzero stride minor with all exterior denominators controlled

有限良素数假设下同一指定主子式非零且外分母可控，尚欠无穷位高度与局部秩亏的严格比较。[完整证明](results/R1624-integral-toda-sections-and-inert-frobenius-return.md)。

### R1625：The integral Hecke order and residual defect of the auxiliary CM quotient

真正Cartan同源在局部恰为一致化元。秩一新商的λ挠Sha维数等于原p挠维数加零或二，差值由原Selmer群在辅助素数的像决定。[完整证明](results/R1625-the-integral-hecke-order-and-residual-defect-of-the-auxiliary-cm-quotient.md)。

### R1623补证：Sharp boundary costs for the actual foreign class polynomials

外素首层类多项式在边界只留单项，结合高度预算得到显式CM乘子可达的精确主项。[完整证明](results/R1623-class-polynomials-removing-first-horizontal-poles.md)。

### R1624补证：All prescribed native places with an integral affine stride

有限良素假设下保住指定本素集合的同一仿射进度可逐项整化，仍有已知非零主子式。[完整证明](results/R1624-integral-toda-sections-and-inert-frobenius-return.md)。

### R1625补证：Many distinct large study primes with exact residual comparison

按文中一般模数平均上界，大素因子及倍点高度给无界研究素数上的真实秩一新商；辅助群λ挠维数恰等于原p挠维数。[完整证明](results/R1625-the-integral-hecke-order-and-residual-defect-of-the-auxiliary-cm-quotient.md)。

### R1626：A prime-degree trace on the original curve for the Cartan residue

实际有理CM除子在具体p次二面体子域中有提升；在原曲线上取迹即得有理剩余类，并分离全体辅助域的共同局部指数。[完整证明](results/R1626-a-prime-degree-trace-on-the-original-curve-for-the-cartan-residue.md)。

### R1626补证：A quadratic discriminant window for the common Heegner index

辅助Cartan商上所有实际有理CM除子的共同λ指数由判别式为O(ℓ²)的有限窗精确取得。[完整证明](results/R1626-a-prime-degree-trace-on-the-original-curve-for-the-cartan-residue.md)。

### R1624补证：The ordinary spectral curve and exact factorial content at all depths

普通原theta的谱覆盖与各层质量确定Mahler主子式的精确阶乘赋值。[完整证明](results/R1624-integral-toda-sections-and-inert-frobenius-return.md)。
