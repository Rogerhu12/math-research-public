# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：2f59edb09d47dbfe0ddb33e0414abb2dc8a42c19

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- [两种研究素数都适用的有界整表](notes/2026-12-11-both-study-prime-types-on-one-bounded-integer-brandt-table-and-the-absolute-factor-twenty-four.md)。$K=\mathbf Q(\sqrt{-3})$，惯性 $q,r$ 满足 $\gcd(q+1,r+1)=24n$，$n$ 平方自由且最小素因子趋于无穷。只须在无穷多个 $n$ 上有 $24W_{EE}\ne0$ 或 $24W_{ER}\ne0$。这几篇的交叉参考曲线记作 $R:y^2=x^3-1800$。[整壳](notes/2026-12-11-one-eisenstein-norm-sum-with-twelve-lifts-per-pair-and-a-positive-proportion-in-every-row.md)把前者化成 $N(a)+N(b)=qr$ 上一个固定权的全和。[二元乘积](notes/2026-12-11-the-entire-two-prime-brandt-table-in-a-product-of-binary-series-at-all-indices.md)在所有输出指标都只给原表乘同一新形式。
- [所有研究素数的精确比较](notes/2026-12-11-one-rational-three-torsion-reference-and-the-exact-usual-ideal-at-both-types-of-study-prime.md)另用固定秩零参考 $R_+:y^2=x^3+5625$。对所有充分大的普通或超奇异研究素数，参考矩为单位时，原矩生成通常群的第零 Fitting 理想。[整个通常主部的公式](notes/2026-12-11-the-full-primary-profile-on-one-block-and-the-exact-point-determinant-at-every-pair.md)给二元矩的截断赋值等于主部阶赋值加两倍有理点约化行列式赋值。[同选完整点行](notes/2026-12-11-simultaneous-full-depth-point-rows-and-every-even-reference-moment-on-one-prime-sequence.md)能使任意有限组研究素数共用辅助对，并使参考项和点行列式均可逆。仍须原矩在无穷多个研究素数上有某深度的非零值。
- 可取 $r>q^{27}$。[指定两个对数后的估计](notes/2026-12-11-all-prescribed-second-logarithms-and-disjoint-complete-residue-systems-inside-the-actual-columns.md)在每个第二纤维给成套的不交列组，第一矩跑遍全环。还能在完整收缩中删去比例趋一的列。要证删完留下的各组按原第二对数相加非零。
- 另在[同阶素数簇](notes/2026-12-11-bounded-orders-on-simultaneous-prime-tuples-and-exact-differences-in-ring-class-fields.md)上，整个 Heegner 导数点的约化若有无界阶即可。[绝对常数十二](notes/2026-12-11-the-integral-tensor-of-frobenius-pairs-its-full-prime-power-bound-and-an-absolute-twelve.md)给出 $\mathbf Q(\sqrt{-w})$ 的真实 Frobenius 对张量。[固定复乘点](notes/2026-12-11-a-fixed-cm-list-with-simultaneous-full-order-in-every-rational-projection-of-the-cluster.md)和[有理源的混合](notes/2026-12-11-square-root-support-from-inert-two-step-paths-and-simultaneous-mixing-on-the-actual-ramified-orbit.md)控制每个研究素因子的实际非零支撑。待证原始全和乘十二以后非零。
- [完整素数指标只读一个格的一条向量](notes/2026-12-11-the-complete-prime-coefficient-at-one-explicit-quaternary-lattice-and-one-vector.md)。取 $N=24300,D=4N,a=7D$，$p,q\equiv-1\bmod120$ 且都为 $1\bmod7$，$q\equiv-1\bmod p$。$M_*=\langle1\rangle\perp D(X^2+Y^2+YZ+2Z^2)$，$b=(1,0,0,0)$。只须无穷多个 $p$ 各有 $q$ 使式 (2) 中全部 $q(q-1)$ 个入方向在 $b$ 的原加权和非零。[同一整壳](notes/2026-12-11-one-integral-quaternary-shell-at-p-times-q-squared-and-the-exact-number-at-every-direction.md)是 $an^2+7x^2+7y^2+c^2=pq^2$，$y\equiv c\bmod2$，$q\nmid n$。
- [固定方向隔离原对数](notes/2026-12-11-isolating-one-logarithm-after-the-entire-norm-and-prime-shell-sums-at-a-fixed-direction.md)后，[按原质量先合并所有格](notes/2026-12-11-a-growing-rank-after-the-full-genus-sum-on-a-common-finite-quadric.md)。同一有限二次曲面上的方向乘标记矩阵秩 $\gg_{p,u,\varepsilon}q^{1/2-\varepsilon}$，$u$ 是预定进度中正比于 $p$ 的素数。仍须证明所有行之和非零，不能省略方向。原消失蕴涵见[全环类导数](notes/2026-12-11-two-vanishing-moments-for-every-ring-class-character-of-order-p-without-tame-acyclicity.md)。
- [第一层全除点群概形上的等价判据](notes/2026-12-11-an-equivalence-on-the-entire-first-division-scheme-and-sifting-every-other-study-factor.md)。固定 $G$ 是原曲线的有理函数，$I$ 是全复乘单位群的增广理想。任意大的 $Y$ 下要找到分裂 $q$，使 $q-1$ 在固定坏集外的因子全大于 $Y$ 且不整除 $\#E(\mathbf F_q)$，而 $G|_{E[q]}\notin I^3 A(q)$。四次或一个单侧核也等价。[四个固定小映射](notes/2026-12-11-one-fixed-rational-function-and-four-fixed-differences-on-the-entire-division-algebra.md)在另一族筛过的导子上给充分检验。全曲线上有[共同留数障碍](notes/2026-12-11-a-joint-residue-obstruction-for-all-four-maps-and-linear-degree-on-every-division-orbit.md)，仍需有限轨道上的整性失败。
- [整层复乘塔](notes/2026-12-11-one-trace-normalized-third-inverse-in-the-full-integral-tower-of-every-sifted-conductor.md)上的归一三次逆差分，在两处的[插值分母逐层相同](notes/2026-12-11-a-self-dual-integral-fourier-law-and-equal-denominators-at-both-primes-in-the-entire-cm-tower.md)。[全平坦除点代数](notes/2026-12-11-the-entire-finite-flat-division-algebra-and-the-exact-two-variable-order-without-a-character-projection.md)保留连通和全部非本原层，$I^3$ 的首个障碍层由原两变量二次项的共同赋值给出。
- [研究素数分歧的野层](notes/2026-12-10-a-wild-degree-p-trace-at-moving-discriminant-minus-p-and-the-cubic-local-test-for-the-entire-usual-primary.md)取 $p\equiv71\bmod120$、$F=\mathbf Q(\sqrt{-p})$。在[真实六维商](notes/2026-12-10-one-de-rham-line-controls-the-entire-ramified-jet-and-all-three-mixed-divisibilities.md)中用三组整轨道和检验三次和 $p+2$ 次两枚局部障碍。对每个这样的充分大 $p$，[单个素导子的每个标记里都有真实返回线张成全商](notes/2026-12-10-the-full-six-dimensional-wild-quotient-at-every-single-label-of-one-prime-conductor.md)。待证原定系数的全和在无穷多处不落入相应差分子空间，详见 [open](open.md)。
- 取迹到一级后，[原配对只读一个常数项](notes/2026-12-10-a-level-one-theta-square-and-one-constant-term-for-the-original-inert-pairing.md)。以 $z=1/j$ 展开，按 $p=12m+5$ 或 $12m+11$ 取 $W=E_2^2/E_4^{3/4}$ 或 $E_2^2 E_4^{3/4}/E_6$。[固定 Hankel 阵](notes/2026-12-10-a-fixed-hankel-sequence-and-the-indispensable-corner-at-infinity-in-the-original-inert-test.md)从 $[z^{m+1}]W$ 起取 $m+1$ 或 $m+2$ 阶，未替换时为单位。[原替换列](notes/2026-12-10-the-marked-column-from-one-fixed-two-variable-array-at-the-actual-prime-index.md)取固定双变量表的第 $p$ 列，待证无穷多个惯性素数上换列后行列式恰被 $p$ 整除一次。自动的一次必须留在判据里。

## 新增数学结论

### R1952：The ramified anticyclotomic quadratic moment of the fixed curve of conductor 389

对正密度普通研究素数，在随p分歧的虚二次域上把固定389a的真首野二次矩写为固定Brandt行的加法邻坐标二次迹，保留各理想类的真实偏移。用Lei–Neamțu预印本的一向主猜想整除，任一层精度下非零即可证明原曲线整个通常Sha的p主部有限。[完整证明](results/R1952-the-ramified-anticyclotomic-quadratic-moment-of-the-fixed-curve-of-conductor-389.md)。

### R1953：Exchange symmetry, Fricke parity, and the exact test on isolated residual blocks

严格求出角循环的交换符号与Fricke稳定旧层的迹反对称，并证明隔离A-free残余单块上全迹零迫C/M_r对角零。进一步纯局部证明char0 cuspidal ρ|B不可约，故Hom(St,Endρ)=0，原角循环同一辅素type严格消失，双辅须两处均跨type。模p角映射恰由projective Perm的连接同构Hom(Aug,Endρbar)=H¹(G,Endρbar)产生，保留真正整同余/导出数据，未把无equiv lift或generic L非零冒充原迹。[完整证明](results/R1953-exchange-symmetry-fricke-parity-and-the-exact-test-on-isolated-residual-blocks.md)。

### R1954：The tame Mordell–Weil pairing as the first variation of one elliptic Frobenius determinant

同一固定四次曲线在全部有限扩域上的完整 Mellin 和，给出带分母与边界修正的驯 Mordell–Weil 配对。全部特征多项式的整群环关系与真实自相关给出参考列的明确模秩下界。[完整证明](results/R1954-the-tame-mordell-weil-pairing-as-the-first-variation-of-one-elliptic-frobenius-determinant.md)。

### R1955：Three unramified torus periods on one ordinary form of weight $p+1$ detecting the ramified quadratic moment

固定秩二曲线389a1的首个分歧反圆周层由同一普通权p+1新形式的整圈无有限分歧Hecke角色周期恢复。整有限差分逐阶还原全部p个原系数模p，特别是三角周期的二阶差给原通常Sha主部有限的充分判据。[完整证明](results/R1955-three-unramified-torus-periods-on-one-ordinary-form-of-weight-p-plus-one-detecting-the-ramified-quadratic-moment.md)。
