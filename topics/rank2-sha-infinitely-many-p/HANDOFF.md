# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：40ec23133c36704d2329c150b33673a70ceed229

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- [研究素数分歧的野层](notes/2026-12-10-a-wild-degree-p-trace-at-moving-discriminant-minus-p-and-the-cubic-local-test-for-the-entire-usual-primary.md)取 $p\equiv71\bmod120$、$F=\mathbf Q(\sqrt{-p})$。在[真实六维商](notes/2026-12-10-one-de-rham-line-controls-the-entire-ramified-jet-and-all-three-mixed-divisibilities.md)中用三组整轨道和检验三次和 $p+2$ 次两枚局部障碍。对每个这样的充分大 $p$，[单个素导子的每个标记里都有真实返回线张成全商](notes/2026-12-10-the-full-six-dimensional-wild-quotient-at-every-single-label-of-one-prime-conductor.md)。待证原定系数的全和在无穷多处不落入相应差分子空间，详见 [open](open.md)。

- 取迹到一级后，[原配对只读一个常数项](notes/2026-12-10-a-level-one-theta-square-and-one-constant-term-for-the-original-inert-pairing.md)。以 $z=1/j$ 展开，按 $p=12m+5$ 或 $12m+11$ 取 $W=E_2^2/E_4^{3/4}$ 或 $E_2^2 E_4^{3/4}/E_6$。[固定 Hankel 阵](notes/2026-12-10-a-fixed-hankel-sequence-and-the-indispensable-corner-at-infinity-in-the-original-inert-test.md)从 $[z^{m+1}]W$ 起取 $m+1$ 或 $m+2$ 阶，未替换时为单位。[原替换列](notes/2026-12-10-the-marked-column-from-one-fixed-two-variable-array-at-the-actual-prime-index.md)取固定双变量表的第 $p$ 列，待证无穷多个惯性素数上换列后行列式恰被 $p$ 整除一次。自动的一次必须留在判据里。
- [两个共同导子](notes/2026-12-10-two-weights-on-one-pair-of-conductors-extract-the-same-multiple-of-every-supersingular-vertex.md)能在整图商提取任意顶点的同一原标量倍，仍须使标量在无穷多处非零。分裂射线的[同一整同调类](notes/2026-12-10-the-two-marked-moments-as-periods-of-integral-classes-at-one-fixed-bianchi-level.md)可在固定 Bianchi 层读原矩，[两个尖点](notes/2026-12-10-two-explicit-cusp-loops-splitting-the-integral-marked-period-at-all-large-study-primes.md)给真整截面，需证实际同调类在原商有像。

- [惯性原配对](notes/2026-12-10-a-weight-p-plus-three-supersingular-pairing-for-the-original-inert-logarithm.md)通过两次 Cartier 把 $p^2 n$ 项移到权 $p+3$ 的超奇异点求和，只需线性范围内的真 CM 乘积。[同一调和数矩阵](notes/2026-12-10-one-fixed-harmonic-cauchy-matrix-for-the-cubic-supersingular-trace.md)和[两条固定二项式部分和](notes/2026-12-10-two-fixed-binomial-prefixes-and-the-complete-supersingular-trace-without-a-moving-harmonic-matrix.md)精确给出三次分母的全部权向量。待证无穷多个惯性 $p$ 上保留原权的总和非零。
- 负十一，$p$ 在 $F K(\sqrt{181})$ 全分裂时，[两标量赋值](notes/2026-12-10-exact-original-length-in-the-inert-scalar-and-both-split-difference-denominators.md)都是原通常主部总长度一半，含无穷。[单个整轨道](notes/2026-12-10-independent-prime-divisors-of-the-same-integral-heegner-orbit-denominator.md)的二次逆差分分母在 $q-1$ 奇因子都大的进度上能否超过四，见 [open](open.md)。[六导子](notes/2026-12-10-six-auxiliary-primes-and-the-exact-joint-denominator-table-for-one-actual-heegner-orbit.md)同时给所有指定素数幂的精确分母计数。[三参考轨的迹一卷积](notes/2026-12-10-a-trace-one-test-over-the-fixed-cm-field-for-every-one-sided-marked-orbit.md)把单侧射线检验降到固定二次域。

- [不随研究素数变化的射线轨道](notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md)给 $V_2(q),V_3(q)$ 的同时整除。两型研究素数都可由[实际二阶矩](notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md)读出原通常主部的总长度。[固定旧标记的完整普通首位](notes/2026-12-10-removing-the-entire-ordinary-division-orbit-from-the-original-tangent-digit.md)已消去整条新除点轨道。仍须对无穷多处给出低阶非零。
- $F$ 取负71、239，$p$ 在 $F,K$ 分裂。[实际 Heegner 迹为整 Pfaffian 的单位倍](notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md)，不要求 CM 满像。[最小满轨指数](notes/2026-12-10-the-cyclotomic-filtration-of-the-minimum-orbit-index-and-every-cyclic-capitulation-factor.md)在深度 $B$ 的赋值为 $B\delta+2\sum_i\min(B,s_i)$。某层小于 $2B$，或[任一点范数成功的比例](notes/2026-12-10-the-original-divisible-corank-from-the-frequency-of-one-nonzero-point-norm.md)在某层上极限大于一半，均等价于原通常主部有限。精确量词见 [open](open.md)。负十一的[原标记单位等式](notes/2026-12-10-a-quartic-base-change-and-the-unit-heegner-multiplier-for-the-original-discriminant-minus-eleven.md)另用实二次基变换。

- [全奇数阶矩](notes/2026-12-10-every-original-elementary-divisor-from-one-actual-relative-point-and-all-its-odd-tame-moments.md)的精确赋值为成对原长度从小到大的截断部分和，单点同时达到。[循环逐次检验](notes/2026-12-10-a-one-tame-cyclic-direction-test-and-the-density-obstruction-from-the-original-primary.md)只取一条驯循环方向，纯野矩为零、双导非零且为有理点同余类。若 $n-1$ 个独立障碍行能通过，原指数有界。[真实中心值](notes/2026-12-10-one-split-prime-attaining-the-full-selmer-order-in-both-tame-directions.md)在惯性研究素数上两个分裂方向可同时达到 $n+2$。须取得无穷多处低阶非零。

- [整个相对点格的双导数](notes/2026-12-10-the-exact-first-moment-of-the-entire-relative-point-lattice-and-a-double-derivative-test-for-usual-finiteness.md)。普通非异常 $p$，$d=2+\dim T[p]\ge4$，取余维三分裂域 $D$ 和反分圆 $F_m$。给定任意 $b$，[单个真实点](notes/2026-12-10-one-high-wild-point-orbit-represents-every-original-selmer-class-at-each-prescribed-precision.md)的共轭模 $p^b$ 可表示整个原 Selmer 群。域随 $b$ 变。对所有向 $DF_a$ 迹零的点取野权 $\lfloor h/p^a\rfloor$、驯权 $u_i$ 的混合矩。充分高 $a$ 和 $m\ge a+b$ 时，其总像在原余秩为正时为零，余秩为零时等于原有理点平面乘原群阶的平方根。无穷多处各一个双导数非零足够。详细量词见 [open](open.md)。

- [普通完整一导](notes/2026-12-10-the-complete-ordinary-tangent-on-one-etale-fiber-of-a-fixed-differential-equation.md) 把全部精度写在对偶 Frobenius 的同一首层核上，核函数满足固定的微分方程。缺无穷多处完整和非零。Robert 单位给环类域中越来越多的秩一非平分量，仍需原平凡分量。

## 新增数学结论

### R1804：Almost all horizontal terms are nonzero even inside one fixed tame weight and one common conductor

固定同一驯权和任意固定下降前缀，延伸到同一高素幂导子后的水平偶部非零比例下极限至少为一减去 O(1/p)。[完整证明](results/R1804-almost-all-horizontal-terms-are-nonzero-even-inside-one-fixed-tame-weight-and-one-common-conductor.md)。

### R1805：The common denominator of the original CM inverse at almost all bounded translates in one fixed number field

在一个固定圆分域中，几乎全部有界平移上的原逆差分整截断公共分母都有同一精确二次主项。[完整证明](results/R1805-the-common-denominator-of-the-original-cm-inverse-at-almost-all-bounded-translates-in-one-fixed-number-field.md)。

### R1806：The common rational Cartier profile at both types of prime of the fixed squared Hermite series

固定平方 Hermite 级数在两型素数的平凡角有同一有理函数的 Cartier 返回公式，惯性处全角首次 Euler 积分有界。[完整证明](results/R1806-the-common-rational-cartier-profile-at-both-types-of-prime-of-the-fixed-squared-hermite-series.md)。

### R1807：The exact ordinary common denominator of the first Euler primitive of the integerized squared Hermite sequence

整化平方 Hermite 序列的首次 Euler 积分公分母恰为分裂素数的最小公倍数部分。一条固定有理序列在平凡角的三阶积分检测原通常有限。[完整证明](results/R1807-the-exact-ordinary-common-denominator-of-the-first-euler-primitive-of-the-integerized-squared-hermite-sequence.md)。

### R1808：The two oriented ordinary Frobenius operators on every Euler primitive of the original squared Hermite series

两个方向互逆的 CM Frobenius 合成有理算子，在全部普通角对任意阶 Euler 积分控制分母，保留原 Euler 因子代价。[完整证明](results/R1808-the-two-oriented-ordinary-frobenius-operators-on-every-euler-primitive-of-the-original-squared-hermite-series.md)。
