# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：eedc7320280f19e4d1e29d8abd5bd65984f2e5cb

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- 固定原曲线 $E:y^2=x^3+225$ 秩二，参考取 $R_+:y^2=x^3+5625$。[两类研究素数的精确比较](notes/2026-12-11-one-rational-three-torsion-reference-and-the-exact-usual-ideal-at-both-types-of-study-prime.md)在所有充分大的普通、超奇异研究素数及所有深度成立，原矩生成通常群的第零 Fitting 理想。[主部公式](notes/2026-12-11-the-full-primary-profile-on-one-block-and-the-exact-point-determinant-at-every-pair.md)给二元矩赋值等于主部阶赋值加两倍点行列式赋值。[同时选点行](notes/2026-12-11-simultaneous-full-depth-point-rows-and-every-even-reference-moment-on-one-prime-sequence.md)可使任意有限组研究素数共用辅助对、参考项和行列式均可逆。仍须原二元矩在无穷多个研究素数上有某深度非零。
- [有界整 Brandt 表](notes/2026-12-11-both-study-prime-types-on-one-bounded-integer-brandt-table-and-the-absolute-factor-twenty-four.md)取惯性 $q,r$，$\gcd(q+1,r+1)=24n$，$n$ 平方自由且最小素因子趋无穷。须无穷多个 $n$ 有 $24W_{EE}\ne0$ 或 $24W_{ER}\ne0$。此处旧参考为 $R:y^2=x^3-1800$。[十二个提升的整壳](notes/2026-12-11-one-eisenstein-norm-sum-with-twelve-lifts-per-pair-and-a-positive-proportion-in-every-row.md)把前者化成固定权的 $N(a)+N(b)=qr$ 全和。已付各行、指定对数纤维内的满秩及正比例支撑，仍需原加权全和非零。
- [全除点代数的等价检验](notes/2026-12-11-an-equivalence-on-the-entire-first-division-scheme-and-sifting-every-other-study-factor.md)用固定有理函数 $G$ 及全复乘单位群增广理想 $I$。须在任意粗筛阈值下找到非异常分裂 $q$ 使 $G|_{E[q]}\notin I^3A(q)$，全平坦塔已有精确障碍赋值。[共同整列与素数供给](notes/2026-12-11-a-common-integral-marked-moment-for-a-power-sized-product-of-study-primes-at-the-same-split-conductor.md)保留完整素于 $p$ 的迹，并给大研究素因子及共同整除。共同因子目前不足以压过真实二次矩高度。[普通素数的全辅助比较](notes/2026-12-11-keeping-both-tame-euler-factors-omitted-at-anomalous-auxiliaries-for-ordinary-study-primes.md)已去掉辅助非异常限制，保留全部被省的 Euler 因子及有限部分的整除下界。
- [固定四次式的 Lang 计算](notes/2026-12-11-the-tame-mordell-weil-pairing-as-the-first-variation-of-one-elliptic-frobenius-determinant.md)把原有理点配对读为同一椭圆 Frobenius 因子的行列式一阶项，全部扩域、全部可用合数精度及双取向均已核。原 theta 二次项的另一个算术系数仍待非零，不能由此配对的非零代付。
- [六标记 Prym](notes/2026-12-11-one-six-point-prym-carries-the-full-mordell-weil-kummer-extension-and-the-marked-tame-pairing.md)保留通常 Sha 的真实局部条件。[固定整 1-动机](notes/2026-12-11-one-fixed-integral-one-motive-through-every-layer-of-the-marked-prym-tower.md)在所有 $p^a$ 层将完整通常主部识别为实际 Prym 同源 Selmer 到标记商上同调的核。Jossen 的局部平凡性定理给任何额外 Tate 类在约化标记商中有无界阶，尚无所需全局上界。[同一个整 Alexander 模](notes/2026-12-11-one-integral-alexander-module-for-every-marked-prym-and-the-fixed-logarithm-extension.md)把全部层的一阶 Frobenius 数据放入固定几何扩张，并算出全行列式的固定 Kummer 常数。原配对在椭圆与边界两部分中抵消，待把原 Robert 二次项对齐到非对角扩张。
- 新固定曲线取 $E_0=389\mathrm a1$。[研究素数分歧的二次矩](notes/2026-12-11-the-ramified-anticyclotomic-quadratic-moment-of-the-fixed-curve-of-conductor-389.md)用 $F=\mathbf Q(\sqrt{-p})$，$p\equiv3\bmod4$、$(389/p)=-1$，普通且 $a_p^2\ne1\bmod p$。Lei–Neamti 的实际整除方向给原 theta 二次项在特征零非零足以控制完整通常主部。第一野层为导子 $p$，全部旧类的主化修正 $k_a$ 必须保留。[单个高权形式的全角周期](notes/2026-12-11-three-unramified-torus-periods-on-one-ordinary-form-of-weight-p-plus-one-detecting-the-ramified-quadratic-moment.md)恢复整层系数，[三完整中央值](notes/2026-12-11-three-complete-unramified-central-values-with-one-period-scale-for-the-ordinary-curve-of-conductor-389.md)付同一尺度及所有 Euler 因子。[全深比较](notes/2026-12-11-the-whole-ramified-anticyclotomic-series-from-unramified-torus-periods-of-ordinary-forms-at-fixed-tame-level.md)继续读取原级数的特征零阶，待证无穷多处阶恰二。
- [原角变形的迹与对称性](notes/2026-12-11-exchange-symmetry-fricke-parity-and-the-exact-test-on-isolated-residual-blocks.md)给真实双辅助构造及隔离剩余块上的精确矩阵判据。局部非零只在完整惯性模上已证，仍须全局块的对角投影非零。[旧导子逐点范数](notes/2026-12-11-exact-old-conductor-norms-for-upper-triangular-frobenius-and-twenty-four-old-character-traces.md)使完整旧分量上的二十四个指定加权迹消失，单分量的 genus 权仍需另付。特征零同辅助型的角耦合为零，跨型整同余与原正号单辅助、负号双辅助的符号条件必须保留。
- [同阶素数簇的有界阶检验](notes/2026-12-11-bounded-orders-on-simultaneous-prime-tuples-and-exact-differences-in-ring-class-fields.md)仍给另一入口，完整 Heegner 导数点在 $q_i=d_i n-1$ 的约化若有无界阶即可。四元整格的原方向全和、[分歧野层的六维商](notes/2026-12-10-one-de-rham-line-controls-the-entire-ramified-jet-and-all-three-mixed-divisibilities.md)、[固定 Hankel 阵的原换列](notes/2026-12-10-the-marked-column-from-one-fixed-two-variable-array-at-the-actual-prime-index.md)均保留在 open 及来源笔记。各自还需原指定全和或指定行列式的首个非零值。

## 新增数学结论

### R1962：One integral Alexander module for every marked Prym and the fixed logarithm extension behind the six Frobenius coefficients

六标记 Prym 各层的整同调来自同一 Alexander 模的显式商；固定有限对数层给全部一阶 Frobenius，任意非平分量的完整行列式是同一代数数的 Kummer 字符乘三次 Tate 因子。[完整证明](results/R1962-one-integral-alexander-module-for-every-marked-prym-and-the-fixed-logarithm-extension.md)。

### R1963：Keeping both tame Euler factors omitted at anomalous auxiliaries for ordinary study primes

对每个充分大的普通研究素数，完整旧标记在任意分裂辅助射线商上的两省略 Euler 行列式均落入 I^r，首可能项另被 p^t 整除。异常辅助素数、辅助幂和混合轴同样保留原完整精度。[完整证明](results/R1963-keeping-both-tame-euler-factors-omitted-at-anomalous-auxiliaries-for-ordinary-study-primes.md)。

### R1964：An integral equivariant cofactor at inert study primes with every tame auxiliary allowed

在惯性研究素数，用两变量严格 Selmer 的 μ=0、全部辅助处的局部 Frobenius 和 JLK 的奇异高度一整单位下降，得到原完整椭圆单位的等变余子式。异常辅助、多轴及辅助幂均保原增广 I^r 和首可能项的有限主部整除。[完整证明](results/R1964-an-integral-equivariant-cofactor-at-inert-study-primes-with-every-tame-auxiliary-allowed.md)。

### R1965：A composite Jacobi angle on one full CM division group and its exact values on Lang maps

构造满 CM 除子群上的 p 阶 Jacobi 角，计算所有圆分乘积、Fermat 商、弦与等差和的角值。在惯性研究射线上，保留全部 648 旧标记的 Lang 范数精确乘以一个增广一阶因子；普通研究素数的两个实际 Frobenius 在同一商上的角值之和为 1。[完整证明](results/R1965-a-composite-jacobi-angle-on-one-full-cm-division-group-and-its-exact-values-on-lang-maps.md)。

### R1966：The cubic deck action on the actual CM packets and six old character traces on each Weil pairing component

由CM Fourier支持证明Y∘S3=[ζ3]Y与Y∘S2=−Y，保留aux-degree带来的ζ3^{jn}。固定Weil组件与旧3端两支的Norm符号同步，使4|t的原包成为固定CM单位乘水平包。显式dual-edge逆映射付单组件principal取消，得到每组件六个旧字符迹，仅在旧字符空间上保留C非零，最终Galois对角仍待证明。[完整证明](results/R1966-the-cubic-deck-action-on-the-actual-cm-packets-and-six-old-character-traces-on-each-weil-pairing-component.md)。

### R1967：The fixed semiabelian lift of the six branch divisors and its symmetric Kummer pairing for the original tame coefficient

六个原分支点的固定半阿贝尔提升给出真实十维整商及各层对称 Kummer 矩阵。复乘投影把原 tame 系数精确分成固定乘法数与两原点的一项半阿贝尔配对。[完整证明](results/R1967-the-fixed-semiabelian-lift-of-the-six-branch-divisors-and-its-symmetric-kummer-pairing-for-the-original-tame-coefficient.md)。
