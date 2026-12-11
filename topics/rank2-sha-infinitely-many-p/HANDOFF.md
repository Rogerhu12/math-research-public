# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：f974d6ee263e1ad5fd52b24dea59e042bad57326

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- [第一层全除点群概形上的等价判据](notes/2026-12-11-an-equivalence-on-the-entire-first-division-scheme-and-sifting-every-other-study-factor.md)。固定 $G$ 是原曲线的有理函数，$I$ 是全复乘单位群的增广理想。任意大的 $Y$ 下要找到分裂 $q$，使 $q-1$ 在固定坏集外的因子全大于 $Y$ 且不整除 $\#E(\mathbf F_q)$，而 $G|_{E[q]}\notin I^3 A(q)$。四次或一个单侧核也等价。[四个固定小映射](notes/2026-12-11-one-fixed-rational-function-and-four-fixed-differences-on-the-entire-division-algebra.md)在另一族筛过的导子上给充分检验。全曲线上有[共同留数障碍](notes/2026-12-11-a-joint-residue-obstruction-for-all-four-maps-and-linear-degree-on-every-division-orbit.md)，仍需有限轨道上的整性失败。
- [整层复乘塔](notes/2026-12-11-one-trace-normalized-third-inverse-in-the-full-integral-tower-of-every-sifted-conductor.md)上的归一三次逆差分，在两处的[插值分母逐层相同](notes/2026-12-11-a-self-dual-integral-fourier-law-and-equal-denominators-at-both-primes-in-the-entire-cm-tower.md)。[全平坦除点代数](notes/2026-12-11-the-entire-finite-flat-division-algebra-and-the-exact-two-variable-order-without-a-character-projection.md)保留连通和全部非本原层，$I^3$ 的首个障碍层由原两变量二次项的共同赋值给出。
- [全部驯斜率的共同多项式](notes/2026-12-10-one-compatible-quadratic-on-all-tame-directions-in-the-ramified-test-and-two-coordinates-sufficient-after-any-prescribed-tail.md)。若存在一处野局部失败，则至多两个固定素数足以在任意指定其余斜率后使大部分取值失败。待证无穷多处归一二次式或仿射式非零。
- [单侧原轨的首阶界](notes/2026-12-10-a-large-prime-order-one-sided-orbit-with-simultaneous-central-nonvanishing-and-a-bound-for-its-integral-order.md)在正下对数密度的研究素数给 $s<3(p-1)/8$。[两个幂迹](notes/2026-12-10-the-study-prime-frobenius-and-two-trace-tests-in-the-marked-ray-residue-field.md)检测 $s\le3$，仍欠这一低阶界。[固定有理热核](notes/2026-12-10-one-rational-euler-primitive-on-all-inert-critical-disks-without-a-tame-projector.md)在全部惯性临界盘的统一整化分母给同一原曲线的另一检验。

- [研究素数分歧的野层](notes/2026-12-10-a-wild-degree-p-trace-at-moving-discriminant-minus-p-and-the-cubic-local-test-for-the-entire-usual-primary.md)取 $p\equiv71\bmod120$、$F=\mathbf Q(\sqrt{-p})$。在[真实六维商](notes/2026-12-10-one-de-rham-line-controls-the-entire-ramified-jet-and-all-three-mixed-divisibilities.md)中用三组整轨道和检验三次和 $p+2$ 次两枚局部障碍。对每个这样的充分大 $p$，[单个素导子的每个标记里都有真实返回线张成全商](notes/2026-12-10-the-full-six-dimensional-wild-quotient-at-every-single-label-of-one-prime-conductor.md)。待证原定系数的全和在无穷多处不落入相应差分子空间，详见 [open](open.md)。

- 取迹到一级后，[原配对只读一个常数项](notes/2026-12-10-a-level-one-theta-square-and-one-constant-term-for-the-original-inert-pairing.md)。以 $z=1/j$ 展开，按 $p=12m+5$ 或 $12m+11$ 取 $W=E_2^2/E_4^{3/4}$ 或 $E_2^2 E_4^{3/4}/E_6$。[固定 Hankel 阵](notes/2026-12-10-a-fixed-hankel-sequence-and-the-indispensable-corner-at-infinity-in-the-original-inert-test.md)从 $[z^{m+1}]W$ 起取 $m+1$ 或 $m+2$ 阶，未替换时为单位。[原替换列](notes/2026-12-10-the-marked-column-from-one-fixed-two-variable-array-at-the-actual-prime-index.md)取固定双变量表的第 $p$ 列，待证无穷多个惯性素数上换列后行列式恰被 $p$ 整除一次。自动的一次必须留在判据里。
- [两个共同导子](notes/2026-12-10-two-weights-on-one-pair-of-conductors-extract-the-same-multiple-of-every-supersingular-vertex.md)能在整图商提取任意顶点的同一原标量倍，仍须使标量在无穷多处非零。分裂射线的[同一整同调类](notes/2026-12-10-the-two-marked-moments-as-periods-of-integral-classes-at-one-fixed-bianchi-level.md)可在固定 Bianchi 层读原矩，[两个尖点](notes/2026-12-10-two-explicit-cusp-loops-splitting-the-integral-marked-period-at-all-large-study-primes.md)给真整截面，需证实际同调类在原商有像。

- [惯性原配对](notes/2026-12-10-a-weight-p-plus-three-supersingular-pairing-for-the-original-inert-logarithm.md)通过两次 Cartier 把 $p^2 n$ 项移到权 $p+3$ 的超奇异点求和，只需线性范围内的真 CM 乘积。[同一调和数矩阵](notes/2026-12-10-one-fixed-harmonic-cauchy-matrix-for-the-cubic-supersingular-trace.md)和[两条固定二项式部分和](notes/2026-12-10-two-fixed-binomial-prefixes-and-the-complete-supersingular-trace-without-a-moving-harmonic-matrix.md)精确给出三次分母的全部权向量。待证无穷多个惯性 $p$ 上保留原权的总和非零。
- 负十一，$p$ 在 $F K(\sqrt{181})$ 全分裂时，[两标量赋值](notes/2026-12-10-exact-original-length-in-the-inert-scalar-and-both-split-difference-denominators.md)都是原通常主部总长度一半，含无穷。[单个整轨道](notes/2026-12-10-independent-prime-divisors-of-the-same-integral-heegner-orbit-denominator.md)的二次逆差分分母在 $q-1$ 奇因子都大的进度上能否超过四，见 [open](open.md)。[六导子](notes/2026-12-10-six-auxiliary-primes-and-the-exact-joint-denominator-table-for-one-actual-heegner-orbit.md)同时给所有指定素数幂的精确分母计数。[三参考轨的迹一卷积](notes/2026-12-10-a-trace-one-test-over-the-fixed-cm-field-for-every-one-sided-marked-orbit.md)把单侧射线检验降到固定二次域。

- [不随研究素数变化的射线轨道](notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md)给 $V_2(q),V_3(q)$ 的同时整除。两型研究素数都可由[实际二阶矩](notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md)读出原通常主部的总长度。[固定旧标记的完整普通首位](notes/2026-12-10-removing-the-entire-ordinary-division-orbit-from-the-original-tangent-digit.md)已消去整条新除点轨道。仍须对无穷多处给出低阶非零。
- $F$ 取负71、239，$p$ 在 $F,K$ 分裂。[实际 Heegner 迹为整 Pfaffian 的单位倍](notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md)，不要求 CM 满像。[最小满轨指数](notes/2026-12-10-the-cyclotomic-filtration-of-the-minimum-orbit-index-and-every-cyclic-capitulation-factor.md)在深度 $B$ 的赋值为 $B\delta+2\sum_i\min(B,s_i)$。某层小于 $2B$，或[任一点范数成功的比例](notes/2026-12-10-the-original-divisible-corank-from-the-frequency-of-one-nonzero-point-norm.md)在某层上极限大于一半，均等价于原通常主部有限。精确量词见 [open](open.md)。负十一的[原标记单位等式](notes/2026-12-10-a-quartic-base-change-and-the-unit-heegner-multiplier-for-the-original-discriminant-minus-eleven.md)另用实二次基变换。

## 新增数学结论

### R1829：The nonsplit quotient of the finite Weil weights and the identically zero split summand

分裂壳的全和抵消，非分裂简单商为奇一元 Weil 表示。每个非分裂壳能保留非零的单点权。[完整证明](results/R1829-the-nonsplit-quotient-of-the-finite-weil-weights-and-the-identically-zero-split-summand.md)。

### R1830：The companion inert lattice and the integral of the whole weighted theta series

两张互补格的 U_p 互换各带一个 p，原正号剩余维数至少三时每个系数的赋值至少为指标的赋值加一。[完整证明](results/R1830-the-companion-inert-lattice-and-the-integral-of-the-whole-weighted-theta-series.md)。

### R1831：A weight-five contraction with an index bound independent of the inert conductor

将惰性辅助方向与奇一元 theta 配对。权五的原配对是否非零可用与辅助导子无关的线性指标界检验。[完整证明](results/R1831-a-weight-five-contraction-with-an-index-bound-independent-of-the-inert-conductor.md)。

### R1832：A linear index bound for the entire inert theta test by a generic square

对所有惰性辅助素数，由一般线性组合的平方得到检测整张原 theta 的线性指标界。[完整证明](results/R1832-a-linear-index-bound-for-the-entire-inert-theta-test-by-a-generic-square.md)。

### R1833：Equidistribution of the original old-marked Frobenius moments on a one-sided conductor at every depth

惯性处取特定圆分导子，所有因子单侧并有非异常因子。完整旧标记的 Frobenius 余类可以指定前段的任意原矩。[完整证明](results/R1833-equidistribution-of-the-original-marked-frobenius-moments-on-a-one-sided-conductor-at-every-depth.md)。
