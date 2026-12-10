# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：445f377b5dfefaec4727d9aee9b27f0b85cf116b

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- 分裂辅助素位。[R1689](results/R1689-arbitrary-ordinary-selmer-functionals-at-acyclic-split-primes.md) 给全部指定泛函，R1690 两条旋转像之交恰为原 $T[p^a]$。R1691 与[极化](notes/2026-12-10-one-integral-split-scalar-and-simultaneous-square-divisibility-of-all-tame-traces.md)给分裂导子的一次导数向量和公共标量 $\eta_p$，其赋值等于原惯性 $\gamma_p$。分裂迹有一个不能二重整除就足够。[实际投影](notes/2026-12-10-many-split-acyclic-conductors-with-nonzero-prime-order-traces-and-a-middle-derivative.md)已证无穷多个 $p$ 存在幂次多条 $p\mid q-1$ 的分裂导子有真迹阶 $b<(p-1)/2$。继续研究全分裂导子中的最小阶与其在原 Selmer 群上的投影。
- [R1683](results/R1683-a-perfect-finite-plane-in-the-pure-deep-tower.md)–[R1688](results/R1688-six-pairs-sharing-a-conductor-in-residual-dimension-four.md) 给任意自由严格平面，$n>0$ 条纯深导子上斜率指定每条满阶线。可除 Selmer 对偶自由秩一，有限商是一对满深度因子。真实点 $R/z^n$ 的 Kummer 阶为 $p^{a-\min(a,c)}$。R1681 还给一浅多深的混合塔本原层真非挠。须区分原无穷项和辅助域可除群。
- [普通完整一导](notes/2026-12-10-the-complete-ordinary-tangent-on-one-etale-fiber-of-a-fixed-differential-equation.md) 把全部精度写在对偶 Frobenius 的同一首层核上，核函数满足固定的微分方程。缺无穷多处完整和非零。Robert 单位给环类域中越来越多的秩一非平分量，仍需原平凡分量。

- 负十一环类域。令 $T=\Sha(C/\mathbf Q)[p^\infty]$，$n=\dim T[p]=2k$。无穷多处 [R1651](results/R1651-a-no-loss-heegner-flag-in-every-residual-dimension.md) 有 $n\le b_i<(p-1)/2$；若 $n=0$ 则该处已过。否则 [R1652](results/R1652-terminal-heegner-lines-and-the-exact-localization-rank.md) 给 $n+1$ 素末端域，原通常有限等价于正号可实现局部缺陷至少 $n-1$ 维。负号已满 $n$ 维，不能互换。
- [R1667](results/R1667-the-exact-common-mixed-order-in-the-initial-lattice.md) 有 $2b_i=2\rho_i+\ell_{\mathcal O}\Sha(H_i/F)[p^\infty]$。[R1668](results/R1668-one-nonzero-product-stabilizes-all-depths.md) 以任意一层任意一个非零导数固定共同阶 $c<\infty$，且 $c=0\Leftrightarrow\rho_i=0$。原一次标量满足 $v_p\gamma_p=c+\sum a_i$，其中 $a_i$ 是 $T$ 的成对长度含无穷项。待证无穷多处 $\gamma_p\ne0$ 或直接排除原无穷项。
- [R1674](results/R1674-prescribed-selmer-lines-and-exact-cyclic-character-support.md) 对任何有限 $c$ 可指定所有正号行和旧 Selmer 线，次数 $p^{b+c}$ 里至多缺 $c$ 个点群本原层，原消失核与范数指数乘积至多 $p^c$。[反射配对](notes/2026-12-10-a-free-cyclic-selmer-lattice-and-the-entire-divisible-defect-of-every-one-line-switch.md) 不需导数非零：一维切换时全 Selmer 对偶是去范数的整群环，缺层全是可除群。辅助可除群和原 $T$ 必须区别。

- [R1635](results/R1635-prescribing-the-first-lifting-form-of-the-actual-cm-quotient.md)–[R1640](results/R1640-all-prescribed-depths-of-the-mixed-pencil.md)。可对任意有限组充分大研究素数同时选择两导子，使各混合阶的初层交替障碍非退化。次数 $p$ 时，辅助有限主部 $C$ 是原 $\Sha[p]$，相对像 $V$ 之余维恰为原主部余秩。待证无穷多个 $p$ 有 $V=C$。次数 $p^j$ 时，原有限部分长度逐一增加 $j$。[实际旋转](notes/2026-12-10-one-rotation-on-a-free-field-selmer-module-recovers-every-original-smith-index-and-the-first-pairing.md) 在自由的 $p^{j+1}$ 层只有两个零 Smith 元是等价检验（每个 $p$ 允许任取 $j$）。R1637–38 是另一方向，负十一混合三阶给实际类；待证其在原有限商上的配对。R1634 的固定强整除列则须证 lcm 超多项式增长。


- [统一的固定水平坐标](notes/2026-12-10-one-horizontal-residue-in-an-algebraic-parameter-for-all-primes-on-the-original-heegner-curve.md)。在判别式十的同一曲线上取原椭圆对数 $G=H_7Z^7+H_{13}Z^{13}+\cdots$，两首项非零。R1605–1608 已去两型同余限制。所有充分大的 $p$，$H_{1+p-\chi_{-3}(p)}$ 在原位置为单位充分给通常主部零；这等价于首个原 Hermite 比赋值一或真实点局部指数一。要证明这种单位在无穷多个 $p$ 发生；它比主目标强。
- [固定七次根坐标](notes/2026-12-10-the-seventh-root-period-the-exact-universal-denominator-and-all-its-leading-blocks-at-every-large-prime.md)。$X=(G/H_7)^{1/7},F=X^6,A=Z/X$。$p=6m+\chi$，整块分母已定。待证无穷多处 $[F^{m-1}]\log A$（分裂）或 $[F^{m-1}]A^{-2}$（惯性）模 $p$ 非零。原曲线与原微分固定。
- R1597–98、R1604、R1609。原主部有限等价于某层原 Tate 类群第三指数小于层数，亦等价于某个 $L,p-\chi\mid n$ 的两行导数比赋值小于 $2(1+v_p n)$。普通处原高度秩给斜率一的增长对数，已保证一对；待排除额外的一次或更高次增长对。
- R1603、R1606–07。普通原一导等价检验包括原固定权二 Serre–Tate 微分的对数矩、反向单射线的对数和加无穷尾、固定有理 theta 芽的中环常数。有限对数项的超越性及非平角的非零不控制完整抵消。其他未付原命题见 [open](open.md) 和 [GAPS](GAPS.md)。


- [R1621](results/R1621-all-prime-powers-and-the-alternating-heegner-scalar.md)。全素数幂实际 Heegner 导数在有理秩二群上的坐标理想为单一交替标量 $(c_p)$，非零即给原通常有限。[三轨道交叉约化](notes/2026-12-10-six-cross-reductions-of-three-heegner-orbits-detect-the-full-alternating-content-at-all-prescribed-prime-powers.md) 在有限域同时读取任意有限模数的全部理想。待证无穷多个 $c_p\ne0$；R1622 给非分裂 Cartan 上的有理 CM 除子检验。R1618 的 Cayley 固定除数给独立的通常有限素数计数等式。

## 新增数学结论

### R1700：The complete ordinary tangent on one etale fiber of a fixed connection

原普通一阶矩的全部精度降到首层核上的同一个固定函数，给出其有理微分方程与椭圆零纤维。[完整证明](results/R1700-the-complete-ordinary-tangent-on-one-etale-fiber-of-a-fixed-connection.md)。

### R1701：The first nonzero split moment on all tame directions

分裂导子中最低非零矩为奇次齐次多项式，取值在原正号群里，附带两个更高次数的实际有限提升。[完整证明](results/R1701-the-first-nonzero-split-moment-on-all-tame-directions.md)。

### R1702：The split differential and the full new primary at every minimum

在每个分裂迹最小阶处，微分满射到整个原 Selmer 群，辅助通常主部恰有两个长度一因子和原挠维数个长度二因子。[完整证明](results/R1702-the-split-differential-and-the-full-new-primary-at-every-minimum.md)。

### R1703：The integral module of all relative elliptic cocycles between deep layers

两纯深层之间全部相对椭圆上同调均处处局部平凡，给出其整循环模、全部 Smith 指数和相邻层的单一 Jordan 块。[完整证明](results/R1703-the-integral-module-of-all-relative-elliptic-cocycles-between-deep-layers.md)。

### R1704：The alternating quadratic obstruction at every geometric split character

二次障碍是每个分裂超平面上的交替二次型，在任意非零几何方向其混合变化可指定为任何交替矩阵。[完整证明](results/R1704-the-alternating-quadratic-obstruction-at-every-geometric-split-character.md)。

### R1705：A primitive Pfaffian divides the first actual split moment

真实分裂首项有原始 Pfaffian 因子，最小阶为原 p 挠维数加非负偶数。此界在 q−1 的无穷多大素因子上成立。[完整证明](results/R1705-a-primitive-pfaffian-divides-the-first-actual-split-moment.md)。

### R1706：The split excess is the exact terminal inert order

每个最小分裂域里，Pfaffian 的额外次数是任意一维末端惯性组的精确整除阶，等于零恰当普通共同阶等于零。[完整证明](results/R1706-the-split-excess-is-the-exact-terminal-inert-order.md)。

### R1707：Algebraic integer expansions of the complete ordinary tangent

沿原首层标记给出全共轭整展开和小复增长展开，逐项消去可变外素分母。[完整证明](results/R1707-algebraic-integer-expansions-of-the-complete-ordinary-tangent.md)。

### R1708：The point lattice of the ring class Robert orbit and the original capitulation class

即使研究素数整除环类数，原 Robert 类也在整点格内，一阶下降的通常群像由固定循环上同调精确给出。[完整证明](results/R1708-the-point-lattice-of-the-ring-class-robert-orbit-and-the-original-capitulation-class.md)。
