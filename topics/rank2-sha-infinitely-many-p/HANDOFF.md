# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：2d692a2ace49d8e413e117caf3f6e7a317944761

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

### R1648：A fixed elliptic difference extension and the exact central spectral density

范十三差分扩张三列代数独立，原同余类临界中心谱密度为四分之七。[完整证明](results/R1648-the-fixed-elliptic-difference-extension-and-central-density.md)。

### R1649：The additive convolution and the translated ordinary tangent

原切向对数的所有非平凡频率赋值与整体外部Smith因子精确可得，并控制中心平移的精度。[完整证明](results/R1649-the-additive-convolution-and-translated-ordinary-tangent.md)。

### R1646补证：The three-prime Kolyvagin class from finite localization

两旧导子的一阶提升障碍和新导子处局部值给出标准三素导数；旧指数二且两型独立时覆盖原剩余群的每条线。[完整证明](results/R1646-the-top-digit-and-a-third-heegner-conductor.md)。

### R1650：The full three-conductor primaries and the exact localization depth

三导子所有好斜率的通常主部有同一表示。允许的正号局部线可整体实现恰等于原主部有限，且非零局部化所需阶数恰比原指数多一层。[完整证明](results/R1650-the-three-conductor-primaries-and-the-localization-depth.md)。

### R1649补证：The complete tame average of the translated tangent

从两个不同单位平移恢复原切向前两位，并确定驯平均卷积模平方的完整格。[完整证明](results/R1649-the-additive-convolution-and-translated-ordinary-tangent.md)。

### R1648补证：Individual translates and the two unit coordinates

十三同源各平移与逐层相位明确，原导数化为固定二次域两单位坐标的对数导数差。[完整证明](results/R1648-the-fixed-elliptic-difference-extension-and-central-density.md)。

### R1651：A no-loss Heegner flag in every residual dimension

任意剩余维数下，真实初始阶给出原Sha[p]维数上界；指数不增的导子旗标逐次给出一组基及末端迹零簇的整个主部消失。[完整证明](results/R1651-a-no-loss-heegner-flag-in-every-residual-dimension.md)。

### R1652：Terminal Heegner lines and the exact localization rank

原p挠维数为n时至少实现p的n减一次方条末端线；正号的全局可达局部维数为n减原余秩再减该线在有限商的维数。[完整证明](results/R1652-terminal-heegner-lines-and-the-exact-localization-rank.md)。

### R1653：The opposite-prime denominator of the original ordinary tangent

同一原切向数的对侧分母精确给出全部μ与λ，利用Lucas逐位展开确定首指数。[完整证明](results/R1653-the-opposite-prime-denominator-of-the-ordinary-tangent.md)。

### R1648补证：Two original thirteen-orbits and the nineteen comparison

固定四次单位的对数非零，但其十九端几何范数和原行算子不同。[完整证明](results/R1648-the-fixed-elliptic-difference-extension-and-central-density.md)。

### R1653补证：The absolute height of a single fixed-field product

全部取向与原真射线的固定域乘积高度有两种精确增长率，分别检测原切向零与非零。[完整证明](results/R1653-the-opposite-prime-denominator-of-the-ordinary-tangent.md)。

### R1654：The terminal negative Cassels–Tate form is the old local graph

末端负号主部上的完美交替配对等于旧局部横向与有限部分的配对和，保留全局余链修正。[完整证明](results/R1654-the-terminal-negative-cassels-tate-form.md)。

### R1655：The single-conductor finite group and the asymmetric cubic

单导子高位配对限制全部有限长度，指数二时给出全群，并判别非对称三阶类消失。[完整证明](results/R1655-the-single-conductor-primary-and-asymmetric-cubic.md)。

### R1656：One determinant for the three-prime classes

正号维四时同一行列式标定三素类；共同非零时单导子有限长度达到上界。[完整证明](results/R1656-one-determinant-for-the-three-prime-classes.md)。

### R1657：The exact real quadratic unit and the physical two-axis operator

十三双轴乘积为固定实二次单位的负二十四次幂；同权加性算子给回原行的显式倍数。[完整证明](results/R1657-the-real-quadratic-unit-and-the-two-axis-operator.md)。

### R1656补证：Strict decrease from a higher single-conductor elementary divisor

若单导子最大有限长度至少四，则至少p减二再减原阶个混合斜率的真实指数降至少二。[完整证明](results/R1656-one-determinant-for-the-three-prime-classes.md)。

### R1657补证：Two nonzero logarithmic coefficients on the physical grid

两个实际有权对数均非零，原行与混合整行的一导不能同零，附项仍在伴随成分。[完整证明](results/R1657-the-real-quadratic-unit-and-the-two-axis-operator.md)。
