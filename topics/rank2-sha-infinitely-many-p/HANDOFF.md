# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：b25dc22f727e96dc8dab16823028da6c3e20968d

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- [惯性原配对](notes/2026-12-10-a-weight-p-plus-three-supersingular-pairing-for-the-original-inert-logarithm.md)通过两次 Cartier 把 $p^2 n$ 项移到权 $p+3$ 的超奇异点求和，只需线性范围内的真 CM 乘积。[同一调和数矩阵](notes/2026-12-10-one-fixed-harmonic-cauchy-matrix-for-the-cubic-supersingular-trace.md)和[两条固定二项式部分和](notes/2026-12-10-two-fixed-binomial-prefixes-and-the-complete-supersingular-trace-without-a-moving-harmonic-matrix.md)精确给出三次分母的全部权向量。待证无穷多个惯性 $p$ 上保留原权的总和非零。
- 负十一，$p$ 在 $F K(\sqrt{181})$ 全分裂时，[两标量赋值](notes/2026-12-10-exact-original-length-in-the-inert-scalar-and-both-split-difference-denominators.md)都是原通常主部总长度一半，含无穷。[单个整轨道](notes/2026-12-10-independent-prime-divisors-of-the-same-integral-heegner-orbit-denominator.md)的二次逆差分分母在 $q-1$ 奇因子都大的进度上能否超过四，见 [open](open.md)。[六导子](notes/2026-12-10-six-auxiliary-primes-and-the-exact-joint-denominator-table-for-one-actual-heegner-orbit.md)同时给所有指定素数幂的精确分母计数。[三参考轨的迹一卷积](notes/2026-12-10-a-trace-one-test-over-the-fixed-cm-field-for-every-one-sided-marked-orbit.md)把单侧射线检验降到固定二次域。

- [不随研究素数变化的射线轨道](notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md)给 $V_2(q),V_3(q)$ 的同时整除。两型研究素数都可由[实际二阶矩](notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md)读出原通常主部的总长度。[固定旧标记的完整普通首位](notes/2026-12-10-removing-the-entire-ordinary-division-orbit-from-the-original-tangent-digit.md)已消去整条新除点轨道。仍须对无穷多处给出低阶非零。
- $F$ 取负71、239，$p$ 在 $F,K$ 分裂。[实际 Heegner 迹为整 Pfaffian 的单位倍](notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md)，不要求 CM 满像。[最小满轨指数](notes/2026-12-10-the-cyclotomic-filtration-of-the-minimum-orbit-index-and-every-cyclic-capitulation-factor.md)在深度 $B$ 的赋值为 $B\delta+2\sum_i\min(B,s_i)$。某层小于 $2B$，或[任一点范数成功的比例](notes/2026-12-10-the-original-divisible-corank-from-the-frequency-of-one-nonzero-point-norm.md)在某层上极限大于一半，均等价于原通常主部有限。精确量词见 [open](open.md)。负十一的[原标记单位等式](notes/2026-12-10-a-quartic-base-change-and-the-unit-heegner-multiplier-for-the-original-discriminant-minus-eleven.md)另用实二次基变换。

- [全奇数阶矩](notes/2026-12-10-every-original-elementary-divisor-from-one-actual-relative-point-and-all-its-odd-tame-moments.md)的精确赋值为成对原长度从小到大的截断部分和，单点同时达到。[循环逐次检验](notes/2026-12-10-a-one-tame-cyclic-direction-test-and-the-density-obstruction-from-the-original-primary.md)只取一条驯循环方向，纯野矩为零、双导非零且为有理点同余类。若 $n-1$ 个独立障碍行能通过，原指数有界。[真实中心值](notes/2026-12-10-one-split-prime-attaining-the-full-selmer-order-in-both-tame-directions.md)在惯性研究素数上两个分裂方向可同时达到 $n+2$。须取得无穷多处低阶非零。

- [整个相对点格的双导数](notes/2026-12-10-the-exact-first-moment-of-the-entire-relative-point-lattice-and-a-double-derivative-test-for-usual-finiteness.md)。普通非异常 $p$，$d=2+\dim T[p]\ge4$，取余维三分裂域 $D$ 和反分圆 $F_m$。给定任意 $b$，[单个真实点](notes/2026-12-10-one-high-wild-point-orbit-represents-every-original-selmer-class-at-each-prescribed-precision.md)的共轭模 $p^b$ 可表示整个原 Selmer 群。域随 $b$ 变。对所有向 $DF_a$ 迹零的点取野权 $\lfloor h/p^a\rfloor$、驯权 $u_i$ 的混合矩。充分高 $a$ 和 $m\ge a+b$ 时，其总像在原余秩为正时为零，余秩为零时等于原有理点平面乘原群阶的平方根。无穷多处各一个双导数非零足够。详细量词见 [open](open.md)。

- [普通完整一导](notes/2026-12-10-the-complete-ordinary-tangent-on-one-etale-fiber-of-a-fixed-differential-equation.md) 把全部精度写在对偶 Frobenius 的同一首层核上，核函数满足固定的微分方程。缺无穷多处完整和非零。Robert 单位给环类域中越来越多的秩一非平分量，仍需原平凡分量。

- 负十一环类域。令 $T=\Sha(C/\mathbf Q)[p^\infty]$，$n=\dim T[p]=2k$。无穷多处 [R1651](results/R1651-a-no-loss-heegner-flag-in-every-residual-dimension.md) 有 $n\le b_i<(p-1)/2$；若 $n=0$ 则该处已过。否则 [R1652](results/R1652-terminal-heegner-lines-and-the-exact-localization-rank.md) 给 $n+1$ 素末端域，原通常有限等价于正号可实现局部缺陷至少 $n-1$ 维。负号已满 $n$ 维，不能互换。
- [R1667](results/R1667-the-exact-common-mixed-order-in-the-initial-lattice.md) 有 $2b_i=2\rho_i+\ell_{\mathcal O}\Sha(H_i/F)[p^\infty]$。[R1668](results/R1668-one-nonzero-product-stabilizes-all-depths.md) 以任意一层任意一个非零导数固定共同阶 $c<\infty$，且 $c=0\Leftrightarrow\rho_i=0$。原一次标量满足 $v_p\gamma_p=c+\sum a_i$，其中 $a_i$ 是 $T$ 的成对长度含无穷项。待证无穷多处 $\gamma_p\ne0$ 或直接排除原无穷项。

- [R1635](results/R1635-prescribing-the-first-lifting-form-of-the-actual-cm-quotient.md)–[R1640](results/R1640-all-prescribed-depths-of-the-mixed-pencil.md)。可对任意有限组充分大研究素数同时选择两导子，使各混合阶的初层交替障碍非退化。次数 $p$ 时，辅助有限主部 $C$ 是原 $\Sha[p]$，相对像 $V$ 之余维恰为原主部余秩。待证无穷多个 $p$ 有 $V=C$。次数 $p^j$ 时，原有限部分长度逐一增加 $j$。[实际旋转](notes/2026-12-10-one-rotation-on-a-free-field-selmer-module-recovers-every-original-smith-index-and-the-first-pairing.md) 在自由的 $p^{j+1}$ 层只有两个零 Smith 元是等价检验（每个 $p$ 允许任取 $j$）。R1637–38 是另一方向，负十一混合三阶给实际类；待证其在原有限商上的配对。R1634 的固定强整除列则须证 lcm 超多项式增长。

- R1597–98、R1604、R1609。原主部有限等价于某层原 Tate 类群第三指数小于层数，亦等价于某个 $L,p-\chi\mid n$ 的两行导数比赋值小于 $2(1+v_p n)$。普通处原高度秩给斜率一的增长对数，已保证一对；待排除额外的一次或更高次增长对。
- R1603、R1606–07。普通原一导等价检验包括原固定权二 Serre–Tate 微分的对数矩、反向单射线的对数和加无穷尾、固定有理 theta 芽的中环常数。有限对数项的超越性及非平角的非零不控制完整抵消。其他未付原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 新增数学结论

### R1779：Tame Fourier reconstruction and fixed-index columns of the one-sided integral orbit

一处辅助素理想上的有限 Fourier 变换居中提升后恢复全条 Hermitian 整轨，输入为固定有理函数的 Taylor 系数。固定物理标号的列有分段仿射公式。[完整证明](results/R1779-the-tame-fourier-reconstruction-and-the-fixed-index-columns-of-the-one-sided-integral-orbit.md)。

### R1780：The second moment in every fixed angular progression and a common denominator of the original CM inverse jet

固定可取角进度内原 Fock 质量的二阶矩给真非零系数计数，同一 CM 逆差分在 Néron 坐标的公共分母有二次除以对数的高度下界。[完整证明](results/R1780-the-second-moment-in-every-fixed-angular-progression-and-a-common-denominator-of-the-original-cm-inverse-jet.md)。

### R1781：The third matrix equation and both inverse difference denominators at every large prime

实际点矩阵的三阶方程和添行插值给所有大素数上的两个分母公式。当一次行在点面上为零时，二矩精确读出旧负号中的含量。[完整证明](results/R1781-the-third-matrix-equation-and-both-inverse-difference-denominators-at-every-large-prime.md)。

### R1782：Finite Fock Gram bounds on simultaneously growing native progressions of the original theta moments

原 theta 各旋转的 Gram 矩在同时增长的进度上有双边估计，可在多个研究素数的共同行上选出真非零子式。[完整证明](results/R1782-finite-fock-gram-bounds-on-simultaneously-growing-native-progressions-of-the-original-theta-moments.md)。
