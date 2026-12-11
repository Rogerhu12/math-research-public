# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：b08a026567f3f9cc634605f750c5a90d39953be9

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- [两种研究素数都适用的有界整表](notes/2026-12-11-both-study-prime-types-on-one-bounded-integer-brandt-table-and-the-absolute-factor-twenty-four.md)。$K=\mathbf Q(\sqrt{-3})$，惯性 $q,r$ 满足 $\gcd(q+1,r+1)=24n$，$n$ 平方自由且最小素因子趋于无穷。只须在无穷多个 $n$ 上有 $24W_{EE}\ne0$ 或 $24W_{ER}\ne0$。这几篇的交叉参考曲线记作 $R:y^2=x^3-1800$。[整壳](notes/2026-12-11-one-eisenstein-norm-sum-with-twelve-lifts-per-pair-and-a-positive-proportion-in-every-row.md)把前者化成 $N(a)+N(b)=qr$ 上一个固定权的全和。[二元乘积](notes/2026-12-11-the-entire-two-prime-brandt-table-in-a-product-of-binary-series-at-all-indices.md)在所有输出指标都只给原表乘同一新形式。
- [同一符号的全深度比较](notes/2026-12-11-one-sign-on-the-whole-inert-auxiliary-product-and-the-full-depth-diagonal-comparison.md)在研究素数 $p$ 惯性、参考混合坐标为单位时，给出整个 $p^h\parallel\gcd(q+1,r+1)$ 上的检验。两条对角混合级数在模 $p$ 后非零。需要原级数在零点的取值。
- 可取 $r>q^{27}$。[指定两个对数后的估计](notes/2026-12-11-all-prescribed-second-logarithms-and-disjoint-complete-residue-systems-inside-the-actual-columns.md)在每个第二纤维给成套的不交列组，第一矩跑遍全环。还能在完整收缩中删去比例趋一的列。要证删完留下的各组按原第二对数相加非零。
- 另在[同阶素数簇](notes/2026-12-11-bounded-orders-on-simultaneous-prime-tuples-and-exact-differences-in-ring-class-fields.md)上，整个 Heegner 导数点的约化若有无界阶即可。[绝对常数十二](notes/2026-12-11-the-integral-tensor-of-frobenius-pairs-its-full-prime-power-bound-and-an-absolute-twelve.md)给出 $\mathbf Q(\sqrt{-w})$ 的真实 Frobenius 对张量。[固定复乘点](notes/2026-12-11-a-fixed-cm-list-with-simultaneous-full-order-in-every-rational-projection-of-the-cluster.md)和[有理源的混合](notes/2026-12-11-square-root-support-from-inert-two-step-paths-and-simultaneous-mixing-on-the-actual-ramified-orbit.md)控制每个研究素因子的实际非零支撑。待证原始全和乘十二以后非零。
- [完整素数指标只读一个格的一条向量](notes/2026-12-11-the-complete-prime-coefficient-at-one-explicit-quaternary-lattice-and-one-vector.md)。取 $N=24300,D=4N,a=7D$，$p,q\equiv-1\bmod120$ 且都为 $1\bmod7$，$q\equiv-1\bmod p$。$M_*=\langle1\rangle\perp D(X^2+Y^2+YZ+2Z^2)$，$b=(1,0,0,0)$。只须无穷多个 $p$ 各有 $q$ 使式 (2) 中全部 $q(q-1)$ 个入方向在 $b$ 的原加权和非零。[同一整壳](notes/2026-12-11-one-integral-quaternary-shell-at-p-times-q-squared-and-the-exact-number-at-every-direction.md)是 $an^2+7x^2+7y^2+c^2=pq^2$，$y\equiv c\bmod2$，$q\nmid n$。
- [固定方向隔离原对数](notes/2026-12-11-isolating-one-logarithm-after-the-entire-norm-and-prime-shell-sums-at-a-fixed-direction.md)后，[按原质量先合并所有格](notes/2026-12-11-a-growing-rank-after-the-full-genus-sum-on-a-common-finite-quadric.md)。同一有限二次曲面上的方向乘标记矩阵秩 $\gg_{p,u,\varepsilon}q^{1/2-\varepsilon}$，$u$ 是预定进度中正比于 $p$ 的素数。仍须证明所有行之和非零，不能省略方向。原消失蕴涵见[全环类导数](notes/2026-12-11-two-vanishing-moments-for-every-ring-class-character-of-order-p-without-tame-acyclicity.md)。
- [第一层全除点群概形上的等价判据](notes/2026-12-11-an-equivalence-on-the-entire-first-division-scheme-and-sifting-every-other-study-factor.md)。固定 $G$ 是原曲线的有理函数，$I$ 是全复乘单位群的增广理想。任意大的 $Y$ 下要找到分裂 $q$，使 $q-1$ 在固定坏集外的因子全大于 $Y$ 且不整除 $\#E(\mathbf F_q)$，而 $G|_{E[q]}\notin I^3 A(q)$。四次或一个单侧核也等价。[四个固定小映射](notes/2026-12-11-one-fixed-rational-function-and-four-fixed-differences-on-the-entire-division-algebra.md)在另一族筛过的导子上给充分检验。全曲线上有[共同留数障碍](notes/2026-12-11-a-joint-residue-obstruction-for-all-four-maps-and-linear-degree-on-every-division-orbit.md)，仍需有限轨道上的整性失败。
- [整层复乘塔](notes/2026-12-11-one-trace-normalized-third-inverse-in-the-full-integral-tower-of-every-sifted-conductor.md)上的归一三次逆差分，在两处的[插值分母逐层相同](notes/2026-12-11-a-self-dual-integral-fourier-law-and-equal-denominators-at-both-primes-in-the-entire-cm-tower.md)。[全平坦除点代数](notes/2026-12-11-the-entire-finite-flat-division-algebra-and-the-exact-two-variable-order-without-a-character-projection.md)保留连通和全部非本原层，$I^3$ 的首个障碍层由原两变量二次项的共同赋值给出。
- [研究素数分歧的野层](notes/2026-12-10-a-wild-degree-p-trace-at-moving-discriminant-minus-p-and-the-cubic-local-test-for-the-entire-usual-primary.md)取 $p\equiv71\bmod120$、$F=\mathbf Q(\sqrt{-p})$。在[真实六维商](notes/2026-12-10-one-de-rham-line-controls-the-entire-ramified-jet-and-all-three-mixed-divisibilities.md)中用三组整轨道和检验三次和 $p+2$ 次两枚局部障碍。对每个这样的充分大 $p$，[单个素导子的每个标记里都有真实返回线张成全商](notes/2026-12-10-the-full-six-dimensional-wild-quotient-at-every-single-label-of-one-prime-conductor.md)。待证原定系数的全和在无穷多处不落入相应差分子空间，详见 [open](open.md)。
- 取迹到一级后，[原配对只读一个常数项](notes/2026-12-10-a-level-one-theta-square-and-one-constant-term-for-the-original-inert-pairing.md)。以 $z=1/j$ 展开，按 $p=12m+5$ 或 $12m+11$ 取 $W=E_2^2/E_4^{3/4}$ 或 $E_2^2 E_4^{3/4}/E_6$。[固定 Hankel 阵](notes/2026-12-10-a-fixed-hankel-sequence-and-the-indispensable-corner-at-infinity-in-the-original-inert-test.md)从 $[z^{m+1}]W$ 起取 $m+1$ 或 $m+2$ 阶，未替换时为单位。[原替换列](notes/2026-12-10-the-marked-column-from-one-fixed-two-variable-array-at-the-actual-prime-index.md)取固定双变量表的第 $p$ 列，待证无穷多个惯性素数上换列后行列式恰被 $p$ 整除一次。自动的一次必须留在判据里。

## 新增数学结论

### R1915：Isolated actual terminal vertices for many complete ramified logarithm sums

在 w 远大于辅助素数的范围，取判别式 −w 上范数 t≡3 mod 4 的素理想源。借 j=1728 处的整四元格，证明当 qrt<√w 时每个 q 邻点在全部源与全部所选辅助素数中只有这一条边。几乎所有给定进度 w 同时有大量这样的 t 和 q。故保留实际终点时，各 q 的完整正号对数和在模掉所有原点误差后仍线性无关，尚需与指定 Y 配对。[完整证明](results/R1915-isolated-actual-terminal-vertices-for-many-complete-ramified-logarithm-sums.md)。

### R1916：An explicit nonzero annular derivative and infinitely many exterior primes on the marked 67-ray

在研究素数67，原648标记与二层737个本原轨点给首指标2，三种精确运算得到第58对数导数57 mod 67。故所有充分高的原平凡驯角有号整数均含外素因子，单条研究射线产生无穷个不同外素数。[完整证明](results/R1916-an-explicit-nonzero-annular-derivative-and-infinitely-many-exterior-primes-on-the-marked-67-ray.md)。

### R1917：One motivic symbol at composite level and its two finite-field points for the full horizontal modulus

在同一全复合层的一枚 Siegel 单位 K₂ 符号上同时恢复两条原 Kato 列的全部研究素幂分量。粗数筛使一切交叉 Euler 因子为单位，有限域的两个真点经 −W 倍直接给原 Frobenius 读数。[完整证明](results/R1917-one-motivic-symbol-at-composite-level-and-its-two-finite-field-points-for-the-full-horizontal-modulus.md)。

### R1918：Prescribed complete positive moments along an isolated horizontal path

对所有充分大 p，在无穷多 w 上可同时任意指定判别式 −w 真实水平路径两侧及任意有限多维理想类盒中除中心外各源的完整正号一阶对数矩阵，已与指定 Y 配对。证明用两种互补旧标记、带标同源图、Q(i) 惯性及 Kummer。每个读数的每条边均在全体源中孤立，未控制其余源总和。[完整证明](results/R1918-prescribed-complete-positive-moments-along-an-isolated-horizontal-path.md)。

### R1919：One sign on the whole inert auxiliary product and the full-depth diagonal comparison

两张真实对角表的混合矩在偶层归一后皆有非零剩余级数。全辅助群上的开根符号因此统一。研究素数惯性且参考混合坐标为单位时，原通常主部无限迫对角坐标在实际深度整层消失。[完整证明](results/R1919-one-sign-on-the-whole-inert-auxiliary-product-and-the-full-depth-diagonal-comparison.md)。
