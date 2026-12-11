# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：bf0bc5e9fadf8c6198c81d6210d080ea3df67c99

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

### R1958：The whole ramified anticyclotomic series from unramified torus periods of ordinary forms at fixed tame level

用全边界整测度和多线性格将389a1的整条分歧反圆周级数逐层接到真实无分歧角中央值。相邻高权角的两个完整中央L值比消去所有Petersson周期，其p进极限精确等于p^{2e−1}，其中e是原特征零零阶。[完整证明](results/R1958-the-whole-ramified-anticyclotomic-series-from-unramified-torus-periods-of-ordinary-forms-at-fixed-tame-level.md)。

### R1959：One fixed integral 1-motive through every layer of the marked Prym tower

在每个 p^a 次标记循环覆盖上，以基域上真实商同源将原 usual Sha[p^a] 识别为相应 Prym Selmer 的精确核。全部核的过渡同构于一个固定整 1-motive 的除点系统；由 Jossen 的整局部–整体定理，任何非零相容通常类在良辅助位模真正四标记点格的局部阶必无界。[完整证明](results/R1959-one-fixed-integral-one-motive-through-every-layer-of-the-marked-prym-tower.md)。

### R1960：Exact old-conductor norms for upper triangular Frobenius and twenty-four old character traces

精确求出 u(t)D 旧标记各中间顶点的2、3导子深度。由新形式的degeneracy纤维和为零，完整旧环类范数逐点降为0或带确定负号的水平包，保留原辅助对数生成元与原点，由此在全部Weil配对组件上取得真实的24个旧幺幂特征迹，明确单组件与最终Galois对角非零仍待证明。[完整证明](results/R1960-exact-old-conductor-norms-for-upper-triangular-frobenius-and-twenty-four-old-character-traces.md)。

### R1961：Simultaneous rational quotients of angular central values for the original ordinary Selmer groups

原物理角中心值的同一个有理商在任意有限组普通分裂研究素数上同时给 Katz 零阶；一段内的研究素数可用一次有理分子读出精确半阶，它控制通常 Selmer 的余秩。[完整证明](results/R1961-simultaneous-rational-quotients-of-angular-central-values-for-the-original-ordinary-selmer-groups.md)。

### R1962：One integral Alexander module for every marked Prym and the fixed logarithm extension behind the six Frobenius coefficients

六标记 Prym 各层的整同调来自同一 Alexander 模的显式商；固定有限对数层给全部一阶 Frobenius，任意非平分量的完整行列式是同一代数数的 Kummer 字符乘三次 Tate 因子。[完整证明](results/R1962-one-integral-alexander-module-for-every-marked-prym-and-the-fixed-logarithm-extension.md)。

### R1963：Keeping both tame Euler factors omitted at anomalous auxiliaries for ordinary study primes

对每个充分大的普通研究素数，完整旧标记在任意分裂辅助射线商上的两省略 Euler 行列式均落入 I^r，首可能项另被 p^t 整除。异常辅助素数、辅助幂和混合轴同样保留原完整精度。[完整证明](results/R1963-keeping-both-tame-euler-factors-omitted-at-anomalous-auxiliaries-for-ordinary-study-primes.md)。
