# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：69f9cc1d8b001a4c7a3a1a00a5402499af93cbc1

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- [原除点域类群](notes/2026-12-10-the-complete-usual-sha-at-every-exponent-in-the-odd-smith-positions-of-the-bare-division-class-groups.md)：$p>37$，R1588 的第 $b$ 层原 Tate 标量商第三、五等奇数位各取两份恰得 $\Sha[p^b]$。待证无穷个 $p$ 各有某层第三指数小于 $b$。
- [同一固定导子的高权比较](notes/2026-12-10-one-fixed-level-higher-weight-form-realizing-whole-usual-selmer-groups-at-arbitrary-simultaneous-depths.md)：同一 $n$ 可同时在任意指定有限素数集、任意指定深度实现原通常 Selmer。全局二阶上同调给所有初等因子。待压低增长对数或惯性处某一权的群阶。
- R1595 的共轭残表示权二伴随在充分大惯性 $p\equiv-1\bmod360$ 有限，$p$ 挠整等于原残 Selmer；普通对应角秩一。继续研究固定参考下的 Heegner 点相对指数。R1591 的非平角非零未给原二导。
- R1590、R1593–1594、R1596 的原普通一导同时可由积分秩、反向单射线原函数分母、特殊纤维迹和有限值表测出。待在无穷 $p$ 排除平凡角色的精确抵消。R1585–1589 的格、主部和矩阵问题仍见缺口表。

## 新增数学结论

### R1600补证：The ordinary companion, its logarithm and its finite quotient

分裂处对调角色的原Katz赋值精确为有限商长加两倍局部点指数。[完整证明](results/R1600-the-integral-orders-at-all-inert-companion-places.md)。

### R1600补证：The opposite companion and the actual toric derivative

反角因子用固定三次CM形式控制，得到两型原曲线真正的环面一导。[完整证明](results/R1600-the-integral-orders-at-all-inert-companion-places.md)。

### R1601：Two original Heegner points on a single cubic twist line

惯性p≡−1模360，目标与参考的真实Heegner点在同一直线上；两点比的赋值精确为目标伴随群半长。[完整证明](results/R1601-two-original-heegner-points-on-a-single-cubic-twist-line.md)。

### R1602：Lifting the original point through powers of the study prime

辅助分裂导子的研究素数幂阶塔上，原点的整除指数统一控制可能消失的阶数。[完整证明](results/R1602-lifting-the-original-point-through-powers-of-the-study-prime.md)。

### R1603：The entire original tangent from one opposite isogeny

普通指定平凡驯角的原一导在全部精度由一条对侧同源的非零核和固定整微分序列计算。[完整证明](results/R1603-the-entire-original-tangent-from-one-opposite-isogeny.md)。

### R1601补证：The primitive reference point on the original neighbor orbit

惯性进行类的参考Heegner点本原，目标点的实际Mordell–Weil指数为有限伴随群半长。[完整证明](results/R1601-two-original-heegner-points-on-a-single-cubic-twist-line.md)。

### R1601补证：The fixed Waldspurger periods of both old differentials

在同一个旧环面和固定角上，参考微分首项非零，目标微分首项严格为零。[完整证明](results/R1601-two-original-heegner-points-on-a-single-cubic-twist-line.md)。

### R1601补证：One fixed horizontal primitive and the first divided coefficient

固定水平原函数的第p+2系数为单位当且仅当目标点指数为一，对应伴随群长二。[完整证明](results/R1601-two-original-heegner-points-on-a-single-cubic-twist-line.md)。

### R1601补证：Horizontal congruences and a global Cartier primitive

全部水平角的首精度返回同一标量；原微分的整体有理原函数只需固定支持。[完整证明](results/R1601-two-original-heegner-points-on-a-single-cubic-twist-line.md)。

### R1603补证：A transcendental logarithmic component of the original tangent

在至少常数倍X/log²X个分裂素数上，对数项与1、log(1+p)在代数数上线性独立；无穷修正仍待控制。[完整证明](results/R1603-the-entire-original-tangent-from-one-opposite-isogeny.md)。

### R1600补证：Fixed clean conjugates and angular differentials in each progression

固定微分在每条相容等差数列上有无穷非零角；正密度惯性类上可指定有限多个固定非原角的整群为零。[完整证明](results/R1600-the-integral-orders-at-all-inert-companion-places.md)。

### R1604：Both exchanged local lines and alternating class group positions

同一原类群的奇数位给高权趋近的整个有限群，偶数位给另线的有限商；交替和是普通点的局部指数。[完整证明](results/R1604-both-exchanged-local-lines-and-alternating-class-group-positions.md)。

### R1603补证：The original doubling changes of center

同一原一导的真实倍二改中心给一批线性独立的无穷尾差。[完整证明](results/R1603-the-entire-original-tangent-from-one-opposite-isogeny.md)。

### R1603补证：Faithful energy at every large split prime

普通大素数的全部本原乘法角色块能量有渐近，移去粗整数与筛条件。[完整证明](results/R1603-the-entire-original-tangent-from-one-opposite-isogeny.md)。

### R1603补证：The least field and torus dimension for the actual number

单一真实对数项所需参数域包含原对侧六旋转商，乘法维数至少线性增长。[完整证明](results/R1603-the-entire-original-tangent-from-one-opposite-isogeny.md)。

### R1605：One quaternionic curve and the actual inert Heegner coefficient

以同一判别式十的曲线承载两条旧微分，把指定系数的判据扩至所有充分大的惯性素数。[完整证明](results/R1605-one-quaternionic-curve-and-the-actual-inert-heegner-coefficient.md)。

### R1606：The exact split logarithm of the original Heegner point

原指定普通环面点的局部指数为秩一有限商半长加本原点局部指数，第p个水平系数为单位时原通常主部零。[完整证明](results/R1606-the-exact-split-logarithm-of-the-original-heegner-point.md)。

### R1607：The common spectral primitive of the actual ordinary cylinders

真实测度各剩余类全部负矩的指数变换同时代数独立，无穷尾的预解式满足固定微分方程。[完整证明](results/R1607-the-common-spectral-primitive-of-the-actual-ordinary-cylinders.md)。

### R1605补证：The primitive seventh-power point

共同第七角的两个高权中心都非零，原七次投影点在所有大惯性素数局部本原。[完整证明](results/R1605-one-quaternionic-curve-and-the-actual-inert-heegner-coefficient.md)。

### R1605补证：The thirteenth angle and the surviving rotation types

全旧标原微分的两个最小非零旋转阶为七与十三。[完整证明](results/R1605-one-quaternionic-curve-and-the-actual-inert-heegner-coefficient.md)。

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
