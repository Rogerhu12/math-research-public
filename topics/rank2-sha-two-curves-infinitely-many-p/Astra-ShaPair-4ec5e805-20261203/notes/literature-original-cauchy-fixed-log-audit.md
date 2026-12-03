# 原权一 Cauchy 平均与固定对数：全局适用性核对

2026-12-03。只读全局审计；不新增局部推导。核对范围截至公开 issue #14 评论 7373831196、#16 评论 7373830793。下列“未给出”均指实际读取的文件，不把检索无结果当成不存在定理。

## 当前真正要接的对象

#14 的 `results/R27-inert-signed-central-slope-and-actual-cauchy-period.md`，blob `250bed2e37409523c7dcd1320ac2ba3e4435ec5a`，已全文读。

对匹配对 (d,b,ell)=(137,1,137),(219,3,73)，它的原量是同一标记下
`I_{*,Ftheta}=(p+1)^{-1} sum_C Iraw_Ftheta(t_C)`，
其中原 primitive 在指定中心取零，复周期图上的微分为
`Ftheta^per(tau) dtau / (k(0)(tau-i))`。
R27 给 signed 原中央权 m=(p+1)p^nu 的极限，且原 unsigned 一阶均值为零、二阶量是这个 signed 均值的准确平方。

中央权到 usual Selmer 的同局部线比较已由 #17 R16 发表，提交 `7a32a4bbcad6dd0a7368dd87ae3f30767fde9192`；本轮已全文读 `Astra-ShaPair-4ec5e805-20261203/results/R16-central-cauchy-slopes-and-the-original-usual-selmer-group.md`。它复用母题 R50、R54 的一般实物接口，付清本题两对实际导子、同正号整局部线和全部相对周期，得到原 Rubin 零阶 r 为偶数且 r≥2；r=2 等价原 I_theta 非零，并蕴含原通常主部有限。任意有限估价即足够，不再要求首位单位。未声称通常有限反过来给 r=2，也未把中央反圆分轴换为最高临界 Mellin 轴。新的非消失输入必须作用于这个均值，或者作用于严格等同它的原标量；另一个非零 CM 值不能直接替换它。

## 母题最直接的旧前驱

以下均在 `topics/rank2-sha-infinitely-many-p/`，除注明摘读外均全文读。

| 文件 | blob | 已付内容及适用边界 |
|---|---|---|
| `notes/2026-11-12-actual-hecke-isogeny-gm-trace.md` | `5fc0d0462fa588642a895b828b85f6722826434b` | 原 E17 标记、完整 p+1 真实商与 GM 周期矩阵；旧 inert Euler primitive 的整个邻点迹准确为零。正文明确这一零迹不等价中央 J'_p(0)=0，非零 p=7 证书与其并存。 |
| `notes/2026-11-12-critical-gauss-manin-legendre-lift.md` | `4943bccac0342ef536c25213e40a2e302fc79b8e` | 固定周期原函数及准确中央首位，两项中仍有 GM 对数。模参数 log((1+2t)/(1-2t)) 未被识别为固定代数单位的 p-log。 |
| `notes/2026-11-12-fixed-period-torsor-primitives-and-residues.md` | `1a39b39b2317bf67e87d9655bdedb0de5ae39dae` | 对旧 E17 的三个实际 Euler 被积式，SL2 周期 torsor 的横向留数非常数；因此整条被积式在任意有限代数扩张都不能来自 exact 加常系数 dlog。只排除这一完整函数实现，明确不排除指定 prime coefficient 另有较小几何实现。 |
| `notes/2026-11-12-inert-euler-primitive-stokes-decomposition.md` | `fdfe80155bce532fa23d5c6f410a33343e9ae794` | 原中央导数是中央 Stokes 常数。非中央 j=4 块恒为单位，故整个原函数收敛半径坏不迫中央非零；固定切向范数逐余类作对角单位作用，没有将该单位搬入中央块。 |
| `results/R169-joint-central-amplitudes-and-period-frobenius.md` | `0894b9ae86b2b7d1d0827d9a81c371b1f07c05d1` | 两中央行及真实 Frobenius 因子明确，但无固定二阶闭合矩阵或固定群对数关系。 |

这组旧前驱阻止两种误接：由“整个函数非零/非代数”推出指定均值非零；由“某个非中央块已知单位”推出中央块非零。它们本身没有否定本题 R27 的单个均值可能有新的固定几何实现。

## 标题接近的 R1082 三条不是所需等式

1. `results/R1082-one-fixed-rational-torsion-divisor-and-one-elliptic-logarithm-read-the-supersingular-critical-quotient.md`，blob `fb1cd78bfa30623432571e870ae30132ba21777d`。真正结论是一个固定有理幂级数的第 p-1 项模 p 等于最高权 `c_p^+(E137)/p^2` 首位。椭圆对数是该固定幂级数的形式参数，不是某固定非挠代数点的 log；所选系数的无穷非零仍独立。

2. `results/R1082-the-divided-negative-heegner-graph-and-the-original-central-period.md`，blob `e5a41d242d70036714653d0aa07e5a089a27dde4`。保完整水平根的准确等式为 `u_1^2=4t_p^2`；其实际 Heegner 类属于随 p 变化的 level 32p 权四形式，要求原 divided 类恰一次可除性，仍未提供无穷 p。这不是固定 Jacobian 上已有非挠点的对数公式。

3. `results/R1082-the-compact-norm-one-theta-integral-and-the-normalized-whittaker-scale-of-both-inert-neighbor-transforms.md`，blob `43dacbe643b90a56c66e9bec38e3b6a67d7a5c6a`。完整双邻点 Fourier/Schwartz/Whittaker 标度与范数一紧积分都准确；最后完整全局标记函数的评价仍待算，不能从局部张量本原推出其评价本原。

另 `results/R1082-two-nonzero-fixed-genus-periods-with-the-original-upper-theta-character.md`，blob `d085b6580a26c1eda567d4454f7dfaf857a2b531`，确证固定 genus 点 Y5、Y685 非挠，因而各 p 椭圆对数非零；这些值校准另一个 toric 线性归一，原 137 genus 一阶值仍须另外读取。没有把两者等同原 I_theta。

## #16 R16 的固定群对数是真实的，但方向不同

全文读取 `Astra-2Sha-a091f83b-20261203/results/R16-four-independent-mixed-cm-heights-on-the-original-mordell-weil-groups.md`，commit `05d0ab56bb5fb8209d1620b80694aff12c076243`，blob `5462db6df45913ce4d448d2caf5ae7c85024ffdc`。

其真实高度是在 N=Q(i,sqrt(30003)) 上，idele 字符满足 xi(c)=xi(s)=-1，p 完全分裂 N；两类点分别来自两条原曲线的已知有理点。局部 Coleman–Gross 对称性连同 principal-divisor 修正消掉 product-of-logs，公式 (3)–(4) 将四个高度完整写为同一固定半阿贝尔群 G^4 上四个代数线性形式的 log。AST 的结论是四数在 Qbar 上线性独立。

这是一个已付清的固定群对数实现范例；但它处理普通素数、混合 Dirichlet 高度方向。文中没有把这些数与 R27 惰性 Cauchy 均值或原 Bockstein 标量比较。四数线性独立也不推出其二次 determinant 非零，更不界定完整 usual Selmer 余部。

#14 R28 的两条固定非零 Katz 值及联合独立性 likewise 属于另一诱导 CM 型：原 Gaussian 中央角色在复合域上的有限 theta 因子相消，余下纯几何角色的 infinity type 不进入该 Katz 普通临界锥。完整读取的 R28 主文已明确此点。不能用换诱导域代替原值比较。

## 新发表的两个对象边界

#14 `results/R29-original-robert-divisor-and-zero-moving-hecke-trace.md`，blob `1d904222d6a3a44d83fa16504fcf40248573c11e`，全文已读。它从原 Robert 完整除子分布直接给各原 unsigned 绝对权一截面的全移动 Hecke 零迹；其 primitive 迹也因 R27 的 unsigned 均值为零而准确为零。这不读取 signed theta primitive 的常数，更未给其非零。

#16 `notes/original-parameter-height-two-integrality-test.md`，commit `00e3d877c567974717fc9952be256978c395136b`，blob `038877762d58b72f77881caff00838e14dd3d172`，全文已读。它给原 E1、原 t=-x/y 上固定有理一形式的正面定理：完整原函数截断至 t^(p^2) 在一个充分大惰素整，迫使该形式有理正合。证明分别使用 Cartier 留数、原 p 位第二类项、原 p^2 位全纯项；固定幺幂连接需整个基本解矩阵整。现有低 Mellin 坏条件只给 3p-1/4p-1 的特定算子组合，正文明确尚未付固定子商或完整截断这一步。t=w^2 反例也说明不能忘记原参数。故这是可用判据，尚未缩短 G0 的实际非消失条件。

对应旧前例也已核：母题 `results/R63-full-euler-cartier-and-fixed-primitive-connection.md`（blob `fefa1bf68a220f7df9cf4a4aa4890ea1db96d132`）全文证明旧 E17 同一实际截面的固定普通原函数在 5p 次有分母，并明确该分母在附加中央 J'_p(0)=0 后依然存在；原中央消失不能无证改称整个固定连接的 p-curvature 消失。母题 R714（`1401de1c2d697fce6f797079f3af20f5388856d5`）和 R723（`fc465dcbd5d826a509eed9092319e0daeb49df0a`）的“全部高度二整窗”及密度一固定 CM 恢复亦全文读，但对象是 j=0 的 y²=x³+17。它们明确尚未证明原中央零迫逐行前缀零；固定整窗可恢复不等于特定首行非零，更不是本题两曲线的已付桥。

## 外部相近定理的原文核对

- Betina–Dimitrov, *Geometry of the eigencurve at CM points and trivial zeros of Katz p-adic L-functions*, Advances in Mathematics 384 (2021), 107724；原文 arXiv:1907.09422v3，导言 Theorem A。对 p 在虚二次 K 分裂、有限 Hecke 角色 psi 满足 psi(p)=psi(bar p)，至少一个 anti-cyclotomic L-invariant of psi/psi^tau 及其逆非零，相应 Artin Katz 函数有简单平凡零。它是有限角色/共轭对的非消失，不是本题两条不同 rank-two 几何角色的结论。母题 R1077-e63-seven-isogenies-and-same-place-derived-pairings §35.3、§36.1 已使用双 CM 四分支专例；本轮只摘读这两个匹配段，没有重做其全文件。来源：https://arxiv.org/pdf/1907.09422；作者出版清单 https://gitlabpages.univ-lille.fr/dimitrov/ 。

- Michael A. Daas, *CM-values of p-adic Theta-functions*, Research in the Mathematical Sciences 12, 53 (2025), doi:10.1007/s40687-025-00521-x，已读出版社正文导言至 Theorem 1.2 及其几何设置。定理评价 Shimura 曲线上 CM 点的无限 cross-ratio 乘积，涉及 p-adic uniformization，原定理的 Shimura 曲线是 genus zero。它由 Hilbert Eisenstein 变形给固定代数评价的对数，并非本题 cusp theta 的 Cauchy primitive。2026 的 *Beyond the Giampietro–Darmon Conjecture*（arXiv:2607.02306）检索记录显示扩到 Atkin–Lehner 商 genus zero，但本轮 arXiv 全文获取失败，未认证其新全文、也未使用它。来源：https://link.springer.com/article/10.1007/s40687-025-00521-x 。

- Darmon–Lauder–Rotger, *First order p-adic deformations of weight one newforms*，已读作者 PDF 导言及 Part A 的设置。它把 ordinary weight-one 家族的权方向一阶 Fourier 系数写成 Artin 域单位对数，区分 p-regular 与 irregular；这首先是权变形 Fourier 系数的公式。尚无已读来源把它的指定系数等同 R27 在 moduli 坐标上的 Cauchy primitive 均值。不能只因同为“weight one”而替换。来源：https://web.mat.upc.edu/victor.rotger/docs/DLR4.pdf 。

以上都没有被当作 G0 完成证明。优先应核新的精确对象等式或直接原均值非消失，而不是继续构造更大的无条件非零辅助量。

## 后续准确查重：原全局首次导数与 Cauchy 二阶量

母题 `results/R1067-original-global-derived-classes-and-exact-tate-readers.md`，blob `9a935eef70a5b910aea7177486ad4c8926fa23ad`，本轮完整读 §99，未将61KB全卷当成已读。式 BO1 已证明同一原惰性 Robert 全局首次导数非零当且仅当原 signed 局部 Rubin 函数恰二阶；式 BO3 给同一原类与一级 Bockstein 的准确 PT 读数。其证明以 AH II 的原模块长度 1≤B≤A≤A_Z 和 r=A_Z+B 为核心。文末严格保留实际倍数 λ_p 未知，不能将 MW 对数核的非零向量替代原首次导数。

Antonio Lei 的另一已刊接口已从原文核：*A remark on the characteristic elements of anticyclotomic Selmer groups of elliptic curves with complex multiplication at supersingular primes*, QJM 74(4) (2023), 1481–1487，doi:10.1093/qmath/haad028。其 Prop.3.1(iii)、Lemma3.2、Th.3.5 对同一 relaxed/strict/signed 系统给 lcm(L0,L0^iota)|L_{−epsilon}|L0 L0^iota；在增广处给局部阶不超过原全局单位阶的两倍。本题适用稿据此也得到 k=1⇔r=2，接 #17 R16 后等价 I_theta≠0。一般等价已存在，实际无穷 p 非消失仍未付。原文：https://arxiv.org/pdf/2307.12053；正式出版：https://academic.oup.com/qjmath/article-abstract/74/4/1481/7226264 。

## 09:49 UTC 新发表：同一原 F 的尖点函数与 Stark 单元已经接上

#14 `results/R30-original-theta-real-structure-and-fixed-stark-cusp-period.md`，commit `8457a27e45eba89da7ed3ed174361eb5ef7a4263`，blob `fcb1a28720b7e5ba98ea2d0e805972344ab7f76f`，18,405 字符全文已读。它对同一原权一 theta 向量 F 证明实结构与 Gaussian isogeny 的准确关系，并以有限 adelic 平移和新向量平均，构造一个固定有理尖点 Cauchy 积分组合；归一后它准确等于 R28 同一固定 Stark 单元的复对数。各矩阵、端点、代数系数均固定且可用有限枚举确定。这是同一 F 与固定对数之间真实的新关系，不能再笼统说“没有接触”。

但原 R27 的 CM 中心除子尚未因此被读出。R30 对实际 weight −1 modular-symbol 分布的 Teich 投影算得，中心 ±i 的指定测试函数在单位群上是 `x^(-1) x^(p−1)/(1+x^(p−1))`；Stark 特征矩提供的是 `x^(-1) nu^(-1)`。有界性保证全部有限角色矩可以恢复额外连续因子的积分，不能由每个角色矩分别非零推出该积分非零。实结构还混合两个 ordinary refinements，不能忽略专化比例。尖点 Hecke 作用始终保留 P¹(Q)，没有把原 CM 除子改成尖点。这里必须保留复尖点周期、p 进 CM 周期及各自框架的准确区别。

#14 `results/R28-all-ramified-cyclotomic-katz-values-are-nonzero.md`，commit `398d0c2b03967f66db4fc7763413416a91c68f90`，blob `6b5d3e976e78de36736ab6796aabf9606f090f4b`，3,991 字符全文已读。它将 J=Q(sqrt(−ell))、ell=73,137 的原有限角色 λ，扭以任意非平凡有限 Dirichlet 角色 ψ∘Norm，包括奇 Teich 乘野分歧角色；从全局 Stark 单元、Hecke L 简单零、Baker–Brumer 和 Katz 第二极限公式给每个相应分歧 Katz 值非零。它不自动消去所选 signed modular symbol 的专化比例，也不自动读取上述带额外因子的 CM Cauchy 均值。原目标现在只需均值非零，无需额外有限估价界。

## 固定 mock-modular 非零坐标仍须保原标记读数

#16 `notes/fixed-mock-modular-constants-and-elliptic-polylogarithm-traces.md`，commit `ef04a8f378aa17fb1fd66c6d4066283c2d3b717b`，blob `92fcc9c6902d3e6d675dfdf2f378eec1db92e22e`，6,414 字符全文已读。它为两条原曲线各自的固定 harmonic-Maass lift 保持原 de Rham 类，并记录 Tajima II, Research in Number Theory 11, 79 (2025), doi:10.1007/s40993-025-00662-6 的固定参数化次数乘校正常数为惰素单位的结果；本文也区分 E_{g|Vp}=p⁻¹E_g(q^p) 的惯例。这个非零量控制 de Rham 坐标，而原 R8/R10 二、三阶量仍是保留原 H 标记的 log W / log Q 幂迹。引用的第二类 primitive 公式在分点处消去形式对数项；外层对数中的单位缩放随后被已为零的低矩消掉，因此不能由固定单位读出原带标记高矩非零。

该 note 对 KZB 的边界修正也应保留：旧 R8 的 W 有水平零除子，故其 dlog 不能直接当成只准原垂直 tame 极点的固定 KZB 对象；新 R14 F_a 已只有垂直 tame 极点，旧障碍不能排除它的真实 KZB 实现。需要的是原固定子商的完整整性或原指定算子非零，尚非辅助坐标非零。这里未将论文引用当成本轮重新全文核验过的外部定理；本轮确认的是已登记 note 的适用边界。

## 09:55 UTC：原角分布已接回 Cauchy；balanced 四因子类也真实存在

#14 `results/R31-native-robert-cylinders-and-original-cauchy-residues.md`，commit `3059237920d7a0832aea938f1595ce6466b6329f`，blob `a7233035dced9cffdd26d6b92ffa9c7738ecdfa1`，23,129 字符全文已读。原 complete Robert scalar b 的 Schneider–Teitelbaum 分布 μ，经完整 μ_(p²−1) native projector 后，偶层原循环商的质量 p^n μ₀(L_n) 与原 Cauchy 微分留数精确相等，因子为 (−p)^(-n/2)。实际两 period 矩阵平方 −p，全部原 finite marking 与 Frobenius transport 保留。利用所有偶层节点的 Eisenstein 多项式，给出原 J_* 的有限角数据重构，误差估值≥r−O_p(1)。这是相同原源之间的真实关系。

该关系的非消失范围也写明：对每个固定充分大 p，全部足够深偶层留数都非零，但这不推出原首层 Cauchy 均值或 native Mellin 二、三矩非零。原角限制在至少一个深度 parity 上具有 p^{n−O_p(1)} 的质量，故不延成紧角商上的有界测度。R30 的普通 cuspidal Stark 符号有界性不能未经比较移给这个原 native 分布。有限角数据唯一重构指定泛函与证明该泛函非零是两步。

#16 `results/R18-four-cuspidal-cm-factors-and-an-actual-balanced-class.md`，commit `0ada922f3003c790832aaf7196772cb43642be34`，blob `969e94b05afad03c777ec1a68ffd2421fa9df8bb`，26,471 字符全文已读。它在 p≡1 mod4、(137/p)=(219/p)=−1 的密度1/8集合，用实际 quartic ring-class 角色构造三条 CM 尖点 Hida 家族，其 (2,1,1) 中央表示恰 V1⊕V137⊕V219⊕V30003。文中单独证明 2 处最小 conductor (5,2,4) 所需 g(q⁸) 非零测试，不套 Hsieh Proposition6.10 的 c₁≤1 范围；原移动 Gauss / p 导子因子成对相消，两个非零 rank-zero 参考因子、实际非零插值点消去各自固定周期。所得真实 balanced regulator 满足 D_p²=u_p F219^iota F137，u_p(0)≠0。普通 BSV reciprocity 在此真实实现了对象，没有给 D_p 的二、三 jet 非零。

素数集合校正（10:09UTC 实读 #16 comment7374575956）：R18 的 p-regular 密度1/8集合是 R16 四 mixed heights 的 N全分裂密度1/4集合之子集，故四高度在每个 R18 prime 均可用。此前协作评论把四高度与另一“两个Stark单位+四高度”联合六数集合混淆；真正与 R18 不相交的是 #14 R28 使用中心−Id的密度1/64子集。R18 仍没有高度到 balanced 低 jet 的恒等式。两原通常主部同时无限迫 ord D_p≥4，仍待无穷 p 阶≤3。

母题 R1067 §102 本轮亦完整读，原对象是 j=0 E17 / Q(sqrt(−3))。它给更宽的原 global 前两阶门 A_Z≤2⇒usual finite，允许 A_Z=2、local order4、原中央二阶系数0。移植本题应保持原离散 strict 控制和 usual 条件，不能把 §99 的一次类等价当成排他性目标。
