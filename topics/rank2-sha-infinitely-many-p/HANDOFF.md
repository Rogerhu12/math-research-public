# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：da778aab6f922fbb4c4096037f3ad8cecc34f77c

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

### R1896：A linear lower bound on the Teichmüller congruence of every exterior prime of the actual marked determinant

对原有号行列式的每个移动外素数 ℓ 证明 n≤(r+1)v_q(ℓ^{q−1}−1)+O_q(1)，其中 r=φ(q−1)/2。通过真正 Teichmüller 轴理想的平衡复乘同源，在各外部剩余特征中用整加法陪集的点重数控制零除子。平凡驯角的每个外素幂因子均至少为 q^{n−1}−1。[完整证明](results/R1896-a-linear-lower-bound-on-the-teichmuller-congruence-of-every-exterior-prime-of-the-actual-marked-determinant.md)。

### R1897：Full difference rank on the prime logarithm fibers and the one missing total

固定旧素数 11 取充分深偶次 CM 导子，闭环所有实际源和完整 p 对数纤维合并。用加法特征、非分裂环面生成元迹及增广对偶排除劈裂，证明固定日志相邻起点差秩恰 p−1，整矩阵满秩 p 当且仅当原 −w 总和非零。另核导子下降和中心化角色混合矩的反射消去。[完整证明](results/R1897-full-difference-rank-on-the-prime-logarithm-fibers-and-the-one-missing-total.md)。

### R1898：A fixed CM list with simultaneous full order in every rational projection of the cluster

预先固定同一复乘阶上有限个标记点。沿相近素数组可选任意固定多个点，使所有非零小系数组合在各 w 的有理投影均恰 n 阶，所有 p∣n 同时有效。全图上任意接近一的比例的源可同时见到这样的多个靶。[完整证明](results/R1898-a-fixed-cm-list-with-simultaneous-full-order-in-every-rational-projection-of-the-cluster.md)。

### R1899：The exact row module for the common squarefree logarithm in both traversal directions

共同平方自由模 n 的所有真实对数纤维同时保留，允许不同 p 在不同非有理标记顶点活跃。一条固定闭环用正反向对偶同源遍历，两向相邻差在 Z/n 上张成全增广。原行模精确为总和属于 S₀·(Z/n) 的向量，任意分块并和仍成立。[完整证明](results/R1899-the-exact-row-module-for-the-common-squarefree-logarithm-in-both-traversal-directions.md)。

### R1900：Square-root support from inert two-step paths and simultaneous mixing on the actual ramified orbit

固定复乘阶出发，分裂素数走一步、惰性素数走两步。所有不同导子的约化在平方根范围无碰撞，加权欧拉乘积保住完整 √w 下界。指定 −w 轨道内几乎每个源在每个 p∣n 上同时远离常值，删去少量真实 Frobenius 对后差仍生成整个 n 阶群。[完整证明](results/R1900-square-root-support-from-inert-two-step-paths-and-simultaneous-mixing-on-the-actual-ramified-orbit.md)。

### R1901：Simultaneous blocks in the size of the original signed integers and Frobenius restrictions on a mixed marked ray

在任一固定起点进度上，原平凡驯角整数于 X^{1−o(1)} 个连续块逐层为单位，或超过 q^{n−1}·log X/(loglog X)^2 的常数倍。对同一真实多研究素数射线的原始 Fourier 和，证明每个移动外素需同时满足各研究位的定量 Frobenius 收缩，每个外素幂在全部野导子模数上有同一符号。[完整证明](results/R1901-simultaneous-blocks-in-the-size-of-the-original-signed-integers-and-frobenius-restrictions-on-a-mixed-marked-ray.md)。
