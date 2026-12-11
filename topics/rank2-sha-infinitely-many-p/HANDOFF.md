# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：abd11c6880901e410e72ac9b73ba2ccd7b4047b3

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

### R1877：Exact contents of the marked division norm and discriminant with a common archimedean generator

逐素位计算原三阶逆在带标范数和判别式中的精确高斯赋值，并将二者放在同一组复球面平均下比较。三个独立选择的循环生成步长保留真实分母及模常数分母，且使整层所有复共轭同时满足 M^{1/2+o(1)} 上界。[完整证明](results/R1877-exact-contents-of-the-marked-division-norm-and-discriminant-with-a-common-archimedean-generator.md)。

### R1878：Ideal norms in the fixed Robert translation field for the one-sided prime test

两固定度 p 的循环域上明确的范数理想同时在类群模 p 消失，当且仅当原单侧两杯之差为零。两个秩零三次伴随使严格核上的转移为同构，完整射线类群的一阶增广充分条件仍有超过实际检测的维数损耗。[完整证明](results/R1878-ideal-norms-in-the-fixed-robert-translation-field-for-the-one-sided-prime-test.md)。

### R1879：One-digit transport at the second prime for all ideal Hecke returns

以全好理想为后续 Hecke 指标，先取真实全 q 入边，固定旧余类的返格只保留模 r 一层射影运输，连 p 标签也去掉，实际重数列张成全部 Λ_M 像。借 K=Q(√21) 的单位归一、有限个非奇异平面碰撞限制和矩阵系数的支集秩界，无损保留全部小素数行。[完整证明](results/R1879-one-digit-transport-at-the-second-prime-for-all-ideal-hecke-returns.md)。

### R1880：The four original differences over algebraic germs and an adelic radius bound

原四映射的共同留数障碍延伸到一切分歧代数芽。任一同一复参数上的二阶亚纯解族至少一项的加权分母以对数增长，上极限常数至少四分之一。[完整证明](results/R1880-the-four-original-differences-over-algebraic-germs-and-an-adelic-radius-bound.md)。

### R1881：All starting classes and all ideal summands with two observed residual directions

各起点格及全部右理想（含非主和一切终点类）都按真实质量合并，只记录固定两条模 r 方向的像。借 Spin 双陪集统一终点和短射影提升，Norm 𝔡≤r^(31/8) 内的列在最终格向量求和后仍有 ≫r^(1/2−ε) 秩。[完整证明](results/R1881-all-starting-classes-and-all-ideal-summands-with-two-observed-residual-directions.md)。

### R1882：Independent pullbacks of every contraction and two lower bounds for its denominator

同一固定乘子在全部深度和任意多个互素拉回下给代数独立的原逆差分。单个逆差分的加权分母除以截断对数，上极限至少二分之一，下极限至少四分之一，固定坏位均可删去。[完整证明](results/R1882-independent-pullbacks-of-every-contraction-and-two-lower-bounds-for-its-denominator.md)。

### R1883：The primitive character determinant of the marked inverse at both study places and every fixed external place

原标记函数及三阶逆的最高层特征行列式满足固定比值 q³。两个研究素位的赋值由连通高斯和与各驯角色的两项 Mellin 首次数精确给出，每个固定外素位在充分高层对每一个本原特征均只保留已知的垂直因子。[完整证明](results/R1883-the-primitive-character-determinant-of-the-marked-inverse-at-both-study-places-and-every-fixed-external-place.md)。
