# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：8f3622058800519e23eac201b8a2d7442e84d4ae

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- 固定原曲线 $E:y^2=x^3+225$ 秩二，参考取 $R_+:y^2=x^3+5625$。[两类研究素数的精确比较](notes/2026-12-11-one-rational-three-torsion-reference-and-the-exact-usual-ideal-at-both-types-of-study-prime.md)在所有充分大的普通、超奇异研究素数及所有深度成立，原矩生成通常群的第零 Fitting 理想。[主部公式](notes/2026-12-11-the-full-primary-profile-on-one-block-and-the-exact-point-determinant-at-every-pair.md)给二元矩赋值等于主部阶赋值加两倍点行列式赋值。[同时选点行](notes/2026-12-11-simultaneous-full-depth-point-rows-and-every-even-reference-moment-on-one-prime-sequence.md)可使任意有限组研究素数共用辅助对、参考项和行列式均可逆。仍须原二元矩在无穷多个研究素数上有某深度非零。
- [有界整 Brandt 表](notes/2026-12-11-both-study-prime-types-on-one-bounded-integer-brandt-table-and-the-absolute-factor-twenty-four.md)取惯性 $q,r$，$\gcd(q+1,r+1)=24n$，$n$ 平方自由且最小素因子趋无穷。须无穷多个 $n$ 有 $24W_{EE}\ne0$ 或 $24W_{ER}\ne0$。此处旧参考为 $R:y^2=x^3-1800$。[十二个提升的整壳](notes/2026-12-11-one-eisenstein-norm-sum-with-twelve-lifts-per-pair-and-a-positive-proportion-in-every-row.md)把前者化成固定权的 $N(a)+N(b)=qr$ 全和。已付各行、指定对数纤维内的满秩及正比例支撑，仍需原加权全和非零。
- [全除点代数的等价检验](notes/2026-12-11-an-equivalence-on-the-entire-first-division-scheme-and-sifting-every-other-study-factor.md)用固定有理函数 $G$ 及全复乘单位群增广理想 $I$，原指定低次项仍待非零。[普通全辅助比较](notes/2026-12-11-keeping-both-tame-euler-factors-omitted-at-anomalous-auxiliaries-for-ordinary-study-primes.md)及[惯性全辅助比较](notes/2026-12-11-an-integral-equivariant-cofactor-at-inert-study-primes-with-every-tame-auxiliary-allowed.md)允许异常辅助，保留全部被省 Euler 因子及有限部分的整除下界。[完整 Jacobi 角标](notes/2026-12-11-a-composite-jacobi-angle-on-one-full-cm-division-group-and-its-exact-values-on-lang-maps.md)读取同一真实除点群、Frobenius 商、Lang 乘数及 $\lambda(2)=-q_p(2)$。[两条保留旧标记的方向](notes/2026-12-11-two-old-mark-preserving-isogenies-generating-both-jacobi-directions-at-every-study-prime.md)生成两个增广变量，全部混合恒等式仍保留同一个未知原输入。共同整系数的已有高度估计不足，正在检验多行行列式能否放大整除。
- [六标记 Prym 的全层比较](notes/2026-12-11-one-fixed-integral-one-motive-through-every-layer-of-the-marked-prym-tower.md)保留完整通常主部及真实局部条件。Jossen 的定理给额外 Tate 类在约化标记商中有无界阶，所需全局上界仍待证。[固定半阿贝尔提升](notes/2026-12-11-the-fixed-semiabelian-lift-of-the-six-branch-divisors-and-its-symmetric-kummer-pairing-for-the-original-tame-coefficient.md)把原 tame 配对读入同一十维整实现。[处处紧的固定 1-动机](notes/2026-12-11-the-everywhere-integral-marked-one-motive-that-reads-the-original-tame-pairing-and-its-whole-flat-selmer-group.md)将固定乘数消至单位，并以每个有限层的有限平坦 Selmer 群读取完整通常 Sha。[原 Robert 类的全局提升](notes/2026-12-11-the-global-semiabelian-lift-of-the-original-robert-derivative-and-its-local-tate-boundary.md)把二次项读成两个指定局部杯积。[共同校准素](notes/2026-12-11-a-single-calibrated-principal-prime-reading-both-native-robert-coordinates-at-every-depth.md)同时读取任意有限组研究素数与深度，原杯积非零仍待证明。
- 新固定曲线取 $E_0=389\mathrm a1$。[研究素数分歧的二次矩](notes/2026-12-11-the-ramified-anticyclotomic-quadratic-moment-of-the-fixed-curve-of-conductor-389.md)用 $F=\mathbf Q(\sqrt{-p})$，$p\equiv3\bmod4$、$(389/p)=-1$，普通且 $a_p^2\ne1\bmod p$。Lei–Neamti 的实际整除方向给原 theta 二次项在特征零非零足以控制完整通常主部。[三完整中央值](notes/2026-12-11-three-complete-unramified-central-values-with-one-period-scale-for-the-ordinary-curve-of-conductor-389.md)付同一尺度及所有 Euler 因子。[全深比较](notes/2026-12-11-the-whole-ramified-anticyclotomic-series-from-unramified-torus-periods-of-ordinary-forms-at-fixed-tame-level.md)读取原级数的特征零阶，待证无穷多处阶恰二。第一野层及全部旧类主化修正仍须保留。
- [原角变形的矩阵判据](notes/2026-12-11-exchange-symmetry-fricke-parity-and-the-exact-test-on-isolated-residual-blocks.md)仍须实际全局 Galois 块上的非零对角。[单 Weil 分量的完整迹](notes/2026-12-11-the-cubic-deck-action-on-the-actual-cm-packets-and-six-old-character-traces-on-each-weil-pairing-component.md)保留 cubic deck 相位与真正主系列取消。[四条固定二次扭曲](notes/2026-12-11-four-fixed-quadratic-twists-give-every-remaining-old-two-adic-translation-of-the-original-point-family.md)给全部剩余旧平移，并在真实 cyclotomic 陪集逐一隔离六个旧特征。非零惯性算子仍可能跨不同全局块，原正号单辅助、负号双辅助及每条扭曲自己的算术条件必须保留。
- [同阶素数簇的有界阶检验](notes/2026-12-11-bounded-orders-on-simultaneous-prime-tuples-and-exact-differences-in-ring-class-fields.md)仍给另一入口，完整 Heegner 导数点在 $q_i=d_i n-1$ 的约化若有无界阶即可。四元整格的原方向全和、[分歧野层的六维商](notes/2026-12-10-one-de-rham-line-controls-the-entire-ramified-jet-and-all-three-mixed-divisibilities.md)、[原 Hankel 换列的固定 beta 积分](notes/2026-12-11-fixed-beta-quadrature-and-the-least-polar-degree-of-a-primitive-for-the-original-supersingular-hankel-column.md)及[真实标记的 Lamé 残数](notes/2026-12-11-the-actual-marked-residues-on-the-commutator-elliptic-curve-and-their-return-at-the-ordinary-critical-points-of-a-fixed-lame-equation.md)保留完整原列、椭圆端点及除 $p$ 分子。分母方程固定，原随 $p$ 变化的完整分子仍须非零。

## 新增数学结论

### R1976：Fixed beta quadrature and the least polar degree of a primitive for the original supersingular Hankel column

证明原超奇异 Hankel 全逆的实际权与一枚固定 Beta 矩及椭圆端点修正相合，并将原标记替换列送回固定 E₁ 上的微分。读数为零恰有总极次数小于 p 的有理原函数，非零时最小总极次数严格等于 p。[完整证明](results/R1976-fixed-beta-quadrature-and-the-least-polar-degree-of-a-primitive-for-the-original-supersingular-hankel-column.md)。

### R1976补证：The actual marked residues and the fixed Lamé denominator

保留全部原marked y并逐点识别为真实模形式微分的残数。固定Lamé方程给K_b=1/γ²，将完整读数返回到ordinary临界点，原随p变化的harmonic分子保持不变。[完整证明](results/R1976-fixed-beta-quadrature-and-the-least-polar-degree-of-a-primitive-for-the-original-supersingular-hankel-column.md)。

### R1977：A nonzero motivic cubic unit and the two global Robert classes on the same pair of curves

曲线225与784的同构图把真Rankin–Eisenstein类投到固定实三次数域的非挠单位。其反圆周Bockstein给同域Tate类群余不变量的独立上界，原两条Robert类的全局杯在该三次Brauer线上精确读取二阶项。[完整证明](results/R1977-the-motivic-cubic-unit-and-the-two-global-robert-classes-on-the-same-pair-of-curves.md)。

### R1978：Weil component multipliers and the exact cubic self-twist of the inertia operator on the original finite level

区分全Weil组件自然Hecke与补行列式Hecke。已付逐组件测试仅可能读平凡权及χ−3，后者在原层经3端明确投影后由有理九次同源把迹精确化成原无权迹的线性组合，所见跨χ−3块非零等价于同投影上的自然Hecke对角非零。未证明该对角非零。[完整证明](results/R1978-weil-component-multipliers-and-the-exact-cubic-self-twist-of-the-inertia-operator-on-the-original-finite-level.md)。

### R1979：The two divided unary returns and the fixed Lamé primitive next to the original inert harmonic

原权 p+2 调和分子逐矩形格作精确二重整除。每个超奇异点只需两个定 Lamé 方程的半长 Taylor 系数取第二位，其余全用剩余域。相邻次数的双线性原函数等于一个固定有理级数剔除同时整除项，尚须原全和非零。[完整证明](results/R1979-the-two-divided-unary-returns-and-the-fixed-lame-primitive-next-to-the-original-inert-harmonic.md)。
