# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：814b722febc424b50eff9f533bbfc93d87ff6739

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

### R1863：One incoming trace of the two-logarithm sum recovers every active line weight

取 a=28N，先固定 p 和充分大的 q，再取充分大的 r。双对数求完整 q 入边和后，保留 r 出边可同步恢复每个有效 q 线权模常数，协向量映射秩至少为 p q³ 的固定正常数倍。任意非零 b 的实际读数在正比例于 r 的方向上非零，仍须控制下一次范数与格求和。[完整证明](results/R1863-one-incoming-trace-of-the-two-logarithm-sum-recovers-every-active-line-weight.md)。

### R1864：The fixed cubic Robert class and primitive two-place cups at all sufficiently large inert study primes

固定 S₃ 域 K(∛10) 上，原 E225 的两非平三次分量由 E22500 和 E144 的非零中央值校准。原 Robert 类与同一系统导数的两地 Weil 杯在所有充分大惯性研究素数、所有精度均本原，新增辅助层仍可在研究处完全分裂。[完整证明](results/R1864-the-fixed-cubic-robert-class-and-primitive-two-place-cups-at-all-sufficiently-large-inert-study-primes.md)。

### R1865：All squarefree products of inert logarithms and one common strict Selmer space

任意多个惰性相对对数的全轨道矩受同一有理严格 Selmer 空间控制。原主部若无限，一切非零三重矩必须在同一个有限射影平面给出不共线三点，二次域可逐组三元选取。[完整证明](results/R1865-all-squarefree-products-of-inert-logarithms-and-one-common-strict-selmer-space.md)。

### R1866：Unbounded Hecke degree on the second direction even at one receiving vector

固定 p,q 后，单个接收格与任意非零模 p 向量上的各阶 q 来向场对剩余 r 方向的函数，在线性阶数不超过 (log log r)/(2 log q) 减固定常数时线性无关。最后的 Λ 映射恢复固定层权三递推，前 L 个独立场至少损失 L 减固定层维数维。[完整证明](results/R1866-unbounded-hecke-degree-on-the-second-direction-even-at-one-receiving-vector.md)。

### R1867：The fixed strict Selmer dual detected by differences of the two cubic Robert cups

在固定三次域把两个相反角色的 Robert 类与单素射线角色配对，得到原 Tate 系数的两枚杯；局部主项相消后的差由真正的 Heisenberg 交换子调节。变动辅助素数可给出同一固定受限严格 Selmer 对偶中的任意泛函。[完整证明](results/R1867-the-fixed-strict-selmer-dual-detected-by-differences-of-the-two-cubic-robert-cups.md)。

### R1868：Two skew matrices give all the actual inert derivatives up to one scalar

两张由原局部化和放宽条件构成的反对称矩阵，用同一个标量给出一切惰性平方自由导数和原对数读值。所有支撑共用两阵，包含深驯惯性，非零三重矩的第二因子也已确定。[完整证明](results/R1868-two-skew-matrices-give-all-the-actual-inert-derivatives-up-to-one-scalar.md)。

### R1869：Fixed marked generators with no moving index and the discriminant support of the actual inverse

固定有限个原 CM 移位在所有避开固定坏素的完整除点概形上生成整坐标环。用这些标记构造的第三逆联合整环在 étale 研究位没有额外判别式素，其指数长度给出原分母的逐层下界。[完整证明](results/R1869-fixed-marked-generators-with-no-moving-index-and-the-discriminant-support-of-the-actual-inverse.md)。
