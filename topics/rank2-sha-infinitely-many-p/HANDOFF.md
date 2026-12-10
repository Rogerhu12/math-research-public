# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：21ac7f4dddcf98825fcfa3a5cf01d27ce9b570fb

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

### R1634：One strongly divisible denominator sequence from two fixed divisors

整数取值的两个固定除数给两型统一强整除列；最小公倍数的对数增长指数恰为通常有限的素数总数。[完整证明](results/R1634-a-strongly-divisible-sequence-from-two-fixed-divisors.md)。

### R1633补证：The exact negative index and full quadratic primaries

负商的缺维恰等于扭曲有理秩减一加原主部余秩；负71、239在同一批二面体域上的主部全部为零。[完整证明](results/R1633-two-forced-zero-rows-and-two-rank-one-negative-rows.md)。

### R1635：Arbitrary first lifting forms on the strict Selmer hyperplane

在原Selmer群任选非零行，可用正密度导子同时指定其核上任意交替形式为实际CM商的第二层提升障碍。[完整证明](results/R1635-prescribing-the-first-lifting-form-of-the-actual-cm-quotient.md)。

### R1636：Prescribed capitulation modulo divisibles and the exact Selmer trace

对任意剩余线R可预设限制在去可除商上的核，其辅助可除p挠的迹恰为R与原可除部分的交。[完整证明](results/R1636-prescribed-capitulation-and-the-exact-selmer-trace.md)。

### R1636补证：The exact shift of all reduced elementary divisors

有限部分每对长度加一，唯指定直线在有限部分非零时一对不变；两域有限层Selmer群阶之比恰为一或p²。[完整证明](results/R1636-prescribed-capitulation-and-the-exact-selmer-trace.md)。

### R1632补证：The full Galois group and the old cubic markings

第七Toda除子的全单项群与原三次标记独立，得到每种旧标记下的同时单根分布。[完整证明](results/R1632-the-simple-nontorsion-points-of-the-fixed-seventh-toda-divisor.md)。

### R1632补证：The two Schur complements and the fixed old residues

普通Hankel阵两端余子式给出原逆质量读数，并将首回返写到固定旧极点。[完整证明](results/R1632-the-simple-nontorsion-points-of-the-fixed-seventh-toda-divisor.md)。

### R1634补证：Short CM directions and a convergent double difference

两型固定除数可用次临界短方向实现，真实二差分解在整平面绝对正常收敛。[完整证明](results/R1634-a-strongly-divisible-sequence-from-two-fixed-divisors.md)。

### R1637：The divided trace on every two-prime mixed field

双素每一非轴斜率的真实整商在两处分歧素数有精确交叉约化。[完整证明](results/R1637-the-integral-divided-trace-in-the-two-prime-mixed-fields.md)。

### R1638：Two visible original classes from the third cyclic digit

第三位在全部斜率上给出原通常Sha的两条实际类组成的二次族，任一非零则至少p减二个斜率非零。[完整证明](results/R1638-the-third-cyclic-digit-and-two-visible-original-classes.md)。

### R1634补证：Small CM directions of Gaussian order

短方向的二差实现高斯阶，额外分母与本素固定除数互素。[完整证明](results/R1634-a-strongly-divisible-sequence-from-two-fixed-divisors.md)。

### R1634补证：Concentrating the critical type in one fixed CM direction

固定范十三方向承载唯一临界型原像；真实二差及低阶余项给出临界盘均方下界。[完整证明](results/R1634-a-strongly-divisible-sequence-from-two-fixed-divisors.md)。

### R1638补证：The mixed lifting obstruction on the two third-order classes

实际第三阶两类满足公共核上的混合提升矩阵约束。[完整证明](results/R1638-the-third-cyclic-digit-and-two-visible-original-classes.md)。

### R1638补证：Prescribed absolute and relative mixed lifting forms

同一新导子可同时指定各绝对配对及另一配对的差，在正群维四时压到一维。[完整证明](results/R1638-the-third-cyclic-digit-and-two-visible-original-classes.md)。
