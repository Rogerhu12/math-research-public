# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：ec1a914be6eab97d0f949423e4e401ebd46f0d8f

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- [完整素数指标只读一个格的一条向量](notes/2026-12-11-the-complete-prime-coefficient-at-one-explicit-quaternary-lattice-and-one-vector.md)。取 $N=24300,D=4N,a=7D$，$p,q\equiv-1\bmod120$ 且都为 $1\bmod7$，$q\equiv-1\bmod p$。$M_*=\langle1\rangle\perp D(X^2+Y^2+YZ+2Z^2)$，$b=(1,0,0,0)$。只须无穷多个 $p$ 各有 $q$ 使式 (2) 中全部 $q(q-1)$ 个入方向在 $b$ 的原加权和非零。[同一整壳](notes/2026-12-11-one-integral-quaternary-shell-at-p-times-q-squared-and-the-exact-number-at-every-direction.md)是 $an^2+7x^2+7y^2+c^2=pq^2$，$y\equiv c\bmod2$，$q\nmid n$。
- [固定方向隔离原对数](notes/2026-12-11-isolating-one-logarithm-after-the-entire-norm-and-prime-shell-sums-at-a-fixed-direction.md)后，[按原质量先合并所有格](notes/2026-12-11-a-growing-rank-after-the-full-genus-sum-on-a-common-finite-quadric.md)。同一有限二次曲面上的方向乘标记矩阵秩 $\gg_{p,u,\varepsilon}q^{1/2-\varepsilon}$，$u$ 是预定进度中正比于 $p$ 的素数。仍须证明所有行之和非零，不能省略方向。原消失蕴涵见[全环类导数](notes/2026-12-11-two-vanishing-moments-for-every-ring-class-character-of-order-p-without-tame-acyclicity.md)。
- [第一层全除点群概形上的等价判据](notes/2026-12-11-an-equivalence-on-the-entire-first-division-scheme-and-sifting-every-other-study-factor.md)。固定 $G$ 是原曲线的有理函数，$I$ 是全复乘单位群的增广理想。任意大的 $Y$ 下要找到分裂 $q$，使 $q-1$ 在固定坏集外的因子全大于 $Y$ 且不整除 $\#E(\mathbf F_q)$，而 $G|_{E[q]}\notin I^3 A(q)$。四次或一个单侧核也等价。[四个固定小映射](notes/2026-12-11-one-fixed-rational-function-and-four-fixed-differences-on-the-entire-division-algebra.md)在另一族筛过的导子上给充分检验。全曲线上有[共同留数障碍](notes/2026-12-11-a-joint-residue-obstruction-for-all-four-maps-and-linear-degree-on-every-division-orbit.md)，仍需有限轨道上的整性失败。
- [整层复乘塔](notes/2026-12-11-one-trace-normalized-third-inverse-in-the-full-integral-tower-of-every-sifted-conductor.md)上的归一三次逆差分，在两处的[插值分母逐层相同](notes/2026-12-11-a-self-dual-integral-fourier-law-and-equal-denominators-at-both-primes-in-the-entire-cm-tower.md)。[全平坦除点代数](notes/2026-12-11-the-entire-finite-flat-division-algebra-and-the-exact-two-variable-order-without-a-character-projection.md)保留连通和全部非本原层，$I^3$ 的首个障碍层由原两变量二次项的共同赋值给出。
- [全部驯斜率的共同多项式](notes/2026-12-10-one-compatible-quadratic-on-all-tame-directions-in-the-ramified-test-and-two-coordinates-sufficient-after-any-prescribed-tail.md)。若存在一处野局部失败，则至多两个固定素数足以在任意指定其余斜率后使大部分取值失败。待证无穷多处归一二次式或仿射式非零。
- [单侧原轨的首阶界](notes/2026-12-10-a-large-prime-order-one-sided-orbit-with-simultaneous-central-nonvanishing-and-a-bound-for-its-integral-order.md)在正下对数密度的研究素数给 $s<3(p-1)/8$。[两个幂迹](notes/2026-12-10-the-study-prime-frobenius-and-two-trace-tests-in-the-marked-ray-residue-field.md)检测 $s\le3$，仍欠这一低阶界。[固定有理热核](notes/2026-12-10-one-rational-euler-primitive-on-all-inert-critical-disks-without-a-tame-projector.md)在全部惯性临界盘的统一整化分母给同一原曲线的另一检验。

- [研究素数分歧的野层](notes/2026-12-10-a-wild-degree-p-trace-at-moving-discriminant-minus-p-and-the-cubic-local-test-for-the-entire-usual-primary.md)取 $p\equiv71\bmod120$、$F=\mathbf Q(\sqrt{-p})$。在[真实六维商](notes/2026-12-10-one-de-rham-line-controls-the-entire-ramified-jet-and-all-three-mixed-divisibilities.md)中用三组整轨道和检验三次和 $p+2$ 次两枚局部障碍。对每个这样的充分大 $p$，[单个素导子的每个标记里都有真实返回线张成全商](notes/2026-12-10-the-full-six-dimensional-wild-quotient-at-every-single-label-of-one-prime-conductor.md)。待证原定系数的全和在无穷多处不落入相应差分子空间，详见 [open](open.md)。

- 取迹到一级后，[原配对只读一个常数项](notes/2026-12-10-a-level-one-theta-square-and-one-constant-term-for-the-original-inert-pairing.md)。以 $z=1/j$ 展开，按 $p=12m+5$ 或 $12m+11$ 取 $W=E_2^2/E_4^{3/4}$ 或 $E_2^2 E_4^{3/4}/E_6$。[固定 Hankel 阵](notes/2026-12-10-a-fixed-hankel-sequence-and-the-indispensable-corner-at-infinity-in-the-original-inert-test.md)从 $[z^{m+1}]W$ 起取 $m+1$ 或 $m+2$ 阶，未替换时为单位。[原替换列](notes/2026-12-10-the-marked-column-from-one-fixed-two-variable-array-at-the-actual-prime-index.md)取固定双变量表的第 $p$ 列，待证无穷多个惯性素数上换列后行列式恰被 $p$ 整除一次。自动的一次必须留在判据里。
- [两个共同导子](notes/2026-12-10-two-weights-on-one-pair-of-conductors-extract-the-same-multiple-of-every-supersingular-vertex.md)能在整图商提取任意顶点的同一原标量倍，仍须使标量在无穷多处非零。分裂射线的[同一整同调类](notes/2026-12-10-the-two-marked-moments-as-periods-of-integral-classes-at-one-fixed-bianchi-level.md)可在固定 Bianchi 层读原矩，[两个尖点](notes/2026-12-10-two-explicit-cusp-loops-splitting-the-integral-marked-period-at-all-large-study-primes.md)给真整截面，需证实际同调类在原商有像。

## 新增数学结论

### R1869：Fixed marked generators with no moving index and the discriminant support of the actual inverse

固定有限个原 CM 移位在所有避开固定坏素的完整除点概形上生成整坐标环。用这些标记构造的第三逆联合整环在 étale 研究位没有额外判别式素，其指数长度给出原分母的逐层下界。[完整证明](results/R1869-fixed-marked-generators-with-no-moving-index-and-the-discriminant-support-of-the-actual-inverse.md)。

### R1870：Large rank after the final lattice sum on equal-length paths with one actual initial edge

固定格与一条实际首边不变，保留同一充分大偶长度的各返回路径。经过完整 Λ 范数求和后，分列矩阵仍有至少 r 的 1/2−ε 次幂的常数倍秩；全体指定素指标可由线性组合独立读出。仍须控制原来的同长列和。[完整证明](results/R1870-large-rank-after-the-final-lattice-sum-on-equal-length-paths-with-one-actual-initial-edge.md)。

### R1871：The moving discriminant of the single marked coordinate and its cost for the actual inverse

用原非扭零点的 CM 原始分母理想给出每个固定方向差值范数的准确极限，证明单一标记坐标的外判别式对轨长超线性，并量化以它插值真实第三逆所需的外分母。[完整证明](results/R1871-the-moving-discriminant-of-the-single-marked-coordinate-and-its-cost-for-the-actual-inverse.md)。

### R1872：The Smith factors of actual three-prime Heegner matrices and the entire usual primary

导子389固定两枚辅助素数后，全部三素数原导数在新素数处的读值矩阵有非零三阶子式与整个通常主部有限等价。有限时实现全部 Smith 因子，无限时每一精度同时经秩二自由模分解。[完整证明](results/R1872-the-smith-factors-of-actual-three-prime-heegner-matrices-and-the-entire-usual-primary.md)。

### R1873：The one-sided vanishing density of the two cubic Robert cups and the usual primary corank

在不预设通常 Selmer 局部化的单侧标记素数中，计算两枚原三次 Robert 杯积之差消失的精确相对密度及全深极限；指数为通常主部余秩，有限时首常数还读出局部 Mordell–Weil 指数与通常主部阶。[完整证明](results/R1873-the-one-sided-vanishing-density-of-the-two-fixed-cubic-robert-cups-and-the-usual-primary-corank.md)。

### R1874：The exact law of the reciprocal Heegner matrix and four primes suffice

同一张导子与读值素数表已够检验导子389的原通常主部。有限时得到真实矩阵的精确逐次分布、最小行列式赋值和达到比例。四枚变动素数在充分高精度的成功率至少为一减常数除以研究素数。[完整证明](results/R1874-the-exact-law-of-the-reciprocal-heegner-matrix-and-four-primes-suffice.md)。

### R1875：Large final rank with all first edges and actual path multiplicities in one-line transport packets

同一起点的全部首边与 Spin 返回路径以实际整数重数合并。终点仅记录模 r 运输和在一条全局固定线上的模 r² 作用，不再记录 p 运输；无限个共同长度上，完整 Λ 求和后仍保留至少 r 的 1/2−ε 次幂的常数倍秩，且每个非零包的原路径数无界。[完整证明](results/R1875-large-final-rank-with-all-first-edges-and-actual-path-multiplicities-in-one-line-transport-packets.md)。
