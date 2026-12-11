# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：f1d8a543dcec7865e4e0cc4a79830dffcc070204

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

### R1929：A degree-$b$ marked-torsor isogeny and the finite norm-one evaluation of every strict Selmer row

对每个原严格 Selmer 类（包括有非零 Sha 像者），在其真正的 b-覆盖上用次数 b 的标记除子和模 b 乘积角色构造精确的半阿贝尔同源核。反射位全部 b 个范一坐标之积给原二阶杯，研究素幂无损；标记可取单个全实对称群域。[完整证明](results/R1929-a-degree-b-marked-torsor-isogeny-and-the-finite-norm-one-evaluation-of-every-strict-selmer-row.md)。

### R1930：A fixed Galois trace test from all ordinary and supersingular points

固定 q，把真实邻点正号 Kummer 类送入奇中心角矩阵，得到固定曲线上的一阶表示。若原 Selmer 维至少三，则其紧支撑一次上同调在每个指定反射元的迹的一阶项在完整中心环上为零。普通项按 π 所在阶合并，给出 q 射影阶含 p 时也成立的 Kummer 抵消。任一非零元足以证通常 p 主部为零。 对每个充分大 p 及随后所有充分大辅助 q，证明几何 Kummer 满像。[完整证明](results/R1930-a-fixed-galois-trace-test-from-all-ordinary-and-supersingular-points.md)。

### R1931：The exact usual Fitting ideal of each full inert mixed coordinate

惯性研究素数上，对任意偶数个惯性辅素，参考矩为单位时原有界整表混合矩生成通常 Selmer 群只在这些辅位换横截条件后的第零 Fitting 理想。用高权降回原系统的生成性和同一局部化方阵，精度不折半。[完整证明](results/R1931-the-exact-usual-fitting-ideal-of-each-full-inert-mixed-coordinate.md)。

### R1932：Full relative Kato lifts for every strict torsor with auxiliary ramification only at transposition reflection primes

每个真实严格类的已归一 Kato 双列均可升入整条带标记曲线的相对 étale 二阶上同调。Lefschetz 铅笔确保惯性固定标，额外允许分歧均可限制到旧射线上的单对换反射素位，各处实际惯性行只在两标间取相反值。[完整证明](results/R1932-full-relative-kato-lifts-for-every-strict-torsor-with-auxiliary-ramification-only-at-a-single-transposition.md)。

### R1933：An integral convolution unit and the translated Bianchi cocycle for the entire marked central column

用原曲线四挠点构造增广为 (π−1)/6 的整群环单位，使同一 K 有理相关和保留各辅助 q 幂角色的整个真实中心列。完整旧标记的相关和由固定 180 层 Sczech 余循环给出，共有固定外分母，整列欧氏字长为 O(ℓ log ℓ)。[完整证明](results/R1933-an-integral-convolution-unit-and-the-translated-bianchi-cocycle-for-the-entire-marked-central-column.md)。
