# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：d602da0d6d1d517b89f72e359dc6ebdfce0da2e5

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- [R1635](results/R1635-prescribing-the-first-lifting-form-of-the-actual-cm-quotient.md)–[R1640](results/R1640-all-prescribed-depths-of-the-mixed-pencil.md)。可对任意有限组充分大研究素数同时选择两导子，使各混合阶的初层交替障碍非退化。次数 $p$ 时，辅助有限主部 $C$ 是原 $\Sha[p]$，相对像 $V$ 之余维恰为原主部余秩。待证无穷多个 $p$ 有 $V=C$。次数 $p^j$ 时，原有限部分长度逐一增加 $j$。[实际旋转](notes/2026-12-10-one-rotation-on-a-free-field-selmer-module-recovers-every-original-smith-index-and-the-first-pairing.md) 在自由的 $p^{j+1}$ 层只有两个零 Smith 元是等价检验（每个 $p$ 允许任取 $j$）。R1637–38 是另一方向，负十一混合三阶给实际类；待证其在原有限商上的配对。R1634 的固定强整除列则须证 lcm 超多项式增长。

- [R1627](results/R1627-the-exact-usual-corank-from-two-finite-groups-in-a-dihedral-extension.md)。R1625–26 的秩一商与原有理约化非零时，原主部有限等价于辅助有限主部中次数 $p$ 域相对群的像指数至多 $p$。待证此界在无穷多 $p$ 达到。素因子计数已改用已发表的界；同一 $p$ 有幂次多个联合无交的辅助域。R1630 所有小判别式 Cartan 迹都非挠；负 1511、311 扭曲秩至少三，整行强制零。改用解析秩一的负 71、239 两行。

- [统一的固定水平坐标](notes/2026-12-10-one-horizontal-residue-in-an-algebraic-parameter-for-all-primes-on-the-original-heegner-curve.md)。在判别式十的同一曲线上取原椭圆对数 $G=H_7Z^7+H_{13}Z^{13}+\cdots$，两首项非零。R1605–1608 已去两型同余限制。所有充分大的 $p$，$H_{1+p-\chi_{-3}(p)}$ 在原位置为单位充分给通常主部零；这等价于首个原 Hermite 比赋值一或真实点局部指数一。要证明这种单位在无穷多个 $p$ 发生；它比主目标强。
- [固定七次根坐标](notes/2026-12-10-the-seventh-root-period-the-exact-universal-denominator-and-all-its-leading-blocks-at-every-large-prime.md)。$X=(G/H_7)^{1/7},F=X^6,A=Z/X$。$p=6m+\chi$，整块分母已定。待证无穷多处 $[F^{m-1}]\log A$（分裂）或 $[F^{m-1}]A^{-2}$（惯性）模 $p$ 非零。原曲线与原微分固定。
- R1597–98、R1604、R1609。原主部有限等价于某层原 Tate 类群第三指数小于层数，亦等价于某个 $L,p-\chi\mid n$ 的两行导数比赋值小于 $2(1+v_p n)$。普通处原高度秩给斜率一的增长对数，已保证一对；待排除额外的一次或更高次增长对。
- R1603、R1606–07。普通原一导等价检验包括原固定权二 Serre–Tate 微分的对数矩、反向单射线的对数和加无穷尾、固定有理 theta 芽的中环常数。有限对数项的超越性及非平角的非零不控制完整抵消。其他未付原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

- [原第二层迹零格](results/R1617-the-wild-trace-zero-lattice-at-conductor-squared.md)。惯性 $p$ 取导子 $p^2$ 实际原对数在首驯角的投影 $A$。单位判据等价于 $v_L(A)=p+2$，也等价于野共轭生成整条迹零格。R1615 给深层有号 CM 迹的精确全局分母；要控制原行。R1611 给代数首圈多项式模 $p^2$ 的两型检验。R1612–13 私有双极不能直接给原点非零。
- R1614 的原 theta 逐项 Taylor 商有非零子式和本素整除，缺同一子式全外素分母。R1616 的几何周期商有共同高度界，缺同一个非零子式足够强的坏素整除。

- [R1621](results/R1621-all-prime-powers-and-the-alternating-heegner-scalar.md)。全素数幂实际 Heegner 导数在有理秩二群上的坐标理想为单一交替标量 $(c_p)$，非零即给原通常有限。[三轨道交叉约化](notes/2026-12-10-six-cross-reductions-of-three-heegner-orbits-detect-the-full-alternating-content-at-all-prescribed-prime-powers.md) 在有限域同时读取任意有限模数的全部理想。待证无穷多个 $c_p\ne0$；R1622 给非分裂 Cartan 上的有理 CM 除子检验。R1618 的 Cayley 固定除数给独立的通常有限素数计数等式。

## 新增数学结论

### R1655补证：Exact first integral mixed coefficient

指向最大有限因子的素数给第一非零混合微分的精确阶，长度二时再给局部二位的约束。[完整证明](results/R1655-the-single-conductor-primary-and-asymmetric-cubic.md)。

### R1653补证：Archimedean concentration and first exterior divisors

固定普通素数有无穷层的原标记循环原像在正比例共轭处达到大值，首次外素必须全裂于野层。[完整证明](results/R1653-the-opposite-prime-denominator-of-the-ordinary-tangent.md)。

### R1661：All derivative content at each precision and the normalized length formula

无需末端非零假设，每层的真实导数赋值等于同层全系统公共量加原长度尾和再截断；除公共量后首个非零阶恰为d减一。[完整证明](results/R1661-full-derivative-content-and-the-normalized-length-formula.md)。

### R1662：Primitive layers and the integral cyclic Mordell–Weil lattice

深环类塔的低阶Selmer条件保持，真迹给出各层阶与有限初等因子，在指定消失条件下满整格。[完整证明](results/R1662-primitive-layers-and-the-cyclic-mordell-weil-lattice.md)。

### R1663：The original division quotient and the Robert system

原除法商投到固定Robert系统的增广为四十一，除指定例外为单位。[完整证明](results/R1663-the-original-division-quotient-and-robert-system.md)。

### R1664：A uniformizer from the ordinary cyclic primitive

原循环原像给整环一致化元、全局非幂及精确辅助幂剩余。[完整证明](results/R1664-a-uniformizer-from-the-ordinary-cyclic-primitive.md)。

### R1663补证：Full Robert coordinates along one auxiliary ray

同一辅助射线在所有深度保持Robert真双坐标的满Kummer像。[完整证明](results/R1663-the-original-division-quotient-and-robert-system.md)。

### R1664补证：The full primitive-divisor height at ordinary auxiliary primes

未改循环读数的本原分子高度主项全部由定向全裂的普通辅助素数贡献。[完整证明](results/R1664-a-uniformizer-from-the-ordinary-cyclic-primitive.md)。

### R1665：The first mixed vector as a Cassels–Tate dual

单导子最长因子的交替配对使最低阶混合向量精确对偶于可指定的新局部行，因而能实现每条直线。[完整证明](results/R1665-the-first-mixed-vector-as-a-cassels-tate-dual.md)。

### R1666：A single coefficient ring bounds the total auxiliary length

在同一环逐素切换横向条件，单导子辅助主部长度之和不超过初始阶的两倍；取等推出末端导数非零。[完整证明](results/R1666-the-total-auxiliary-length-in-one-coefficient-ring.md)。

### R1667：The exact common mixed order in the initial lattice

初始迹阶等于辅助主部总长度一半加真实混合导数公共阶；共同阶为偶数，增加恰好原p挠维数个导子可达。[完整证明](results/R1667-the-exact-common-mixed-order-in-the-initial-lattice.md)。

### R1668：One nonzero product stabilizes all depths

任意阶数任意一层有一个非零导数即可固定全部更深层的公共阶；单导子总长度等号在所有合格初始素位同步。[完整证明](results/R1668-one-nonzero-product-stabilizes-all-depths.md)。

### R1664补证：Logarithmic digits on every fixed native stride

原切向零时每条固定步长都以有界间隙出现一阶对数，另一情形各位置线性加深。[完整证明](results/R1664-a-uniformizer-from-the-ordinary-cyclic-primitive.md)。

### R1669：Exact order with one deep and several shallow conductors

不等深度中逐条斜率的真实迹阶与浅层实际混合导数匹配。[完整证明](results/R1669-the-order-with-one-deep-and-several-shallow-conductors.md)。

### R1670：A prescribed class as the whole kernel over a minimum-degree field

三次原始的维四无限情形下，每个原始向量在一个二面体环类域中给出确切限制核与互补范数。[完整证明](results/R1670-a-prescribed-class-as-the-whole-kernel-at-minimum-degree.md)。

### R1671：Full Kummer independence of the ordinary wild orbit

普通循环原像归一后真野轨给出全部Kummer坐标和当地迹零对数格。[完整证明](results/R1671-full-kummer-independence-of-the-ordinary-wild-orbit.md)。

### R1672：Prime auxiliary moduli for the full Robert derivative

几乎每个单辅助素数同时对一组增长的研究素数给出满射线坐标。[完整证明](results/R1672-prime-auxiliary-moduli-for-the-robert-derivative.md)。

### R1673：The ring class norm of the Robert class

满标记换位回到秩零参考，给出真正环类范数的非零性。[完整证明](results/R1673-the-ring-class-norm-of-the-robert-class.md)。
