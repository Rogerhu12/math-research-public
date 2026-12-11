# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：0f5366e0b167d2c7c239c9bd1587fa8374fce103

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- 固定原曲线 $E:y^2=x^3+225$ 秩二，参考取 $R_+:y^2=x^3+5625$。[两类研究素数的精确比较](notes/2026-12-11-one-rational-three-torsion-reference-and-the-exact-usual-ideal-at-both-types-of-study-prime.md)在所有充分大的普通、超奇异研究素数及所有深度成立，原矩生成通常群的第零 Fitting 理想。[主部公式](notes/2026-12-11-the-full-primary-profile-on-one-block-and-the-exact-point-determinant-at-every-pair.md)给二元矩赋值等于主部阶赋值加两倍点行列式赋值。[同时选点行](notes/2026-12-11-simultaneous-full-depth-point-rows-and-every-even-reference-moment-on-one-prime-sequence.md)可使任意有限组研究素数共用辅助对、参考项和行列式均可逆。仍须原二元矩在无穷多个研究素数上有某深度非零。
- [有界整 Brandt 表](notes/2026-12-11-both-study-prime-types-on-one-bounded-integer-brandt-table-and-the-absolute-factor-twenty-four.md)取惯性 $q,r$，$\gcd(q+1,r+1)=24n$，$n$ 平方自由且最小素因子趋无穷。须无穷多个 $n$ 有 $24W_{EE}\ne0$ 或 $24W_{ER}\ne0$。此处旧参考为 $R:y^2=x^3-1800$。[十二个提升的整壳](notes/2026-12-11-one-eisenstein-norm-sum-with-twelve-lifts-per-pair-and-a-positive-proportion-in-every-row.md)把前者化成固定权的 $N(a)+N(b)=qr$ 全和。已付各行、指定对数纤维内的满秩及正比例支撑，仍需原加权全和非零。
- [全除点代数的等价检验](notes/2026-12-11-an-equivalence-on-the-entire-first-division-scheme-and-sifting-every-other-study-factor.md)用固定有理函数 $G$ 及全复乘单位群增广理想 $I$，原指定低次项仍待非零。[普通全辅助比较](notes/2026-12-11-keeping-both-tame-euler-factors-omitted-at-anomalous-auxiliaries-for-ordinary-study-primes.md)及[惯性全辅助比较](notes/2026-12-11-an-integral-equivariant-cofactor-at-inert-study-primes-with-every-tame-auxiliary-allowed.md)允许异常辅助，保留全部被省 Euler 因子及有限部分的整除下界。[完整 Jacobi 角标](notes/2026-12-11-a-composite-jacobi-angle-on-one-full-cm-division-group-and-its-exact-values-on-lang-maps.md)读取同一真实除点群、Frobenius 商、Lang 乘数及 $\lambda(2)=-q_p(2)$。[两条保留旧标记的方向](notes/2026-12-11-two-old-mark-preserving-isogenies-generating-both-jacobi-directions-at-every-study-prime.md)生成两个增广变量，全部混合恒等式仍保留同一个未知原输入。共同整系数的已有高度估计不足，正在检验多行行列式能否放大整除。
- [六标记 Prym 的全层比较](notes/2026-12-11-one-fixed-integral-one-motive-through-every-layer-of-the-marked-prym-tower.md)保留完整通常主部及真实局部条件。Jossen 的定理给额外 Tate 类在约化标记商中有无界阶，所需全局上界仍待证。[固定半阿贝尔提升](notes/2026-12-11-the-fixed-semiabelian-lift-of-the-six-branch-divisors-and-its-symmetric-kummer-pairing-for-the-original-tame-coefficient.md)把原 tame 配对读入同一十维整实现。[处处紧的固定 1-动机](notes/2026-12-11-the-everywhere-integral-marked-one-motive-that-reads-the-original-tame-pairing-and-its-whole-flat-selmer-group.md)将固定乘数消至单位，并以每个有限层的有限平坦 Selmer 群读取完整通常 Sha。仍须控制此群，或证明与原 Robert 二次项的全局行列式比较。原点配对非零及其局部对数均不能代付该首项。
- 新固定曲线取 $E_0=389\mathrm a1$。[研究素数分歧的二次矩](notes/2026-12-11-the-ramified-anticyclotomic-quadratic-moment-of-the-fixed-curve-of-conductor-389.md)用 $F=\mathbf Q(\sqrt{-p})$，$p\equiv3\bmod4$、$(389/p)=-1$，普通且 $a_p^2\ne1\bmod p$。Lei–Neamti 的实际整除方向给原 theta 二次项在特征零非零足以控制完整通常主部。[三完整中央值](notes/2026-12-11-three-complete-unramified-central-values-with-one-period-scale-for-the-ordinary-curve-of-conductor-389.md)付同一尺度及所有 Euler 因子。[全深比较](notes/2026-12-11-the-whole-ramified-anticyclotomic-series-from-unramified-torus-periods-of-ordinary-forms-at-fixed-tame-level.md)读取原级数的特征零阶，待证无穷多处阶恰二。第一野层及全部旧类主化修正仍须保留。
- [原角变形的矩阵判据](notes/2026-12-11-exchange-symmetry-fricke-parity-and-the-exact-test-on-isolated-residual-blocks.md)仍须实际全局 Galois 块上的非零对角。[单 Weil 分量的完整迹](notes/2026-12-11-the-cubic-deck-action-on-the-actual-cm-packets-and-six-old-character-traces-on-each-weil-pairing-component.md)保留 cubic deck 相位与真正主系列取消。[四条固定二次扭曲](notes/2026-12-11-four-fixed-quadratic-twists-give-every-remaining-old-two-adic-translation-of-the-original-point-family.md)给全部剩余旧平移，并在真实 cyclotomic 陪集逐一隔离六个旧特征。非零惯性算子仍可能跨不同全局块，原正号单辅助、负号双辅助及每条扭曲自己的算术条件必须保留。
- [同阶素数簇的有界阶检验](notes/2026-12-11-bounded-orders-on-simultaneous-prime-tuples-and-exact-differences-in-ring-class-fields.md)仍给另一入口，完整 Heegner 导数点在 $q_i=d_i n-1$ 的约化若有无界阶即可。四元整格的原方向全和、[分歧野层的六维商](notes/2026-12-10-one-de-rham-line-controls-the-entire-ramified-jet-and-all-three-mixed-divisibilities.md)、[固定 Hankel 阵的原换列](notes/2026-12-10-the-marked-column-from-one-fixed-two-variable-array-at-the-actual-prime-index.md)保留在 open 及来源笔记，均仍须原指定全和或指定行列式的首个非零值。

## 新增数学结论

### R1966：The cubic deck action on the actual CM packets and six old character traces on each Weil pairing component

由CM Fourier支持证明Y∘S3=[ζ3]Y与Y∘S2=−Y，保留aux-degree带来的ζ3^{jn}。固定Weil组件与旧3端两支的Norm符号同步，使4|t的原包成为固定CM单位乘水平包。显式dual-edge逆映射付单组件principal取消，得到每组件六个旧字符迹，仅在旧字符空间上保留C非零，最终Galois对角仍待证明。[完整证明](results/R1966-the-cubic-deck-action-on-the-actual-cm-packets-and-six-old-character-traces-on-each-weil-pairing-component.md)。

### R1967：The fixed semiabelian lift of the six branch divisors and its symmetric Kummer pairing for the original tame coefficient

六个原分支点的固定半阿贝尔提升给出真实十维整商及各层对称 Kummer 矩阵。复乘投影把原 tame 系数精确分成固定乘法数与两原点的一项半阿贝尔配对。[完整证明](results/R1967-the-fixed-semiabelian-lift-of-the-six-branch-divisors-and-its-symmetric-kummer-pairing-for-the-original-tame-coefficient.md)。

### R1968：Four fixed quadratic twists give every remaining old two-adic translation of the original point family

固定四twist精确点恒等式含Gauss系数、清分母、aux相位χ_d(n)、原ringclass域及显式3-isogeny，旧2端branch与Weil determinant同步。另由E在2 tame付非空cyclotomic coset，j=(1,1,0)使原E即可逐组件隔离U/U6六个单字符，给真实C或M_r的加权迹。最终Galois对角非零仍待证明。[完整证明](results/R1968-four-fixed-quadratic-twists-give-every-remaining-old-two-adic-translation-of-the-original-point-family.md)。

### R1969：The everywhere integral marked 1-motive that reads the original tame pairing and its whole flat Selmer group

对原六个分支点取唯一处处紧的半阿贝尔提升，逐好素处计算碰合交数并用共轭消去余项，得到原 tame 系数的无误差公式。一个固定整模型在所有充分大研究素数的每个有限平坦层上恰给通常 Tate–Shafarevich 群的对应主部。[完整证明](results/R1969-the-everywhere-integral-marked-one-motive-that-reads-the-original-tame-pairing-and-its-whole-flat-selmer-group.md)。

### R1970：Two old-mark-preserving isogenies generating both Jacobi directions at every study prime

对每个研究素数 p>5，两个保全648旧标记的实际 CM 同源在双边 Jacobi 商上给出可逆的两方向矩阵，归一全核迹精确实现所有混合有限差分。在每一固定容许研究射线中，相对密度一的 p 满足这些新增核的全部素幂射线纤维阶与 p 互素。[完整证明](results/R1970-two-old-mark-preserving-isogenies-generating-both-jacobi-directions-at-every-study-prime.md)。

### R1971：The global semiabelian lift of the original Robert derivative and its local Tate boundary

将原反圆分 Robert 导数提升至固定标记半阿贝尔群，两个真实局部 Tate 边界按原超奇标尺合成原二次系数。并计算圆分塔中各分裂素位的环面项，给出 E225 解析秩恰为二的直接 Mellin 积分证明。[完整证明](results/R1971-the-global-semiabelian-lift-of-the-original-robert-derivative-and-its-local-tate-boundary.md)。
