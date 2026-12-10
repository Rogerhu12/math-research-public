# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：62ab383f840f713cadccb8a2bbb724f262b1155a

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- [R1627](results/R1627-the-exact-usual-corank-from-two-finite-groups-in-a-dihedral-extension.md)。R1625–26 的秩一商与原有理约化非零时，原主部有限等价于辅助有限主部中次数 $p$ 域相对群的像指数至多 $p$。待证此界在无穷多 $p$ 达到。素因子计数已改用已发表的界；同一 $p$ 有幂次多个联合无交的辅助域。R1630 所有小判别式 Cartan 迹都非挠；负 1511、311 扭曲秩至少三，整行强制零。改用解析秩一的负 71、239 两行。

- [统一的固定水平坐标](notes/2026-12-10-one-horizontal-residue-in-an-algebraic-parameter-for-all-primes-on-the-original-heegner-curve.md)。在判别式十的同一曲线上取原椭圆对数 $G=H_7Z^7+H_{13}Z^{13}+\cdots$，两首项非零。R1605–1608 已去两型同余限制。所有充分大的 $p$，$H_{1+p-\chi_{-3}(p)}$ 在原位置为单位充分给通常主部零；这等价于首个原 Hermite 比赋值一或真实点局部指数一。要证明这种单位在无穷多个 $p$ 发生；它比主目标强。
- [固定七次根坐标](notes/2026-12-10-the-seventh-root-period-the-exact-universal-denominator-and-all-its-leading-blocks-at-every-large-prime.md)。$X=(G/H_7)^{1/7},F=X^6,A=Z/X$。$p=6m+\chi$，整块分母已定。待证无穷多处 $[F^{m-1}]\log A$（分裂）或 $[F^{m-1}]A^{-2}$（惯性）模 $p$ 非零。原曲线与原微分固定。
- R1597–98、R1604、R1609。原主部有限等价于某层原 Tate 类群第三指数小于层数，亦等价于某个 $L,p-\chi\mid n$ 的两行导数比赋值小于 $2(1+v_p n)$。普通处原高度秩给斜率一的增长对数，已保证一对；待排除额外的一次或更高次增长对。
- R1603、R1606–07。普通原一导等价检验包括原固定权二 Serre–Tate 微分的对数矩、反向单射线的对数和加无穷尾、固定有理 theta 芽的中环常数。有限对数项的超越性及非平角的非零不控制完整抵消。其他未付原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

- [原第二层迹零格](results/R1617-the-wild-trace-zero-lattice-at-conductor-squared.md)。惯性 $p$ 取导子 $p^2$ 实际原对数在首驯角的投影 $A$。单位判据等价于 $v_L(A)=p+2$，也等价于野共轭生成整条迹零格。R1615 给深层有号 CM 迹的精确全局分母；要控制原行。R1611 给代数首圈多项式模 $p^2$ 的两型检验。R1612–13 私有双极不能直接给原点非零。
- R1614 的原 theta 逐项 Taylor 商有非零子式和本素整除，缺同一子式全外素分母。R1616 的几何周期商有共同高度界，缺同一个非零子式足够强的坏素整除。

- [R1621](results/R1621-all-prime-powers-and-the-alternating-heegner-scalar.md)。全素数幂实际 Heegner 导数在有理秩二群上的坐标理想为单一交替标量 $(c_p)$，非零即给原通常有限。[三轨道交叉约化](notes/2026-12-10-six-cross-reductions-of-three-heegner-orbits-detect-the-full-alternating-content-at-all-prescribed-prime-powers.md) 在有限域同时读取任意有限模数的全部理想。待证无穷多个 $c_p\ne0$；R1622 给非分裂 Cartan 上的有理 CM 除子检验。R1618 的 Cayley 固定除数给独立的通常有限素数计数等式。

## 新增数学结论

### R1626：A prime-degree trace on the original curve for the Cartan residue

实际有理CM除子在具体p次二面体子域中有提升；在原曲线上取迹即得有理剩余类，并分离全体辅助域的共同局部指数。[完整证明](results/R1626-a-prime-degree-trace-on-the-original-curve-for-the-cartan-residue.md)。

### R1626补证：A quadratic discriminant window for the common Heegner index

辅助Cartan商上所有实际有理CM除子的共同λ指数由判别式为O(ℓ²)的有限窗精确取得。[完整证明](results/R1626-a-prime-degree-trace-on-the-original-curve-for-the-cartan-residue.md)。

### R1624补证：The ordinary spectral curve and exact factorial content at all depths

普通原theta的谱覆盖与各层质量确定Mahler主子式的精确阶乘赋值。[完整证明](results/R1624-integral-toda-sections-and-inert-frobenius-return.md)。

### R1627：The exact usual corank from two finite groups in a dihedral extension

同一p次域上相对Sha像嵌入秩一新商的有限主部，指数的以p为底对数舍去奇偶一位恰为原通常主部余秩；指数至多p当且仅当原主部有限。[完整证明](results/R1627-the-exact-usual-corank-from-two-finite-groups-in-a-dihedral-extension.md)。

### R1627补证：The reference over both common dihedral fields

同一批辅助域中参考曲线的整个通常主部为零；两曲线迹零格的局部约化分别满与零。[完整证明](results/R1627-the-exact-usual-corank-from-two-finite-groups-in-a-dihedral-extension.md)。

### R1624补证：The exact product and the ordinary block law

原加性质量的全乘积是显式单位，原Hankel子式的普通分块在密度一研究素数上同时传递。[完整证明](results/R1624-integral-toda-sections-and-inert-frobenius-return.md)。

### R1628：A bounded dual Hermite reading for both study types

两型格的单一对偶读数同时有原全素分母、统一有界实值及超指数衰减尾项。[完整证明](results/R1628-a-bounded-dual-hermite-reading-for-both-study-types.md)。

### R1629：A fixed Bernoulli sum detecting ordinary primes

同一个固定Bernoulli部分和在分裂七模十二类保留指定深度的原分母，并有显式双Lambert变换。[完整证明](results/R1629-a-fixed-bernoulli-sum-detecting-ordinary-primes.md)。

### R1625补证：Published average bounds and large families at each retained prime

用已发表的一般模数估计移去新预印本输入；每个留下的研究素数又有幂次多个联合无交的辅助扩张。[完整证明](results/R1625-the-integral-hecke-order-and-residual-defect-of-the-auxiliary-cm-quotient.md)。

### R1624补证：The ordinary Frobenius return as a complete section

普通Frobenius回返推广到整条椭圆曲线，确定谱范数、迹方向及刚化常数。[完整证明](results/R1624-integral-toda-sections-and-inert-frobenius-return.md)。

### R1628补证：The forced denominators at every native position

两型忠实对偶提升的所有本素位置都有精确强制赋值，低项亦带深分母。[完整证明](results/R1628-a-bounded-dual-hermite-reading-for-both-study-types.md)。

### R1630：Simultaneous small quadratic fields and many conductors at each study prime

固定负点与小判别式域族在幂次多个导子上一同读取交替标量；每一行的剩余零性相同。[完整证明](results/R1630-many-small-quadratic-fields-and-many-independent-conductors.md)。

### R1631：A single class-number-one Heegner orbit and its paired cyclic derivatives

固定负十一扭曲的解析秩一与局部原始性给出单个轨道的奇偶导数成对消失，第一对任一非零即给原主部零。[完整证明](results/R1631-one-class-number-one-orbit-and-paired-cyclic-derivatives.md)。

### R1630补证：Every Cartan trace is nontorsion up to the cube-root discriminant bound

变判别式正号平均证明整个立方根窗口内指定Cartan迹全部非挠；待排除同一素处全部可除。[完整证明](results/R1630-many-small-quadratic-fields-and-many-independent-conductors.md)。

### R1628补证：Preserving an entire interval in one small real reading

一个有理实尾同时保留整段局部系数并有逐素精确的低和分母，待控外部代价。[完整证明](results/R1628-a-bounded-dual-hermite-reading-for-both-study-types.md)。

### R1632：The 630 simple nontorsion points of the fixed seventh Toda divisor

固定第七Toda截面的630个零点皆简单非挠，模旋转后为单一不可约轨道。[完整证明](results/R1632-the-simple-nontorsion-points-of-the-fixed-seventh-toda-divisor.md)。

### R1631补证：The exact order-p orbit is nontorsion

固定单点的精确p阶迹在保留的配对上非挠，排除无穷阶亏。[完整证明](results/R1631-one-class-number-one-orbit-and-paired-cyclic-derivatives.md)。

### R1631补证：A nonzero middle derivative and the joint lattice

Gauss和及高度下界把亏损压到半层以下，在同一合成域中保留同时格。[完整证明](results/R1631-one-class-number-one-orbit-and-paired-cyclic-derivatives.md)。

### R1632补证：Independent CM directions on one torsion grid

真实第七截面的105个标的相互正交且复乘独立；同一辅助核上有同时简单零。[完整证明](results/R1632-the-simple-nontorsion-points-of-the-fixed-seventh-toda-divisor.md)。

### R1633：Two forced zero rows and two rank-one negative rows

负311、1511扭曲有三个独立点，原交替标量恒零；负71、239扭曲解析秩恰一，保留后一对原非零检验。[完整证明](results/R1633-two-forced-zero-rows-and-two-rank-one-negative-rows.md)。
