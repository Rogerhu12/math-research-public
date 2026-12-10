# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：6090ed89d48d05c0ff70a50007ec65d1e4740b13

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- [整个相对点格的双导数](notes/2026-12-10-the-exact-first-moment-of-the-entire-relative-point-lattice-and-a-double-derivative-test-for-usual-finiteness.md)。普通非异常 $p$，$d=2+\dim T[p]\ge4$，取余维三分裂域 $D$ 和反分圆 $F_m$。给定任意 $b$，[单个真实点](notes/2026-12-10-one-high-wild-point-orbit-represents-every-original-selmer-class-at-each-prescribed-precision.md)的共轭模 $p^b$ 可表示整个原 Selmer 群。域随 $b$ 变。对所有向 $DF_a$ 迹零的点取野权 $\lfloor h/p^a\rfloor$、驯权 $u_i$ 的混合矩。充分高 $a$ 和 $m\ge a+b$ 时，其总像在原余秩为正时为零，余秩为零时等于原有理点平面乘原群阶的平方根。无穷多处各一个双导数非零足够。详细量词见 [open](open.md)。
- 分裂域首项 $Y=A P$，其中 $P$ 为原始 Pfaffian 向量，$e=\deg A$ 偶，$n>0$ 时 $e=0$ 等价 $c=0$。即使 $e>0$，在同时有最小方向的 Veronese 双循环域里，[去缺层的真实点](notes/2026-12-10-a-true-point-generating-the-saturated-split-lattice-up-to-one-power-of-p-without-the-constant-scalar-hypothesis.md)仍使原 $T[p]$ 全部消失。区别于在原有限商上检测非零。

- 分裂辅助素位。[R1689](results/R1689-arbitrary-ordinary-selmer-functionals-at-acyclic-split-primes.md) 给全部指定泛函，R1690 两条旋转像之交恰为原 $T[p^a]$。R1691 与[极化](notes/2026-12-10-one-integral-split-scalar-and-simultaneous-square-divisibility-of-all-tame-traces.md)给分裂导子的一次导数向量和公共标量 $\eta_p$，其赋值等于原惯性 $\gamma_p$。分裂迹有一个不能二重整除就足够。[实际投影](notes/2026-12-10-many-split-acyclic-conductors-with-nonzero-prime-order-traces-and-a-middle-derivative.md)已证无穷多个 $p$ 存在幂次多条 $p\mid q-1$ 的分裂导子有真迹阶 $b<(p-1)/2$。
- [R1683](results/R1683-a-perfect-finite-plane-in-the-pure-deep-tower.md)–[R1688](results/R1688-six-pairs-sharing-a-conductor-in-residual-dimension-four.md) 给任意自由严格平面，$n>0$ 条纯深导子上斜率指定每条满阶线。可除 Selmer 对偶自由秩一，有限商是一对满深度因子。真实点 $R/z^n$ 的 Kummer 阶为 $p^{a-\min(a,c)}$。R1681 还给一浅多深的混合塔本原层真非挠。须区分原无穷项和辅助域可除群。
- [普通完整一导](notes/2026-12-10-the-complete-ordinary-tangent-on-one-etale-fiber-of-a-fixed-differential-equation.md) 把全部精度写在对偶 Frobenius 的同一首层核上，核函数满足固定的微分方程。缺无穷多处完整和非零。Robert 单位给环类域中越来越多的秩一非平分量，仍需原平凡分量。

- 负十一环类域。令 $T=\Sha(C/\mathbf Q)[p^\infty]$，$n=\dim T[p]=2k$。无穷多处 [R1651](results/R1651-a-no-loss-heegner-flag-in-every-residual-dimension.md) 有 $n\le b_i<(p-1)/2$；若 $n=0$ 则该处已过。否则 [R1652](results/R1652-terminal-heegner-lines-and-the-exact-localization-rank.md) 给 $n+1$ 素末端域，原通常有限等价于正号可实现局部缺陷至少 $n-1$ 维。负号已满 $n$ 维，不能互换。
- [R1667](results/R1667-the-exact-common-mixed-order-in-the-initial-lattice.md) 有 $2b_i=2\rho_i+\ell_{\mathcal O}\Sha(H_i/F)[p^\infty]$。[R1668](results/R1668-one-nonzero-product-stabilizes-all-depths.md) 以任意一层任意一个非零导数固定共同阶 $c<\infty$，且 $c=0\Leftrightarrow\rho_i=0$。原一次标量满足 $v_p\gamma_p=c+\sum a_i$，其中 $a_i$ 是 $T$ 的成对长度含无穷项。待证无穷多处 $\gamma_p\ne0$ 或直接排除原无穷项。
- [R1674](results/R1674-prescribed-selmer-lines-and-exact-cyclic-character-support.md) 对任何有限 $c$ 可指定所有正号行和旧 Selmer 线，次数 $p^{b+c}$ 里至多缺 $c$ 个点群本原层，原消失核与范数指数乘积至多 $p^c$。[反射配对](notes/2026-12-10-a-free-cyclic-selmer-lattice-and-the-entire-divisible-defect-of-every-one-line-switch.md) 不需导数非零：一维切换时全 Selmer 对偶是去范数的整群环，缺层全是可除群。辅助可除群和原 $T$ 必须区别。

- [R1635](results/R1635-prescribing-the-first-lifting-form-of-the-actual-cm-quotient.md)–[R1640](results/R1640-all-prescribed-depths-of-the-mixed-pencil.md)。可对任意有限组充分大研究素数同时选择两导子，使各混合阶的初层交替障碍非退化。次数 $p$ 时，辅助有限主部 $C$ 是原 $\Sha[p]$，相对像 $V$ 之余维恰为原主部余秩。待证无穷多个 $p$ 有 $V=C$。次数 $p^j$ 时，原有限部分长度逐一增加 $j$。[实际旋转](notes/2026-12-10-one-rotation-on-a-free-field-selmer-module-recovers-every-original-smith-index-and-the-first-pairing.md) 在自由的 $p^{j+1}$ 层只有两个零 Smith 元是等价检验（每个 $p$ 允许任取 $j$）。R1637–38 是另一方向，负十一混合三阶给实际类；待证其在原有限商上的配对。R1634 的固定强整除列则须证 lcm 超多项式增长。


- R1597–98、R1604、R1609。原主部有限等价于某层原 Tate 类群第三指数小于层数，亦等价于某个 $L,p-\chi\mid n$ 的两行导数比赋值小于 $2(1+v_p n)$。普通处原高度秩给斜率一的增长对数，已保证一对；待排除额外的一次或更高次增长对。
- R1603、R1606–07。普通原一导等价检验包括原固定权二 Serre–Tate 微分的对数矩、反向单射线的对数和加无穷尾、固定有理 theta 芽的中环常数。有限对数项的超越性及非平角的非零不控制完整抵消。其他未付原命题见 [open](open.md) 和 [GAPS](GAPS.md)。


- [R1621](results/R1621-all-prime-powers-and-the-alternating-heegner-scalar.md)。全素数幂实际 Heegner 导数在有理秩二群上的坐标理想为单一交替标量 $(c_p)$，非零即给原通常有限。[三轨道交叉约化](notes/2026-12-10-six-cross-reductions-of-three-heegner-orbits-detect-the-full-alternating-content-at-all-prescribed-prime-powers.md) 在有限域同时读取任意有限模数的全部理想。待证无穷多个 $c_p\ne0$；R1622 给非分裂 Cartan 上的有理 CM 除子检验。R1618 的 Cayley 固定除数给独立的通常有限素数计数等式。

## 新增数学结论

### R1725：Independent logarithmic periods at every finite depth of the actual ordinary tangent

逐一保留每个原野前缀，在每个有限深度给出独立对数周期及上一射线层比较。[完整证明](results/R1725-independent-logarithmic-periods-at-every-finite-depth-of-the-actual-ordinary-tangent.md)。

### R1726：Gauss sums as equivariant centers of the complete ordinary first-level expansion

用实际 Gauss 和选择等变展开中心，保留原普通精度并消去逆元的外素分母。[完整证明](results/R1726-gauss-sums-as-equivariant-centers-of-the-complete-ordinary-first-level-expansion.md)。

### R1727：Concentration bounds for the true first child digit in ordinary cylinders

普通原测度各野层的子数字有统一集中度上界，首层原对数数字也有幂次节省。[完整证明](results/R1727-concentration-bounds-for-the-true-first-child-digit-in-ordinary-cylinders.md)。

### R1728：One fixed tensor of Mordell–Weil points for a ring class Robert orbit and its integral augmentation lattice

跨素数固定 Robert 点张量，算出整增广格指数及实际导数至通常限制核的精确商。[完整证明](results/R1728-one-fixed-tensor-of-mordell-weil-points-for-the-ring-class-robert-orbit-and-the-integral-augmentation-lattice.md)。

### R1729：A prescribed original class survives in many minimal fields and dies in their common unramified cyclic extension

给定原类可在许多最小分裂域中保持非零，再同时消失于共同的无分歧循环扩张。[完整证明](results/R1729-a-prescribed-original-class-survives-in-many-minimal-fields-and-dies-in-their-common-unramified-cyclic-extension.md)。

### R1730：A rational normal curve of actual split Kummer directions in one bicyclic field

构造单个双循环域，其实际 Kummer 方向沿有理正规曲线分布，控制全部例外。[完整证明](results/R1730-a-rational-normal-curve-of-actual-split-kummer-directions-in-one-bicyclic-field.md)。

### R1731：The relative norm primary group in the closed pencil is annihilated by every line norm

额外次数为零的双循环域中，相对范数簇整个通常主部被每个方向的范数杀掉。[完整证明](results/R1731-the-relative-norm-primary-group-in-the-closed-pencil-is-annihilated-by-every-line-norm.md)。

### R1732：The actual common Heegner trace gives the sharp elementary divisors of the points in every direction of the closed pencil

同一真实迹给每条相对方向的点格初等因子、椭圆限制核和精确范数。[完整证明](results/R1732-the-actual-common-heegner-trace-gives-the-sharp-elementary-divisors-of-the-points-in-every-direction-of-the-closed-pencil.md)。
