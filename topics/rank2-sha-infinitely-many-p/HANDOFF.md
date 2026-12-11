# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：e0bafd0906a0eeb52f64df6c51f364a0dafee2c3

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

### R1890：Balanced sources and isolated actual directions with the common modulus and positive Frobenius projection

共同平方自由模 n 下，借 F_w 有理标记点和 q 图混合，≍w 个均衡源有某 p∣n 的正 Frobenius 投影非恒定。选大固定 d_q 后单圆 Weil 界压过所有短同余碰撞，逆取 a=wqu−D 得真实线性权 m=±1 的单方向非零项。完整同构类先合并，其他类同时撞入该方向的比例趋零。[完整证明](results/R1890-balanced-sources-and-isolated-actual-directions-with-the-common-modulus-and-positive-frobenius-projection.md)。

### R1891：The integral Dwork annulus readings of the original signed determinant and its old vertical parameters

平凡驯角的相邻有号整数之比由原 Mellin 单位所定义的一枚整 Dwork 测度的环带质量和有限个多项式根精确读取。逐个校正规范后的旧竖赋值可确定单层符号，并得 A_n≡±1 mod q^{n−1}，每次激活的真实外理想范数至少为 (q^{n−1}−1)²。[完整证明](results/R1891-the-integral-dwork-annulus-readings-of-the-original-signed-determinant-and-its-old-vertical-parameters.md)。

### R1892：Simultaneous large class numbers in an ordered cluster with a common rough divisor

用多对数模进度、短欧拉乘积和 Maynard 正权构造任意固定长度的相近素数 qᵢ=dᵢn−1，n 平方自由且粗。每个小素数在每个较大负判别式域惰性，全部 h(−qᵢ)/√qᵢ 同时趋于无穷。指定 −w 原轨道内几乎每个源见到任意固定多种真实值。[完整证明](results/R1892-simultaneous-large-class-numbers-in-an-ordered-cluster-with-a-common-rough-divisor.md)。

### R1893：The two ordinary Euler factors, rational reflection primes, and the single norm ideal on the conjugate division axis

普通分裂研究素数的两枚中央 Euler 因子乘积恰为相应固定曲线有限群阶除 p，两共轭 CM 轴均有原始整坐标。反射素数的有理杯积由单个次数 2(p−1) 的单侧除点域中一枚理想检测，并保留通常主部的全深密度尺度。[完整证明](results/R1893-the-two-ordinary-euler-factors-and-the-single-reflection-norm-ideal-on-the-conjugate-division-axis.md)。

### R1894：One closed CM isogeny path for all rational sources and their actual positive logarithm sums

在判别式 −w 的 h 个实际有理源上固定同次数且素于 2Nwq 的一条闭合同源路径，仅选一条起始 q 线。相邻起点只改变一源。固定日志原点和随路径传入原点两法下，均有正比例起点使全 h 源按共同 q 线合并的正投影加权和非恒定，Frobenius 共轭线仍可成对合并。[完整证明](results/R1894-one-closed-cm-isogeny-path-for-all-rational-sources-and-their-actual-positive-logarithm-sums.md)。

### R1895：The integral tensor of Frobenius pairs, its full prime-power bound and an absolute twelve

用判别式 −w 的全部有理源及 q 线上 Frobenius 对构造无生成元的整张量。在所有大 p 上其阶给整个通常主部的指数上界。任意固定长度相近素数组可令每对张量群阶恰 12n，n 平方自由且粗，目标若失败则所有完整张量最终被 12 杀掉。[完整证明](results/R1895-the-integral-tensor-of-frobenius-pairs-its-full-prime-power-bound-and-an-absolute-twelve.md)。
