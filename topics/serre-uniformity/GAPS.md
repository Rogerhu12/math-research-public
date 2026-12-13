# Serre 一致性的全局剩余缺口

[**R2119-a-uniform-height-cutoff-and-finite-decision-procedure-for-thirty-seven**](results/R2119-a-uniform-height-cutoff-and-finite-decision-procedure-for-thirty-seven.md) 已证明。对全部 p>37 的异常曲线证明 h(j)<T₀+8。采用近满消失与测试点余阶估计，给出判定最优界 37 的有限算法，未执行穷举。

主目标已给出完整证明。显式界和判定程序不判断 C=37 的真值，也未处理任意数域。

[**R2119-an-explicit-absolute-bound-in-serre-uniformity-over-the-rationals**](results/R2119-an-explicit-absolute-bound-in-serre-uniformity-over-the-rationals.md) 已证明。给出绝对上界 C=10⁵T₀，其中 s=2^512000，k=2^(s^50)，T₀=2^(k³)。逐项控制截面、辅助分裂素及高度常数，使用已纳入的有效整数对数根基界。

显式素界并不等于 37，尚需把所有较小异常素的有理点高度也压入可计算范围。

[**R2119-serre-uniformity-over-the-rationals-by-a-common-radical-estimate**](results/R2119-serre-uniformity-over-the-rationals-by-a-common-radical-estimate.md) 已证明。对所有无 CM 的有理椭圆曲线证明存在绝对异常素数上界。用同一非裂正规化子标记集合覆盖两类椭圆值，推出全高度 5/6，再接仓库中的整数根基证明，得到 11/12 的矛盾。

主目标的论证已闭合，尚需列明显式常数与精确的适用范围。未证明最优界 37。

[**R2119-integer-radical-inequalities-with-the-full-formal-proof-sources**](results/R2119-integer-radical-inequalities-with-the-full-formal-proof-sources.md) 已证明。已收齐并纳入整数 abc 经典版和有效版两套 Lean 证明的全部 585 个非 Mathlib 依赖源文件，明确指数 11/10 和对数阈值特化。

需把两项已给源码的整数不等式接到全部原曲线的局部估计，并核实截面与常数。

[**R2119-an-exact-relative-two-part-index-of-the-marked-sixteen-isogeny-units**](results/R2119-an-exact-relative-two-part-index-of-the-marked-sixteen-isogeny-units.md) 已证明。X₀(16) 链的二单位在 t 和任意子群 A 均非平凡的投影上生成相对单位子格，准确二部指数等于 H 类群同一投影的二部阶。

相对指标本身尚未纳入 p 射线方向。

[**R2119-inert-bad-primes-and-binary-words-of-supersingular-paths**](results/R2119-inert-bad-primes-and-binary-words-of-supersingular-paths.md) 已证明。导子二顶点处，所有惰性且 3 或 5 模 8 的实际坏素 q 均满足 q≥2|A_a|+1，A_a 由严格类群的共同核给出。三、五两处均强制忠实性。

需在不计算每个严格类群的情况下刻画共同核，并限制惰性坏素。

[**R2119-two-local-ramification-tables-for-the-critical-ternary-rotation-field**](results/R2119-two-local-ramification-tables-for-the-critical-ternary-rotation-field.md) 已证明。临界且立方三旋转判别式多项式时，仅余两张分歧表。小指数时 r,s 均在 F 惰性且 两素数的指数和一，大指数时均为 7 模 12、在 F 分歧且等尺度。其余层积均为次幂量。

两表同样满足局部 Frobenius 迹零检验，需利用额外的三扭字段或剩余判别式的素因子。

[**R2119-level-rigidity-for-the-odd-ternary-identity-and-mixed-parity-exclusion**](results/R2119-level-rigidity-for-the-odd-ternary-identity-and-mixed-parity-exclusion.md) 已证明。奇三旋转恒等式强制 J 整且全部层积 P/(rs) 为次幂量，s≡1 mod4 时 P/r=r^{o(1)}，故混合奇偶在退化序列中三旋转判别式必超多项式。

两个系数均为 3 模 4 时还可能各自承受正比例权重，缺少无条件的单素降层。

[**R2119-height-from-any-ramified-product-of-the-original-binary-ternary-and-outer-characters**](results/R2119-height-from-any-ramified-product-of-the-original-binary-ternary-and-outer-characters.md) 已证明。任意异常素集合积 n 上，二挠号、可用的三处实号和外号任意乘积若在所选素有分歧且剥后导子 D 在近二次范围，则 J 整且 h(J)≪ n^{1+ε} min(n,D)。

跨域导子小可限制整个异常层积，但单素处若所有分歧乘积导子均大则尚无矛盾。

[**R2119-many-simple-central-zeros-for-every-negative-sign-type**](results/R2119-many-simple-central-zeros-for-every-negative-sign-type.md) 已证明。同一近二次导子范围任取负号指定型，精确解析秩一的不同复系统数也至少常数乘 max(1,n^{1−ε}/D)。

一阶导数非零给出大量秩一比较对象，尚无这些投影上异常点与已知点的统一比较。

[**R2119-near-linear-multiplicity-for-every-regular-type-with-bounded-twist**](results/R2119-near-linear-multiplicity-for-every-regular-type-with-bounded-twist.md) 已证明。任意平方自由 n=MR 指定全部正则局部型，正号且 D 在近二次范围时中心非零不同复系统数至少 max(1,n^{1−ε}/D) 乘常数。

小扭时对每个型有近线性多个秩零系统，尚缺单素实际大导子时的非零性或替代下降。

[**R2119-a-quantitative-regular-cuspidal-line-at-any-specified-cusp**](results/R2119-a-quantitative-regular-cuspidal-line-at-any-specified-cusp.md) 已证明。任意指定原始频率、任一正规化子外号，存在正则尖型使复重叠平方至少 c/s，允许行列式扭。

给出单个局部尖型的最佳量级，尚需同一指定型上足够多中心值非零的不同特征系统。

[**R2119-primitive-angular-points-are-all-elliptic-subvarieties-of-the-marked-quotient**](results/R2119-primitive-angular-points-are-all-elliptic-subvarieties-of-the-marked-quotient.md) 已证明。固定 p-图的本原五元解逐一对应主极化商上全部度 g 的椭圆子曲线，微分条件自动，正交互补恰好等权配对。

标记商上的几何计数仍须排除不同 g 的模 p 相消。

[**R2119-primitive-five-variable-spheres-retain-the-entire-graph**](results/R2119-primitive-five-variable-spheres-retain-the-entire-graph.md) 已证明。超奇异两步路径消去中间曲线，逐个完整 p-图化为本原五元二次型球面，权变换为 σ₁(d)/d² 且可逆。

只得到带符号本原表示数恒等式，尚不能从其角向缺失判定消去泛函为零。

[**R2119-one-determinant-matrix-on-a-moret-bailly-line**](results/R2119-one-determinant-matrix-on-a-moret-bailly-line.md) 已证明。同一 Moret–Bailly 直线全部可分解点的角计数由同一椭圆范数向量经 det(v_l,v_s)^{(p−3)(p+1)} 矩阵给出。精确秩 (p−2)²、核维 4p−3 及幂基

尚缺不可分解点上的关系，整矩阵的秩未给出实际范数向量的非消失

[**R2119-angular-counts-as-elliptic-norms-on-a-line-of-principal-polarizations**](results/R2119-angular-counts-as-elliptic-norms-on-a-line-of-principal-polarizations.md) 已证明。固定角 z 的度数和 pm 双同源计数逐项化为同一 Moret–Bailly 直线除一个点外 p² 个主极化曲面上范数 m 的椭圆映射计数，保留微分权。用反等距图的 p² 种提升穷尽直线

单点计数仍可能很大，同一直线上有多个分解点可比较

[**R2119-three-angular-harmonics-on-every-pair-of-supersingular-curves**](results/R2119-three-angular-harmonics-on-every-pair-of-supersingular-curves.md) 已证明。任何杀分歧 Shimura 像的线性泛函给出所有超奇异曲线对上度数和 pm 的双同源角分布恰为 A+Bz²+Cz⁻²，端项由短 Hecke 路径决定。升权使整个超奇异模块可见

尚须用双同源几何或未控常数项消去非零线性泛函

[**R2119-the-binary-word-of-a-cm-path-at-three-forces-strict-characters**](results/R2119-the-binary-word-of-a-cm-path-at-three-forces-strict-characters.md) 已证明。p≡7 mod 24、2 扭好超奇异、p 落导子二 x′_a 且二挠符号在 3 分歧时，非零严格类在 ⟨a⟩ 上必须忠实。X₀(16) 的 2 单位模 3 剩余位沿定向同源链区分全部类

忠实性本身尚不排除较大的严格类群

[**R2119-integrality-and-height-on-the-odd-ternary-identity**](results/R2119-integrality-and-height-on-the-odd-ternary-identity.md) 已证明。立方 J 的真实三旋转号若为 λδ_r，r 为两大系数中一个三模四素数，则 n=r₁r₂ 充分大时 J 必整且 h(J)≪n^{2+ε}。三处旧 Steinberg 与两个尖系的扭后根数为正

临界过后仍需压低高度至能排除另一系数的范围

[**R2119-simultaneous-trace-zero-lifts-through-complete-odd-towers**](results/R2119-simultaneous-trace-zero-lifts-through-complete-odd-towers.md) 已证明。一处实际四次惯性在辅助域和一批奇系数旋转域上均消失时，任一同时外号元素可保持辅助值、全部剩余矩阵和圆分角色，同时在所有选定完整塔上迹为零。故立方奇退化支不能仅靠加深三幂强迫非零迹

全深度相容不提供实际素数分布，须用另外的全局输入

[**R2119-a-central-twist-of-the-ternary-action-at-the-two-determinant-threshold**](results/R2119-a-central-twist-of-the-ternary-action-at-the-two-determinant-threshold.md) 已证明。双行列式退化的立方 J 分支，辅助号为偶时三旋转域判别式必超任意幂。为奇且该域多项式大时，其角色只能是 λδ_r，r 是选中三模四系数且有真实四次惯性。中心扭保留全部分母

奇退化号本身等于三旋转号时，其负陪集全为反射

[**R2119-both-ordinary-branches-force-the-full-elementary-ray-quotient**](results/R2119-both-ordinary-branches-force-the-full-elementary-ray-quotient.md) 已证明。相同坏素数须在 H 的模 4p 射线类群全部相关初等二商分裂，秩恰为 2r_a。用连接二挠到 Lie 的同构穿过非约化 Hecke 环，两个分支的惯性限制给满 H¹

尚需从给定几何有理点强制某个原素数不满足相应分裂

[**R2119-a-common-elementary-extension-at-all-bad-primes-of-a-dyadic-source**](results/R2119-a-common-elementary-extension-at-all-bad-primes-of-a-dyadic-source.md) 已证明。p≡7 mod 8 在 2 扭好超奇异、p 落导子二非高斯块时，所有真极点、两种符号的奇分歧及不满足高斯表示的普通接触均须在同一 H 上初等二扩张全分裂。给出固定类中的精确比例和严格类秩二择一

分裂类若生成类群则自动通过，且仅使用简单分支可能丢掉一半射线类

[**R2119-each-eisenstein-self-bracket-lowers-to-a-complementary-first-bracket**](results/R2119-each-eisenstein-self-bracket-lowers-to-a-complementary-first-bracket.md) 已证明。r+s=p+1 时 g_{U_p[G_r,G_r]_{s−2}}=−(s+1)[G_r,G_s]₁/3。用超奇异局部三次系数只留下两对导数，给出逐个权而非仅张成空间的等式

Shintani 后再 Shimura 已退回第一括号，但非单位系统上的中间像尚可能更大

[**R2119-two-level-one-tests-give-the-entire-ramified-shimura-image**](results/R2119-two-level-one-tests-give-the-entire-ramified-shimura-image.md) 已证明。对偶分歧 Shimura 像精确等于两个一级整权空间的线性像和，系数是所有 i+j=pm 的 Hecke 乘积的首项和及二次加权和。无需半单假设或 Hecke 闭包

两组算子有稠密的共同系数关系，仍不知是否总满秩

[**R2119-the-ramified-shintani-image-is-a-span-of-half-integral-weight-brackets**](results/R2119-the-ramified-shintani-image-is-a-span-of-half-integral-weight-brackets.md) 已证明。角向中央判别式 p* 的 Shintani 像恰是 U_p[G_{p−1−2e}(4τ),θ]_e 的张成。逐个广义系统全张成当且仅当中央符号为单位。用 Farey 路径给出非平方判别式项的有限公式

混合符号的一阶像有了精确形式，仍缺排除所有非单位因子的论证

[**R2119-a-single-pattern-for-all-omitted-ramification-outside-the-coefficients**](results/R2119-a-single-pattern-for-all-omitted-ramification-outside-the-coefficients.md) 已证明。分点塔非阿贝尔子域若漏掉任何系数外的参与分歧，则所有参与系数均三模四，漏掉的每个素数引起相同非空分歧型，且不同塔的中心像给出固定的向量值二次角色关系

该关系可能同时涉及多个系数的行列式及另一些系数的旋转号，需限制原曲线对它的实现

[**R2119-one-entire-rotation-discriminant-survives-in-every-nonabelian-division-subfield**](results/R2119-one-entire-rotation-discriminant-survives-in-every-nonabelian-division-subfield.md) 已证明。任意多个异常大素数全塔的任意非阿贝尔正规闭包子域，判别式必承受至少一个完整实际域的分歧根。全为中心残余时每个参与系数本身及其全部旋转分歧均保留，关键为两个惯性群的换位子

尚有非中心分量时，其他中心分量的分歧或可被吸收

[**R2119-common-ramification-survives-in-all-nonabelian-division-subfields**](results/R2119-common-ramification-survives-in-all-nonabelian-division-subfields.md) 已证明。一枚充分大异常素数下，任取若干异常大素数的完整分点塔，任意非阿贝尔正规闭包的子域判别式被所有实际域的公共分歧根整除。无需二次号独立，含二次扭，双行列式临界时该根超任意幂

若部分号不分歧，其他塔的中心二次像可能干扰分离

[**R2119-actual-radicals-at-an-unrelated-small-quadratic-value**](results/R2119-actual-radicals-at-an-unrelated-small-quadratic-value.md) 已证明。ψ 可与原曲线无关。若实际乘积 λ、Wλ 达固定幂，除 λ 和 ψ 外的所有实际域、非立方的 T（λ 非 Eisenstein 时）、dU 或 k∈{λ,ψ} 的 UV_{m−1} 都超任意幂。双行列式临界两原域及公共分歧同样超任意幂

立方 J 无三循环，且 k 等于两负号之一时 U 单独不受控

[**R2119-a-common-involution-coset-in-all-bounded-adelic-quotients**](results/R2119-a-common-involution-coset-in-all-bounded-adelic-quotients.md) 已证明。任意小归一化值 ψ 加多项式导子的实际乘积 λ、Wλ≥X^ν，在所有有界次多项式判别式射影分点商中，ψ=λ=−1 的共同陪集全为平方一，公共核阿贝尔。模数可含全部检测素数，线性商模中心亦然

还须从实际曲线抽出违反共同陪集条件的低判别式商，单一二次号不能提供

[**R2119-a-second-order-obstruction-from-the-integral-ramified-central-symbol**](results/R2119-a-second-order-obstruction-from-the-integral-ramified-central-symbol.md) 已证明。角向第一提升核 K 在中央扭符号 Z 的约化零化子上满足任意提升 xyZ∈p²T。由积分双 Shintani 配对得维数≤Smith 阶至少二的数目加阶一数目的一半向下取整

单个一阶因子已不可能贡献，但高阶或多重因子仍未排除

[**R2119-why-the-ordered-four-block-test-duplicates-the-half-line-test**](results/R2119-why-the-ordered-four-block-test-duplicates-the-half-line-test.md) 已证明。纠正四块检验的独立性预期。满级对称基下的单线测试落在二次剩余自对偶码，两个相邻半和恒为 0 和原半和。p 的首项匹配保 Weil 配对，故原比较自动推出两列比较

四块标量检验没有增加约束，保留原半和及其严格类，转而考察后者在实际坏素数的局部限制

[**R2119-the-dyadic-half-line-test-by-a-weight-one-theta-derivative**](results/R2119-the-dyadic-half-line-test-by-a-weight-one-theta-derivative.md) 已证明。p≡7 mod 8 的二进单线形式坐标等于 γ⁻¹(h₁(ΠL)+res(a/2)·h₀(ΠL))，h₀,h₁ 只用特征二权一 theta 形式，在深盘只需其一阶项

须从所有 p 直线的一阶系数中读出同一标记的各半和关系

[**R2119-one-calibration-for-all-dyadic-sources-in-the-conductor-two-block**](results/R2119-one-calibration-for-all-dyadic-sources-in-the-conductor-two-block.md) 已证明。p≡7 mod 8 在 2 扭好超奇异，若严格类为零，导子二块的全部三列必按 eχ(a) 比例变化，高斯点全零。至多 log₃h 个 CM 迹即可统一校准

相邻两列是否真带来独立约束须在同一个 2 进特殊纤维上验证

[**R2119-simultaneous-support-of-a-small-value-on-actual-coefficient-pairs**](results/R2119-simultaneous-support-of-a-small-value-on-actual-coefficient-pairs.md) 已证明。有实际偶号 λ=χ₁χ₂、Wλ≥X^ν 且 Dλ 多项式时，每个多项式系数对的两行列式正核必须包含小归一化值的角色。两域各有两系数即无此退化，一域有两系数则另一域被钉住

单一系数原型仍允许辅助号乘积趋零，须结合导子端点

[**R2119-a-rare-class-sieve-with-three-pairs-of-complementary-conductors**](results/R2119-a-rare-class-sieve-with-three-pairs-of-complementary-conductors.md) 已证明。退化号 ψ 的理想范数在秩三域的每个 ψ 正类上，指数超过 max(a/2,b/4) 即有满指数素数，a 为 ψ 导子指数、b 为其余三对最大和。双行列式临界时 a 仅余 0、1

a=1 时余因子恰在 Burgess 界下，a=0 时必有两个几乎全导子的扭

[**R2119-the-unique-degenerating-sign-at-the-two-determinant-threshold**](results/R2119-the-unique-degenerating-sign-at-the-two-determinant-threshold.md) 已证明。双行列式的四次临界序列上，三个辅助号中恰有一个归一化 L 值趋零，其余六个非主号（含原乘积号）趋一。辅助值有正下界则四次幂严格增强

唯一退化号正好在检测元素上为正，普通正质量论证失效

[**R2119-continuous-convolutions-beyond-the-largest-individual-burgess-cutoff**](results/R2119-continuous-convolutions-beyond-the-largest-individual-burgess-cutoff.md) 已证明。秩 m≥3 多二次域任意非恒等 g，令 H 为在 g 取负的角色导子积。若正列非主归一化 L 值有正下界，g 的素数在 H^δ 至 H^(1/4−δ) 有固定正质量。竖线平移比和两个 L² 因子给出最大单项支撑以后连续性

正列某 L 值趋零时目标素数质量确会趋零，仍可能有满指数供给

[**R2119-the-two-division-sign-and-the-first-escaping-dyadic-level-at-small-normalized-residue**](results/R2119-the-two-division-sign-and-the-first-escaping-dyadic-level-at-small-normalized-residue.md) 已证明。单个原域 D，层积≥D^δ，归一化 L 值趋零。二挠号异域时 dU 超任意 D 幂，同域时 U 与实际首脱层极点根基 V_{m−1} 的乘积超任意幂，整 j 时同域仅付正分子 U

二挠同号时首脱层极点或三次分子可能承担任意大分歧，异号二挠域本身也可很大

[**R2119-superpolynomial-separation-of-every-other-actual-field-at-small-normalized-residue**](results/R2119-superpolynomial-separation-of-every-other-actual-field-at-small-normalized-residue.md) 已证明。归一化二次 L 值趋零且最小负层积是导子 D 的固定正幂以上时，所有异号实际域判别式都超任意 D 幂，含有界系数。非立方时 T 也超任意幂，后者仅需限制 M 上的负层积

仍可能只有一个实际商域，且实际高度、三次分歧和分母都无界

[**R2119-all-frobenius-classes-at-a-vanishing-normalized-quadratic-value**](results/R2119-all-frobenius-classes-at-a-vanishing-normalized-quadratic-value.md) 已证明。归一化 L(1,λ) 趋零时，含该二次域的任意有界次多项式判别式 Galois 扩张，在每个固定正幂窗的 Frobenius 倒数质量恰按负陪集均匀分布。无高维 Artin 全纯假设

极小归一化留数的分支可处理任意有限探针，其余留数仍可能有一般素数偏差

[**R2119-a-fourth-power-for-the-ternary-radical-alone-at-a-small-normalized-quadratic-residue**](results/R2119-a-fourth-power-for-the-ternary-radical-alone-at-a-small-normalized-quadratic-residue.md) 已证明。非立方 j，任意实际符号乘积在 M 上非平凡，log D=O(log W) 且归一化 L 值趋零或 (1−β)log D→0 时，T 单独超过 W^(4+b)。任意大 D 给显式 A log A 损失

归一化 L 值不小时仍需控制与实际三循环素数同时出现的短负素数

[**R2119-a-linear-logarithmic-profile-at-all-but-boundedly-many-dyadic-scales**](results/R2119-a-linear-logarithmic-profile-at-all-but-boundedly-many-dyadic-scales.md) 已证明。实际增强乘积指数 θ≥1/4+ξ 时，除有界个二倍尺度外，归一化 log|L| 在任意固定圆盘上接近 b(−Re z)₊，零点沿虚轴密度 b/(2π)，2θ−1/2+cξ≤b≤1/4。上端还可改成因子差分阈值

该分布仍符合整体解析增长上界，尚须从真实旋转域找独立约束

[**R2119-the-odd-period-obstruction-is-a-ramified-quadratic-central-symbol**](results/R2119-the-odd-period-obstruction-is-a-ramified-quadratic-central-symbol.md) 已证明。权 p−1 奇周期上的唯一互补括号障碍恰为导子 p 二次扭中央符号经 T_p 逆变换。显式公式 𝒟(λ)=2(−1)^(h−1)L(T_p P) 在整个模 p 格成立

分歧 Shimura 系数和奇周期有相同的中央扭来源，但归一化和局部重数可能不同

[**R2119-many-nonreal-zeros-at-every-scale-above-the-enhanced-quarter-power**](results/R2119-many-nonreal-zeros-at-every-scale-above-the-enhanced-quarter-power.md) 已证明。实际增强乘积 P≥D^(1/4+ξ) 迫每个 C/log D≤r≤1/8 上至少 cr log D 个计重非实零点，ar≤|Imρ|≤r 且 1−Reρ<η|Imρ|，η 任意固定。也排除距离 1 为 o(1/log D) 的实零点

尚无逐个判别式的零点密度上界能排除所有尺度的线性下界

[**R2119-a-second-dyadic-test-from-four-blocks-of-p-lines**](results/R2119-a-second-dyadic-test-from-four-blocks-of-p-lines.md) 已证明。p≡7 mod 8 在 2 可扭好超奇异且 p 在导子二非高斯块时，若无相应严格类，两个相邻半块的模四坐标须等于给定 CM 迹，所有角色共用一次交换。用同一惰性元的平方区分列

未排除 CM 标定值与实际模四标记在全部无严格类角色上相等

[**R2119-testing-the-whole-plus-space-gives-exactly-the-ramified-shimura-obstruction**](results/R2119-testing-the-whole-plus-space-gives-exactly-the-ramified-shimura-obstruction.md) 已证明。全部权 p−1/2 的 tame plus 测试精确等价于权 p/2 的分歧 Shimura 测试。证明两权均可提升、U_p 互换，额外整权导数分量的留数和自动消失

扩大到同层同支持的全部互补权形式没有新条件

[**R2119-a-small-normalized-quadratic-residue-supplies-split-primes-immediately-past-the-square-root**](results/R2119-a-small-normalized-quadratic-residue-supplies-split-primes-immediately-past-the-square-root.md) 已证明。任意负基本判别式，L(1,χ) 相对截断欧拉积足够小时，√D·D^ε 至 D 的每个二倍区间有满指数分裂素数。实际增强乘积超过 D^(1/4+δ) 则比值有正下界，L(1,χ)≫1/log D

常规大小留数仍允许 √D 以上的短分裂空隙，需排除早段极限测度来处理

[**R2119-a-dyadic-obstruction-from-sums-over-half-the-lines**](results/R2119-a-dyadic-obstruction-from-sums-over-half-the-lines.md) 已证明。p≡7 mod 8，二次扭后在 2 好超奇异，p 处非高斯且 Frobenius 在二挠标量，则 H(⁴√−p) 模二上素理想的类群二秩至少 2h/3−h/ord(𝔭₂)。用两半线集，不需模四 CM 接触

p 处另一类点的二挠上 Frobenius 非标量，半和的两个局部坐标可能都与 CM 迹成比例

[**R2119-a-ramified-shimura-coefficient-obstruction-for-the-inert-first-lift-kernel**](results/R2119-a-ramified-shimura-coefficient-obstruction-for-the-inert-first-lift-kernel.md) 已证明。惰性一阶核与判别式 p* 的 Shimura 像在超奇异自对偶配对下正交。每个剩余系统维数至多对应 Shimura 核维数，存在该系统的非零正空间本征向量满足 b_p=0

尚未排除该模 p 半整权本征向量的分歧系数为零

[**R2119-common-ramification-needed-to-lower-the-real-quadratic-conductor**](results/R2119-common-ramification-needed-to-lower-the-real-quadratic-conductor.md) 已证明。双实际域的乘积导子 D 与共同分歧 M 满足 log_U D+C log M loglog U/log² U≥8√e−o(1)。允许短负素数在指数 a 以下完全任意，Vinogradov 指数只损 O(a)。

共同分歧可以远大于 exp(log² U/loglog U)，且单一实际域没有非平凡偶符号

[**R2119-full-scalar-depth-and-counting-small-ordinary-frobenius-fields**](results/R2119-full-scalar-depth-and-counting-small-ordinary-frobenius-fields.md) 已证明。任意多域与任意大判别式，普通模型真迹 a 和判别式分解 −Db² 在外陪集与非惰性旋转处分担完整层数。全部 D≤Z 且所收层积≥U 的素数计数≪3^ω(P) X√Z/U。

单个 p 在短素数区间仍可能所有普通 Frobenius 域都让 p 惰，且原商号全正

[**R2119-split-trace-zero-sparsity-beyond-every-fixed-power-of-the-attained-level**](results/R2119-split-trace-zero-sparsity-beyond-every-fixed-power-of-the-attained-level.md) 已证明。单个或同域多层 N 在 log D≤(2a−ε) log X log N/loglog N 时，X^a 至 X^b 的分裂真零迹素数倒数和节省对数幂。判别式可超过任意固定幂。

同域分裂零迹已在超多项式判别式范围稀疏，仍需识别迫使它们出现的全局输入

[**R2119-ordinary-primes-with-a-prescribed-moving-frobenius-field**](results/R2119-ordinary-primes-with-a-prescribed-moving-frobenius-field.md) 已证明。实际 Cartan 层增长且判别式为多项式时，普通素数具有任一指定不同 Frobenius 域的倒数质量趋零，层≥Y^δ 时有幂节省，可同时排除小判别式域。含潜在好与 K 惰支。

尚无普通 Frobenius 域必须频繁很小的反向估计，单个大分歧素数仍可负担整个导子

[**R2119-the-least-degree-of-a-cm-contact-in-a-deep-dyadic-marked-disc**](results/R2119-the-least-degree-of-a-cm-contact-in-a-deep-dyadic-marked-disc.md) 已证明。二进深三倍数且有效稳定子平凡的盘中，模四接触的最低 CM 次数由一个二元格与二进同余刻画，几乎所有标记需 p^(1/2+o(1)) 次，定次数不足

已知低度 CM 接触的精确障碍，需从高次数轨道中保留单个标记的信息，或改用半轨除子

[**R2119-vanishing-of-all-the-ramified-coefficients-of-a-first-lift-zagier-representative**](results/R2119-vanishing-of-all-the-ramified-coefficients-of-a-first-lift-zagier-representative.md) 已证明。惰性一阶核可取二阶多项式代表，使全部 p 倍判别式的 CM 迹模 p² 也为零，对应 Zagier 形式模 p 在全部超奇异点消失

惰性与分歧处的同一代表均已消失，仍需控制其主部或推回原 f 为零

[**R2119-two-determinant-tests-remove-the-common-ramification-of-two-actual-signs**](results/R2119-two-determinant-tests-remove-the-common-ramification-of-two-actual-signs.md) 已证明。任意两个不同实际域，两层积较小者 U 满足 U⁴≪(r₁r₂D₁₂)^(1+ε)，只付符号乘积导子，双 3 mod 4 还可取最小公倍数。亦适用于扩大选择后的最小负积。双 1 mod 4 异域已由 R1927 排除。

共同分歧不再影响该双系数界，但尚可只有一个大实际系数

[**R2119-an-eight-root-e-conductor-gap-for-any-two-large-actual-fields**](results/R2119-an-eight-root-e-conductor-gap-for-any-two-large-actual-fields.md) 已证明。任意立方类及分母，两实际域较小层积 U 迫 V≫U^(8√e−ε)。秩 r≥2 改乘 2−2^(2−r)，且所有偶字符有最小负权导子界，秩可增长。

已压缩多个大域共存与相互判别式抵消的可能性。无第二实际域时尚需用同一系数或几何输入产生另一种限制。

[**R2119-strictly-superquadratic-growth-of-the-two-octahedral-radicals-at-every-noncube**](results/R2119-strictly-superquadratic-growth-of-the-two-octahedral-radicals-at-every-noncube.md) 已证明。非立方 J 无条件 VT≫P^(2+c)，任意分母、实际域和全部最大层，彻底去掉 3 mod 6 极点代价。混合符号素数质量为零，偶导子逐个大于 1.13 而平均至多 0.96。

近二次分支已经彻底排除。VT 仍可随曲线无界增长，须处理单素数高度与分歧不受限的情形，未达 Serre 一致性。

[**R2119-a-growing-cartan-angle-excludes-positive-reciprocal-mass-of-split-trace-zero-primes**](results/R2119-a-growing-cartan-angle-excludes-positive-reciprocal-mass-of-split-trace-zero-primes.md) 已证明。在判别式与层数均为多项式的任意正幂区间，增长的实际 Cartan 层迫使分裂真迹零素数倒数和趋零，含固定素数深层。近二次时短素数几乎只能全正或全负。

分裂零迹的异常质量已排除，应与全部偶字符的最小负素数界直接联用

[**R2119-the-burgess-vinogradov-bound-with-negligible-negative-prime-mass**](results/R2119-the-burgess-vinogradov-bound-with-negligible-negative-prime-mass.md) 已证明。短负素数在每个固定正幂内区间倒数质量趋零时，任意二次特征仍有 4√e 倍的导子指数下界，容许所有次幂以下小素数不受控

需把一般二次负号的质量化为多个实际域的混合符号，再由旋转核控制真迹零的素数

[**R2119-an-explicit-crystalline-correction-on-the-dual-gross-lattice**](results/R2119-an-explicit-crystalline-correction-on-the-dual-gross-lattice.md) 已证明。对偶 Gross 格的 Hecke 校正由权 p+3 插值形式的一次导数明确给出，得到不含抽象投影的分歧迹检验

校正项已确定，仍需从分歧与惰性两种 theta 的联立消失恢复 f

[**R2119-a-fifth-power-for-the-ternary-radical-by-optimizing-the-compact-cubic-kernel**](results/R2119-a-fifth-power-for-the-ternary-radical-by-optimizing-the-compact-cubic-kernel.md) 已证明。非立方近二次时 T≥P^(1/5+ε)。把三循环测度中单位质量右移得到紧核平均≤3(1−exp(−2/3))/2，卷积差只付原函数超调部分

三次导子区间已收至 1/5<log_P T，仍需结合逐次最小权和分歧条件排除其余区间

[**R2119-a-biquadratic-norm-test-for-true-traces-at-eisenstein-inert-primes**](results/R2119-a-biquadratic-norm-test-for-true-traces-at-eisenstein-inert-primes.md) 已证明。任一实际域 K≠M 的系数 r 给 M 惰性且 K 分裂的真实迹检验。最小负层积四次方≪(rD_K)^(1+ε)，近二次迫 rD_K≥T^(12/7+a)

M 惰性与分裂的权重均有导子下界，尚未同时排除小子积在两侧由不同元素取得

[**R2119-from-the-inert-first-lift-kernel-to-both-ternary-theta-vanishings**](results/R2119-from-the-inert-first-lift-kernel-to-both-ternary-theta-vanishings.md) 已证明。惰性一阶核强制 Gross 格与对偶格上的二次调和 theta 同时模 p 消失，后一个由无损 Fricke 迹降到 p/2+3 后作 Shimura 谱排除

双格消失尚未推出系数 f 为零，需要从退化处的混合项反演或控制原格的 p 进可除性

[**R2119-successive-negative-weights-force-rank-at-least-five-at-the-quadratic-transition**](results/R2119-successive-negative-weights-force-rank-at-least-five-at-the-quadratic-transition.md) 已证明。用 ker χ_M 的逐次最小负权基与对偶子空间的导子和，证明非立方近二次时正权实际二次域至少有五个线性无关

低秩被进一步排除。未知所有更高秩能否满足逐次权重与全部单域的导子限制。

[**R2119-supersingular-dyadic-contacts-with-five-canonical-rational-sections**](results/R2119-supersingular-dyadic-contacts-with-five-canonical-rational-sections.md) 已证明。正二进赋值中除至少十五的三倍数外，实际标记点模四必与五个指定 CM 截面之一重合，含野稳定子及赋值十二情形

模四接触现覆盖所有非极深二进整支，仍需排除严格类群成分或同一顶点，另有深三倍数与极点

[**R2119-a-sixth-of-the-ternary-log-conductor-below-the-four-largest-fields**](results/R2119-a-sixth-of-the-ternary-log-conductor-below-the-four-largest-fields.md) 已证明。近二次时四个最大商域以外的层积≥T^(1/6+a)≥P^(1/48+a/8)，至少五个域各承担固定正权。用两组三字符导子预算与补符号切断四域集中。

仍需联合约束其余多域的所有三字符关系，而不逐个枚举字段。

[**R2119-dyadic-contacts-when-two-ramifies-in-the-dihedral-field**](results/R2119-dyadic-contacts-when-two-ramifies-in-the-dihedral-field.md) 已证明。p≡1 mod 4 且模四重合而 p 顶点不同，奇类数 m 强制固定 HF 的二类秩≥2m/3−1。用二进非分歧倍点与惯性不变量的正合性。

类群条件尚可能满足，m 未必一致增大，仍需排除同顶点与其他二进盘。

[**R2119-an-explicit-eighth-power-for-the-ternary-radical-at-transition**](results/R2119-an-explicit-eighth-power-for-the-ternary-radical-at-transition.md) 已证明。非立方近二次过渡时 T≥P^(1/8+ε)。用四循环跳变迫三循环卷积立方根的尾密度≤1，再用有符号三次 Hecke 核的正原函数作定量微分比较。

尚余 1/8<log_P T<1 的可能范围。要联结符号码距离与更精确的三循环质量或排除四循环跳变。

[**R2119-a-forced-gap-and-a-jump-in-the-four-cycle-prime-measure**](results/R2119-a-forced-gap-and-a-jump-in-the-four-cycle-prime-measure.md) 已证明。非立方二次过渡迫八面体正级数的归一化极限在 0 有质量 m≥1/2。四循环素数的对数加权密度在 1 前一段为零，右极限为 1/(2m)，且在 (0,1−log_H T² 的极限) 消失。

仅正卷积允许零点原子引起跳变。须用三次与四次真表示间的约束排除这一极端分布。

[**R2119-dyadic-contacts-force-strict-dihedral-classes-in-a-fixed-tower**](results/R2119-dyadic-contacts-force-strict-dihedral-classes-in-a-fixed-tower.md) 已证明。p≡3 mod 4 两有理源模四重合且 p 顶点不同，在指定块迫大量严格二面体 Selmer 类与固定扩张的二类群线性秩。二进普通时自动与 −7 或 −28 的 CM 源模四重合。

需控制该固定数域的严格类群特征，或处理同顶点、二进超奇异及其他素数余类。

[**R2119-a-unary-theta-and-cartier-test-for-both-angular-trace-signs**](results/R2119-a-unary-theta-and-cartier-test-for-both-angular-trace-signs.md) 已证明。任一单符号权 2p+3/2 尖点形式，可经匹配二次符号的一元 theta 与 Cartier 单射到整权 p+1，超奇异值给出精确公式。尤其任一非平方 d 可测惰性核。

仍需由整权映射的非消失反推一阶角向系数非零，处理可能的 Hecke 重数。

[**R2119-bounded-sign-rank-and-a-common-frobenius-pattern-at-transition**](results/R2119-bounded-sign-rank-and-a-common-frobenius-pattern-at-transition.md) 已证明。非立方近二次时所有实际字段数绝对有界，至少四个各有 P^c 总层，M 必由大字段奇乘积给出。q≤T^(6/7+c) 的非零真迹在删去坏支撑后迫所有符号全正。

需在固定有限符号群中排除 M 负号跳变，或推出短真迹在某个实际域不分裂。

[**R2119-the-eisenstein-sign-is-forced-with-polynomial-separation-from-every-other-sign**](results/R2119-the-eisenstein-sign-is-forced-with-polynomial-separation-from-every-other-sign.md) 已证明。非立方二次过渡时删去所有 M=Q(√−3) 层后，M 必为其余至少三个实际商域的奇乘积，其他非平凡组合导子≥T^(5/7+a)，非恒等负层积≥T^(3/7+a)。前三组之外仍有 P^a 总权。

M 的负号需要三挠四循环或其他检验，三循环乘积全在其核内，须弥补这一个符号。

[**R2119-a-small-conductor-relation-among-actual-rotation-signs-at-transition**](results/R2119-a-small-conductor-relation-among-actual-rotation-signs-at-transition.md) 已证明。非立方 VT=P^(2+o(1)) 迫所有实际商域生成的群中有非平凡二次字符的导子 P^o(1)，允许无界秩。用三循环乘积作正下界，仅对非主项求和。

该字符可能是多个实际符号的乘积或爱森斯坦符号。需控制其支撑中的小权字段。

[**R2119-products-of-three-cycle-primes-in-every-logarithmic-interval-above-the-cubic-threshold**](results/R2119-products-of-three-cycle-primes-in-every-logarithmic-interval-above-the-cubic-threshold.md) 已证明。任意非立方 j 的三循环素数平方自由乘积，在 T²≤H^u 的每个固定窗 (H^u,H^v) 都有固定正倒数质量，可删多项式支撑。用极限支撑最小元上的圆周加法。

未控制这些乘积的所有商域符号。大导子频率可用 Burgess，小导子频率仍可能改变目标符号。

[**R2119-one-weight-and-the-exact-supersingular-value-of-the-split-trace-form**](results/R2119-one-weight-and-the-exact-supersingular-value-of-the-split-trace-form.md) 已证明。全部普通迹只需权 p+1 的单个 Z_h^*。两种符号的半整权尖点形式在超奇异集上的限制各自单射，并求出普通迹形式的精确取值。

要证明权 p+1 的 Hecke 迹对 Cauchy 矩阵检测充分，仍需排除非零共核。

[**R2119-octahedral-power-saving-with-a-small-cubic-resolvent-conductor**](results/R2119-octahedral-power-saving-with-a-small-cubic-resolvent-conductor.md) 已证明。由三次域上 Hecke 次凸性和所有二次扭的导子互补，非立方任意分母及任意多商域 P²≪(10+VT)^(1−c)(2T)^C，故 VT≤P^(2+b) 迫 T≥P^a。

基域判别式的多项式损失仍留下 P^a≤T≤P^(1−c)，还须处理任意大导子及单个大素数。

[**R2119-a-split-trace-form-and-a-linear-ordinary-discriminant-test**](results/R2119-a-split-trace-form-and-a-linear-ordinary-discriminant-test.md) 已证明。普通 CM 迹的导数为权 2p+3/2 的四级加空间尖点形式，判别式只需 D≤p。故惰性一阶核强迫所有普通迹消失对每个 p>37 成立。

惰性与普通迹都已是同权线性范围的有限检测，尚需证明二者共同消失迫使 f 为零。

[**R2119-strict-separation-of-the-ternary-and-quartic-radicals-at-transition**](results/R2119-strict-separation-of-the-ternary-and-quartic-radicals-at-transition.md) 已证明。非立方任意分母，VT≤P^(2+b) 迫 T≤P^(1−c)、V≥P^(1+c)。每个非 M 系数 r 均有 T≤r^(4/3)P^(2/3−c)，只有三个非 M 域则 T≤P^(7/9−c)。

纯三次分歧根基 T 仍可能在 P 的两个正幂之间，V 主导时如何防止多场并存未知。

[**R2119-fixed-cm-reduction-test-for-all-poles-and-rational-cm-contacts**](results/R2119-fixed-cm-reduction-test-for-all-poles-and-rational-cm-contacts.md) 已证明。固定 CM 秩一商的共同约化检验不需要未知 Mordell–Weil 格指数。所有极点或与有理 CM 点碰撞的好素数须共享足够多 Hecke 因子，两种情形的必要秩分别至少 p^(1/8−1/(16√e)−o(1))、p^(3/8−o(1))，后者要求 p 顶点不同。

在指定 Frobenius 集内有指数相对密度上界，仍需迫使实际极点或 CM 接触包含不能通过检验的素数。

[**R2119-one-common-field-for-all-one-mod-four-coefficients-at-the-quadratic-transition**](results/R2119-one-common-field-for-all-one-mod-four-coefficients-at-the-quadratic-transition.md) 已证明。对 r≡1 mod 4，W(g)≪(rV)^(1/4+ε) 对一切固定 K_r 的符号成立。非立方 VT≤P^(2+b) 时每个该类 r≥TP^c 且共享唯一商域。

余下至少两个宏观字段只含 3 mod 4 系数，其二次 Hecke 因子的判别式损失需进一步消去。

[**R2119-dihedral-positive-series-for-all-signs-over-a-three-mod-four-field**](results/R2119-dihedral-positive-series-for-all-signs-over-a-three-mod-four-field.md) 已证明。任意 j、r≡3 mod 4、K 为该实际商域时，任意固定 K 的符号 g 的负层积满足 W(g)²≪rV D_K^(−1/4)(rV)^ε。取射影旋转满二部角与两个有理因子。

仍需校正 K 本身的负号，或消除辅助系数成本，并说明导子增长如何给出绝对异常素界。

[**R2119-three-distinct-moving-fields-at-a-quadratic-transition**](results/R2119-three-distinct-moving-fields-at-a-quadratic-transition.md) 已证明。非立方任意分母，VT<P^(2+b) 时至少三个不同的实际商域各有 P^a 的层，类数均大于一。以最大组作负号筛种子，尾项二矩强迫第三组。

三块并不自动给出足够多独立符号，需统一控制其余符号的总量及分布。

[**R2119-legendre-polynomial-and-residue-matrices-for-split-traces**](results/R2119-legendre-polynomial-and-residue-matrices-for-split-traces.md) 已证明。全部普通 CM 消失等价于有限组 Legendre 多项式系数矩阵的迹消失，最高权可化为超奇异参数差与商映射计数的显式线性式。

需证明这些矩阵的迹约束对 f/H 的所有极点留数分离，或识别共核并结合惰性投影。

[**R2119-one-gaussian-test-and-the-odd-triple-width-radical**](results/R2119-one-gaussian-test-and-the-odd-triple-width-radical.md) 已证明。奇阶极点令二挠符号独立，单个 Gaussian 素数检验给 dT^(1−2η)≫P^(4−ε)，任意非立方 VT·O₃^δ 严格超二次。

近二次过渡迫使 3 mod 6 阶极点根基 O₃≥P^(4η−o(1))V^(1−2η)，尚需去掉这类分母的贡献。

[**R2119-strict-quadratic-growth-of-the-binary-discriminant-times-the-ternary-radical**](results/R2119-strict-quadratic-growth-of-the-binary-discriminant-times-the-ternary-radical.md) 已证明。对任意非立方 j，一切实际异常素数完整层数之积 P 均满足 d₂T≍VOT≫P^(2+b)，b 绝对正。整 j 时即 VT，无商域数目、深度占比或类数限制。用两个三循环素数补齐二挠符号。

该根基仍随 j 无界；非整还计入所有奇极点。立方时实际三次分割角色退化。

[**R2119-a-positive-proportion-at-one-moving-field-at-the-octahedral-transition**](results/R2119-a-positive-proportion-at-one-moving-field-at-the-octahedral-transition.md) 已证明。非立方任意分母，VT≥P^(2+b) 或必有类数大于一的实际商域承载 P^a。整 j 或奇极点根基≤P^a 时可指定为二挠号域与高斯域的合成中唯一可能的非高斯虚二次域。

在临界指数上还不能排除某个变化商域承载固定比例和其余分散层并存。

[**R2119-strict-fourth-power-for-every-nontrivial-sign-over-the-eisenstein-field**](results/R2119-strict-fourth-power-for-every-nontrivial-sign-over-the-eisenstein-field.md) 已证明。任意商域符号乘积 λ 在爱森斯坦域非平凡，则 D_λ T≫W_λ^(4+b)，W_λ 是该域上 λ 为负时其余负号完整层的最小乘积，b 绝对正。可按任意符号子空间取几何平均。

该下界仍以商域导子及非立方接触为输入，很多独立小层可能只各自付出很少。

[**R2119-two-level-four-moment-forms-test-all-ordinary-cm-traces**](results/R2119-two-level-four-moment-forms-test-all-ordinary-cm-traces.md) 已证明。普通 CM 迹的奇偶 Frobenius 矩各自形成 Γ₀(4) 尖点形式，和为一级。f/H 在两椭圆点为零时，全分裂判别式的普通迹消失等价于 D<2p(p+1) 的本原迹消失。

这一有限测试仍未证明对每个充分大的 p 都能恢复来源 f。

[**R2119-recover-all-ordinary-cm-traces-by-level-two-markings**](results/R2119-recover-all-ordinary-cm-traces-by-level-two-markings.md) 已证明。在完整二挠标记上以同源模二迹区分奇偶，任意 n（包括偶数）的算子迹给出分开的 Frobenius 矩。权仅需 4,6,…,p+1，按判别式三角反演即等价于全部普通 CM 迹消失。

仍需让这些标记上的迹约束作用到单个 f，并给出一致的非消失机制。

[**R2119-real-product-character-of-two-moving-noneisenstein-rotation-fields**](results/R2119-real-product-character-of-two-moving-noneisenstein-rotation-fields.md) 已证明。非立方且任意两个不同的非爱森斯坦实际域，VT 比两组全部层数乘积的 5/2 次幂多固定正幂。整 j 或两组极点全双深时超过 14/5。实乘积角色只付自身导子。

两域结论不要求前导域固定，但不能将每对的约束直接乘出任意多域的同一指数。

[**R2119-all-split-cm-traces-vanish-under-the-inert-first-lift-hypothesis**](results/R2119-all-split-cm-traces-vanish-under-the-inert-first-lift-hypothesis.md) 已证明。对充分大 p，U_f 的惰性 CM 迹全零迫使 R=f/H 的全部普通 CM 迹全零，不限判别式。四对权的组合消去任意阶相切，以二进同源在首个非零位置导出矛盾，遂得所有权全部 Hecke 算子的迹正交。

尚须从普通迹和惰性一阶迹全零恢复 f，特别是本征线上普通投影的对角配对。

[**R2119-tame-hecke-insertions-in-the-ordinary-cm-moment-trace**](results/R2119-tame-hecke-insertions-in-the-ordinary-cm-moment-trace.md) 已证明。对任意 n 素于 p、Q=p^a 及偶 k≥4，Tr(U_Q(f·)T_n|S_k)=−(1/2)∑_{p∤s}s^(k−2)t_{4nQ−s²}(f/H)。普通迹全零则权乘后 U_p 对包括 T_p 的整个 Hecke 代数迹正交。

迹正交只控制算子的对角信息，不自动给出算子或 f 消失。

[**R2119-ordinary-class-sums-as-traces-of-a-fourier-coefficient-operator**](results/R2119-ordinary-class-sums-as-traces-of-a-fourier-coefficient-operator.md) 已证明。所有 Q=p^a、偶 d≥2，S_{d+2} 上 g↦U_Q(fg) 的迹恰为 −(1/2)∑s^d t_{4Q−s²}(f/H)，亦为 fH^{d(Q−1)/(p−1)−1} 的显式系数和。

算子迹形式尚不能恢复 f，需进一步引入任意素于 p 的同源对应以分出各个本征方向。

[**R2119-ordinary-cm-traces-from-the-inert-first-lift-kernel**](results/R2119-ordinary-cm-traces-from-the-inert-first-lift-kernel.md) 已证明。若 U_f 的惰性 CM 迹全零，则 R=f/H 的普通 CM 迹在全部 D<p 的分裂判别式均为零。用两对权的投影、同源对应留数和互逆不动点抵消，所有好 Hecke 平移同样成立。

小判别式惰性与分裂迹同时为零尚未证明 f 为零，尤其需处理非平凡理想类的相消。

[**R2119-the-first-lift-trace-kernel-vanishes-at-both-elliptic-invariants**](results/R2119-the-first-lift-trace-kernel-vanishes-at-both-elliptic-invariants.md) 已证明。若第一提升 U_f 的惰性 CM 迹全零，则 f/H 及其来源的所有好 Hecke 平移在 0 与 1728 均为零，无论在该素数是普通还是超奇异。

这只限制了有理函数分子的两个零点，仍可能有正维核。

[**R2119-quantitative-rank-of-all-rotation-signs-from-any-class-number-one-level**](results/R2119-quantitative-rank-of-all-rotation-signs-from-any-class-number-one-level.md) 已证明。任意类数一实际商域 F 给出全部符号秩 ≪A log(2A)，A=1+log(10+V)/log(2P_F)。非立方且全部类数一层合占固定正幂就有 VT≫P^(2+b)。

首要剩余情形为全部类数一乘积只有 P 的任意小幂，特别是唯一异常素数给出变化的大类数域。

[**R2119-boundedly-many-actual-fields-from-one-large-gaussian-or-eisenstein-level**](results/R2119-boundedly-many-actual-fields-from-one-large-gaussian-or-eisenstein-level.md) 已证明。高斯或爱森斯坦子积 ≥(10+V)^κ 即迫使同曲线全部实际商域个数有界（可取并其余各素数），包含任意分母及立方情形。非立方且该子积 ≥P^κ 时无条件 VT≫P^(2+b)。

条件仍需指定两个域之一承载相当的深度。两者都小或均不出现时须找到同样可用的正迹来源。

[**R2119-a-uniform-short-split-sieve-for-the-actual-negative-signs**](results/R2119-a-uniform-short-split-sieve-for-the-actual-negative-signs.md) 已证明。短分裂范围内，任意 W 的各层同为负号的素数倒数和至多常数倍 loglog(3Y)(W/φ(W))²/W。对 W≥(loglog(3Y))² 一致趋零，含任意分母及立方情形。

这还只控制小素数上带负号的频率，须把局部稀少性转为商域总个数或总层数的限制。

[**R2119-continuity-at-the-joint-octahedral-transition-for-bounded-sign-rank**](results/R2119-continuity-at-the-joint-octahedral-transition-for-bounded-sign-rank.md) 已证明。非立方、商域符号秩有界，若爱森斯坦或高斯子积占固定正幂，则无条件 VT≫P^(2+b)，无需限制 V 大小。恰两域且含爱森斯坦者无需子积占比。

固定秩的连续性尚不能直接用于趋于无穷的符号群。

[**R2119-short-split-primes-correct-arbitrarily-many-rotation-signs**](results/R2119-short-split-primes-correct-arbitrarily-many-rotation-signs.md) 已证明。非立方且爱森斯坦子积 P_M≥P^κ，若四次分歧根基 V 的 1/2+ε 次幂小于常数倍 P_M^(1/6)，则 P²≪(10+VT)^(1−δ)(10+V)^(1/2+2ε)，不限制商域个数。

符号纠正的短分裂范围仍不足以覆盖任意大的 V。

[**R2119-common-support-with-every-small-inert-cm-trace-without-class-number-loss**](results/R2119-common-support-with-every-small-inert-cm-trace-without-class-number-loss.md) 已证明。任意有理来源与每一个惰性极大阶 CM 迹在总权至少 log(p−1)−log Y−o(log p) 的阶上逐标签共享 Y p^(−o(1)) 个单零系统，Y=p^(1/8)D^(−1/4)≥p^δ。短纯元同时计入所有理想类。

共同特征系蕴含的秩一直线关系仍未直接约束 j 的大小，需利用不同惰性域的关系联立。

[**R2119-finite-inert-trace-test-for-all-pure-lift-polynomials**](results/R2119-finite-inert-trace-test-for-all-pure-lift-polynomials.md) 已证明。任意 d≤p−1 的纯提升多项式的惰性 CM 迹组成显式半整数权尖点形式，判别式界为 ⌊(3+(2d+1)(p+1)²)/4⌋。真本征线只需基本判别式，给出形式 Shimura 像。

有限系数测试不等于所有大素数上都非零，还须找一致非消失机制。

[**R2119-two-pure-lines-exhaust-the-full-lift-eigenspace-in-the-generic-range**](results/R2119-two-pure-lines-exhaust-the-full-lift-eigenspace-in-the-generic-range.md) 已证明。以完备群代数中的双交换子和两个非零斜率排除高次真本征向量。正规化子中一般局部范围内的系统在全提升上恰有两条互换的纯线，每个符号各一维。

此结论尚未覆盖普通分裂、整体可约及端点标签，也没有证明惰性 CM 迹在纯线上非零。

[**R2119-improved-common-support-by-homogeneous-interpolation**](results/R2119-improved-common-support-by-homogeneous-interpolation.md) 已证明。齐次行列式和对偶格将任意两有理点的共同特征系下界提升到 p^(1/16−ε)，保留逐惯性标签及全体阶的加权结论。

仍须控制共享系上 Abel–Jacobi 像的线性关系，或从多个不同来源构造足够多独立的约束。

[**R2119-all-normalizer-system-coincidences-and-the-two-possible-lift-degrees**](results/R2119-all-normalizer-system-coincidences-and-the-two-possible-lift-degrees.md) 已证明。刻画正规化子全部权标的同系可能和纯本征线的最小次数。Hu–Wang 范围内全提升的真本征向量仅余两种次数，每个 Frobenius 符号维数至多二。

高次混合项仍可能下降到纯线，另有分裂和边界系统未定。

[**R2119-common-hecke-support-for-every-pair-of-rational-sources-at-every-large-prime**](results/R2119-common-hecke-support-for-every-pair-of-rational-sources-at-every-large-prime.md) 已证明。任意两个原有理点在每个充分大 p 共有至少 p^{1/40−ε} 个特征零系统，无剩余类、p−1 光滑性和约化分量条件。在按 log s 加权至少 39/40−ε 的惯性阶上每个标号均有该共同下界。对任意充分大 s|p−1 另有逐阶下界。

任意两原点均有大量共同特征系统，去掉了按分量选择 CM 伙伴的需要。但在所有小类数域分裂的 p 上未必有有理 CM 点；共同因子的整格性和实际约化仍待利用。

[**R2119-strict-second-and-eighth-powers-for-the-entire-eisenstein-product**](results/R2119-strict-second-and-eighth-powers-for-the-entire-eisenstein-product.md) 已证明。对全部商域为 Q(√−3) 的实际正规化深度积 P，无共同 CM 比较假设。非立方 J 满足 AB≫P^{2+c}，立方 J 满足 B≫D_F≫P^{8+c}，绝对有效。A 是去六非三倍赋值根，B 是 J−1728 去六正奇赋值根，F 是三线旋转域。用短段十二次迹和长段四循环同时比较。

已把非立方严格二次及立方严格八次幂推进至整个爱森斯坦商域积。A、B 仍可变化，非爱森斯坦商域仍需额外机制。

[**R2119-common-principal-support-on-a-class-number-one-component-and-two-fixed-partners**](results/R2119-common-principal-support-on-a-class-number-one-component-and-two-fixed-partners.md) 已证明。同一类数一 CM 分量上，每个奇素幂主系惯性标号至少有 ≫√p/log p 个共同单零系统。p≡3 mod4 所有来源可统一配固定高斯点，p≡5 mod8 全部配 8000 点，各得至少 p^{1/2−o(1)} 个共同系统。

两组剩余类已有与 p 无关的单个 CM 伙伴。p≡1 mod8 可取随 p 变化的奇类数域，但仍需把共同支撑转成对非 CM 点的限制。

[**R2119-the-gaussian-period-meets-every-nongaussian-residual-block-of-a-rational-source**](results/R2119-the-gaussian-period-meets-every-nongaussian-residual-block-of-a-rational-source.md) 已证明。p≡3 mod4 且约化非 1728 时，原有理点的每个奇类群可见模二二面体标号均与固定高斯 CM 点共享至少 2^{v₂(p+1)−2} 个几何单零系统。用高斯单位配对后再专化，在两个有理阶上同时产生所需列。p≡7 mod8 时几乎所有相关角色还可加倍。

原先按 p 选择的 CM 域已在 p≡3 mod4 的非高斯分量上固定为 Q(i)。同分量的模二配对为零，还需奇素数的逐阶检验。

[**R2119-component-pairings-force-common-support-at-every-inertia-label**](results/R2119-component-pairings-force-common-support-at-every-inertia-label.md) 已证明。两组原有理除子的超奇异列施加次数理想一次和三次后，模 s 加权配对秩 r 迫使每个允许 s 幂惯性阶的每个标号上都有至少 r 个共同的特征零系统。由 Grothendieck 配对与正交商消挠，包含全部二部及 s=3。

共同支撑现可由具体加权 Brandt 配对检测；任意两列的配对秩仍可能为零。须对实际有理点和选定 CM 迹给出下界。

[**R2119-the-full-principal-row-of-an-old-steinberg-times-a-cuspidal-type**](results/R2119-the-full-principal-row-of-an-old-steinberg-times-a-cuspidal-type.md) 已证明。原八面体权一乘积在 p 处由旧 Steinberg 与深度零尖点型投到主系时，所有非零频率且和非零的系数都是平移范数圆和。若角色阶大于 p−1，则有同一 p 上素位使它们全为单位，模 p 化为一个纯幂。包括所有本原中心角色的延拓。

p 处第一行不会在任何本原中心角色上单独消失，但共同坏素处的投影及实际标记的非零仍须同时保证。

[**R2119-exact-pure-power-hecke-modules-on-all-supersingular-lifts**](results/R2119-exact-pure-power-hecke-modules-on-all-supersingular-lifts.md) 已证明。模 p² 提升的纯单坐标次数 ≤d 函数恰为特殊纤维函数直和权 d(p−1) 的尖点空间，1≤d<p，作用为 lT_l。用扩充 Serre 导子的 d 阶算子实现，两个部分同谱不交，每个新系统在纯方向只出现在唯一的本征线上。

已将全部纯方向化为一级模形式；还需消去混合本征方向并分析实际 CM 迹的非消失。

[**R2119-regular-angular-tests-and-the-derivative-cost-of-two-centre-height-collisions**](results/R2119-regular-angular-tests-and-the-derivative-cost-of-two-centre-height-collisions.md) 已证明。p≡1 mod4 时全部有理超奇异点的实际坏靶仿射秩缺 k，迫使每个本原惯性标号至少 k/2 个导数消失，所有正规奇标号合计至少 (p−1)k/8 个。全谱仅本原标号加主系补迹即仿射独立。

两种半稳定图都已把高度秩缺转为逐惯性标号上的高阶零点下界；未证明这些缺失量足够小。两中心情形另有独立二面体环面限制。

[**R2119-drinfeld-angular-traces-and-the-derivative-cost-of-compact-height-collisions**](results/R2119-drinfeld-angular-traces-and-the-derivative-cost-of-compact-height-collisions.md) 已证明。p≡3 mod4 时 Drinfeld 部分迹等于按除环剩余角加权的自同源和。非特殊有理分量相对高斯靶的秩缺 k，强迫每个本原惯性标号至少 k/2 个导数消失，共至少 (p+1)k/8 个。任意碰撞使每个本原标号和至少半数奇标号有三阶以上中心零。

实际坏靶未分离将迫使在整批惯性标号上有高阶中心零；尚无能排除这种同时消失的上界。全谱的分离并不保证 Heegner 商分离。

[**R2119-one-cm-trace-with-large-common-support-for-every-rational-source**](results/R2119-one-cm-trace-with-large-common-support-for-every-rational-source.md) 已证明。每个充分大 p 可先固定一个奇类数惰性域，使其 CM 迹与任意原有理点共同支撑至少 h(−4p)/6 个环面单零系统（p≡1 mod4）；p≡3 mod4 除约化 1728 外共同支撑至少 (4/27)h(−4p)·2^{v₂(p+1)−2} 个二幂型单零系统。两者在每个共同因子上张同一系数域直线。

已对几乎所有有理分量实现同一 CM 迹的大量共同秩一因子，仍需从共同支撑推出点的刚性，并处理高斯分量。

[**R2119-three-simultaneous-toric-multiplicities-for-a-height-collision**](results/R2119-three-simultaneous-toric-multiplicities-for-a-height-collision.md) 已证明。p≡1 mod4 时若两个坏靶相同，每个能区分其奇类群坐标逆序对的剩余二面体系上至少有 5n 个环面系统。F 正号内坐标相等与相反的单零各至少 n 个，导数为零也至少 n 个，n 是 h(−4p) 的二部。另给出全部碰撞的幂零阶版本。

高度碰撞若改变奇类群投影的逆序对，则至少 h(−4p)/6 个 F 正号环面系统中心导数消失。尚缺足够强的反向重数界。

[**R2119-hu-wang-rigidity-for-the-first-lift-systems-on-the-entire-lift-set**](results/R2119-hu-wang-rigidity-for-the-first-lift-systems-on-the-entire-lift-set.md) 已证明。无须仿射假设，权 p−1 扭转系统在全部模 p² 超奇异提升函数中的共同本征空间恰是显式的两个一阶方向，Frobenius 固定仅一条。用标架提升的四元数解释和 Hu–Wang 的分次定理排除混合首项。

实际角边的任一首提升特征系必须满足惰性迹全消失和奇周期障碍，已去掉仿射假设。其他权及首提升迹是否总非零仍待证。

[**R2119-simultaneous-rational-drinfeld-projections-and-a-strict-gaussian-height-test**](results/R2119-simultaneous-rational-drinfeld-projections-and-a-strict-gaussian-height-test.md) 已证明。p≡3 mod4 时，CM 迹支撑在二幂惯性部分的 Tate 格同时满射到各有理非 1728 的 Drinfeld 尾格。充分大 p 有一个实际 Heegner 高度方向在全部这些顶点严格小于 1728 的值，故高斯靶为暴露点。

已对所有 p≡3 mod4 分离高斯坏靶，尚需用实际辅助高度判定非 CM 点能否与其同靶，且未分开其余各对。

[**R2119-all-rational-supersingular-differences-in-the-simple-zero-toric-lattice**](results/R2119-all-rational-supersingular-differences-in-the-simple-zero-toric-lattice.md) 已证明。p≡1 mod4 时 Heegner 商的 Frobenius 固定环路整格模二满射到全部有理超奇异点的增广核。删任一有理坐标后其余坐标在 Z₂ 上任意指定，故该符号的环面单零系统至少 h(−4p)/2−1 个。

p≡1 mod4 已在整格上恢复全部有理坐标差，坏高度读到的是逐系统的平方，须处理不同系统各取不同符号的可能。

[**R2119-the-integral-hecke-action-on-the-two-centre-graph-by-moving-target-divisors**](results/R2119-the-integral-hecke-action-on-the-two-centre-graph-by-moving-target-divisors.md) 已证明。对所有 p≡1 mod4，在两中心半稳定图上用 Weil 配对和普通 étale 商定向，沿超奇异路径移动整条 Hecke 除子，得到图循环格上的整数等式 T_l=(l/p)B_l，确定全部符号和单条路径坐标。

环面谱坏项现可精确用 Brandt 矩阵计算。要分离有理分量仍需限制在真实 Heegner 谱，或证明足够多其他特征系有非零导数。

[**R2119-rank-zero-for-joint-dihedral-markings-by-real-quadratic-base-change**](results/R2119-rank-zero-for-joint-dihedral-markings-by-real-quadratic-base-change.md) 已证明。对两个不同虚二次域的实际二面体标记，用实二次基变换及 Nekovář 定理证明四维张量的中心非零推出相应 Mordell–Weil 重数为零，允许共同分歧和非平凡中心。两个权一 theta 形式的乘积给充分检验。

四维项可无条件从中心非零降到秩零；尚需证明权一乘积在与原几何兼容的低层类型有非零投影。共同符号域的负号不能这样绕过。

[**R2119-no-degree-system-and-an-exact-factor-count-for-full-normalizer-cohomology**](results/R2119-no-degree-system-and-an-exact-factor-count-for-full-normalizer-cohomology.md) 已证明。非分裂正规化子曲线的普通一阶上同调也没有次数特征系，因而与超奇异点模完全不交。计算模 p 置换系数的全部简单因子，首提升方向的谱只在一次出现的 A₁ 中贡献。

首提升方向的谱来源已唯一确定，但更高次形变能否进入同一上同调、以及真实点的非平凡消失条件仍需解决。

[**R2119-dyadic-class-separation-and-affine-rank-of-the-actual-bad-height-targets**](results/R2119-dyadic-class-separation-and-affine-rank-of-the-actual-bad-height-targets.md) 已证明。p≡1 mod8 时，将实际坏纤维的超奇异差识别为图 Jacobian 半周期，恢复模二图 Hecke 作用。实际二次 Chabauty 靶区分二类群平方比的逆序对，给 n/4 个仿射独立靶。p≡9 mod16 且 n≥8 时增强为 n/2 个仿射独立靶，其中 n 是 h(−4p) 的二部。

坏纤维谱靶已能分辨二进类群信息；仍须将辅助处的真实解析缺陷与这些独立靶逐一比较。该秩可能随二类群而小。

[**R2119-independent-initial-rows-of-the-first-brackets-by-short-words-and-residues**](results/R2119-independent-initial-rows-of-the-first-brackets-by-short-words-and-residues.md) 已证明。互补一阶 Rankin–Cohen 括号的前 c√(p/log p) 个正 Fourier 系数行模 p 线性独立。用扩张图将有限域两条有理差分升级成有理微分的群上恒等式，再由留数跳点的间距导出矛盾。

周期判据中的 Bernoulli 向量有初段独立的 Hecke 平移，尚无全长循环性。原角边的高阶变形也未消去。

[**R2119-the-signed-denominator-character-and-the-odd-four-frame-parity-at-all-eisenstein-levels**](results/R2119-the-signed-denominator-character-and-the-odd-four-frame-parity-at-all-eisenstein-levels.md) 已证明。两符号域均为 Q(√−3) 时，规范化后所有已达层的线性比较角色之三次方恰为同一带符号的极点乘积的二次角色，只取阶为 2 模 4 的极点。由此无额外三次因子的四阶奇中心联合标记对任意分母、任意这些层均为负号。

消去三次分歧的四阶标记必有负号，中央值法在该支上不能直接提供秩零商。其他符号域及保留三次角色的匹配仍开放。

[**R2119-hecke-separation-of-the-entire-normalizer-cohomology-from-the-special-fibre**](results/R2119-hecke-separation-of-the-entire-normalizer-cohomology-from-the-special-fibre.md) 已证明。原非分裂正规化子曲线整个模 p 抛物上同调与超奇异点模相交至多次数特征系。杀惰性 CM 迹的 Hecke 角边若仅依赖特殊纤维，必全零。仿射情形再由首个提升方向的有限迹检验控制。

仅依赖特殊纤维的角边已经排除。混合符号是否仿射，以及哪些奇周期特征向量同时杀全体迹，尚未确定。

[**R2119-the-entire-complementary-bracket-span-and-one-odd-period-functional**](results/R2119-the-entire-complementary-bracket-span-and-one-odd-period-functional.md) 已证明。互补一阶括号张成整个权 p+3 尖点空间，等价于权 p−1 的单个 Bernoulli 偶周期向量循环生成，也等价于每个奇周期特征向量有指定线性泛函非零。给出逐特征系判据，不假设模 p 半单。

周期泛函的消失仍可能发生在个别特征系上。该等价关系只刻画括号所见方向，不能把其核直接当成全部 CM 迹核。

[**R2119-the-regular-principal-spectrum-has-constant-bad-height**](results/R2119-the-regular-principal-spectrum-has-constant-bad-height.md) 已证明。对原曲线所有正则主系支撑的迹零 Hecke 方向，完整坏高度在半稳定图上恒定。于是新 CM 族提供 ≫p(log p)²/loglog p 个代数独立、坏项精确为零的二次 Chabauty 方程。

正则主系无需确定有理点落在哪个坏分量，但也不能从这些方向区分各分量。须控制辅助处共同根或者引入环面谱。

[**R2119-short-joint-correspondences-on-linear-markings-with-unbounded-artin-fields**](results/R2119-short-joint-correspondences-on-linear-markings-with-unbounded-artin-fields.md) 已证明。在全线性标记上对有限类型、实际 Artin 表示及新形式的联合共轭轨做整数插值。用真实 Frobenius 矩阵消挠，允许任意分歧和非平凡中心特征。所得短对应的高度界不含 Artin 域次数与导子损失。

消挠与整数插值已适用于奇中心角色，但秩零和首系数仍须在同一对标记上成立，局部符号仍可能阻断应用。

[**R2119-a-linear-family-of-simultaneous-cm-traces-from-prime-level-theta-series**](results/R2119-a-linear-family-of-simultaneous-cm-traces-from-prime-level-theta-series.md) 已证明。Gross 三元 theta 提升和 Kowalski–Michel 的自然计数给出 ≫p 个不同基本判别式的独立 CM 列，皆可配到互异素级中心值非零形式。原非分裂正规化子曲线获得维数 ≫p(log p)²/loglog p 的单个 CM 类生成的有理 Hecke 商，秩等于维数。

已获线性多个独立最大阶 CM 列和同标签的线性投影秩。大商上任意新有理点坐标的高度、分母及相互制约仍无统一控制。

[**R2119-complementary-rankin-brackets-detected-by-first-lift-cm-traces**](results/R2119-complementary-rankin-brackets-detected-by-first-lift-cm-traces.md) 已证明。首个提升方向若杀全部惰性 CM 迹，则其所有 Hecke 平移都在超奇异完美配对下正交于所有互补偶权的一阶 Rankin–Cohen 括号。利用两组三角 Hecke 作用的孤立分量，即使两权同时非正则也成立。

第一提升方向的迹核受权 p+3 括号控制。该括号族的 Hecke 张成空间仍待确定，且高次提升方向需另行处理。

[**R2119-a-holomorphic-inert-trace-form-for-the-first-lift-direction**](results/R2119-a-holomorphic-inert-trace-form-for-the-first-lift-direction.md) 已证明。对次数小于 p、在超奇异点模 p 消失且常数项为零的多项式，惰性 CM 迹除以 p 的加权生成级数是权 2p+3/2 的尖点形式。由此首个提升方向只需检验判别式绝对值 ≤p，特征形式更只需基本判别式。

已把提升方向的所有惰性 CM 迹精确化成有限个条件；尚未证明它们张满所需对偶，亦须从实际有理点取得非平凡障碍。

[**R2119-bounded-oscillator-detection-for-the-coupled-cubic-and-all-rational-denominators**](results/R2119-bounded-oscillator-detection-for-the-coupled-cubic-and-all-rational-denominators.md) 已证明。把耦合尖点表示写成两个振子平面，用有限个有界 Eisenstein 范数对应的频率在任意剩余特征 ℓ>p+1 命中一个非零投影矩阵元。由此 [u±1] 在 2、3、p 均分歧的每个方向都满足去 6p 支撑 C≥p^{1−o(1)}，允许任意有理分母。

p 处外来三次角平凡时，固定平面恰缺所需二次权，当前检测无法应用。近线性下界仍允许更大支撑。

[此前记录及归档索引](GAPS-archive-2026-12-12-before-bounded-oscillator-detection-for-the-coupled-cubic-and-all-r.md)。

## 全局量词与可用下界

仍须对所有非 CM 的 $E/\mathbf Q$ 给出一个异常素数绝对上界，或证明存在实际无界反例。必须覆盖单个任大素数、变化的二次域、整与非整 $J=j(E)$。[全高度导子估计](results/R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md)给出 $H=h(J)\gg p$ 以及原曲线适当扭曲的对数导子 $o(H)$。[低度单位方程](results/R2119-a-low-degree-unit-equation-hierarchy-with-negligible-field-discriminant.md)中根判别式的对数亦是 $o(H)$。若能在这些实际参数上证明绝对 $c>0$ 使
$$
 \operatorname{rad}_F(\lambda)\ge c\,h(\lambda)-O(1+\log\operatorname{rd}F),
$$
就能排除反序列。一般 abc 不能作无条件输入。

## 整点和变化类群

[预选基本商](results/R2119-one-preselected-fundamental-quotient-detects-every-large-integral-original-point.md)检出原始二挠单位。[共同支撑](results/R2119-two-actual-kummer-detections-share-an-eisenstein-newform.md)在复三次域只有一个二进位、$p$ 不分歧且不除类数时给出原点与指定 CM 除子的共同秩一标准商。需要控制两点在同一整格内的比例和各局部圆盘，且须处理变化的局部化类群及其余分解型。满 $S_4$ 时的[三挠非 CM 分量](results/R2119-ternary-cross-ratios-detect-every-integral-original-point.md)也可能有正秩。

[尖点消失](results/R2119-simultaneous-vanishing-on-a-cusp-orbit-and-a-height-bound-by-the-character-period.md)在分裂方向存在时给 $H\ll dp^3$，$d$ 为特征周期。[密度一定理](results/R2119-density-one-uniform-height-and-mass-bounds-and-the-actual-ramification-exception.md)覆盖相对密度一的素数上的全部奇整点，得 $H\ll p^4$。还要处理例外素数和二进非单位，尤其是退化实标记、分裂分歧素数及二进平方检验失败的情形。即使在四次界内，与线性下界的间隔仍未消除。

## 非整点与总极点深度

非零检测仍须控制变化商中的局部深度。双零时，[同时分裂](results/R2119-simultaneous-splitting-of-the-main-pole-and-both-elliptic-contact-divisors.md)给出承载几乎全部质量的极点，在项目分点域全分裂且深度为 $6p$ 的倍数。[精确分散下界](results/R2119-divided-powers-beyond-the-coefficient-prime-and-the-endpoint-dispersion-of-true-poles.md)给出 $H\gg p^{7/3}\log p$，[二次矩](results/R2119-a-positive-part-second-moment-for-all-the-true-pole-phases-together.md)限制了不同向量合计的集中程度。仍须排除每个极点只承担少量质量、总和却达到 $(1-o(1))H$ 的分布。平方分母时联合有符号质量趋于平衡同样没有限制总深度。

## 同点下降与跨层比较

B2 中[真实细块无限阶](results/R2119-every-genuine-ternary-hecke-block-in-b2-has-infinite-order.md)对所有高度成立。[有序二挠覆盖](results/R2119-both-individual-descent-classes-from-the-ordered-binary-cover-of-the-actual-b2-blocks.md)及[深层两投影](results/R2119-coarse-ordered-blocks-and-two-explicit-descent-classes-when-nine-divides-p-plus-one.md)仍要求排除由同一实际标记同时实现的下降类，并处理非整和 B1 分支。[变化接收层的可见性](results/R2119-simultaneous-visible-sha-and-rank-exclusion-over-many-preselected-fields.md)容许剩余类落在 Sha 中。必须加入原点强制实际有理提升的论证，或利用不同的全局限制。

## 有理极化与曲线

须统一限制由实际异常对产生的极化或曲线。对单个固定簇的有限性和在各自变化扭曲上得到的 Jacobian，均未给出一致性。各分支的当前目标与逐篇证明见 [open.md](open.md) 和 [results.md](results.md)。
