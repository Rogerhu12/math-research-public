# 尚未完成的 Serre 一致性问题

[**R2119-the-period-polynomial-space-of-all-three-term-coordinate-symbol-identities**](results/R2119-the-period-polynomial-space-of-all-three-term-coordinate-symbol-identities.md) 已证明。坐标差的全部三项 Steinberg 关系，等价于浅层配对反对称多项式的三项和落在一条 Dickson 直线上。精确解空间维数为 ⌊(p+3)/4⌋−⌊(p+1)/6⌋−1，不能仅凭这些关系推出全消失。

形式解空间仍有 p/12 量级维数。尚不清楚实际超奇异特殊纤维给出哪些向量。 比较实际剩余向量与模符号并核验有限检验，另推进整塔内最大未分歧商。

[**R2119-height-free-upper-bounds-for-the-three-small-primitive-angular-indices**](results/R2119-height-free-upper-bounds-for-the-three-small-primitive-angular-indices.md) 已证明。对 d=3,4,6 整除 p+1 的各层，实际精确阶角单位指数至多 O(p⁴ log²p)，常数不依赖高度、符号域及导子。反射负方向的基本单位高度至少为常数乘 H/(p log p)。

小次数指数上界能把类数和实际高度联系起来，仍未排除大判别式的实际变化域。 把复相位的逼近和短向量相结合，去掉角次数有界假设。另核查第一层局部配对的剩余空间。

[**R2119-the-rational-point-and-single-coordinate-fields-at-every-torsion-depth**](results/R2119-the-rational-point-and-single-coordinate-fields-at-every-torsion-depth.md) 已证明。在 Q(P_n)、Q(x(P_n)) 上，H_n 内 p 全分裂最大商均为阶 p^{max(0,n−h)} 的实圆分扩张，任意分母都处处未分歧。两域的最大绝对阿贝尔子域精确为 (K Q(μ_{p^{min(n,h)}}))⁺，且 K(P_n) 对 Q(P_n) 有限位未分歧。

圆分商增长本身仍与单点域次数相容。更大的商可在整个无限分点塔中检出。同步时磁盘写满，保留改动、腾出空间后已恢复推送。 计算完整分点塔内的最大未分歧商，比较其随点的层数变化的转移映射。

[**R2119-the-complete-first-level-local-symbol-obstruction-on-rational-good-disks**](results/R2119-the-complete-first-level-local-symbol-obstruction-on-rational-good-disks.md) 已证明。好或二次扭好超奇异行的首层坐标差比之间，所有有序 Hilbert 符号同时消失等价于全部互补零数字行列式消失。它们仅依赖有理特殊纤维。增设本题 Actions 工作流 serre-hurwitz-pair-272e.yml 检验联合零集。

还未证明这些剩余常数可以排除哪些盘。数值检验只用于判断是否应更换输入，不能作为一致性证明。 比较同时消去和特殊纤维的自同构，继续单点域在 Q 上的精确下降。

[**R2119-the-zero-digit-determinant-is-constant-on-every-rational-supersingular-disk**](results/R2119-the-zero-digit-determinant-is-constant-on-every-rational-supersingular-disk.md) 已证明。对每个互补偶权 a+b=p+1，G_bD_a−G_aD_b 模 p 只依赖原超奇异特殊纤维。在指定横切变形上，整个多项式严格等于常数加一个倍数的 t−t^p。单用形式导数会误判一阶提升的可见性。

还不知各剩余常数同时为零是否限制超奇异模量。若自动为零，必须使用单点域的更高层数据。 把这些常数与实际 Hilbert 符号严格对应，在各剩余纤维比较它们的联合零集。

[**R2119-the-all-depth-point-fields-and-their-exact-unramified-torsion-quotients**](results/R2119-the-all-depth-point-fields-and-their-exact-unramified-torsion-quotients.md) 已证明。在好或二次扭好约化行，K(P_n) 在 p 处对每个 n 只有一个素点。即便任意极点，完整分点扩张的最大未分歧商也可算出，类群在 n>h 时满射到阶 p^{n−h} 的圆分群和阶 p^{min(h,n−h,T−h)} 的平移群之积。整点的横向平移 Hilbert 检验延伸至任意 n。

增长发生在不同单点域内，尚不产生矛盾。需比较这些域间的范数、极点支撑与同一超奇异提升。 从全深度域的扩张和范数恢复共同类，检查横向平移是否比第一层的形式恒等式给出更强限制。

[**R2119-the-exact-rank-function-across-both-sides-of-the-tame-tower**](results/R2119-the-exact-rank-function-across-both-sides-of-the-tame-tower.md) 已证明。设 ℓ≥5、ℓ^a∣p+1、r 为原 K 的 ℓ 秩。各层反射固定子域与另一侧的 ℓ 秩由同一列 r 个整数在 (ℓ^j−1)/2 和 (ℓ^j+1)/2 截断求和，且两侧间有以原类群为核的正合列。每一新层的类数赋值增量又有两个量中较小者给出的下界。

精确秩并不控制无关素数支撑的相对类数。仍要从实际坐标单位或同一曲线的全部层中得到额外限制。 研究零数字分量的互补深斜率是否有内在的非自动值，并转向所有深度的单点域。

[**R2119-squares-in-the-actual-dihedral-class-numbers-and-angular-unit-indices**](results/R2119-squares-in-the-actual-dihedral-class-numbers-and-angular-unit-indices.md) 已证明。所有精确阶类数商均为整数，唯一可能分母是未分歧三次层的 3。D>4 且奇 d>3 整除 p+1 时，精确阶类数商和单位指数商都是完全平方，给出反射子域中的平方根及三次层的精确修正。

反射公式仍允许大小相容的整数平方。还需从同一个旋转群的整表示中提取层间限制和实际全局上界。 求出反射子域在所有 ℓ 幂层的类群秩函数，并继续联立坐标差的两个局部读数。

[**R2119-the-paired-class-groups-of-the-actual-tame-anticyclotomic-tower**](results/R2119-the-paired-class-groups-of-the-actual-tame-anticyclotomic-tower.md) 已证明。对每个 ℓ≥5、ℓ^a∣p+1，实际反圆分塔全部 ℓ 类群由同一反演不变方阵给出。设原域 K 的 ℓ 秩为 r，反射固定子域的类数每层至少新增 ℓ^r 因子，首层 ℓ 秩至少 r。

增长仍取决于原 K 的类群，尤其允许 r=0。需把整层的反射固定类群和单位指数的关系同时读出。 确定反射两侧的整模及每层秩，比较所有奇阶的单位指数和类数平方公式。

[**R2119-both-zero-digit-coordinates-and-the-divided-hurwitz-slope**](results/R2119-both-zero-digit-coordinates-and-the-divided-hurwitz-slope.md) 已证明。对每个偶 a=4,…,p−1，实际横坐标差比在 {a,pa} 的完整局部像是由 (−G_a/a, ((a−1)G_a+G_{pa})/(pa)−G_{p²−1+a}/(p²−1+a)) 约化给出的直线或零。保留三个系数的除 p 校正，亦适用于每个好超奇异提升。

须确定主导项已固定时，第二项是否随全局可见的提升参数变化，以及与互补浅角色的斜率关系。 用同一提升下两个互补角色的深斜率比较全局单位局部化，并核查反圆分协调层的类群约束。

[**R2119-the-divided-kronecker-boundary-and-all-positive-digit-angles**](results/R2119-the-divided-kronecker-boundary-and-all-positive-digit-angles.md) 已证明。建立 Cartier–Kronecker 在 q=p 的除 p 边界恒等式及其转置。由此两位数字均非零的所有非平凡非圆分偶权上，局部本原性与对偶同时成立，配对仍自动消去。

剩下零数字轨道含两个不同深度，较深读数超出通常的模 p 展开。在整体类群上还需额外限制。 分离零数字轨道的第二读数和浅层的原始回返项，检查是否给出非自动斜率。

[**R2119-the-fixed-angular-index-and-descent-of-the-original-ideal-classes**](results/R2119-the-fixed-angular-index-and-descent-of-the-original-ideal-classes.md) 已证明。每个坐标子域上，实际单位指数商的旋转不动部分在 ℓ≥5 时恒零，原 K 的 ℓ 类群恰等于上层不动类群。D>4 时连 2、3 也确定，单位指数商的不动部分至多有一个由 j 和 p 决定的三阶例外。

三次例外须区分类群在三次层主化与 3 处有分歧。其余分量尚可承担全部下界。 把三次例外和原有严格惯性指数三的相对单位、类群公式联立，并补足局部互反边界。

[**R2119-the-full-interior-rectangle-of-tate-dual-local-coordinate-ratios**](results/R2119-the-full-interior-rectangle-of-tate-dual-local-coordinate-ratios.md) 已证明。在好约化及二次扭好约化的每个超奇异提升，两个 p 进数字都在 2 到 p−2 的偶权上，坐标差比局部非零与 Tate 对偶权非零等价。给出完整读数和全局饱和推论，全部这些互补 Hilbert 符号自动平凡，含末行。

内区互反检验自动消去，不能由它限制实际提升。尚需处理数字 0、1、p−1 及其它约化情形，并用真实类群的额外限制。 研究所有精确角指数在分歧次数素因子处的限制，并计算边界项的配对。

[**R2119-the-dyadic-saving-in-the-joint-angular-defect**](results/R2119-the-dyadic-saving-in-the-joint-angular-defect.md) 已证明。在前一联合计数中剥离两个伯努利族强制的 2 幂，局部及全局饱和奇角的统一下界提高为 1.49p/log p。

这给出非零角的下界，仍需检查它们对偶权上的同时相容条件。 先检验好约化的整个双权区间内，互反律产生的约束是否为形式恒等式。

[**R2119-many-saturated-odd-angles-in-the-two-cm-comparison-rows**](results/R2119-many-saturated-odd-angles-in-the-two-cm-comparison-rows.md) 已证明。在两个 CM 比较行，至少 (½ log(π²/√D₀)−o(1))p/log p 个奇角同时局部及全局饱和，两行都可取常数 0.79。无需伯努利正则性。

有许多饱和角仍允许全部必要的类数增长。须把非零局部化同其它必要同余联立。 以全部坐标差比间的局部 Hilbert 符号检测随提升变化的剩余限制。

[**R2119-the-two-bernoulli-factors-of-the-actual-odd-angular-index**](results/R2119-the-two-bernoulli-factors-of-the-actual-odd-angular-index.md) 已证明。加性约化的两类 CM 比较行上，奇 j≥3 局部饱和当且仅当 B_{p−j} B_{j,ε₀} 模 p 非零。解析计算辅助 CM 曲线的圆分单位乘子，无需实际符号域等于比较域。

局部读数能等同于辅助 CM 曲线，但仅从该读数不能推出实际符号域或曲线相同。 联立整个横坐标域的两重局部化读数，测试实际全局单位能否逐权满足。

[**R2119-the-local-odd-angular-index-test-and-its-variation-on-supersingular-lifts**](results/R2119-the-local-odd-angular-index-test-and-its-variation-on-supersingular-lifts.md) 已证明。每个奇 j≥3 的实际角单位在 p 处饱和当且仅当 ℘ 展开的第 (p+1)j−2 项模 p 非零。给出随提升参数的精确多项式和次数界。其余加性约化行可直接用相应的 CM 方程作同一检验。

局部零值仍有两种来源，全局指数或单位局部化退化。提升参数的平均不能代替实际点。 在整个横坐标域同时测试两个共轭权的局部化，寻找不依赖提升参数的非消失或反射障碍。

[**R2119-first-cartan-exit-and-the-two-divided-classes-of-the-actual-pole-ideal**](results/R2119-first-cartan-exit-and-the-two-divided-classes-of-the-actual-pole-ideal.md) 已证明。横坐标差比值在 t²、t^{2p} 两权上模 p 非零当且仅当实际正规化子深度恰一，含任意极点、全部 p 处局部类型。深度至少二时，同一极点理想的重数还能同时除以 p 后在两权消失。整点情形相应最高阶指数至少被 p² 整除。

深度一时两权必须都本原，却不迫使它们在 p 处非零。还需限制这些本地平凡的单位或虚单位方向。 用超奇异形式群求其余各权的精确本地读数，结合首退出与类群的反射条件。

## 1. 对全部实际曲线给出全局排除

已经证明 $H=h(j(E))\gg p$。适当扭曲的对数导子和次数至多六的单位方程域的根判别式对数均为 $o(H)$。充分的缺口之一是在同一归一化下证明绝对 $c>0$ 使
$$
 \operatorname{rad}_F(\lambda)\ge c\,h(\lambda)-O(1+\log\operatorname{rd}F).
$$
仅需排除这些实际对象中左端与高度之比趋零的反序列。一般 abc 仍然是猜想，逐个固定域、固定素数的有限性也不足够。

## 2. 实际单位的提升和共同商

整原点已有[预选素数和单一基本商](results/R2119-one-preselected-fundamental-quotient-detects-every-large-integral-original-point.md)，整性消除了二、三挠零类。[共同剩余扩张](results/R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md)及[第二层刚性](results/R2119-rigidity-of-the-second-galois-layer-across-non-wieferich-auxiliary-levels.md)说明跨层可以比较的 Galois 数据。[精确局部 Selmer 条件](results/R2119-exact-local-isogeny-selmer-conditions-and-the-moving-ray-class-group.md)和[圆分范数理想障碍](results/R2119-a-cyclotomic-norm-ideal-and-the-explicit-second-descent-of-actual-cuspidal-evaluations.md)把提升问题变成射线类群、理想范数及局部符号的同时条件。须在原点实际给出的单位上证明它们矛盾，或限制真正的 Mordell–Weil 像。

复三次域只有一个二进位且 $p$ 不分歧、不除类数时，二挠原点与指定 CM 除子已在同一秩一标准商。[整 CM 除子的检测条件](results/R2119-which-integral-cm-divisors-detect-the-binary-cuspidal-class.md)和[标准部分有限 Sha 中的类群子空间](results/R2119-an-actual-ordinary-class-group-subspace-of-finite-sha-from-a-nonzero-cm-projection.md)尚未控制两点比例、整格饱和及所有局部圆盘。其余分解型和变化的类群仍需处理。

## 3. 非整原点与全分裂极点

[全分裂及联合相位定理](results/R2119-split-poles-and-the-absence-of-short-joint-binary-ternary-phase-relations.md)将双零分支中除 $O(H/p)$ 外的真极点质量限制到 $q\equiv1\bmod6p$ 且在两个分点域与 Cartan 二次域全分裂的素数。每个深度是 $6p$ 的倍数。[辅助层与深极点二择一](results/R2119-many-actual-auxiliary-detections-or-exponentially-deep-poles-for-nonintegral-original-points.md)及[进一步的极点分散](results/R2119-almost-linear-pole-dispersion-from-an-undetected-full-auxiliary-level.md)在没有高度上界时仍容许很深的分母分布在许多分裂素数上。

双零分支的 [逐层插值](results/R2119-a-multiscale-taylor-argument-for-all-three-fibers-on-the-double-zero-branch.md) 对每条射影剩余向量给出统一质量上界 $O_\delta(H/p^{1+\delta})$，真极点主质量及 $A-1728B$ 可取 $\delta<1/3$，$A$ 可取 $\delta<3/7$，且 $H\gg_\varepsilon p^{7/3-\varepsilon}\log p$。因而要在允许的全分裂素数上控制不同向量的联合分布。总深度矛盾仍未得到。

一个足够的目标是证明这些允许素数的总质量至多 $(1-c_0)H+o(H)$，其中 $c_0>0$ 绝对。也可直接排除同一低度域中对应的 Fermat 点。仅靠素数密度和极点数目无法限制其总质量。

## 4. 两个对齐分支的同点下降

B2 已有[判别式下界](results/R2119-a-uniform-four-cycle-prime-and-discriminant-bound-for-the-second-aligned-family.md)、[所有实际细块无限阶](results/R2119-every-genuine-ternary-hecke-block-in-b2-has-infinite-order.md)和 $3\parallel p+1$ 时的[精确三分之一点](results/R2119-exact-rational-thirds-of-the-two-actual-cubic-hecke-traces.md)。[实际局部三次特征](results/R2119-the-complete-local-cubic-character-of-the-actual-b2-cartan-field.md)约束每个分裂缺陷素数。[第三分点域](results/R2119-the-actual-rational-torsion-correction-realizing-the-unramified-b2-heisenberg-layer.md)与[CM 校准](results/R2119-cm-calibration-and-the-exact-vanishing-of-one-actual-b2-correction.md)又已强制两条修正中至少一条为零，由固定曲线上一次点乘确定两条修正。

整 B2 且 $3\parallel p+1$ 时，[有序二挠覆盖](results/R2119-both-individual-descent-classes-from-the-ordered-binary-cover-of-the-actual-b2-blocks.md)已分别确定两条实际三分之一点的下降类，[二进自同源检验](results/R2119-an-independent-dyadic-endomorphism-test-for-both-actual-descent-classes.md)另从二处计算同一对指数。$3\mid u$ 时还有[未平移的处处不分歧层与指定二进理想类](results/R2119-unshifted-thirds-and-a-nonprincipal-dyadic-prime-at-every-positive-b2-depth.md)。需排除它们被同一组原始标记和有理点同时实现。

须排除这些具体条件由同一对有理点同时实现，并处理 $3\mid u$、更高三幂、非整分支及 B1。辅助曲线单独有正秩或局部可解不能排除原曲线。

## 5. 非 CM 来源和辅助层

[三挠检测](results/R2119-ternary-cross-ratios-detect-every-integral-original-point.md)在满 $S_4$ 时给出非 CM 来源的标准三维非挠分量。类群项为零仍允许标准重数一或二。非满三挠支不能直接用该表示。[辅助同源对数矩](results/R2119-auxiliary-logarithmic-moments-and-uniform-detection-in-both-elliptic-residue-discs.md)给出非椭圆剩余圆盘上的唯一候选提升。仍需同一原点的全局排除。单独证明高辅助层上有越来越多点并不解决这个问题。

对变化辅助层，[共同 Selmer 空间的奇偶性](results/R2119-parity-and-a-second-independent-copy-in-the-common-actual-selmer-space.md)强制某些混合型有正偶重数。[提升矩阵分布](results/R2119-uniform-alternating-lift-matrices-and-visible-nondivisible-sha-in-a-fixed-field.md)和[同时可见性](results/R2119-simultaneous-visible-sha-and-rank-exclusion-over-many-preselected-fields.md)给出大量接收层，其同型有理点重数为零，而实际剩余类进入可见的 Tate–Shafarevich 群。[非标量第二位](results/R2119-all-finite-lists-of-second-hecke-digits-jointly-with-the-actual-alternating-obstructions.md)及[标量第三位](results/R2119-exact-third-digit-law-at-every-residual-scalar-prime-with-independent-lift-matrices.md)的任意有限批兼容指定都保留这种现象。须找到原点在这些接收层上强制实际有理提升的理由，或从不同的原点专有条件得到矛盾。仅有剩余类的转移并不充分。

[此前研究接口与归档索引](open-before-local-supersingular-detection-20261211.md)。

[逐条记录和此前索引](open-before-coarse-ordered-blocks-20261211.md)。

## 6. 新的限制与仍需解决的部分

二挠分支中，[大高度单位指数](results/R2119-at-most-four-as-the-exponent-of-an-integral-binary-unit-at-large-height.md)在复三次域只有一个二进位时把指数压至四，惰性时只余一次或指定三次族。[固定二次 CM 点](results/R2119-a-fixed-quadratic-cm-logarithm-reads-the-first-regular-coefficient-on-the-binary-annulus.md)读出环域前两项，[共同斜率约束](results/R2119-simultaneous-nonprimitive-slopes-for-the-full-frobenius-fixed-locus.md)给出许多共同非本原位置。仍须比较实际点在所有这些位置的方向，且须处理二处分解或有类群项的分支。

整 B2 的深层，[两条投影](results/R2119-coarse-ordered-blocks-and-two-explicit-descent-classes-when-nine-divides-p-plus-one.md)已精确确定。[纯三次单位线](results/R2119-the-nonzero-coarse-descent-branch-is-empty-on-the-pure-cubic-unit-line.md)上非零投影不可能，零投影仍需处理。[中心三除特征](results/R2119-opposite-central-characters-and-simultaneous-local-triples-in-deep-b2.md)及[加深的形式群界](results/R2119-a-quadratic-gain-in-the-cm-parameter-for-the-deeper-b2-blocks.md)尚不足以同时排除所有扭曲。

对任意实际异常对，[全部根的独立性](results/R2119-independent-rooted-derivatives-over-every-projective-level-without-a-good-twist-assumption.md)和[固定距离最大秩](results/R2119-maximal-fixed-distance-rank-for-arbitrary-exceptional-pairs-and-failure-of-joint-saturation.md)不再要求 p 处二次扭后良好。[相邻层的交](results/R2119-correcting-the-sum-of-the-neighbors-on-the-full-kummer-module.md)与[全部层同时约化](results/R2119-the-exact-reduction-rank-of-the-whole-ball-in-the-exceptional-isogeny-tree.md)已确定。需要研究更高 p 整除关系如何与原点的有理标记和全局域条件相互作用。仅在变化域上产生大秩或饱和亏损并非完成标准。

[此前逐条记录和开放项索引](open-before-secondary-division-20261211.md)。

## 7. 同一伴随曲线和原始标记的整除

[两导子同时检测](results/R2119-a-strict-half-power-simultaneous-prime-for-arbitrary-coprime-cubic-and-quadratic-conductors.md)对互素的有理三次及二次导子无相对增长限制。[极点深度和正接触](results/R2119-strict-simultaneous-support-bounds-on-both-orientations-and-every-first-escaping-dyadic-layer.md)给出严格高于四次的下界。在[整奇参数线](results/R2119-the-dyadically-selected-endpoint-and-an-unconditional-opposite-support-bound-on-the-odd-pure-cubic-line.md)也迫使反向支撑非空且很大。须排除这些大的实际支撑，或证明与全部高度约束冲突。

[同时格的全部初等因子](results/R2119-all-elementary-divisors-of-the-simultaneous-actual-marking-lattice.md)已经确定。[好约化和深邻域](results/R2119-full-local-descent-and-transfer-in-deep-cm-residue-discs.md)的两项局部检验准确取到下层饱和格。[坏约化第二层的横向跳跃](results/R2119-the-exact-transverse-ramification-jump-at-the-first-noncyclic-second-level.md)在 v_p(j)=4 的三、六指数分支强制额外加法类。要区分来自点的类和相对 Sha，并控制变化标记域中的额外有理点。

[此前逐条记录和开放项索引](open-before-global-selmer-classes-and-a-weighted-rank-bound-at-the-bad-s-20261211.md)。

[此前逐条记录和开放项索引](open-before-a-compulsory-split-prime-on-the-direct-support-from-the-cent-20261211.md)。

[此前逐条记录和开放项索引](open-before-the-exact-joint-translation-lattice-of-the-whole-ball-over-a-20261211.md)。

[此前逐条记录和开放项索引](open-before-uniform-complete-splitting-from-one-coefficient-prime-at-any-20261211.md)。

[此前逐条记录和开放项索引](open-before-uniform-positive-density-of-receivers-with-large-nondivisibl-20261211.md)。

[此前逐条记录和开放项索引](open-before-five-residue-classes-in-the-pell-sequence-for-the-aligned-in-20261211.md)。

[此前逐条记录和开放项索引](open-before-one-cubic-unit-line-and-a-linear-count-of-large-integral-inv-20261211.md)。

[此前逐条记录和开放项索引](open-before-the-exact-norm-ideal-of-the-receiving-formal-group-along-the-20261211.md)。

[此前逐条记录和开放项索引](open-before-sharp-relative-norms-and-every-invariant-selmer-height-in-th-20261211.md)。

[此前逐条记录和开放项索引](open-before-the-middle-character-with-all-denominator-corrections-includ-20261211.md)。

[此前逐条记录和开放项索引](open-before-a-polynomial-runge-bound-independent-of-the-sizes-of-the-det-20261211.md)。

[此前逐条记录和开放项索引](open-before-an-inert-cm-test-for-every-ordinary-product-reduction-of-the-20261212.md)。

[此前逐条记录和开放项索引](open-before-two-operators-on-the-class-group-of-a-single-real-division-p-20261212.md)。

[此前逐条记录和开放项索引](open-before-the-cubic-ring-conductor-and-quadratic-separation-of-success-20261212.md)。

[此前逐条记录和开放项索引](open-before-simultaneous-residual-sturm-at-all-cusps-of-common-local-typ-20261212.md)。

[此前逐条记录和开放项索引](open-before-the-dihedral-selmer-comparison-for-each-coupled-binary-sign--20261212.md)。

[此前逐条记录和开放项索引](open-before-an-unbounded-conductor-exclusion-from-the-norm-seven-pairing-20261212.md)。

[此前逐条记录和开放项索引](open-before-the-actual-three-adic-rank-of-the-rotation-and-partition-ine-20261212.md)。

[此前逐条记录和开放项索引](open-before-a-five-term-identity-and-the-period-of-the-paired-binary-sum-20261212.md)。

[此前逐条记录和开放项索引](open-before-from-short-ideal-columns-to-the-full-class-multiplication-ta-20261212.md)。

[此前逐条记录和开放项索引](open-before-thirteen-lifted-bitangents-force-the-pole-mass-to-split-in-b-20261212.md)。

[此前逐条记录和开放项索引](open-before-half-power-rank-at-every-actual-curve-and-matched-classes-of-20261212.md)。

[此前逐条记录和开放项索引](open-before-a-half-level-bound-at-every-supersingular-product-with-unequ-20261212.md)。

[此前逐条记录和开放项索引](open-before-a-growing-matching-on-completely-split-primes-beyond-height--20261212.md)。

[此前逐条记录和开放项索引](open-before-nearly-full-height-for-every-distinct-row-and-column-quotien-20261212.md)。

[此前逐条记录和开放项索引](open-before-removing-all-nonscalar-inertia-from-the-odd-gluing-matching-20261212.md)。

[此前逐条记录和开放项索引](open-before-the-one-edge-ordinary-products-and-two-variable-binary-forms-20261212.md)。

[此前逐条记录和开放项索引](open-before-successive-rotation-coincidences-force-unramified-cubic-rank-20261212.md)。

[此前逐条记录和开放项索引](open-before-linear-rank-over-original-torsion-without-any-rotation-coinc-20261212.md)。

[此前逐条记录和开放项索引](open-before-effective-orbit-product-bounds-at-moving-auxiliary-primes-20261212.md)。

[此前逐条记录和开放项索引](open-before-all-rational-torsion-on-the-original-normalizer-away-from-si-20261212.md)。

[此前逐条记录和开放项索引](open-before-every-odd-prime-power-principal-system-in-each-deep-primitiv-20261212.md)。

[此前逐条记录和开放项索引](open-before-the-rational-hecke-spectrum-at-a-true-tate-pole-20261212.md)。

[此前逐条记录和开放项索引](open-before-exact-inert-prime-traces-and-all-principal-dyadic-twist-rank-20261212.md)。

[此前逐条记录和开放项索引](open-before-rank-over-the-actual-sign-field-and-a-single-reciprocity-pro-20261212.md)。

[此前逐条记录和开放项索引](open-before-simultaneous-inert-kummer-detection-beyond-the-full-lower-to-20261212.md)。

[此前逐条记录和开放项索引](open-before-the-global-to-local-unit-quotient-is-free-on-the-entire-mixe-20261212.md)。

[此前逐条记录和开放项索引](open-before-first-cartan-exit-and-the-two-divided-classes-of-the-actual--20261212.md)。
