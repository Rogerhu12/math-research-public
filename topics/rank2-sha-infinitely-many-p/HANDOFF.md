# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：7f805e237212b9345864b5f99259a8068e7e978f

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

### R1639：All original residual classes on a pencil of elementary finite Sha groups

任意有限组充分大的研究素数共用两个导子；所有混合商的有限主部均恰是原p挠，且相对像满当且仅当原主部有限。[完整证明](results/R1639-the-elementary-pencil-realizing-the-original-residual-group.md)。

### R1640：All prescribed depths of the mixed pencil

同一有限组研究素数可同时任取深度；每层新商主部被一致化元消去，原有限部分各循环因子逐层加长一位。[完整证明](results/R1640-all-prescribed-depths-of-the-mixed-pencil.md)。

### R1641：One progression avoiding the seventh Toda poles at every depth

普通素数的一个固定同余类上第七商所有本素层避极；给出奇异和非奇异小块放大后的秩。[完整证明](results/R1641-one-progression-avoiding-all-native-seventh-toda-poles.md)。

### R1642：Simultaneous exterior Smith factors of one stride array

同一原始矩形在一批外素的全部Smith因子精确，并给出主项。[完整证明](results/R1642-simultaneous-exterior-smith-factors-of-an-original-stride-array.md)。

### R1642补证：A single finite column compression for the full exterior denominator

一枚实际代数行列式同时实现所有指定素位的最小赋值，保留完整外部分母。[完整证明](results/R1642-simultaneous-exterior-smith-factors-of-an-original-stride-array.md)。

### R1643：One rotation on a free Selmer module and its first pairing

次数p的第一旋转矩阵由原Cassels–Tate配对确定；更深实际算子读出原全部截断Smith指数。[完整证明](results/R1643-one-rotation-and-the-original-smith-indices.md)。

### R1644：The perfect finite trace-kernel pairing in all depths

整座塔的辅助迹零商主部是自由有限模；实际交替型Pfaffian非零恰等于原主部有限且长度小于深度的两倍。[完整证明](results/R1644-a-perfect-finite-trace-kernel-pairing-with-no-rational-zeroes.md)。

### R1638补证：Many true mixed traces and the original residual group

长Kummer轨使许多斜率的真实Heegner迹非挠并限制其指数。原Selmer维四时，指定混合商的主部为两条剩余线，原p挠在一个共同合成域消失。[完整证明](results/R1638-the-third-cyclic-digit-and-two-visible-original-classes.md)。

### R1634补证：The full Gaussian spectrum in each original Hermite progression

同一固定整函数在原同余类的完整高斯谱与两类素数的真赋值相接。[完整证明](results/R1634-a-strongly-divisible-sequence-from-two-fixed-divisors.md)。

### R1641补证：The total exterior denominator on each original division layer

第七返回值固定极点的椭圆整除列给出原Schur质量的总外部分母及所有阶数单个子式的同时上界。[完整证明](results/R1641-one-progression-avoiding-all-native-seventh-toda-poles.md)。

### R1645：Both full primary signs and the reverse rotation

原Selmer维四的真实混合域上，负号主部为两条有限线，正号主部同构于原群；从正号到负号的旋转非零恰当且仅当原群有限。[完整证明](results/R1645-both-primary-signs-and-the-reverse-rotation.md)。

### R1646：Simultaneous index preservation and the third conductor

长轨顶位保留原指数上界；指数二时两条三阶类给出原p挠基。再加一导子可以同时取得真非挠迹和迹零簇主部零。[完整证明](results/R1646-the-top-digit-and-a-third-heegner-conductor.md)。
