# Serre uniformity 工作日志

[此前记录及归档索引](log-archive-2026-12-11-before-a-laurent-coefficient-bound-for-inert-directions-independent.md)。

2026-12-11 11:31:03 UTC / Astra-serre-272e3495-20261206　R2119-a-laurent-coefficient-bound-for-inert-directions-independent-of-the-level
未分歧三次圆盘的计数可只依赖环域对数导数在 v₂u=1 处的最小系数赋值 h。给出绝对公式。h<2 时每支至多五个。斜率非单位且首个正 Laurent 系数为单位时三支合计至多五个，斜率赋值不超过一时合计至多两个。
仍须限制 h，或利用不同商的同时对数方向排除同一个原点。特征二下纯一次项给出四次幂，已单独计算其重数。
研究两处特殊纤维的 Frobenius 配对、斜率模二约束和实际 CM 方向。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 11:33:32 UTC / Astra-serre-272e3495-20261206　R2119-even-annulus-slopes-and-a-residual-dihedral-exception-at-the-distinguished-binary-marking
基本型分裂商的指定环域斜率若不被 2 整除，模二表示必从 Q(√−2) 的导子 p 射线特征诱导。p≡11,17 模 24 时斜率必偶。斜率为单位还强制范数三的剩余特征非平凡。
模二二面体同余是必要条件，仍需控制非单位斜率时的首个正 Laurent 系数和指定 CM 方向。
比较实际整单位和同一商的 CM 对数方向，继续检验不依赖斜率的原点限制。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 11:37:27 UTC / Astra-serre-272e3495-20261206　R2119-at-most-four-as-the-exponent-of-an-integral-binary-unit-at-large-height
复三次二分点域只有一个二进位时，除绝对有限多个整 J，原二挠单位只能是正基本单位的一、二、三或四次幂。给出所有非本原行的显式参数。二惰性时仅余一次或 J=−256b³ 的三次行。
大高度下的短列表使用 Siegel 定理，有限例外未有效算出。基本单位及三次域仍可变化，须排除列表中各行的实际非分裂正规化子标记。
继续比较三次行对应的固定三分点域，及整单位与实际 CM 点的二进方向。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 11:43:30 UTC / Astra-serre-272e3495-20261206　R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime
在 p 处二次扭后良好时，对每个 m≥1 的原 p^m 同源层和所有 r 深度 j≤N，同时检出至少两条长度 φ(p^m) 的野惯性块。所得实际点在联合射影域上给出秩至少 2φ(p^m)((r+1)r^(N−1)−1) 的 p 饱和格。
取迹至第一层仍保留最高导子。尚未控制高秩部分对原点的反向约束，且不能把不同 m 的模 p 饱和性直接相加。
继续分解其余驯性特征，检验能否在单一 m 层达到所有标记给出的秩上界。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 11:48:37 UTC / Astra-serre-272e3495-20261206　R2119-the-missing-differential-term-in-the-higher-tame-characters-of-the-exceptional-tower
在 p^m 同源层给出其余驯性分量产生满长度野惯性块的深度判据。最低次取差项消失时，显式一致化元的次项恰好补足，得到精确跃点 B_m−j。另处理 m≥2 的临界跃点和取迹核。
判据仍要从实际同源路径同时实现各指定单位深度。第一层的平凡驯性特征须另算。
通过带四元数标记的辅助 r 路径和超奇异变形参数检验各深度是否全都实现。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 11:53:29 UTC / Astra-serre-272e3495-20261206　R2119-exact-rank-and-saturation-for-all-exceptional-prime-vertices-at-a-fixed-distance
在 p 处二次扭后良好时，所有实际 p^m 同源顶点、全部 p 标记和 r^(l−1)≥p^10 的末边空间同时达到特征零秩上界。固定 m 的整个生成格 p 饱和，每个 W_l 重数恰为 (p+1)φ(p^m)。不同 m 的有理秩可相加。
这说明原点确能在增长的域上产生所有预期分量。末层零迹仍妨碍回到原始层。尚须处理 p 处真正加性约化及从这些格导出全局矛盾。
检验各层最高次差分能否在固定底域同时下降，结合此前射线类群限制研究层间的必然关系。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 11:57:38 UTC / Astra-serre-272e3495-20261206　R2119-a-positive-proportion-of-nonprimitive-dyadic-slopes-on-every-large-fundamental-eisenstein-factor
对 log p>3·10^12 的每个实际基本型分裂 Eisenstein 商，按局部次数加权的二进环域斜率截断赋值均值至少 10^−7。证明将所有二进位的第三 Hecke 系数同余，与实共轭界和指定 p 位的剩余值联合比较。
统一的正比例说明不能把每个商的所有方向都视作本原；还须在被迫出现的非单位位点比较原点、基本单位和 CM 方向。
进一步检验模二方向及首个正 Laurent 系数是否也能施加共同的 Hecke 同余。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 12:03:04 UTC / Astra-serre-272e3495-20261206　R2119-simultaneous-nonprimitive-slopes-for-the-full-frobenius-fixed-locus
对 log p>10^7 的实际基本型分裂 Eisenstein 商，所有被二进 Frobenius 固定的非分裂标记，在同一批系数二进位上的斜率均非单位。这批位点按次数加权至少占 0.006。第三 Hecke 系数平方在指定迹域上相对次数至少千时比例超过 0.10。
共同的非本原位点仍可能给出非零正 Laurent 首项。还须在这些位点上从原点取得不可兼容的限制。
检验原环域和固定二次域上导子二的 CM 标记之间的精确首项关系。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 12:05:24 UTC / Astra-serre-272e3495-20261206　R2119-a-fixed-quadratic-cm-logarithm-reads-the-first-regular-coefficient-on-the-binary-annulus
j=54000 的一对共轭 CM 标记在 Q(√3) 上给出反不变点。其对数除以 2√3 后模四恰为 m+2A，亦等于中心的一阶系数模四。固定二次点与每个非零二挠标准检测共享一个基本商，二次域上重数恰一。
固定实二次点与变化三次标准点位于不同 Galois 型。共同商本身尚不提供两个对数之间的比例，三组同时检测也仍未解决。
继续沿 CM 二次下降以及同一基本单位的三次行检验原点条件。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 12:10:42 UTC / Astra-serre-272e3495-20261206　R2119-the-nonzero-coarse-descent-branch-is-empty-on-the-pure-cubic-unit-line
整 B2 的 J=6912c³(1−c³) 线上，若 9 整除 p+1，则 k 必为零。显式计算源点减去三挠点后的二次 π 下降，并用接触处的局部立方条件同时消去有理三次特征的各分量。
这排除了该整参数线上的非零粗下降分支。没有排除零分支、浅层及其他单位参数行。
对零分支继续比较两个有理扭曲上实际点的三除障碍及接触处的额外限制。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 12:14:38 UTC / Astra-serre-272e3495-20261206　R2119-a-one-dimensional-rational-unit-test-on-the-pointed-auxiliary-curve
在 X₁(p) 与 X₀(r) 的归一化积上，菱形推前为 ω⁻² 的有理 p 挠为零。相应开曲线中只在分量群非零的 p 尖点有留数、且对 r 取迹为零的有理 μ_p 类恰一维。给出由坐标差乘积形成的显式生成元。
这确定了一个开曲线的上同调分量。还须把实际 p 塔每一层的循环差分放入同一分量，并控制特化后的独立性。
比较逐层循环下降类的尖点留数及其在超奇异形式群上的取值。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 12:17:23 UTC / Astra-serre-272e3495-20261206　R2119-one-and-the-same-pointed-modular-unit-for-every-cyclic-derivative
对每条初始 p 线和每个深度，所有延长顶点的末次平移差分求和给出完全相同的下降类。它是指定坐标差模单位的菱形投影乘一个与层数无关的标量，存在实际异常对时该标量非零。
跨层恒等式控制模 p 约化，不能把特征零的实际点直接等同。仍需分析其局部独立性与层间整格的亏损。
用同一模单位在形式群的展开，检验全部 p+1 条初始线在潜在良约化时的独立性。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 12:20:24 UTC / Astra-serre-272e3495-20261206　R2119-independent-rooted-derivatives-over-every-projective-level-without-a-good-twist-assumption
去掉 p 处二次扭后良好的条件。在所有实际异常对及 r^(l−1)≥p^10 的末边层上，p+1 个根的循环下降类在任意更高射影 p 分点域上仍同时局部独立。通过超奇异形式群的坐标差微分检验全部矩，并限制扩域时可丢失的惯性权。
这给出全部根的联合局部检测，尚未排除任意大的单个异常素数。不同层的导数相同，不能直接相加以断言整格饱和。
将根的局部独立性转为任意实际曲线的全顶点秩与固定层饱和，随后计算相邻层的实际交。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 12:22:01 UTC / Astra-serre-272e3495-20261206　R2119-maximal-fixed-distance-rank-for-arbitrary-exceptional-pairs-and-failure-of-joint-saturation
全部实际异常对在每个固定距离 m 上达到 (p+1)φ(p^m) 份末边空间的最大秩，并在任意更高联合域仍 p 饱和。相邻距离合起来必不饱和，饱和商被 p 杀死，维数至少为 (p+1)p^(m−1) 乘末边总秩。给出了逐顶点的关系。
有理秩相加与模 p 的交同时成立。仍缺把这些跨层的实际可除关系送回原始有理点、排除任意大 p 的论证。
改变同源树根以计算更多标记的可除关系，并比较乘法投影上的剩余交。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 12:23:41 UTC / Astra-serre-272e3495-20261206　R2119-every-marking-difference-moves-to-the-next-sphere-modulo-p
把同源树的每条边反向，再用完全相同的下降公式，得到系数为行列式的 p−3 次幂的矩阵。每个顶点全部标记差均模 p 进入下一层的末次差分空间，故相邻层饱和商的维数下界额外乘 p−2。原始顶点的标记差也在内。
还差每个顶点至多一个方向来确定相邻层的全部交。仅有标记差被吸收，不能据此消去原点具有的乘法投影。
计算逐顶点乘法投影的全部关系，考察可除点能否新增有理点约束。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 12:32:23 UTC / Astra-serre-272e3495-20261206　R2119-exactly-one-relation-on-each-higher-sphere-of-multiplicative-projections
在全部实际异常对上，固定距离一的乘法投影独立。距离 m≥2 时唯一关系为全体顶点求和等于零，且原点投影独立于该层。第一同余核一维时，多余关系被精确深度 p²−1 排除，并得到有非零 p 赋值的下降类。
同一球面的乘法投影已确定。相邻层模 p 的交还差一条全和在全 Kummer 上是否属于下一层的检验。
在满射影分点覆盖上修正全和的加法分量，比较下降后的紧曲线类和非分裂剩余表示。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 12:32:49 UTC / Astra-serre-272e3495-20261206　R2119-correcting-the-sum-of-the-neighbors-on-the-full-kummer-module
在满射影三级覆盖上修正所有相邻点的和，下降到非分裂正规化子曲线，用紧曲线的非分裂剩余表示消去修正余项。相邻 m 与 m+1 层饱和商恰为初等 p 群，每份末边空间重数 (p+1)p^(m−1)(p−2)+1_{m≥2}。
这给出逐对相邻层的全部交，不能直接推出多层同时饱和商的指数。还需研究在除过一次 p 的实际点上的新障碍。
分析根顶点的实际范数以及更多层同时加入时的模 p 秩与初等因子。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 12:34:19 UTC / Astra-serre-272e3495-20261206　R2119-the-exact-reduction-rank-of-the-whole-ball-in-the-exceptional-isogeny-tree
同时取所有距离 0 到 M 的实际点。M≥2 时每份末边空间在特征零上重数为 (p+1)p^M−2，模 p 后恰为 (p+1)(φ(p^M)+p^(M−2))。删去原点不改该模 p 像。原始标记差格恰是前两层联合饱和格对首个野循环群的范数像模 p。
这里确定了全部层同时加入时有多少初等因子被 p 整除，尚未确定每个因子的指数，且范数像仍漏掉原点的乘法方向。
研究除过一次 p 的点是否还有可除关系，并把所得范数送回原始有理标记。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 12:36:22 UTC / Astra-serre-272e3495-20261206　R2119-the-multiplicative-projection-after-dividing-a-rooted-derivative-relation-by-p
将边反向所得的一阶关系在模曲线同态格中真正除以 p。用相容的 Teichmüller 提升，商点的乘法投影恰为两步向外单位的带权和。证明处理了改变分点提升时的进位项与算术下降。
这只确定除法点的乘法方向。余下的加法方向仍可阻碍再次除以 p 或向原点下降。
检验除法点剩余加法类在更高射影覆盖上的可下降性与相邻层的更高初等因子。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 12:38:07 UTC / Astra-serre-272e3495-20261206　R2119-a-two-step-bound-for-every-higher-elementary-divisor-of-the-actual-ball
同时饱和到距离 M 时，乘一次 p 把饱和商送入距离 M−2 的饱和商。指数至多 p^⌈M/2⌉，每个 p^j 层均有显式重数上界。证明利用第二球面被排除的额外乘法关系，也适用于首个同余核为循环群的情形。
尚需检验高次初等因子上界是否达到，以及共同除法点如何约束原始有理点。
考虑满分点曲线间的同态格及其 p 进完备化，检查所有高次除法能否在两步之后由原始标记重新生成。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 12:42:01 UTC / Astra-serre-272e3495-20261206　R2119-a-length-three-bound-for-the-integral-lattice-of-all-marking-maps
在满射影 p 塔取所有标记同态的有理张成及其整饱和。用 r 处环面特征与全局 Galois 共轭，证明同态格范数与定四元数函数的一致范数在全部层等价。由 Pan 局部全局相容和 Colmez、Dospinescu、Paškūnas 的剩余长度定理，饱和格模 p 的光滑表示长度至多三。
长度上界还需要与未除标记的三个具体成分逐一比较。它本身没有给出所有有限球的高次因子，也没有排除有理原点。
用边界上的局部常值函数识别三个成分并精确限制固定同余群下的除法点。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 12:44:12 UTC / Astra-serre-272e3495-20261206　R2119-all-elementary-divisors-of-the-simultaneous-actual-marking-lattice
含原点的实际同源树整球饱和商 D_i 满足 pD_i=D_{i−2}。给出每一个初等因子的精确重数，指数恰为 p^⌈i/2⌉。在普遍同态格先识别边界函数、常数及加法类三个成分，再证明向实际点特化仍饱和。
整数因子在变化域中已全部算出，仍须让它们约束原始有理标记。任意高 p 除关系本身没有给出异常素数上界。
比较同余群固定向量和固定域的真正局部 Kummer 像，寻找原点强制提升的额外条件。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 12:45:59 UTC / Astra-serre-272e3495-20261206　R2119-the-adjoint-weil-chatelet-obstruction-to-descending-the-first-derivatives
第一层 p+1 个实际差分中，在原射影域能由任意有理点提升的方向恰好是原始标记差的 p−2 维空间。剩余三维为无迹伴随表示，给出到二级射影域消失的 Weil–Châtelet 类，并在 p 处全部可检出。
该三维障碍排除了相应的原域提升，但原始标记本身的乘法方向仍存在，须用更多原点专有结构约束它。
比较更深层不变量的实际 Kummer 条件，并从二进系数素位的共同迹损失导出全局算术障碍。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 12:49:05 UTC / Astra-serre-272e3495-20261206　R2119-exponentially-many-classes-killed-by-two-on-a-fundamental-eisenstein-factor-and-two-twists
对 p≡2 mod3、二处分裂且含指定 Eisenstein 同余的基本型商，取整系数环作用的同源模型。该模型及 −1、−2 两个扭曲的 Sha[2] 维数均至少为系数次数的 0.0015 倍（log p>10^7），p 分裂于 Q(√−2) 时直接有四分之一的下界。无需假设整个 Sha 有限。
指数下界适用于整系数环模型，不能默认原商二挠群在同源下不变。尚无能与之矛盾的上界或原点排除。
比较到原始商的二主部同源比，并检验二处相反 Steinberg 符号同余强迫的额外类。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 12:51:42 UTC / Astra-serre-272e3495-20261206　R2119-the-two-primary-lower-bound-passes-to-the-original-isogeny-class
在同一基本型 Eisenstein 有理同源类内，二主 Sha 的大小下界适用于每个原始商。整化同源的局部比为 2^(3a+c−4m) 且指数非负。因而 log p>10^7 时原商的二主 Sha 大小至少 2^(0.00075φ(p+1))，允许群本身无穷。
在任意同源模型上所得下界只针对二主部总大小。尚未得到与之相斥的上界，原始有理点也未被排除。
比较二进相反符号和 CM 分歧点在整格上的作用，继续限制可能实现这些类的原商。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 12:56:42 UTC / Astra-serre-272e3495-20261206　R2119-opposite-steinberg-signs-and-the-ramification-module-at-two
在固定基本型和二进剩余系统内，二处分裂新形式数减非分裂数恰为零或一。仅 Q(√−2) 诱导系统多一个，且任意多个好 Hecke 算子的联合特征多项式模 2 只差指定的 CM 一次因子。由此得到全部反号同余深度之和的下界。
反号同余深度的和不能直接当成单个同余的深度。尚未由这个整格比较排除原始有理点。
把反号同余的一阶差构造成二进局部可解类，处理二次型在模 2 上完全不变的分支。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 12:58:30 UTC / Astra-serre-272e3495-20261206　R2119-a-second-lift-forces-dyadic-classes-even-at-full-induction-depth
当基本型商在模 2 上已完整诱导时，任何另一相同剩余系统、相同 p 型的提升都给出非零 Sha[2]，同号也可以。对原整系数模型及两个负扭曲，若同余深度为 t≤1，则每个相应素位的维数至少为剩余次数乘 ⌈et/2⌉。没有此类只可能在单一分裂提升且局部系数域等于型域时。
完整诱导且只有一个提升时没有可比较的一阶差。这个分支能否共存于许多二进位仍需分析。
研究分歧点差在实际商上的投影与同一剩余系统内的重数，进一步约束二进环域斜率。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 13:01:25 UTC / Astra-serre-272e3495-20261206　R2119-multiplicity-one-at-the-dyadic-ramified-cm-system-with-binary-level
在 Q(√−2) 诱导的基本型二进系统上，非分裂正规化子加二级的雅可比簇 Tate 格在好 Hecke 代数上自由秩二。排除旧部后用满射影层的图留数及两种有限环面的不变量比较，约化到一个尖点的首个系数。负号商的每条 p 惯性线因而在对应整代数上自由秩一。
乘一性只给出整格的结构，还需要控制实际曲线映射在各个系数位上留下多少分歧点差。
利用一元生成和模 2 分歧点空间的秩，比较同一剩余系统所有嵌入上的斜率。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 13:03:15 UTC / Astra-serre-272e3495-20261206　R2119-a-total-slope-bound-for-all-embeddings-over-a-fixed-fundamental-type
固定基本型的一个二进嵌入，对全部分裂 Eisenstein 新形式及其上方嵌入同时求和。各嵌入取所有 Frobenius 固定标记的最小斜率赋值 b 截至一，则 Σ(1−b)≤1。故每个轨道的平均 b 至少为 1−1/[F:E]。任一单位斜率迫使恰一个分裂提升且没有反号提升。
若系数域就是型域，平均不等式本身允许单位斜率。即使大量斜率整除，也需把正则系数和全局方向结合起来排除有理点。
用完整诱导处的 Galois 矩阵在更高二进精度读取实际 Tate 周期，另查整 B2 分支的定向支撑。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 13:04:51 UTC / Astra-serre-272e3495-20261206　R2119-twice-the-induction-precision-for-split-traces-and-the-dyadic-tate-period
在 Q(√−2) 诱导深度为 s 的二处分裂基本型商上，Tate 周期的 log₂(q)/(4ord₂(q)) 与 2 同余至深度 2s。每个好素数 ℓ≡1 mod8 的迹也确定至 2s，符号由固定二次剩余符号给出。只用 2p² 层的局部型，无需 Eisenstein 同余。
这些周期和迹条件来自提升本身，尚须与实际点的环域对数同时比较。另需在整与非整分支控制可变支撑。
核对整 B2 分支能否把稀疏探针素数的迹匹配集中到一个定向三次支撑上。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 13:06:42 UTC / Astra-serre-272e3495-20261206　R2119-a-strict-half-power-probe-at-seven-modulo-twelve-for-any-rational-cubic-radical
任意非立方有理数的三次分歧支撑为 R（略去 2、3）。证明存在 q≡7 mod12，q∤6R，使该数在 q 处不是立方，且 q≪(20+R)^(1/2−c)，c>0 绝对有效。用六阶扭曲的非负有理系数，在指定剩余类中保留严格指数。
还要证明这个探测素数必在实际同余的 Hasse 界之外，尤其要处理 q 整除 j 但不在所选支撑的情形。
把两条二挠根式以判别式指定的符号相乘，比较四挠 Frobenius 与在 j=0 处约化的两条曲线。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 13:08:50 UTC / Astra-serre-272e3495-20261206　R2119-separate-lower-bounds-for-the-two-oriented-cubic-supports-of-one-actual-eisenstein-comparison
把同一实际 Eisenstein 比较的正三次支撑分成 R₊、R₋，令 T 为分母参数的无平方因子部分。T=1 时指定一边若根式非立方则单边 R≫P^(4+c)。T>1 时每个非立方分支均有 RᵢT≫P^(4−ε)，两条二挠模不同时合得 R₊R₋T²≫P^(8−ε)。包含相互抵消的接触素数和任意极点深度。
支撑随原曲线变化，这些下界仍允许很大的接触素数。T=1 且指定根式恰为立方时，需要再到高阶二挠寻找差异。
比较反向支撑的四挠条件和实际同源树在好约化处所有高层的局部下降。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 13:11:23 UTC / Astra-serre-272e3495-20261206　R2119-exact-local-multiplicative-descent-at-every-good-exceptional-level
对 p 处二次扭后良好的实际异常对，所有距离的乘法投影下降到第 m 射影域后，恰好是前 m−1 层饱和格的投影满足 p 处全部局部条件。每份末边空间的重数精确等于 2p^(m−1)−1，且每对驯惯性权都有精确长度。
这是乘法商的局部判别。要计算实际点下降的全部障碍，仍要结合加法核并处理在射影塔中不再循环的坏约化层。
核实加法核的逐层截断及其向高 Hasse 赋值的坏约化分支转移。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 13:12:12 UTC / Astra-serre-272e3495-20261206　R2119-the-positive-two-twist-at-large-induction-depth
二进诱导深度 s>1/2 时，+2 扭曲有一个在二处周期商上非零的 Selmer 类，局部投影长度至少 ⌈e(s−1/2)⌉。s=1 时模极大理想投影即平方类 2 的非零倍。无需反号伙伴或 Eisenstein 同余。
正扭曲的有理秩可能为正，故这里不能由 Selmer 非零直接断言 Sha 非零。还须把这种局部投影与实际曲线上的点作比较。
将此类和固定三次同源纤维上的二次域点配对，读取斜率之外的 Laurent 系数。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 13:12:48 UTC / Astra-serre-272e3495-20261206　R2119-five-coefficients-on-the-binary-annulus-from-a-global-dyadic-pairing
在完全诱导且 a₃ 为二进单位处，将 +2 扭曲的局部非零类与固定的 +3 扭曲 CM 点配对。由全局互反得到环域对数微分的五项约束，c₁=c₂=c₄=A，c₃=A+m，(c₅+A)²=m²(h²+h) 模 2。无需斜率是单位。
五项约束仍含 Galois 对角变化参数和首个正则系数。对实际点还需比较各个局部方向与全局点所在的直线。
核对负八判别式 CM 点对首个正则系数的影响，并把定向支撑用于整 B2 纯三次族。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 13:13:44 UTC / Astra-serre-272e3495-20261206　R2119-the-forced-ternary-orientation-on-the-odd-pure-cubic-unit-line
整 B2 且 3∥p+1 时，在 J=6912c³(1−c³)、c 为奇整数的分支证明 k=−m、p∤c、c_m=0 并确定另一投影。反向支撑 L 在三处为立方，L 的每个素因子都使 2 成为局部立方。若 L≠1，其根基至少为常数倍 p^(4+δ)。
L=1 时严格单边支撑估计不适用，L 大时仍需控制全部接触素因子。投影消失不能推出实际点为零。
检查高阶有序除法的局部类，同时把好约化层的乘法判别和加法判别合并。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 13:14:40 UTC / Astra-serre-272e3495-20261206　R2119-full-local-descent-and-transfer-in-deep-cm-residue-discs
好约化及相应深 CM 邻域的第 m 层，两项局部条件都已确定。全部不变标记类中，恰为前 m−1 层的饱和格能在 p 处全部提升为局部点。仅加法导数就给出每份末边空间 2p^(m−1)+1 个一级扩张后消失的 Weil–Châtelet 方向，均在 p 处检出。
深邻域只给出充分条件。若坏约化时第二级射影扩张已经有三维野惯性，循环跳跃的证明不能直接使用。
分别计算三维野惯性下第二层乘法和加法的实际截断，并与原有上界比较。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 13:15:49 UTC / Astra-serre-272e3495-20261206　R2119-the-first-and-fifth-binary-coefficients-from-the-trace-at-three
对 Q(√−2) 诱导深度 s>0，用两个判别式 −8 的 CM 点确定首项关系 g(A+m)≡m(1+Δ₃) 至深度 s。若 g 是单位且 s>1/2，又有 c₅²≡m²(1+Δ₃/g) 至深度 2s−1，消去之前的对角变化参数。s<1 时这后一范围的 c₅ 约化为零。
读出模小幂的系数还不足以确定实际点的全局直线。非循环坏约化也尚有额外局部方向需要核查。
计算三维野惯性第二层的乘法检验，并检查其与全局下降是否兼容。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 13:16:53 UTC / Astra-serre-272e3495-20261206　R2119-the-multiplicative-first-differences-in-the-noncyclic-bad-second-field
坏约化且第二步局部野惯性非循环时，取其不变轴的生成元 τ。第二球面 (τ−1)^(p−2) 的各初始线组合满足乘法局部条件恰当一个二次剩余域矩为零。加上第一球面已有重数 2p，严格超过好约化同层全部乘法有限空间的 2p−1。
这多出的一维只在乘法商通过检验，还不知道其完整提升的局部和全局性质。加法核也可能因平面的跳跃位置而改变。
计算同层每个加法方向的局部判别，另用已登记的共同反向接触定理处理奇参数单位线 L=1 的分支。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 13:17:37 UTC / Astra-serre-272e3495-20261206　R2119-exact-additive-descent-in-the-noncyclic-bad-second-field
坏约化且局部野惯性第二层为三维时，给出加法导数所有方向的充要矩条件。若二维平面的上跳为 j，则局部有限重数为 p(p−1)−1+max(0,2j−p)。超过好约化基准的维数由这个实际跳跃唯一确定。
逐个局部核通过尚不保证原商的全局提升。还需确定实际曲线能实现哪些跳跃，并检查多出的方向是否通过其他素数。
核查原曲线在奇参数单位线的反向支撑是否能为空，同时比较第二层野惯性的跳跃与良好模型的 Hasse 赋值。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 13:19:47 UTC / Astra-serre-272e3495-20261206　R2119-the-dyadically-selected-endpoint-and-an-unconditional-opposite-support-bound-on-the-odd-pure-cubic-line
同一实际 Eisenstein 比较无需二挠同构，已由二进三同源及良好模型确定 σ=−εχ₋₄(N)。整 j 在所选端点六外赋值均为三倍时，结合已知共同接触，反向支撑至少为常数倍 p^(4+δ)。适用于全部奇参数 J=6912c³(1−c³)，故此前 L=1 对充分大 p 已排除。
所选端点也可能有大支撑，且奇参数反向接触虽已下界化，仍无统一上界。旧共同接触定理的充分大门槛也一并继承。
比较其余端点的局部相容性，查三维野惯性中的额外局部类能否通过全部其他素数。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 13:37:16 UTC / Astra-serre-272e3495-20261206　R2119-a-strict-half-power-simultaneous-prime-for-arbitrary-coprime-cubic-and-quadratic-conductors
设非平凡有理三次根特征与范数拉回的非平凡二次特征在 Eisenstein 域的互素有理导子为 R、T。存在绝对 c>0 及分裂素数 q≪(20+RT)^(1/2−c) 使两个特征同时非平凡。无导子相对大小限制，二次导子次幂增长的边界由积分方程的首零点排除。
紧性证明没有给出节省指数的有效数值。只有一个特征非平凡时不能要求同时检测。
将严格指数传递到原曲线和共同伴随曲线的两条三次支撑及所有二幂深度。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 13:37:21 UTC / Astra-serre-272e3495-20261206　R2119-strict-simultaneous-support-bounds-on-both-orientations-and-every-first-escaping-dyadic-layer
非平方分母时两条非立方有向支撑各满足 R_r T≫P^(4+δ)，二挠不同则 R_* T²≫P^(8+2δ)。二挠共同且为 S₃ 时，给定同一 2^b 标记并在该深度首次出现极点，R_* T_b≫(2^bP)^(4+δ)，节省对 b 统一。分别匹配但伴随曲线不同的总积也得到严格节省。
该支撑可以随曲线增长。平方分母且二挠相同时，若没有可检测的首次深度和符号，仍须另用原点条件。
把严格估计和实际端点条件结合，并处理没有共同伴随曲线的原始层。

2026-12-11 13:37:25 UTC / Astra-serre-272e3495-20261206　R2119-the-exact-transverse-ramification-jump-at-the-first-noncyclic-second-level
令 n=p+1。坏约化无好扭时，设 h 为 v_p(j)/3 或 v_p(j−1728)/2。第二层惯性在驯基变换后非循环当且仅当 1<h<2，此时横平面的上跳恰为 n−1−(h−1)n。故额外加法有限类仅在 v_p(j)=4 的三、六指数情形出现，每份多 n/3−1 维。
有确切局部例子，仍须处理全局异常对上这些类能否来自点。
比较全部有限处，在第二层上分离实际标记之外的秩和相对 Sha。

2026-12-11 13:37:29 UTC / Astra-serre-272e3495-20261206　R2119-global-selmer-classes-and-a-weighted-rank-bound-at-the-bad-second-level
坏约化指数三或六且 v_p(j)=4 时，对相对密度至少 1−1/p 的许可辅助素数，第二层额外的 n/3−1 个加法方向全为全局 Selmer 类。按末边总维数加权，它们给出第一层实际标记之外的非平凡秩除以 p−1 加第三层消失的 Sha[p] 维数下界。
额外 Mordell–Weil 点能解释部分方向，饱和本身没有排除该可能。
用横平面限制来提高外来秩的代价，再检查遗漏的辅助 Frobenius。

2026-12-11 13:37:43 UTC / Astra-serre-272e3495-20261206　R2119-a-transverse-rank-alternative-from-the-second-field-selmer-classes
对 v_p(j)=4 的第二层全局加法类，向非分裂轴的互补平面限制后，外来有理点解释的核每种末边类型重数至多一。因此每种类型或者有至少 n/3−2 份相对 Sha[p]，或者有至少 n(p−1)/2 份平面非平凡的额外秩。
维数代价仍允许第二种情况。需控制实际变化域上该类秩，或另用非秩条件排除原点。
在辅助素数的连通和 étale 两支上直接计算分量，消去 Frobenius 数位假设。

2026-12-11 13:37:47 UTC / Astra-serre-272e3495-20261206　R2119-all-auxiliary-primes-and-depths-for-additive-differences-over-an-initial-line
对任意实际异常对、每个许可辅助素数、每层 m≥2，同一初始线上的加法末导数之差均在 p 外满足 Kummer 条件。普通辅助约化用连通与 étale 两支的分量，超奇异约化由尖点单位直接计算。第二层 Selmer 和横平面二择一的额外 Frobenius 假设全部消去。
剩下 p 处的局部条件及额外有理点能否解释真实全局类。该局部消去没有给出变化域的秩上界。
研究其他坏约化深度的局部核及实际标记外的横向表示，同时推进二进方向。

2026-12-11 13:37:51 UTC / Astra-serre-272e3495-20261206　R2119-two-real-quadratic-cm-twists-and-a-local-plane-test-on-the-untwisted-factor
在分裂基本商的指定半周期为零且三处特征值为二进单位时，用两个实二次域上的 CM 点构造原商的两个 Sha[2] 类。由周期平方类和第五个环域系数给出局部行列式 D，D 是单位时取满二处环面 Kummer 空间，并给出一般非零时的长度下界。
D 可能为零，所获局部类也不直接限制原点与变量三次域 CM 除子的比例。
对深全分歧三次域先作固定方向的精确计数，检查能否排除原点与 CM 点同向。

2026-12-11 13:37:55 UTC / Astra-serre-272e3495-20261206　R2119-at-most-two-parameters-per-direction-at-any-frobenius-fixed-marking-on-the-deep-cubic-shells
若 k=v₂(J)>12 且 3 整除 k，对于任意 Frobenius 固定标记，只要细环域的斜率 M、首项 A 至少一个不在 2R 中，给定二进方向至多对应两个 J。若 v(A)<v(M) 或等深且比值剩余非一，至多一个。v(A)<1 时还强迫方向斜率 d 满足 v(d−2)≥2−v(A)。
这个计数按指定标记和方向进行。三次域变化时方向可能变化，若两个系数均在 2R 内也需更多精度。
用第二个判别式负八的标记比较共同斜率，并将固定方向的检验与整二挠点联系。

2026-12-11 13:38:48 UTC / Astra-serre-272e3495-20261206　R2119-a-common-slope-for-the-ramification-orbit-and-the-second-quadratic-cm-lift
p 在 Q(√−2) 惰性时，Frobenius 自身给出的非分裂标记有粗环域 U，二进对合为 U↦4/U。其斜率 h 乘以相应射线特征之和，模 2 给出所有 Frobenius 固定标记的细斜率。第二个实二次 CM 点同时约束周期和首项 A∞，在例外剩余系统有 A∞≡h。
共同乘子本身可能很深。还须以另一条二次点或更高 Laurent 系数约束原点的方向。
计算该粗环域在全分歧三次支上的两个实际对数坐标，并检验它们与固定方向的交。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 13:38:53 UTC / Astra-serre-272e3495-20261206　R2119-at-most-four-parameters-per-direction-at-the-frobenius-marking-in-a-totally-ramified-cubic-disc
在 Frobenius 自身的粗标记处，只要 h/2、A∞ 至少一个赋值小于一，每个固定方向在全分歧三次圆盘中至多有四个参数。若二者之和赋值等于较小值，至多两个。这包含例外诱导剩余系统上 h 不被四整除的全部情形。
共同斜率和首项可以同时很深。固定方向计数仍须与原点实际的三次域和对照除子结合。
比较同一实二次域上两个 CM 点的扭曲 Kummer 类及其射线特征。

2026-12-11 13:41:32 UTC / Astra-serre-272e3495-20261206　R2119-positive-reciprocal-mass-of-simultaneous-primes-in-a-strictly-shorter-interior-interval
对任意 H≥20+RT，允许三次与二次导子有公因子。对充分大 H，在 H^η 和 H^(1/2−η) 之间两个特征同时非平凡的分裂素数倒数和至少为绝对正数 η。删去乘积不超过 exp(H^η) 的任意额外支撑仍保留至少一半。证明用对数差的正性取代小素数处逐项相等。
这一结论允许删掉很多额外接触素数，但通常仍没有把原曲线全部坏支撑的乘积控制在所需范围内。
将有正倒数质量的检测用于不能自由删除坏点的实际表示，并研究共同斜率的二次点约束。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 13:44:59 UTC / Astra-serre-272e3495-20261206　R2119-the-entire-upper-ramification-filtration-above-every-noncyclic-second-projective-level
设第二射影层非循环且横向上跳为 j。每个 i≥2 的横平面和轴在驯基域上的上跳分别是 (i−2)n+j、(i−1)n。第三级在轴子域与横向子域各用一次单位过滤，排除中跳和小跳的另一个候选，以上各层由对数递推。三种坏约化深度全部适用。
整塔分歧已定，还须把这些跳跃代入各层实际末导数，求出全部局部有限核及其向全局点的提升。
计算单链嵌入全域后的权重和整塔末层行和，研究是否强迫新的外来表示。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 13:47:06 UTC / Astra-serre-272e3495-20261206　R2119-a-positive-density-family-of-real-quadratic-twists-from-one-binary-slope
若共同斜率 h 不在 2R 中，每个 ℓ≡3 mod8 且 aℓ 是二进单位的好素数都给出 +2ℓ 扭曲上的显式无限阶点。素数密度为 (1−1/N)/4，N 为 p+1 的奇部。h 是单位时点在系数位本原，p 不除对应实二次域类数时该扭曲秩恰一。
构造用指定基本商的共同斜率。还须处理该斜率很深的情形，并比较实际原点与变化三次域上的点。
以这些实二次扭曲的局部周期投影作对偶检验，去除第五项计算对三处特征值的限制。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 13:49:37 UTC / Astra-serre-272e3495-20261206　R2119-the-fifth-binary-coefficient-when-the-trace-at-three-may-be-a-nonunit
共同斜率 h 为二进单位时，无需三处特征值是单位即得 c₅²=mA+h² mod2。若三处射线特征和不是单位，则原斜率 m 不是单位，而首项 A 和第五项 c₅ 均为单位、剩余相同。证明改用实二次素数扭曲族和全局互反。
h 本身仍可能很深，也需要在同一商上约束实际三次域的对照方向。
在整条二进 Hecke 分量上使用分歧点，检验不依赖单一基本商斜率的真实秩下界。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 13:51:05 UTC / Astra-serre-272e3495-20261206　R2119-unconditional-rank-on-the-split-binary-quotient-for-real-twists-by-squarefree-products
当 p≡2 mod3 且在 Q(√−2) 惰性时，整个二进分裂新商在正密度的 +2ℓ 扭曲及相应任意多素因子 +2L 扭曲上有显式点，有理秩至少 φ(p+1)/2。直接用分歧轨道证明整余切对偶格中模 2 不消失，无单一形式的斜率或 Eisenstein 同余假设。
检测到的基本型可能随 L 变化，且仍须证明与原曲线二挠类在同一特征零因子上相遇。
用 CM 轨道的环类特征和检验实际非零投影的解析秩和 Sha，并比较全局类的共同支撑。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 13:54:58 UTC / Astra-serre-272e3495-20261206　R2119-a-shared-fundamental-eisenstein-factor-for-the-original-binary-detection-and-every-real-quadratic-unit
对任意仅一个二进位、p 不分歧的实二次域 F，用固定 Q(√−3) 的范数拉回构造实际 CM 除子，模单位值为基本单位的 ±8ew_ch_F 次方（相差符号，p 不除 ew_c）。若 p 不除类数，它和任一非零原二挠标准检测有共同基本 Eisenstein 商，在 F 上秩恰一。若 2 在 p 非 Wieferich，该商对所有 F 与原曲线相同。
一般仍只有两两共同支撑。实二次反不变点与原三次域的标准点由不同表示承载，秩一不直接给出两点比例。
考查相应的实二次扭曲解析秩，并寻找在同一分量上约束实际原点的局部比较。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 13:56:30 UTC / Astra-serre-272e3495-20261206　R2119-the-high-additive-selmer-test-and-restriction-from-one-level-lower
非循环第二层以上，任意 m≥3 的局部有限加法类都属于 ΔB_m，Δ=τ^(p^(m−2))−1。模 Δ² 后按初始线求和再乘相应轴平移量，这些行和必须全部相同。故这些类在所有素数处均满足全局 Selmer 条件，其 Weil–Châtelet 像来自前一层的限制。
低层的来源未必在低层满足局部条件。行和恒定给出必要条件，深差分部分的充分性和完整维数尚未确定。
用形式群一阶比较继续计算 ΔB_m 的高权部分，并检查实二次 CM 点的精确解析投影。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 14:03:07 UTC / Astra-serre-272e3495-20261206　R2119-exact-analytic-and-arithmetic-ranks-on-both-sides-of-a-binary-genus-character
实际属特征 CM 轨道的实投影在基本分裂商上非挠、两扭曲域在 p 不分歧且至少一者在二处惰性时，每个系数嵌入的实扭曲中心有单零，虚扭曲中心值非零。对应算术秩为一和零，两侧完整 Sha 有限。涵盖共同 Eisenstein 商和无类数假设的二进无平方因子积构造。
平方特征给出的实扭曲点与原曲线标准分量属于不同的表示。两者各自的秩和有限性仍允许原点。
推广实际轨道的模单位计算到变化的虚二次域，检查哪些中心非零结论可以同时固定新形式。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 14:03:51 UTC / Astra-serre-272e3495-20261206　R2119-a-fixed-sextic-unit-and-cancellation-of-the-cm-contribution-on-the-odd-pure-cubic-unit-line
整 B2 奇纯三次单位线且 3 恰除 p+1 时，在固定域 Q(ω,∛2) 以显式单位作三次互反。3 整除 c 时 p 和反向支撑 L 的剩余符号乘积必须为 ω²。c≡1 时用中心 CM 点自身作同一互反计算，精确消去 p 项，L 的乘积必须为一。
分裂反向素数的根仍有选择，互反乘积也可能为一。尚须把这些检验同正向支撑和实际原点联系起来。
继续检查三处未平移下降的有理三次特征能否强制正向支撑上新的独立条件。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 14:04:26 UTC / Astra-serre-272e3495-20261206　R2119-a-lower-level-meromorphic-differential-for-the-last-additive-difference
非循环第二层以上，对每个 m≥3，把最后差分模平方的局部有限性充要地化为前一层各父顶点 Hasse 形变参数上一条至多单极点的亚纯函数之和的微分权检验。用 Weil 配对导数归一与相对不同精确计算阈值，某个辅助输入确实有单极点。
归约给出全部输入的充要检验，实际核仍须按层计算。局部有限也不能直接推出存在全局有理点。
先求 m=3 最末一段的全部有限方向和第一临界商，再追踪较低次项的消去。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 14:07:09 UTC / Astra-serre-272e3495-20261206　R2119-paired-twists-for-arbitrary-real-and-imaginary-quadratic-fields-with-one-dyadic-place
任意实、虚二次域各有唯一二进位且 p 不分歧、不除两类数时，两扭曲分别有一阶和零阶中心值、相同算术秩及有限 Sha，可同任一原二挠非零检测共用一个基本商。两域在二处都分歧时改用向上的二同源，目标格的特征和恰消失。非 Wieferich 时同一商同时适用于全部这些域。
这些扭曲只覆盖二处不分裂的二次域。原点的非平凡标准表示仍须另行比较。
在二处分裂的虚二次域改用未加权的水平轨道，利用二进赋值检验原形式本身的中心值。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 14:09:42 UTC / Astra-serre-272e3495-20261206　R2119-the-untwisted-central-value-and-all-split-imaginary-twists-from-horizontal-binary-traces
虚二次域 K 在二处分裂、p 不分歧时，水平 CM 轨道之差的二进除子恰为 ±12eh_K 倍两素理想之差。检测非零等价于 p 不除倒置二的类数，允许 p 整除普通类数。故任一非零原标准检测均有共同基本商，其未扭中心值非零、虚扭曲为单零，两侧完整 Sha 有限。K 可固定为 Q(√−7)。
对每一原点存在有理秩零且中心非零的共同商，尚未排除同一商上三次标准分量的实际非挠点。
论证能否同时固定所有 Eisenstein 分量，或把原点的标准投影同这些轨道的局部限制直接比较。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 14:30:30 UTC / Astra-serre-272e3495-20261206　R2119-a-single-totally-ramified-fundamental-eisenstein-orbit-even-at-wieferich-auxiliary-levels
对 r 不等于 0、±1 模 p 的基本分裂 Eisenstein 系统，只要非空，完备好 Hecke 迹环是全分歧离散赋值环，可约理想正是极大理想。二挠层对每个 p>67 无条件只有一个有理轨道和其上一个系数位。证明以同源格实现两种非对角剩余扩张，闭包判别式排除 p 赋值和常值自扩张，再用 VF 排除循环 p² 商。
全分歧次数可能大于一。唯一轨道不等于唯一嵌入，且标准正秩仍需排除。
由离散赋值环确定实际整格、统计分歧次数，把此前依赖非 Wieferich 的同商结论改成无条件的统一量词。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 14:32:25 UTC / Astra-serre-272e3495-20261206　R2119-the-two-integral-lattices-the-ramification-criterion-and-one-binary-factor-for-all-detections
基本 Eisenstein 系统恰有两个稳定格位似类，实际二挠格在常值子线方向，另一个方向为 [r]。系数位分歧当且仅当 r 在 p 为 Wieferich。每个 p>67 均有同一个基本商同时承载全部原二挠和相应 CM 非零检测。未扭中心非零，对 p 不分歧且局部化类数与 p 互素的全部虚二次域，扭曲中心阶数等于二处分裂指标，完整 Sha 有限。
分歧时 D 在模 π 的商中的像为零，配对仍降到该商。变化三次域标准分量的实际重数和整格指数仍须控制。
用模 π 的实际 Kummer 序列处理变化类群的注入和同一秩一格上原始单位的比例。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 14:35:21 UTC / Astra-serre-272e3495-20261206　R2119-a-primitive-original-generator-the-residual-cm-ratio-and-finite-sha-over-the-ramified-coefficient-ring
复三次域仅一个二进位且 p 不分歧时，若实际原单位检测非零且同商有非挠标准 CM 点，则原点生成整个局部化标准格，每条 CM 迹相对原点的比例模 π 正是单位指数比。普通类群的加法特征嵌入有限标准 Sha 的 π 核。p 除类数时所有整 CM 迹必在 π 倍格，均无非 Wieferich 限制。
一阶单位比尚不能限定特征零的完整比例，且类数含 p 时允许所有 CM 迹被 π 整除。
在实际 Kummer 商上求更高的整除障碍，同时比较原点和 CM 轨道的二进方向。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 14:35:25 UTC / Astra-serre-272e3495-20261206　R2119-a-compulsory-split-prime-on-the-direct-support-from-the-central-character-of-the-other-third
整 B2 奇纯三次单位线、3 恰除 p+1 时，另一条实际三分之一点的 Kummer 特征仅能在正向分裂支撑分歧，二和 p 处为零。3 整除 c 时在三处的 Frobenius 值为 −a_p−m，若非零则正向分裂支撑上 3 的三次剩余向量不在 2 和 p 的张成内。
该必要条件允许较大的正向支撑且有特征值为零的例外，需要以反向支撑进一步约束同一特征。
用固定六次域中 p 的范数生成元求全部惰性反向素数的字符值，并检验联合线性条件。

2026-12-11 14:35:29 UTC / Astra-serre-272e3495-20261206　R2119-the-last-two-critical-powers-for-the-third-additive-sphere
非循环第二层上第三球的最后临界层完全确定。写 d=n−j，Δ=T^p，则 ΔT^(d−2) 全有限，前一商的充要条件是第 1 至 j+1 号矩为零。中、大横跳时全部有限维数恰为 n(p²−p−d+2)+1。小跳更早的项只允许窄的傅里叶频带。
小跳必须追踪临界商以下的项，单靠首个微分和主项矩不能决定所有低次幂。
用商积坐标与 CM 提升比较，计算小跳中不变导数的下一项及全部实际有限方向。

2026-12-11 14:35:32 UTC / Astra-serre-272e3495-20261206　R2119-exact-third-sphere-additive-descent-at-the-small-transverse-jump
第三球小横跳 j=n/3−1 时再有一层有限方向。取兼容的二层 Teichmüller 标记，模全有限的 ΔT^(d−2) 空间，只余 d−4 与 d−3 两行，维数分别 n/3−3 与 n/3。用不变导数的一次 Hasse 修正排除更低各行。
全部第三球局部维数已定，仍须辨认进入相对 Sha 的方向，并在任意高度控制同样的有限方向。
按 p 进位追踪末轴逐层下压时的精确不变导数，检查可否统一计算高层全部阈值。

2026-12-11 14:35:36 UTC / Astra-serre-272e3495-20261206　R2119-one-linear-system-on-the-direct-support-with-sextic-residues-for-all-inert-opposite-primes
整 B2 奇纯三次单位线在 3 恰除 p+1 时，固定 Q(∛2) 内取范数 p 的生成元，求出所有惰性反向素数及 p 为立方的分裂反向素数上另一条实际三分之一点的特征值。它们和全部正向素数的局部条件、二三及 p 的值必须由同一有限域线性系统实现。
p 非立方的分裂反向素数仍有根选择，需同先前固定单位的符号乘积配合。
用同一个有序三分点确定剩余的根，并研究这些方程的共同解。

2026-12-11 14:35:40 UTC / Astra-serre-272e3495-20261206　R2119-transcendence-of-the-two-cubic-logarithm-directions-at-every-coefficient-embedding
分裂 Steinberg 新形式商任意一组在系数域上线性无关的代数点，在每个有限位同一系数嵌入上的对数值均在代数数上线性无关。任一非挠三次标准点仅有一个二进位时，两坐标之比在每个嵌入超越。允许 p 在三次域分歧和内扭。
方向超越不能排除两条超越方向相等，也不排除整格约化后两坐标全零。
将分歧和惰性三次情形的实际 CM 对数首项分别写成有限计算，把每个嵌入的方向同原点比较。

2026-12-11 14:35:43 UTC / Astra-serre-272e3495-20261206　R2119-independent-full-congruence-images-on-every-finite-list-of-fundamental-levels
固定 p，任意有限多个不同的基本分裂辅助层同时看，在共同模 π 表示和圆分行列式之外，所有高阶矩阵完全独立。每个 r 处惯性在联合像中正规生成该层整个 SL₂ 第一同余核，每升一级 π 贡献 p³。即使系数位分歧亦然。
这些是固定辅助层上的联合 Galois 像，尚需同时控制原点的有理除点域和实际 Kummer 像。
把完全独立的同余核作用在同一原点的除点塔上，检查平移群能否也同时取满。

2026-12-11 14:35:48 UTC / Astra-serre-272e3495-20261206　R2119-full-joint-translations-for-the-actual-line-divisors-over-all-fundamental-coefficient-torsion
对任意有限多个满射辅助线层及不同类型的二挠原点和 CM 检测，加入各层全部系数挠点后，实际 Kummer 平移仍同时取满各自的二秩系数格。每层取 d_r 个独立值，模 π_r 的 a_r 次幂之联合相对次数为 p 的 2Σa_r d_r 次幂。
平移满像给出全部位数上的独立性，仍允许每个固定原点具有这些塔。需从实际约化施加反方向约束。
在同一有理素数上用原点的约化和 Frobenius 共轭关系限制这些看似自由的位移。

2026-12-11 14:36:24 UTC / Astra-serre-272e3495-20261206　R2119-the-last-coefficient-test-for-the-iterated-additive-descent
三种非循环横跳统一在第二层计算归一不变导数。Weil 特征给出 D^p=D₀^(p−1)D，正阶导数除以配对系数后按 p−1 周期化。商积坐标在三个跳跃都有足够精度，普通下降阶乘消失后的下一项由 Hasse 首项检出。
单枝系数的阶数和矩已确定，向任意高度递推仍须保留相邻两行间的消去和统一精度。
按最高 p 进位逐级移除轴差分，计算剩余的低层核和全部同时局部条件。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 14:36:55 UTC / Astra-serre-272e3495-20261206　R2119-exact-additive-descent-throughout-the-noncyclic-higher-tower
在第二层非循环的三种横跳上，求得任意 m≥3 的全部加法有限方向。逐个 p 进位去掉末轴差分，精确阈值及两个临界行的矩支撑由 m−2 模六决定。每个兄弟重数的有限维数为 n(pa−a−k−1)+|I|+|S|。同一公式在所有 p 上方同时成立，并保留前层 Weil–Châtelet 限制。
已得全部加法方向的局部核，仍需区分实际有理点与相对 Sha，还应处理乘法 Kummer 层的全高度。
在同一坐标比较乘法对数导数与加法递推，特别检查 p 次导数的额外项。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 14:39:21 UTC / Astra-serre-272e3495-20261206　R2119-two-laurent-residues-of-the-full-ramified-cubic-cm-orbit-and-the-shell-of-valuation-thirteen
全分歧复三次域的整个二挠 CM 比较方向模八，由各下降同源细圆环的第 1、5、7 个正 Laurent 系数和目标形变模八决定，允许 Frobenius 不固定的 p 标记。CM 首坐标和指定粗斜率均为单位时，同方向且 v₂J>12、3 不除 v₂J 的原点只能有 v₂J=13，至多一个参数并须 A/m 模二为零或一。
两个单位条件尚未对所有系数位成立，允许的单个候选也须进一步排除。
计算惰性三次域的普通 CM 轨道方向，再把普通和超奇测试放在同一模二微分上。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 14:40:02 UTC / Astra-serre-272e3495-20261206　R2119-the-inert-cubic-cm-direction-from-a-differential-in-characteristic-two
二惰性复三次域的 CM 方向模二恰为普通分支微分比值在带号 CM 约化和上的平方。模 2^n 的方向向量由同一微分前 (4n+7)p(p²−1)/24 个尖点系数决定。该公式无须假定原始性。
二惰性 v₂J=8 时原点方向取决于粗斜率和第一正系数，仍须证明它与实际 CM 和的行列式在某一位非零。
把全部系数嵌入和极点处的深度条件合用，寻找对于同一变化三次域和原始点有效的上界。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 14:41:20 UTC / Astra-serre-272e3495-20261206　R2119-simultaneous-reconstruction-and-the-total-exceptional-depth-at-every-true-pole-from-one-standard-binary-line
二挠标准重数一时，真极点处由同一参考点各嵌入对数比恢复 Tate 参数。用有限群角色投影的迹逐嵌入刻画首项分母，无任一嵌入可恢复的极点总质量至多 p(p−1)log(p(p+1)/(p−1))。
可恢复的素数仍须合计控制。每个局部方向能算出深度并不能限制可能出现的素数。
用 Eichler–Shimura 关系在各真极把相应比较点送入形式群，以代数点代替对数比值做乘积公式。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 14:42:32 UTC / Astra-serre-272e3495-20261206　R2119-a-product-bound-for-the-depth-of-all-true-poles-on-a-common-standard-line
标准重数一时，全体真极阶数的对数总和满足关于参考点的典范高度、支撑及分裂型的乘积上界。用 q+1−T_q 把乘法标签的参考点送入形式群，避免对超越对数比直接使用乘积公式。
此界仍付出每个支撑素数的平方乘参考高度，无法排除支撑本身无界。
寻找在全部极点同时消约化的短算子，并把其指数损失改写为同一对实际标记的剩余子模。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 14:43:05 UTC / Astra-serre-272e3495-20261206　R2119-exact-multiplicative-descent-throughout-the-noncyclic-tower
非循环第二层的任意 m≥2 上，给出全部局部有限的乘法投影及精确维数。末两行矩支撑由加法表平移两位计算。导数次数模 p−1 为一时需保留对数导数的 p 次幂项。
乘法投影在 p 有限还须检验提升到全剩余表示。相邻层加法与乘法维数之差可用于控制实际秩或相对 Sha。
将上一层的精确乘法上界与本层加法下降的精确维数比较，分离来自上一层真实点的类。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 14:43:24 UTC / Astra-serre-272e3495-20261206　R2119-a-linear-system-on-the-opposite-primes-with-one-variable-per-split-prime
奇纯三次单位线且 3 恰除 p+1 时，另一三分之一点的范数代表要求反向支撑上每个素数满足一行线性剩余方程，只有分裂素数各一个变根变量。同一组根还须满足六次单位互反和 p 处消去中心后的局部立方条件。
正反两个支撑的方程还须追踪来自同一实际标记和有理点的局部根，单独方程可解仍不足以推出存在性。
在分裂反向素数处也固定正向特征的无分歧值，消去两套方程之间独立变根的自由度。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 14:46:52 UTC / Astra-serre-272e3495-20261206　R2119-fundamental-torsion-and-all-actual-translations-after-adjoining-elliptic-division-towers-and-their-cohomology
同时加入全部原曲线和有理 CM 椭圆曲线的挠点、p 惯性指数整除十二的所有正规域的阿贝尔闭包及其椭圆 p 主上同调后，所有基本混合商仍有完整行列式一像。再加入这些混合线性塔，p^a 次根的核恰由各辅助素数的 p^(a−1) 次幂生成。全部非平凡型实际除点平移仍满。
原曲线的全部椭圆除点和辅助混合商的除点可同时独立，不能以同一原点为由强求两塔相含。
将精确交域用于实际极点的剩余阶数及局部惯性，区分全局可指定的 Frobenius 与必须出现在极点支撑中的元素。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 14:47:08 UTC / Astra-serre-272e3495-20261206　R2119-simultaneous-reduction-indices-and-one-algebraic-test-point-for-the-mass-on-any-set-of-true-poles
对任意真极子集和任一实际二挠新商，以标准平面饱和格上一个同时约化为零的短向量控制全部深度。上界不含支撑素数大小及三次域常数，也无须标准重数一。任意承载固定高度比例的子集须保留两方向饱和商的有界指数像。
常数仍依赖模曲线与新商，且暂不知同时约化核中一定有大量额外分母。
对每个系数素理想量化约化损失可承担的质量，再将不分裂和分裂的 Frobenius 限制分别求和。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 14:47:26 UTC / Astra-serre-272e3495-20261206　R2119-a-lower-level-multiplicative-subspace-and-the-external-rank-cost-at-every-higher-level
非循环第二层以上，每一层 m≥3 的新加法 Selmer 空间内典范嵌入低一层有限乘法投影。除去其像后，外部新秩除以 p−1 与相对 Sha 维数之和每个兄弟型复制至少为 (j+O(1))p^(m−2)，并给出精确整数下界。
逐层下界尚未区分相对 Sha 与有理新秩。满末层不变性也未控制每条中间塔。
检验分别限制到含轴二维子群后的秩代价及其随层数增长的累积效果。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 14:48:01 UTC / Astra-serre-272e3495-20261206　R2119-two-simultaneous-hecke-divisibilities-from-one-binary-saturation-ideal-on-the-true-poles
同一饱和分母理想逐素幂控制所有真极。未能整除 q+1−a_q 的损失有加权上界，非分裂无分歧二次对另须整除 q+1+a_q。给出有限数据上的显式估计和依赖参考点高度的饱和下界。
若参考高度很大或饱和指数很小，此项约束未迫使矛盾。分裂真极处两因子相同，须利用两标签的剩余独立性。
用任意子集同时约化为零的格，估计分裂极点上 Frobenius 必须接近恒等的总权重。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 14:49:21 UTC / Astra-serre-272e3495-20261206　R2119-coupling-both-supports-by-the-same-choices-of-cubic-roots
奇纯三次单位线的正反两套方程须用同一批立方根。反向分裂素数处 p 非立方时相应变量由正向特征唯一决定，正向惰性缺陷则强迫反向元素为局部立方。证明在中心辨别两种变参数带来的不同平移。
联合方程仍可能有解，尚须分析此线性系统在变化支撑上必须达到的秩与互反对称性。
以局部三次 Hilbert 配对确定反向矩阵的对称部分，研究核与实际支撑向量的关系。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 14:49:41 UTC / Astra-serre-272e3495-20261206　R2119-a-uniform-external-rank-cost-on-every-terminal-plane-containing-the-axis
对 m≥4 以及末层每一个包含非分裂轴的二维子群 P，给出共同的相对 Sha 商。在每一 P 上，除去旧标记后 P 非固定的新秩除以 p−1 加该商的维数至少为每个兄弟型复制 (j+O(1))p^(m−3)。
各平面上分别的秩不能直接相加，同一不可约分量可在许多平面上非平凡。
用末层字符与更高层正规子群的共轭轨道控制这些下界的同时实现。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 14:49:59 UTC / Astra-serre-272e3495-20261206　R2119-scalar-frobenius-or-many-distinct-residue-kernels-on-the-split-binary-poles
分裂二挠真极的两行约化核确定饱和分母理想的一个因子，Frobenius 在该因子上恒等。损失的加权平均对数由核分布熵和显式高度项控制。因此在固定商常数下要么逼近恒等，要么必须出现幂级多不同的射影方向。
参数随 p 改变时商常数与饱和范数未获统一控制，且许多不同方向仍可能共同出现。
比较所有核方向与同一原曲线的极点相位及尖点标签，限制同时出现的范围。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 14:51:38 UTC / Astra-serre-272e3495-20261206　R2119-nilpotent-and-semisimple-costs-for-an-external-mordell-weil-summand
非循环末层按每个兄弟型计，外部新秩的幂零部分必为 (p+1)(p−1)p^(m−2) 的倍数，半单部分必为 (p−1)p^(2m−4) 的倍数。相对 Sha 商不足且低于半单门槛时，全部新秩在纯横向平面均非平凡。
这些整除条件仍允许另一个完整幂零表示复制。须从实际标记格和局部有限性判断其是否可能。
研究幂零末层与标准标记的整格关系，并在同一除点域中精确计算全体标记的剩余平移。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 14:55:04 UTC / Astra-serre-272e3495-20261206　R2119-the-exact-joint-translation-lattice-of-the-whole-ball-over-all-original-torsion
在原曲线全部挠点与所有基本混合线性塔的合成域上，整球饱和标记的除点平移格精确为 T 的 B 份和另一稳定格 T′ 的 D−B 份。所有加法导数仍独立。任意有限批好辅助层可同时取，无须好扭或最大异常素数。
原始未饱和标记的各阶次数还需把乘法投影的核与全部初等因子放在同一个基下。
逐层计算原格可除 p^i 后得到的乘法坐标数，给出原始标记集合全部有限深度的精确次数。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 14:57:21 UTC / Astra-serre-272e3495-20261206　R2119-all-elementary-divisors-of-the-actual-undivided-translation-image
对原始未饱和整球标记，完整计算联合平移像的全部初等因子与任意 p^a 深度的精确次数。关键是可除 p^i 后仍缺失的乘法投影恰等于半径 M−2i 与前一球饱和商之差。
满平移像能排除额外的全局除点关系，仍须把这些约束转化为实际极点深度或各层相对 Sha 的矛盾。
检测实际点强迫的局部标量 Frobenius 条件在变化分母上所能承载的质量。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 14:58:02 UTC / Astra-serre-272e3495-20261206　R2119-small-division-points-and-the-total-pole-mass-with-trivial-poincare-pairing
用 Poincaré 线丛比较两个小除点，在排除高重根后合计同一理想上所有亏秩方向的极质量，去掉分裂二挠极点的熵项。对固定几何数据及大饱和范数，承载固定高度比例的分裂真极几乎全在近乎整个饱和理想上有恒等 Frobenius。
高度常数仍随 p 和商改变，几何对象固定时的大参数结论本身并不排除单个任大 p。
寻找独立于 p 的低层曲线及其同点小除点，或对相应辅助截面与极大理想给出显式的常数。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 14:58:16 UTC / Astra-serre-272e3495-20261206　R2119-an-alternating-opposite-matrix-and-a-stronger-lower-bound-at-the-isolated-nonreal-cubic-contact
固定六次域上的三次互反把反向剩余矩阵修正为交错型，实际支撑指数向量在核内。反向支撑中整除 c²+c+1 且 p 非局部立方的素数不能恰有一个。每个分裂反向素数在 p 为局部立方时必须表示为 x²+27p²y²。
交错核只排除孤立的非零项，两个以上的反向接触仍能互相抵消。
独立估计 c²+c+1 上非三倍赋值的支撑，并检验分裂正向为空及单个反向项的情形。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 14:58:33 UTC / Astra-serre-272e3495-20261206　R2119-a-dihedral-vanishing-theorem-for-the-full-selmer-lifting-obstruction
非循环第二层起，完整 Selmer 提升障碍的交替配对在整块有限乘法标记空间上恒零，含野分歧全部高度。每个未提升类须由标记外的乘法 Selmer 商对偶承载；又给出标记内提升障碍和相隔两层的秩与相对 Sha 下界。
标记内配对为零尚未消去标记外的对偶项。需要限制其表示型或判定满 Selmer 提升能否仍在标记中。
用实际全层野惯性表示及相邻层的限制与核心限制，检验额外对偶项和相对 Sha 的可能来源。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:02:15 UTC / Astra-serre-272e3495-20261206　R2119-simultaneous-full-cm-order-at-all-three-fibers-with-an-absolute-loss-for-arbitrary-original-twists
若原 Mordell 点在有理群可被 p^t 整除，则在 A、A−1728B、B 三纤维同时除去总质量 O(H/p^f+log p) 后，同一除点的六倍在约化上生成完整 CM p^t 挠群，q≡χ_{−3}(q) 模 p^t，且在 A 与 B 上实际 Cartan 符号也相同。f 为一或二，常数绝对。
结论不依赖同源商，仍需排除这些同号素数上的大深度并处理未整除的原点。
把此统一估计与三个纤维的共同剩余相位、实际 Cartan 特征及原始除点的低高度联用。
本次在本地部分克隆核对 README 并逐条推送。

三个纤维的惰性情形修正。非生成元在域上为零，第一步应取恒等自同态，第二步才乘 p，故损失为 H/p² 量级。

2026-12-11 15:05:37 UTC / Astra-serre-272e3495-20261206　R2119-a-quadratic-lower-bound-up-to-logarithms-on-the-split-part-of-the-odd-cubic-unit-line
在整数 c 的原纯三次单位线上，单独取 c²+c+1 中指数非三倍的非三素数，乘积至少为 p²/log³p 量级。证明由显式循环三次单位和格的旋转给出，对 p+1 的三进深度无限制。
需将这批分裂素数的立方剩余限制与原点高度作统一比较。仅有此下界仍容许一个很大的分裂素数。
继续分离直接和反向支撑在 2、3、p 的 Artin 值，检验能否强迫更多相异触点。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:05:55 UTC / Astra-serre-272e3495-20261206　R2119-all-short-additive-tests-of-the-two-binary-residue-rows
两行二挠标记在任意饱和因子上的配对给出加性特征。任意随点变化的大阶类，其配对在承载固定高度比例的极上几乎处处保留近全阶。包括剩余次数大于一时的单个加性方向。
误差常数依赖固定模曲线和商，尚未在变化 p 时统一。
检验三行及更高阶标记的各个交替测试能否排除非平凡的 Frobenius 置换。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:06:14 UTC / Astra-serre-272e3495-20261206　R2119-full-lifts-finite-away-from-the-exceptional-prime-at-all-sufficiently-high-depths
非循环第二层时，除去真极首个非零惯性层和辅助素数首个非零 Frobenius 层，乘法有限类在原层有同一完整提升满足 p 外所有局部条件，在后一层满足全部条件。例外层数对固定曲线与辅助素数有限。
仍要控制原层 p 处的完整局部条件，包括所有共轭位置的同时提升。
在末层群作用下比较完整提升的局部化与较低域的有限像，分离尚未来自标记的部分。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:06:32 UTC / Astra-serre-272e3495-20261206　R2119-a-large-common-division-of-the-ternary-augmentation-forces-complete-splitting-on-the-pole-mass
对任一 3p² 混合真新商，三条独立标记的交替配对同时检测惯性和 Frobenius。公共饱和范数充分大时除去任意小高度比例的极质量，原射影三分点域完全分裂，且商上近乎全部饱和理想的挠点也分裂。
饱和门槛依赖固定商，且实际曲线的这项饱和可能很小。
改用固定辅助模曲线以取得与原异常素数无关的几何常数，考察原标记的可除与不可除两支。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:06:52 UTC / Astra-serre-272e3495-20261206　R2119-local-norms-and-the-surviving-endpoint-obstruction-for-full-lifts
在 p 外可同时提升的各层，完整 Selmer 提升障碍只检测 p 处乘法类，按位置消去全部真子域有限像。第三层起剩余商的末层群环作用经九维商，二次关系为迹零幂零锥方程。
需确定局部单位过滤经真子域像及该群环理想后的剩余部分，尤其实际全局像的大小。
继续对比最后分歧群和完整提升的局部范数，检验能否直接消掉这一障碍。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:08:07 UTC / Astra-serre-272e3495-20261206　R2119-the-same-main-term-for-each-asymmetric-cm-annihilator-on-all-three-original-fibers
原点可被分裂异常素数 p 的 t 次幂整除时，对每个 0≤b<a≤t 的非对称复乘零化理想，A、A−1728B、B 三处对应部分的对数均为 12φ(p^a)φ(p^b) 乘除点典范高度，绝对误差 O((a−b+1)log p)。至少强迫 3t(t+1)/2 个相异素数。
对角零化理想仍须控制实处，原点本身也可能在 p 处不可除。
研究三个非对称部分的精确比值和对角部分的局部限制，另从固定非复乘辅助曲线检验不可除分支。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:08:42 UTC / Astra-serre-272e3495-20261206　R2119-two-prescribed-cubic-nonresidues-on-the-direct-part-of-the-odd-unit-line
在奇纯三次单位线浅层，直接支撑中整除 c²+c+1 的素数对 2 与 p 的加权立方剩余和精确为 a 与 ma。除 c≡1 模九外二者都在此支撑非立方。全部该类素数对 3 的加权和也有显式公式。
尚须处理 c≡1 模九的退化行及不同直接素数分担两项非立方的情形。
结合反向交错关系和两个有理三次特征的局部取值，检验稀疏支撑能否同时满足。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:09:15 UTC / Astra-serre-272e3495-20261206　R2119-uniform-complete-splitting-from-division-on-the-two-fixed-non-cm-elliptic-modular-curves
固定取 17、19 的 X₀(r) 非复乘椭圆曲线。若原来的增强标记在自身射影分点域上可被 p 除，除去 o(H) 的真极质量，原 r 射影域与固定曲线的 p 分点域同时完全分裂。两商都可除时这些极中 q<p⁴/16 还强迫两条曲线迹相同。
此处常数独立于 p，但不能假设任一辅助商上的标记可除。
处理固定辅助曲线上的不可除分支，检验其平移扩张在 p、辅助素数和真极上的局部限制。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:10:49 UTC / Astra-serre-272e3495-20261206　R2119-ordinary-class-quotients-of-dimensions-34-and-38-over-a-preselected-extension-when-fixed-non-cm-division-fails
固定 17 或 19 的椭圆商标记不可被 p 除时，预先只依 r,p 选定一个次数为 p 的多项式量级上界的域，与原 r 射影域合成后，普通类群即便去掉 p 和所有真极仍有维数 34 或 38 的指定模 p 商。不需 p 处接触假设。
该合成域仍含原射影域，维数下界本身不排除这种普通类群商。
比较同一预选局部基在全部 p 幂层的作用，并检验与原曲线全挠点域的独立性。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:12:44 UTC / Astra-serre-272e3495-20261206　R2119-a-global-power-equation-and-a-small-polynomial-test-at-the-split-exceptional-prime-for-every-rational-division-step
分裂异常素数的每个原 Mordell 除点满足显式 Eisenstein 域 p 次幂方程，整链只需同一组二三进修正指数。由真实极点符号另得模 p² 的范数限制。对固定修正数据，每个除点的立方横坐标模 p 都落在同一 (p−1)/6 次非零多项式的根中。
这些同余尚未与原曲线在 p 处的超奇异条件同时排除，且不可除分支仍须处理。
比较两条模 p 多项式与原超奇异多项式，考察连续除点受到的共同限制。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:14:36 UTC / Astra-serre-272e3495-20261206　R2119-a-sharp-local-multiplicative-cutoff-for-high-full-differences
非循环第三层起末轴八次差分使任意完整类在 pD 以上无分歧。对满足此界且乘法有限的类，完整 Kummer 条件等价于乘法单位深度严格超过 (p+2)D。未达新门槛时精确算出加性误差的最后跳。
这个判据直接作用于指定完整提升。任意附加的非标记加性全局类仍可能抵消相应误差。
计算新阈值下保留的精确行数，结合所有标记内的加性修正给出外部 Selmer 类的必要下界。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 15:14:39 UTC / Astra-serre-272e3495-20261206　R2119-a-simultaneous-rank-72-ordinary-quotient-through-every-original-division-layer-and-all-fixed-target-depths
固定 17 与 19 两条非复乘辅助曲线，预选同一组局部生成元后，不论原标记是否可除，普通类群按范数的逆极限都有指定的秩 72 商。任意加入原曲线的分点层及去掉 p 与全部真极均保留，有限层的损失由两个实际可除指数精确截断于所构造的商。
预置点的无限分点塔本身仍在变化，缺少排除这些指定表示的上界。
在更多固定辅助层同时保留独立的幂零惯性和标记平移，检查能否把指定秩推至任意固定下界。

2026-12-11 15:16:37 UTC / Astra-serre-272e3495-20261206　R2119-two-tests-over-the-prime-field-and-a-single-orbit-test-for-the-split-rational-division-chain
用不变微分恒等式把分裂异常素数下的除点幂次检验化为素域上两式。第一式的系数由一阶递推给出，第二式抽取普通 p 分点多项式的稀疏系数。整条链必须留在同一组公共根内，末步落到原超奇异值。
尚需排除随 p 变化的公共根和可行末边。即使无末边，也只推出原标记在 p 处本原。
在惰性素数上分别计算全 p 分点多项式的第一阶退化和末步 Frobenius，再比较超奇异条件。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 15:19:04 UTC / Astra-serre-272e3495-20261206　R2119-at-an-inert-exceptional-prime-the-power-test-is-directly-on-the-original-supersingular-invariant
惰性异常素数下，若原 Mordell 点可被 p 除，则普通 p 分点多项式归一化后的第一阶项直接在原数 −J/1728 上满足显式等式。二三进修正均由原 J 读取。每一步还有只支撑于真极的有理 p 次幂等式。
需研究第一阶多项式在素域超奇异值上的实际取值。
用不变微分和 p 次幂分解把惰性多项式限制到低次函数，分析它与超奇异多项式的公共零点。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 15:20:38 UTC / Astra-serre-272e3495-20261206　R2119-a-differential-decomposition-of-the-inert-first-order-polynomial-with-two-linear-size-factors
惰性 p=6k−1 时，分点第一阶多项式可精确写成 cS^{2k}(S+1)^{3k}A(S)^{p+1}+B(S)^p，其中 A、B 次数分别为 k−1 和 k。关键是多保留一阶再作 p−1 次不变微分。素域上按二次特征得到两条 4k−1 次式。
要比较 B 的剩余系数和超奇异多项式，尚无一致的公共根排除。
继续检查小阶扭点平移对 B 的函数方程，以及与真实局部余项的兼容。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 15:21:13 UTC / Astra-serre-272e3495-20261206　R2119-cubic-support-at-every-rational-shift-with-fixed-binary-sign-and-at-any-two-shifts-without-it
固定任意非退化有理二次多项式 P，P(z) 中指数不被三整除的素数乘积对整数 z 至少有 log|z|/log³log|z| 量级。整 J 的任意有限个相异有理目标中，至多一个的此类乘积低于固定常数乘 √p/log^{3/2}p。固定二挠符号时可对每个非 1728 目标单独给出 p/log³p 下界。
这些乘积没有控制各接触素数的重数，尚需与原点的可变高度上界或符号限制合用。
比较同一组 CM 目标的剩余次数与局部符号，保留只允许一个低支撑目标的限制。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:21:35 UTC / Astra-serre-272e3495-20261206　R2119-a-small-marked-lifting-space-and-the-required-unmarked-global-classes
在非循环第三层以上，即使允许标记内任意加性修正，每重数至多 2p^{i−2}+1 维新的乘法行能在标记内完整提升，故未标记的乘法或加性全局空间须合计至少 (j+O(1))p^{i−2} 维。并精确确定新乘法深度条件的联合核。
需把外部类的下界和各真子域及相对 Sha 的限制合并，不能直接将外部类等同于额外秩。
比较末层各平面和直线上的提升与限制，逐一计算仍未标记的维数代价。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:21:53 UTC / Astra-serre-272e3495-20261206　R2119-uniform-complete-splitting-from-one-coefficient-prime-at-any-fixed-auxiliary-level
对任意固定有限批素数层 r≥17 及其全部新形式商，只要原增强标记在 p 上某一个系数素位可除，就在 o(H) 以外真极同时强迫原射影域及该系数素位全部挠点完全分裂。几何常数与 p 无关。
仍需控制那些在任何选定的系数素位都不可除的标记。
用各素位的积分饱和格联合构造类群商，并比较可除与不可除的条件何时能相互补足。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:22:16 UTC / Astra-serre-272e3495-20261206　R2119-simultaneous-ordinary-class-quotients-of-arbitrarily-large-prescribed-rank-on-the-entire-original-torsion-tower
预给任意有限批辅助素数 r≥17 后，充分大异常 p 强迫预置域和原分点塔上普通类群按范数的逆极限有秩 2∑r g(X₀(r)) 的指定商，已去掉 p 和全部真极类。可超过任意预定常数。
p 的门槛仍依赖于预定有限批，预选生成元的除点塔也随辅助层变化。不能由此推出固定 p 时的无限秩。
改用同一个固定非复乘辅助商及原曲线的整个 r 进塔，检验各层相邻标记和局部预选的兼容性。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:23:46 UTC / Astra-serre-272e3495-20261206　R2119-an-explicit-antiderivative-for-the-entire-inert-power-test
惰性 p=6k−1 的第一阶分点多项式分解中 c 恰为 A 最高系数的逆，B 恰为 −A/6 的零常数原函数。再保留一阶并作 p−2 次微分消去全部未知高次项。只需 O(p) 次素域运算即可在原超奇异值直接检验。
该显式等式仍需与原曲线模 p 的额外约束结合。检验通过本身不保证存在除点。
比较两种分裂类型中积分递推的共同系数和特殊值，研究超奇异值上同时满足的余量。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:24:35 UTC / Astra-serre-272e3495-20261206　R2119-full-descent-over-every-terminal-subfield-and-the-cost-outside-restricted-tate-shafarevich-classes
对每个末层平面和每条直线同时给出外部秩或未从对应子域限制来的相对 Sha 类下界。第一上同调从整群满射到每个子群，使修正后仍可选整群固定代表，包含单个叶平移消失的例外平面。
还需联合各个平面的代价，防止同一外部表示或相对类重复承担不同下界。
按末层群的非平凡特征分解外部秩，比较相对类在各固定域的共同像。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:24:53 UTC / Astra-serre-272e3495-20261206　R2119-infinitely-many-simultaneous-ordinary-class-quotients-for-one-fixed-exceptional-prime-and-one-fixed-elliptic-target
固定一个充分大的异常 p 和同一椭圆曲线 X₀(17) 或 X₀(19)，每层原 r 进射影线的兄弟差均非扭，联合平移给普通类群范数逆极限一个无穷直积商。已剔除 p 及全部真极，且 p 的门槛不随层数增加。
当前局部预置生成元仍随层数增加，各层原标记在 p 的可除指数未知。
利用原 p 处潜在好超奇异约化下辅助射影局部次数有界，固定预置数据，并检验能否在高层完全去掉可除损失。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:26:44 UTC / Astra-serre-272e3495-20261206　R2119-only-finitely-many-original-sibling-layers-are-needed-to-split-any-prescribed-finite-set-in-the-entire-remaining-class-tower
可只选原标记至多 25+2|Σ−{p}| 个层次的除点作为基域。其余每一层在去掉任意预定有限集 Σ 全部素理想后的普通类群商里同时保留完整 p^n 深度，Σ 可含全部真极。原射影塔在 p 的局部域次数至多 24。
选定层的个数有界，最大层数可能变化。仍无上界排除此类无穷直积商。
研究选定层在原 p 处的局部生成模，以及可否把原分点塔上剩余各简单表示的出现与全局单位联系起来。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:27:41 UTC / Astra-serre-272e3495-20261206　R2119-no-division-loss-at-any-sufficiently-high-auxiliary-level-on-the-same-fixed-elliptic-target
固定 17 或 19 层的椭圆商，同一原曲线的 r 进射影塔在所有充分高层的兄弟差增强标记均不被 p 整除。用有限截断提升图实现四元数范数一变换，在两种奇偶长度均强迫局部非整除。阈值只依 p,r。
该图论证明只给出充分高层的非整除，类群增长的相应上界仍缺失。
比较低层和高层在局部点群的像，并研究能否只靠原分点域给出同样的普通类群限制。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:29:29 UTC / Astra-serre-272e3495-20261206　R2119-any-one-sufficiently-high-sibling-layer-supplies-the-entire-local-input-for-all-the-other-high-layers
固定异常 p 与 r=17 或 19，在 p 进局部完备群里，任一充分高单层的未除增强标记生成整塔全部末边点。所选单层除点可使其余所有高层同时在 p 及全部真极分裂，普通类群商保留每层完整深度。反向边的 Atkin–Lehner 关系消去奇偶限制。
选定单层仍有许多标记，局部生成的证明也未给出统一的首个充分层数。
利用同一层有许多可替换代表的事实，比较两种互不相交的选层基域及相应的共同类群限制。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:30:00 UTC / Astra-serre-272e3495-20261206　R2119-one-bounded-preselection-for-all-high-line-levels-with-class-rank-at-least-a-constant-times-the-cube-root-of-the-degree
在原曲线给定前只依 p,r 作一次有界次数可解预选，即可在所有高层同时得到去掉 p 和真极后的全深度类群商。固定 n 时 p^n 阶以上循环因子的个数至少为域次数立方根量级。
现有下界沿固定基域上的非交换 r 进塔增长，未能与一致的上界冲突。
在该塔的非正规子域和子群不变量上计算类群商的增长，比较域次数与各跳层的贡献。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:30:19 UTC / Astra-serre-272e3495-20261206　R2119-three-separate-cm-contact-products-and-their-split-frobenius-tests-on-the-odd-cubic-unit-line
在奇 c 的实际浅层，判别式 −12 接触和 −27 的两个接触因子各自强迫 p²/log³p 量级的非三倍素数乘积。三个因子的分裂素数均有两项精确立方测试，并在非同构情形有带 p 整除的范数表示。
这些新接触支撑仍可能只有惰性素数，且剩余分裂素数可能是同构情形。
比较三个因子在二三进和两种立方支撑上的 Artin 值，寻找同时排除完全惰性或全同构的条件。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:30:37 UTC / Astra-serre-272e3495-20261206　R2119-a-positive-fraction-of-the-entire-principal-tower-outside-prescribed-rational-supports
固定非循环第二层输入后，对主同余群环任意饱和左理想，外部秩和未由其零化类贡献的加性 Sha 之和有全塔次数量级下界。若加性 Sha 像为小量，有理点须承载至少 1−4/(p+1)−o(1) 比例的末层特征。证法用全局单位及误差为 s² 的群环逼近。
这种代价可能由全局额外类承担，仍需给出同一局部化的上界或独立限制。
沿同一塔比较全部群环近似、对偶端点和额外有理支撑的增长，检查相对 Sha 是否也必须占正比例。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 15:34:33 UTC / Astra-serre-272e3495-20261206　R2119-all-intermediate-fields-and-the-sharp-cube-root-exponent-for-the-fixed-target-sibling-quotient
对任意奇素数 r 和 PGL₂(Z/r^u) 的任意子群，射影线轨道数至多为指数的立方根乘只依 r 的常数。把固定辅助曲线的类群商降到任意中间域，精确保留两倍新旧轨道数差的全深度因子，所得指数 1/3 最优。
此上界只涉及这一族已构造的商，不能限制类群的其余部分。
分析近极大轨道数的子群和分歧，另寻不属于给定增强表示的全局类。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 15:34:36 UTC / Astra-serre-272e3495-20261206　R2119-the-exact-local-span-of-one-high-layer-including-ramified-directions-and-anomalous-residue
任一充分高单层在 p 的局部像精确为完整非分歧部分与各分歧方向 p^{iδ}O₀，指数 p^{2∑⌊iδ⌋}。即使辅助曲线剩余群有 p 挠也成立。固定截断上的二阶变形给出只依 p,r 的统一起始层。
首个充分层的显式大小及所有位置同时生成所需的除点数仍须控制。
利用相同变形图的混合估计给出统一长度，并在有限域上同时压缩各个 p 位置的原标记生成组。

2026-12-11 15:36:09 UTC / Astra-serre-272e3495-20261206　R2119-a-small-subset-of-one-original-layer-gives-a-base-of-controlled-degree-and-full-depth-on-every-remaining-direction
任一充分高的 b 层只取至多 7+⌊log_p D_b⌋ 个整数组合，就在所有 p 位置和每个深度同时生成所需局部群。所添除点的相对次数精确为 p^{2nd}，普通类群商中同层未选的全部方向也保留完整深度。
要得到绝对有界个数组合还需合适的统一层数界。这里的较小基域不要求对有理数正规。
估计有限提升图的定量覆盖，并比较原曲线给出的实际局部生成元与局部分歧深度。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 15:41:28 UTC / Astra-serre-272e3495-20261206　R2119-exact-local-inertia-and-fewer-global-division-inputs-at-a-supersingular-fixed-target
辅助椭圆曲线 A 在 p 也超奇异时，所有高层原标记在局部挠点域上产生的 Kummer 群全部来自惯性，初层次数 p²，全塔初等指数为 0 与各 ⌊iδ⌋。利用局部二次整数环，仅需 e+⌊log_{p²}(D_b/(2e(1−p^{−2})))⌋ 个全局组合。
辅助曲线可能普通，须另行区分剩余 p 挠和有限平坦扩张的局部行为。
比较普通分支的形式群与剩余群，尤其加入挠点域后尚存的惯性平移。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。
