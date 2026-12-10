# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：6f0ed323f5dcf4f60b872636313d8bd5d09d64bc

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- [统一的固定水平坐标](notes/2026-12-10-one-horizontal-residue-in-an-algebraic-parameter-for-all-primes-on-the-original-heegner-curve.md)。在判别式十的同一曲线上取原椭圆对数 $G=H_7Z^7+H_{13}Z^{13}+\cdots$，两首项非零。R1605–1608 已去两型同余限制。所有充分大的 $p$，$H_{1+p-\chi_{-3}(p)}$ 在原位置为单位充分给通常主部零；这等价于首个原 Hermite 比赋值一或真实点局部指数一。要证明这种单位在无穷多个 $p$ 发生；它比主目标强。
- [固定七次根坐标](notes/2026-12-10-the-seventh-root-period-the-exact-universal-denominator-and-all-its-leading-blocks-at-every-large-prime.md)。$X=(G/H_7)^{1/7},F=X^6,A=Z/X$。$p=6m+\chi$，整块分母已定。待证无穷多处 $[F^{m-1}]\log A$（分裂）或 $[F^{m-1}]A^{-2}$（惯性）模 $p$ 非零。原曲线与原微分固定。
- R1597–98、R1604、R1609。原主部有限等价于某层原 Tate 类群第三指数小于层数，亦等价于某个 $L,p-\chi\mid n$ 的两行导数比赋值小于 $2(1+v_p n)$。普通处原高度秩给斜率一的增长对数，已保证一对；待排除额外的一次或更高次增长对。
- R1603、R1606–07。普通原一导等价检验包括原固定权二 Serre–Tate 微分的对数矩、反向单射线的对数和加无穷尾、固定有理 theta 芽的中环常数。有限对数项的超越性及非平角的非零不控制完整抵消。其他未付原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 新增数学结论

### R1606补证：Real old vectors and the single-place comparison

固定真实结构给两原水平微分与两行Hermite导数的逐权交叉平方。[完整证明](results/R1606-the-exact-split-logarithm-of-the-original-heegner-point.md)。

### R1606补证：The full ordinary Hecke depletion and the integral Mellin square

普通Serre–Tate微分的去Euler测度平方比与原Katz比分歧仅为常单位和一次群元平移。[完整证明](results/R1606-the-exact-split-logarithm-of-the-original-heegner-point.md)。

### R1606补证：The first Hermite ratio in either reduction type

两型首个Hermite比赋值减一等于目标水平系数赋值；比值赋值为一充分给原主部零。[完整证明](results/R1606-the-exact-split-logarithm-of-the-original-heegner-point.md)。

### R1607补证：The actual Cauchy singularities

Cauchy导数在原单位集的每个缩放点上有不可移奇性，至各代数对数极点的距离由真实同源给出。[完整证明](results/R1607-the-common-spectral-primitive-of-the-actual-ordinary-cylinders.md)。

### R1607补证：One fixed theta germ and its exterior Euler formula

同一有理未除阶乘的形式芽给真实外域差，固定非零参数的径向收敛测出原一导消失。[完整证明](results/R1607-the-common-spectral-primitive-of-the-actual-ordinary-cylinders.md)。

### R1607补证：The middle annulus and unramified samples

同支中环常数项返回原一导，未分歧驯取样随阶给增长的精度。[完整证明](results/R1607-the-common-spectral-primitive-of-the-actual-ordinary-cylinders.md)。

### R1608：One elliptic coordinate for the full conductor-one field

所有充分大素数适用同一原点判据；一个真实目标椭圆坐标生成全首层，整数环统一至多损失七位。[完整证明](results/R1608-one-elliptic-coordinate-for-the-full-conductor-one-field.md)。

### R1609：Simple Smith pairs and the ordinary anticyclotomic height rank

普通处高权群中斜率一的增长对数恰为原反圆周高度秩的一半，至少有一对，无须假设原通常主部有限。[完整证明](results/R1609-simple-smith-pairs-and-the-ordinary-anticyclotomic-height-rank.md)。

### R1605补证：Joint shifted angular means and true minors

固定相容步长上原水平角有平移平方平均及全固定尺寸行列式均值。[完整证明](results/R1605-one-quaternionic-curve-and-the-actual-inert-heegner-coefficient.md)。

### R1607补证：Three fixed translates and exact tame depth

同一中环在三个固定单位平移上的最小赋值精确测出截断到半圈长度的真实一导赋值。[完整证明](results/R1607-the-common-spectral-primitive-of-the-actual-ordinary-cylinders.md)。

### R1607补证：The full phase in fixed Kloosterman sums

固定Kloosterman和的根单位相位给原普通一导，奇频与二幂筛给任意精度。[完整证明](results/R1607-the-common-spectral-primitive-of-the-actual-ordinary-cylinders.md)。

### R1608补证：The same fixed residue in one algebraic coordinate for every prime

原固定代数坐标上第p−1项同时检测两型水平单位；保留原两水平周期分母。[完整证明](results/R1608-one-elliptic-coordinate-for-the-full-conductor-one-field.md)。

### R1608补证：The full Cartier test on a fixed hyperelliptic curve

全部原残值等价于固定超椭圆曲线的真实全Cartier像非零；输入微分仍随素数改变。[完整证明](results/R1608-one-elliptic-coordinate-for-the-full-conductor-one-field.md)。

### R1610：The seventh-root period and every leading denominator block

以原椭圆对数七次根作参数，同一固定周期比组合的全公分母和每块首精度均已精确确定；指定末位仍须证明。[完整证明](results/R1610-the-seventh-root-period-and-every-leading-denominator-block.md)。

### R1608补证：Two Kummer functions on the original Shimura curve

普通处真实Igusa类与目标椭圆函数给原曲线上的有理Cartier读数。[完整证明](results/R1608-one-elliptic-coordinate-for-the-full-conductor-one-field.md)。

### R1607补证：One rational center for simultaneous logarithm approximations

移六阶导数比同时归一化所有指定普通位，真实整数的整除深度与有限分母可精确计算。[完整证明](results/R1607-the-common-spectral-primitive-of-the-actual-ordinary-cylinders.md)。

### R1611：Unweighted algebraic traces of the actual neighbors

首圈邻点的无权代数迹在普通处用负p次幂、惯性处用正p次幂；每一位真实点指数都可用次数线性增长的多项式读取。[完整证明](results/R1611-unweighted-algebraic-traces-of-the-actual-neighbors.md)。

### R1611补证：A uniform bound on the digits needed from the single elliptic polynomial

仅目标点的无标号多项式模p^8或p^9即可检验局部指数是否为一，全部精度以固定额外七或八位恢复。[完整证明](results/R1611-unweighted-algebraic-traces-of-the-actual-neighbors.md)。

### R1612：The Hasse line and the supersingular horizontal coefficient

惯性处原曲线的Hasse线与有理原函数移去两水平分母，Cartier读数可限制极支撑。[完整证明](results/R1612-the-hasse-line-and-the-supersingular-horizontal-coefficient.md)。

### R1613：Seven independent periods for the actual Cartier test

真实七支的几何投影单值群是七因子全乘积，投影周期无有限阶线性微分方程。[完整证明](results/R1613-seven-independent-periods-for-the-actual-cartier-test.md)。

### R1613补证：Independent Igusa towers in the study characteristic

密度一的研究素数上每一支有任意固定多个私有超奇异点，真实Igusa塔几何像为全乘积，Hasse对数导数行无有界复杂度关系。[完整证明](results/R1613-seven-independent-periods-for-the-actual-cartier-test.md)。

### R1614：Exact inert factorial content and the collective cost of the reference

精确提取原theta导数的惯性阶乘因子与各尾段公因数，给出移六阶已知因子的共同清分母代价。[完整证明](results/R1614-exact-inert-factorial-content-and-collective-reference-cost.md)。

### R1611补证：All subcritical horizontal constants as Hecke means

首圈邻点平均模p恰为全部低于分歧次数的水平常数项；两型原检验只需代数参数的首圈多项式模p²。[完整证明](results/R1611-unweighted-algebraic-traces-of-the-actual-neighbors.md)。

### R1615：Exact pole lattices for signed CM traces at every depth

在固定原曲线上，水平常数项加上至第h层的有号CM和，在所有单极点全局函数上的值理想恰有指数h−⌊(N+S_h)/e_{h+1}⌋。[完整证明](results/R1615-exact-pole-lattices-for-signed-cm-traces-at-every-depth.md)。

### R1613补证：The original quadratic Cartier values and private double poles

七支二次微分在原点的值精确读惯性目标平方；密度一各支有任意固定多个私有双极，尚缺原点非零。[完整证明](results/R1613-seven-independent-periods-for-the-actual-cartier-test.md)。

### R1614补证：A common quotient of two original Taylor coefficients

原theta相差六阶的Taylor系数商在两型同时保有原有限性判据，已有必非零子式和本素整除，仍缺该子式的其余分母界。[完整证明](results/R1614-exact-inert-factorial-content-and-collective-reference-cost.md)。
