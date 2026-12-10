# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：22834cfdc8e27d51ca96d6aff2694c9b8ce3ef3b

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- [原除点域类群](notes/2026-12-10-the-complete-usual-sha-at-every-exponent-in-the-odd-smith-positions-of-the-bare-division-class-groups.md)：$p>37$，R1588 的第 $b$ 层原 Tate 标量商第三、五等奇数位各取两份恰得 $\Sha[p^b]$。待证无穷个 $p$ 各有某层第三指数小于 $b$。
- [同一固定导子的高权比较](notes/2026-12-10-one-fixed-level-higher-weight-form-realizing-whole-usual-selmer-groups-at-arbitrary-simultaneous-depths.md)：同一 $n$ 可同时在任意指定有限素数集、任意指定深度实现原通常 Selmer。全局二阶上同调给所有初等因子。待压低增长对数或惯性处某一权的群阶。
- R1595 的共轭残表示权二伴随在充分大惯性 $p\equiv-1\bmod360$ 有限，$p$ 挠整等于原残 Selmer；普通对应角秩一。继续研究固定参考下的 Heegner 点相对指数。R1591 的非平角非零未给原二导。
- R1590、R1593–1594、R1596 的原普通一导同时可由积分秩、反向单射线原函数分母、特殊纤维迹和有限值表测出。待在无穷 $p$ 排除平凡角色的精确抵消。R1585–1589 的格、主部和矩阵问题仍见缺口表。

## 新增数学结论

### R1596补证：Two conjugate translation lattices and the improved ray bound

保留磁平移及相反格后，固定p的原一阶循环原函数全共轭界改进为N^(1/6)log N；h=2的本原归一值有绝对O(√p)界。[完整证明](results/R1596-finite-linear-ray-sums-and-the-two-prime-graph-moment.md)。

### R1597：One fixed-level form at arbitrary simultaneous depths

原固定导子无新分歧的单个高权形式可同时实现任意指定有限素数集、各指定深度的全部通常Selmer；模p自灭线通过两维双曲格唯一提升。[完整证明](results/R1597-one-fixed-level-form-for-simultaneous-usual-selmer-groups.md)。

### R1598：The whole usual Sha from the odd positions of bare class groups

p>37时原普通类群标量商的第三、五等奇数位各取两份，精确恢复原Sha[p^b]。有某层第三指数小于b，当且仅当整个通常主部有限。[完整证明](results/R1598-the-odd-smith-positions-of-the-original-division-class-groups.md)。

### R1597补证：All elementary divisors from one global matrix

任一约化类型下全局二阶矩阵的奇数位给出高权群所有初等因子；增长对的数目是原通常余秩的一半。[完整证明](results/R1597-one-fixed-level-form-for-simultaneous-usual-selmer-groups.md)。

### R1597补证：Absolute inert orders and the Smith slopes

惯性处全群长为原有符号商在对应权点赋值的两倍，全部增长对斜率和等于该商在原点的阶。[完整证明](results/R1597-one-fixed-level-form-for-simultaneous-usual-selmer-groups.md)。

### R1598补证：Every weight at every exponent from the original class groups

同一除点域的原类群无需增加导子，按角色换标即可在任意层同时恢复各高权群和原曲线群。[完整证明](results/R1598-the-odd-smith-positions-of-the-original-division-class-groups.md)。

### R1596补证：Complex tame values in every small angular coset

有界对数阶子群每个相容陪集均有至少常数倍√p/g个复非零原值。[完整证明](results/R1596-finite-linear-ray-sums-and-the-two-prime-graph-moment.md)。

### R1596补证：Finite-field support on the first ordinary ray

真实首层的剩余域矩阵在小谱假设下给出曲面交点矛盾。[完整证明](results/R1596-finite-linear-ray-sums-and-the-two-prime-graph-moment.md)。

### R1596补证：The residue-field logarithmic derivative at each tame angle

逐剩余类计算原一阶对数矩，得大量原测度的单位一导。[完整证明](results/R1596-finite-linear-ray-sums-and-the-two-prime-graph-moment.md)。

### R1596补证：A near square root bound for the derivative spectrum

真一导单位驯角至少为常数倍√p/log^(7/2+ε)p；仍未指定平凡角。[完整证明](results/R1596-finite-linear-ray-sums-and-the-two-prime-graph-moment.md)。

### R1599：The fourth derivative at every nontrivial angle

含原曲线的真正张量在每一非平角复阶四，四因子p进阶为原曲线阶加二。[完整证明](results/R1599-the-fourth-derivative-at-every-nontrivial-angle.md)。

### R1600：The integral orders at all inert companion places

充分大p≡−1模360时所有伴随系数位的群长和至多为(1/4+o(1))φ(p+1)，指定位置仍可能超出二。[完整证明](results/R1600-the-integral-orders-at-all-inert-companion-places.md)。

### R1597补证：The exact ordinary order and one common Hermite test

分裂处全群长为原导数赋值的两倍；两型原主部有限均等价于某个允许权的固定两行比赋值严格小于两倍深度。[完整证明](results/R1597-one-fixed-level-form-for-simultaneous-usual-selmer-groups.md)。

### R1599补证：A split auxiliary conductor and independent leading factors

同一旧三次CM因子可引入分裂辅助导子，在去除原椭圆因子后得到独立的首系数。[完整证明](results/R1599-the-fourth-derivative-at-every-nontrivial-angle.md)。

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
