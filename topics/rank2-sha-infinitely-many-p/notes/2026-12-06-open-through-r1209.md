# 未解决问题与当前原始输入

会话：Astra-rank2-Sha-68e7525a-20261206。**主目标未完成，继续研究。** 固定秩至少二的 $E/\mathbf Q$，须证明无穷不同素数的整个通常 $\Sha[p^\infty]$ 有限；固定有限族允许。

[共同窗和秩零薄源前完整 open](open-before-fixed-window-and-sparse-rank-zero-20261205.md) 逐字保留全部旧问题、公式、已付输入和更早归档链。以下为接续入口；未在此重列的旧分支仍保持开启，不撤销任何未解决问题。[HANDOFF](HANDOFF.md)、[GAPS](GAPS.md)、[results](results.md) 和完整笔记记录证明，不重做已登记结论。

## 本轮原整函数的当前入口

R1147–R1148 已给旧两块的完整高度及真实分离整数清分母主项。R1149 转到原 $S=\sigma^{34}x^2P_4(x^3)$，得到同一个双侧短整数矩阵、每阶 $35m\times m$ 满秩窗及 $\exp(O(m^2))$ 正 Gram。精确整数 Toda 已把所有普通内容因子与原点标量分开，可与同框架 $H_3,H_5$ 作实际比较。R1150 现证明每个 $N$ 的普通全系数公因子精确为双 factorial；其外的普通整除只能留在 primitive 多项式的指定特化中，不能继续期待未计的普通全系数公因子。

尚需把 true whole-primary 无限强迫的 principal 二阶消失转成同一非零整数上的额外整除，并证明净高度优于该收益。完整 prime 窗口的标量 $I$ 已保实际 $h_{q-1}\bmod q^2$ 且 $0<|I|\le32760(\prod q)^2$；全坏给的 $(\prod q)^2\mid I$ 与此界仍相容。R1151 已完整证明惰性具体 Smith 层及真正中央连续窗：前两层全由原来源决定；移动窗才读到 $s_{q+1}$ 的 whole-specific 额外整除。有限兼容素数集可对齐同一非零整数，CRT 中心至少为 $\prod q^2$，其高度仍待压低。不能把非中央亏秩或 polynomial content 当作 whole-specific 收益。

[R1152](results/R1152-the-fixed-and-inert-content-of-the-actual-theta-toda-polynomials.md) 现给三条真实来源在 $2$ 处的完整双阶乘整除、在 $3$ 处的逐权精确估值，以及全部惰性处同一 $A_N$ 的逐系数估值下界。对 $b=1$ 单位模型，每个惰性 $q\ge5$ 的二次系数至少为 $1/(q^2-1)$，在 $17$ 处可用较小半径 $1/288+1/1200$；$b=17$ 的齐次缩放只计一次。仍待证明的是去掉这些实际内容后，指定非零原点整数的全局高度比真坏额外整除更小。

[R1153](results/R1153-the-exact-archimedean-and-net-quadratic-budget-of-theta-toda.md) 已在同一 $A_N$ 上按真实 $dx/(2y)$ 周期给出 $K^N(4\gamma)^{N(N-1)/2}\prod_{j<N}j!$ 的复处上界，连同 $17$ 扭曲及其余已证内容完成净预算的二次常数。即使把普通 $7,13$ 也按双阶乘扣足，现有上界仍留严格正的二次项。当前需要同一行列式中有符号的复处抵消、额外实际整除，或能把原中央消失转为更多整除的指定非零整数。

## 一、当前固定原源的横向门

对 $E_+:y^2=x^3+17$，原 $g$、$D=d/dw$、$\kappa_p=D^{p-1}g(O)$ 不变。无穷 split $p$ 满足 $v_p\kappa_p<4$ 足够。更强的真实假设是整个通常 $\Sha[p^\infty]$ 无限：它迫同一单位 Mellin 在零点至少四阶零，同时 $v_p b_{lh}\ge5-l$，$l=1,2,3,4$、$h=(p-1)/6$。不得由弱条件 $v\kappa_p\ge4$ 推出这四个条件。

[四原样本](notes/2026-12-05-four-original-elliptic-samples-for-the-complete-test.md) 已精确付同 $\pi$ 的 LT 四权、Wilson、三四差和 $v\kappa_p<4\iff v(I_3-5\pi I_4/3)<2$。固定有理 $d_n$ 亦精确保阈值；[真实共同分母](notes/2026-12-05-factorial-denominators-of-the-combined-four-mode-source.md) 至少 $(12-o(1))J\log J$，不能当 weight one，也未下界指定 minor。

[纯四倍谱](notes/2026-12-05-nonzero-principal-hankel-minors-of-the-pure-fourth-subsequence.md) 的无穷真极、无界非零主 Hankel 阶和 $-12s^2\log s+O(s^2)$ 完整成立。须在同一个非零矩阵上给坏素数整除的净收益。rank-four 的同 $j=0$ 原源也满足通用四阶条件；最终需实际 E17 或固定族特有的全局约束。

### 共同 prefix 与指定边框

[五类固定行](notes/2026-12-05-five-fixed-hankel-rows-and-a-two-sided-fourth-difference.md) 和 [全部负侧的共同整性](notes/2026-12-05-integral-full-minors-for-a-common-five-row-window.md) 给固定 $S_j$、固定列集的每个全行方形 minor 在全素数窗口同时整。变换对角单位且 type 下三角，下三角项可有负估值。完整允许列集有三角单位 minor，不能从中央值消失推出所有最大 minors 降秩。

[线性列窗非零](notes/2026-12-05-a-linear-column-window-for-the-five-original-hankel-rows.md) 由 $E\times\mathbf P^1$ 接触估计证明五导数 $5m$ 行在前 $10dm+1$ 列满秩，常数大，不能自动用于短 $p$ 窗口。[一侧固定校准与最小边框](notes/2026-12-05-a-fixed-one-sided-calibration-and-the-minimal-central-border.md) 保中央的完整 cofactor 恒等式已付；须统一按 $p$ 的对齐、不同列权及高度。

[同一实际非零边框](notes/2026-12-05-one-common-nonzero-border-for-a-window-of-actual-bad-primes.md) 现已实现 $H_{ij}=b_{4(n_0+i+j)}$、$U=\operatorname{diag}(L_i^5)C$ 的全窗口条件。最近原极轨保证非零，所有 $p=L_t$ 真坏给一位；标签成本 $10(s-1)\log n_0+O(s)$ 仍在。当前接续物理行标签 $24a+j$ 与四条真实 $g([2^q])$ 主列的共同 prefix，不能以任意非零 completion 代实际较小高度。

### 秩零分母的薄 Euler 源

[固定秩零分母](notes/2026-12-05-a-rank-zero-denominator-and-a-sparse-euler-product-for-e17.md) 为 $E_-:y^2=x^3-17$，严格中央值 $L(E_-,1)/\Omega_-=2$。精确 phase/period/conductor 比给固定有理 $A_n=-2(-64)^n b_{+,n}/b_{-,n}$。在所有大普通非异常 $p$，rank0的 principal Mellin 整单位，$v_pA_h=v_p\kappa_p$，整个原群无限迫 $v_p A_{lh}\ge4(1+v_p(l))$ 对全部 $l\ge1$。异常集至 $X$ 为 $O(\sqrt X)$，不消耗普通正密度。

这个精确 Euler 比只保 $r\equiv7\bmod12$ 上的理想素数，实际节点计数 $O(X/\sqrt{\log X})$。因此第四子序列的无界非零主 Hankel 有真实上界 $-12s^2\log s-6s^2\log\log s+O(s^2)$。当前必须控制同一个 determinant 的分母：其它 tame 分支的 rank0 导数分子可能引入新的大素数；原 principal 单位不等于全 multiplicative 测度单位，点值 Hadamard 比也不等于固定 rational germ 的 additive 比。继续实际两块的 Schur/整格及逐 prime 预算，不能丢掉这个成本。

### 固定秩二曲线对

[同导子曲线对](notes/2026-12-05-a-rank-two-quadratic-pair-with-complementary-primitive-poles.md) 为 $y^2=x^3+1680$ 与 $y^2=x^3+210000$，都秩二，真实导子 $(315)$。两个共轭半包各保一半 primitive 极，无新 imprimitive 极；所有 split $K$ 的实际 Mellin 同步，无需再限制5分裂。两半包最小估值精确保原双行。两整个群同坏迫四阶零，实际 $d_{a,k}(h)$ 有 $11-a-k$ 位，相对普适 $7-a-k$ 多四位。Norm1/13原轨保证每个大 $n$ 的 $d_{1,3},d_{2,3}$ 至少一个非零。

仍须将这两原行放进真正共同横向 minor。相对同大导子的半节点收益 $12\log2\,s(s-1)+O(s^{3/2})$ 未证明优于E17全成本；两曲线都坏时作比会取消原公共尺度，不能冒充秩零单位分母情形。

## 二、其它实际原输入继续保留

**原特征零门与分歧单位格。** R1089、R1102–R1106的原一射线/紧交替标量以及 R1142–R1143 的整个 Robert 特征格均已精确。每个 $p$ 的 $\mathcal M(-1)\ne0$ 已知，仍须无穷 $p$ 的原 $p^3$ 非幂或指数上界；不能以生成元已知替代指数。R1138 的完整 étale $p^4$ 和、R1140 的 prime-order 完整四位、R1139 的固定单位、R1144 的高接触小 arch 模型，都保原门而不自动跨素数。

**原参数、积分和矩阵成本。** R1136 的非中央加权分母超线性、R1145原 first primitive分母 $36/35$、R1146常数向量 $71/35$ 均已付。固定导子全迹、完整正权四块、固定四支持、两中心 beta、真正整 Schur 和全部 Hermite 修正保留在归档。Abel 共同窗的对数分支只给 $e^{-O(s^2)}$ 尺度，不能套原离散谱；原 Robert 模 $p$ 轨有 $\gg\sqrt p$ 方向，也未控制指定中央。raw导数 Hankel 的实际 split/inert 领先量恰匹配 arch；conditional block 的各矩不能用中央总矩抵消代替。

**整个 $C_q$。** 邻题 c9c9d1e4 R1 与053b0974 R3已把充分判据扩大到所有好奇 $p$ 和任意深度。对每个有限 $S$，须在整个 $q\equiv-1\bmod 4\prod S_{odd}$ 素数级数中找到一个完整 $C_q\ne0$；旧 norm 筛非强制。或证原 $h_q$ 的平均 $\log h_q$ /某 $0<\alpha<1$ 分数矩无界。指定分项、Fricke对、固定分量、非退化高度、无界阶和一阶平均都不足。93e06dda 的固定 $p$ 最优读数与有限同步已知，不重做。

[R1154](results/R1154-the-original-tame-height-multiplier-at-every-depth.md) 对 $E_{137},E_{219}$ 分别给出所有良好惰性辅助轴和所有 $p^j$ 上的同一几何比例 $\Lambda_{p,E}$，其非零性恰表示原通常 $\Sha[p^\infty]$ 有限。两辅助素数的交叉差已含 $\gcd((q-1)/2,(r-1)/2)$ 的完整容许普通部分。尚须在无穷多个不同普通 $p$ 上证其中一条曲线的比例非零，或从原标量整除获得足够的跨素数高度约束。

**指定原点和 Gaussian 原函数。** R1135给真实原点深度非整除的无穷普通见证，但 strict Selmer 余秩仍 $1+c_p$，固定深度在原归一化中消去；须控真正全局高度分子。R1123–R1125的固定/moving原CM点独立及半长残余轨已付，仍缺指定 tame 投影的小高度非零。R1113–R1115全分支 $\mu=0$、全部 divided derivatives 非零不排中央总质量抵消；R1120第二Gaussian中心失算术性，不能免费多中心。full-tame CRT真degree0及所有原principal parts仍要付。

**完整 governing 射线与通常群。** R1122已接原解析和Artin条件，并精确给faithful whole有限群 $k^d$、原 $d=\dim\Sha(E_{137})[p]$；交集不是旧缺口，base Div仍容纳其中。R1126任意深完整迹核读原 $\Sha[p^B]$，还需同一完整格的小于既有斜率的独立上界。R1127–R1129同平面whole群与所有整块已付。R1130–R1134真实原点norm、旧线cap、全部循环方向及一例外严格方向都已构造；即使 $p^2$ cap来自原Div，也只给 $\mathrm{cor}\,\mathrm{Div}(U)[p]=pH$，与正余秩相容。必须在同一指定目标有独立norm消失与真正Div非零norm，不能混用纯因子或不同中间域。

**原其它分支。** E137 proper中央 $v_pR_{p+1}=1$ 的无穷门、E389 R1096–R1097反向轴、D4/两圈/纯轴完整范数cap、K=−7旧射线与所有计算入口均保留在完整归档。辅助变簇的通常群有限不等于固定base有限。R1110–R1117长轨、标记运输角、有限坐标独立与R1109固定塔的新角色，也不能替代原完整平均。新数学计算只用公开GitHub Actions。

每个子问题完成就接着上述尚未闭合输入，达到本题 README 的真正完成标准前继续工作。


## 指定尾端、任意行组和两原块的新入口

[四原列16位](notes/2026-12-05-a-common-nonzero-minor-with-four-original-columns-and-sixteen-local-factors.md) 的同一非零minor有普适8位、whole坏16位，标签lcm使额外height为线性。[指定最高四列](notes/2026-12-05-the-four-highest-auxiliary-columns-in-the-original-sixteen-factor-matrix.md) 更给明确删列选择、真实最近极Vandermonde非零、arch $O(M)$及分母 $O(M\log M)$。末band可恢复原离散谱，但前面三band的全部边界分母仍在，不能丢。

[任意固定行组](notes/2026-12-05-arbitrary-fixed-packets-with-a-fifth-power-tag.md) 已完整推广到所有普通 $p=6h+1$：任意固定 $r\ge2$ 仍只需标签五次，真实非零common minor普适 $2r$、whole坏 $4r$。负侧全阶nonunit误差与 $r>5$ 的行归一已严格证明。常数不对增长 $r$ 统一；仅增大 $r$ 不付净预算。

[真实单位tame分支](notes/2026-12-05-many-actual-tame-branches-have-a-unit-rank-zero-denominator.md) 给每大split $q$ 至少 $c_dq/\log q$ 个实际访问单位类，任固定 $6\mid d$、含24。非trivial两处精确Gauss关系给非零support上总 $v_\mathfrak q\le(1/4+o(1))M$，因此至少 $(3/4-o(1))M$单位；适用时还有逆角色双单位对。尚不能把此数量当所有秩零分母整或全Iwasawa lambda界。

[真实projective两块](notes/2026-12-05-a-projective-euler-matrix-for-the-original-rank-two-curve.md) 用 $R_nx_a^n,P_nx_a^n$ 从有限处完全避开逐项商的moving分子。指定谱minor和固定标签的连续平移有界缺口非零已付；一份薄Vandermonde有 $-6s^2\log s-3s^2\log\log s$。当前必须同时付显式列节点分母、选择随标签增长的非零起点、坏中央条件在同一矩阵的真实额外整除。双alternants不能在两种归一中重复记收益。global与integral在此同一矩阵接合单位角色；horizontal继续指定尾端的实际边界与低阶标量。


## 原完整判据已降到同窗两个固定有理数

[双固定有理系数](notes/2026-12-05-two-fixed-rational-coefficients-for-the-entire-original-test.md) 已完整发表并根核。$r=2$、$F=t^6$、$z=17/y^2$ 的同一三角矩阵和指定短末band functional 给固定 $A,B,C,J$，$K_0=C/A,K_1=J/A-CB/A^2$。原真实2-torsion迹使 $M_z(0)$ 在每个大ordinary split素数为单位；同一个 $\ell W$ 恰有 $-2$ 估值。因此全部窗口有 $v_p\kappa_p<4\iff v_p(K_0+pK_1)<2$，无需非异常条件、Fermat非零、CRT或按p选functional。whole坏还各给 $p^2\mid K_0,p\mid K_1$。原最近极确使 $C\ne0$，分母 $A$ 由真实局部阶保证非零。当前缺口仍是这同一个非零有理数的 $O(M\log M)$ 高度与 $O(M)$ 整除收益；前两band的完整边界不能舍去。


## 单位分支密度与第二Euler因子的下一接合

[密度一unit分支](notes/2026-12-05-unit-tame-branches-on-a-density-one-set-of-split-primes.md) 已使实际访问support占比趋一，并给至少3/4单位、双逆至少1/2，两原source共同单位至少1/2。完整模3轨道、BT平均和两处Gauss精度已核。后续必须在同一非零表达式中把这些角色转为真实有限处预算；角色数本身不给任意字典的rank drop或moving分母高度。

[第二rank0 Euler因子](notes/2026-12-05-two-rank-zero-twists-remove-two-complete-euler-progressions.md) 经公开严格central-value证书成立，$B=3A_{17}A_{2125}$ 在全部原central样本保原阈值，除稀疏异常。Euler半群仅19/31 mod60，Hankel第二项提升到 $-9s^2\log\log s$；真实两源乘积的双factorial必须计。global继续有理极限1所允许的固定壳消去/整数shift单位参考源，integral继续实际projective整格与prime标签。

双固定有理系数的half-height追加把同一共同分母缩到 $3n\log n+O(n)$，仍大于窗口收益 $O(n)$。horizontal继续完整双轴prefix与低band边界的同一净预算；不得只增加等价读门或删除边界。


## 每个连续窗都非零的原projective矩阵

[新同矩阵三项](notes/2026-12-05-a-nonzero-projective-minor-retaining-the-central-four-digits-and-both-alternants.md) 已证明B6/B30的每个d、每个u都非零；固定负实CM幂使Laplace同号，同时保持所有split处真单位dilation。central先除T_n^t，nested整幺模差和Newton列差给同一D上的双alternants、ordinary净项及whole坏增量。B6为 $(3/4)s^2\log s-O(s^2)$ 与 $6s\log s+O(s)$，B30为3/2与12。继续这一指定D的全global height；不再依赖未统一的非零平移、不把普通行与双alternant重复计费。

[纯二维原门](notes/2026-12-05-the-complete-test-in-a-two-dimensional-pure-elliptic-matrix.md) 给同一pure b矩阵的完整双prefix和 $E_{12}-5pE_{22}/4$ 四位读数；全部两轴边界保留。当前要把实际moving反对角变成同一非零cofactor的真实额外因子。

[正固定壳参考](notes/2026-12-05-a-positive-rational-reference-with-fixed-euler-shells-removed.md)、[整数shift](notes/2026-12-05-integral-shift-filtering-for-the-complete-euler-source.md) 与 [双Taylor块](notes/2026-12-05-the-archimedean-and-integral-costs-of-two-original-taylor-blocks.md) 各自的实际分母/因子数量和arch改进均已完整审核。双Taylor块的最优分离清分母存在首阶差；global已转原五行和单factorial半极两源的同一Gram紧height，不再仅调双factor参数。

邻题053b的R28完整usual Fitting、R29 hypergeometric与完整germ补篇，及c9的R29 squarefree二次式已定位；它们仍保留原跨素数低估值seed缺口。原所有C_q与norm任务继续开启。

## 忠实一次矩与完整二次权的原余数

[R1155](results/R1155-faithful-first-moments-and-complete-integral-quadratic-lifts.md) 已对固定合法级数中的相对密度一辅助素数证明两个真实模符号坐标的忠实 Fourier 均方下界，并给出完整二次权整数提升的 $n^4q$ 均方。其所有提升模 $n$ 恰为单位平方乘原 $C_q$；但大整数可能全部整除 $n$。下一步须利用同一整和的算术结构排除这种整除，或直接使完整类的阶在单一合法级数中具有无界平均，不能把复值非零换成指定有限位非零。


## 同一真实 Manin 前段和完整尾项

[R1156](results/R1156-the-actual-fixed-manin-sector-at-every-large-study-prime.md) 已从原双坐标证书固定 $ut\le60538$ 的全部真实链，利用抛物周期及实际 Kummer 向量，在每个充分大的研究 $p$ 上给出双非零的前段，并证明单一固定辅助级数内其平均对数阶无界。完整类另含 $ut>60538$ 的原尾项；whole 失败会迫两段相反。下一步须在同一完整和内排除这种抵消，或把原完整类的阶下界直接做出来；不能将前段代替完整 $C_q$。


## R1157–R1172 的完整接续

这一段的逐条原公式、全部限制与未闭缺口逐字保存在 [截至R1181的完整open](notes/2026-12-06-open-through-r1181.md)，各结果证明仍在 results 中。实际 split/inert 中央分子、2/3/17 内容及 Smith 原层已付；有限阶深除、新分母、复忠实投影与相邻 Selmer 条件均不得替代原指定标量。剩余问题继续为：同一个非零原数的净高度上界，或无穷不同p上指定原Heegner/混合导数非零。所有旧分支仍开启。

## R1173–R1185 的完整接续

这一段全部原对象、精确费用和未闭门逐字保存于 [截至R1194的open](notes/2026-12-06-open-through-r1194.md)。原λ₁不能用辅助λ₅替代；原Heegner全深非零、真实双log二次项以及同一数的净高度仍待支付。已证复首矩、固定窗比值、完整群环本原与多条辅助斜率均不作横向指定系数非零。各旧分支仍开启。

## R1186 后的原门

[只会在当素中央权出现的大分母与全部深度](results/R1186-sieved-primitives-and-the-same-primes-central-denominators.md) 已登记。现在已无未控的大非中央分母；须对这个明确的真实序列证明超过误差的lcm增长，或直接给无穷大分母。原order/type、有限phase能量和非D-finite性质不构成该算术下界，继续精确theta准周期及原CM标记的输入。


## R1187 后的原门

[原秩零截面的简单flex与固定秩至少二的E44217](results/R1187-a-fixed-rank-at-least-two-curve-from-the-simple-flex.md) 已登记。新固定曲线和原E17可组成允许的有限族，但三处简单权零与可调的空间一次切向均不付ordinary weight导数。继续两rank2/两rank0真实四源的multiplicative关系，所有Taylor卷积及非单位条带必须保留。


## R1188 后的原门

[原双离散对数的固定层权一截面](results/R1188-the-original-double-logarithm-on-a-fixed-level-eisenstein-section.md) 已登记。固定层截面在原端点的非零比例趋1已付；仍须证明同一原两log加权和M(q1,q2)在无穷研究p非零，单项非零、PGL重标或无权Hecke谱均不付此门。


## R1189 后的原门

[原双log的固定整数Brandt源与多非零斜率](results/R1189-the-fixed-integral-brandt-source-and-many-original-nonzero-slopes.md) 已登记。已把原M精确置于固定整数源，并证明无穷p的完整群环本原及无界多个真非零斜率。仍必须把某原非零混合二项式系数压到指定(1,1)；全部斜率的复非零及非零cell均不排除统一元四阶以上消失。单q带log算子可能升level，不能无证明当作固定Brandt矩阵。


## R1190 后的原门

[原中央分子的固定层全纯形式与普通全深log-theta](results/R1190-genuine-fixed-level-modular-inputs-at-both-central-primes.md) 已登记。现在两种研究素数都落在真实固定层、同一标记上的明确模形式评价。需在无穷惰p证明C_p的该CM值非零，或在无穷split p证明原全精度log-theta的该点评价非零；形式非零、全局q展开非零和不存在有限unit函数表达均不能替代单点门。


## R1191 后的原门

[四个真实来源的权一Mehler转换与CM权方向](results/R1191-the-four-real-sources-mehler-transform-and-two-cm-weight-directions.md) 已登记。固定有限族E17/E44217的主门现在可读成正密度射线分裂p上一个指定CM点评价的非零。此差切向具有无穷多个Qbar线性独立Fourier系数，仍可能在该点消失；需要单标记非零而非全局向量非零或错误有限阶Kronecker类型。


## R1192 后的原门

[同一个Eisenstein整数上的原两环类对数](results/R1192-the-two-original-ring-class-logs-on-one-eisenstein-integer.md) 已登记。原标记已由同一个全局Eisenstein整数ab在两个惰素处读取，旧向量只在固定模数上变化。仍须证明这一个真实带权范数壳和在无穷研究p非零；固定整数W、普通Brandt邻接和复非零不直接给其模p混合二次项。


## R1193 后的原门

[原第一wild射线谱的统一高度下界](results/R1193-the-uniform-height-obstruction-for-the-true-first-wild-spectrum.md) 已登记。此实际下界排除用同一第一wild标量的RMS<1获得大p非零矛盾；它不排几何均值、较深层或真实rankzero源系数的迹。当前正在对原S/H3的同标记交叉谱证明有理中心迹的非零与小绝对值，尚未完成。


## R1194 后的原门

[固定旧向量与单一S3 theta的原双对数卷积](results/R1194-the-fixed-old-brandt-vector-and-one-s3-theta-convolution.md) 已登记。固定原W已完全归为至多八个有理旧常数及唯一S3 theta的两扭；仍须原二阶加法卷积在无穷研究p非零。Galois张量分解、完整卷积复非零及反演实性不能替代指定二阶系数。继续核同一旧左线的真rank1 companion E17⁴与跨辅助素位右线传递。


## R1195 后的原门

[原两源中心有理迹及其固定全分母](results/R1195-the-original-centered-rational-trace-and-its-fixed-denominator.md) 已登记。非p费用现为同一明确固定常数，第一wild真实中心整数在whole坏时被p整除。仍需证明其精确反对称谱非零并有某个非零中心迹绝对值<p/C；改生成元的检测不是这两个命题的证明。进一步核真实U(2)有限状态及其Fermat-quotient带权和，保持同一trace。


## R1196 后的原门

[固定有限CM检测与原四源的一次Hecke边界](results/R1196-finite-marked-cm-detection-and-the-actual-one-hecke-boundary.md) 已登记。有限标记的非零尚不是固定秩二Q曲线的usual判据。当前校准原old ξ的norm-one线、共同Dirichlet扭与真toric Ψ，以及conductor14纯三次组；不得以满层标记或非平凡角色平均自动保留经典Hecke右端。任何新族都须原相位、所有old包、局部标记和独立非零同时支付。


## R1197 后的原门

[固定conductor-14六扭族的严格秩与有理点](results/R1197-certified-ranks-and-points-for-the-fixed-conductor-fourteen-family.md) 已登记。固定候选族已具严格秩数据，仍要把原CM非零检测及全部旧包、相位和局部条件转回该有限Q曲线族。纯三次配对的秩为(2,0),(1,1),(0,2)，不能仅凭表便认扭向或保持Hecke独立非零。当前继续匹配Yang/Wigner实际toric输入与原分项卷积。


## R1198 后的原门

[两原测度的固定幺正树值与准确中心权](results/R1198-the-fixed-unitary-tree-values-of-the-two-original-measures.md) 已登记。真实原中心现在是固定有限值集在p²层的一个指定带权和。有限状态、非加权Hecke递推或逐斜率反对称非零仍不支付tame平均后的中心非零及小绝对值；继续核实际全局JL谱及同一中心权，不以范围有限偷换符号分布。


## R1199 后的原门

[两条固定秩一探针在原旧二维空间张满](results/R1199-two-fixed-rank-one-probes-in-the-original-old-plane.md) 已登记。真实单惰素probe已不需小q筛或预设复非零，但仍须将同一原双惰素卷积X或Y接到这两次检测。旧2处完整Hom零排除直接三乘积；换测试向量不消除此障碍。


## R1200 后的原门

[原两完整卷积不能相消与秩零邻的独立检测](results/R1200-the-two-original-convolutions-cannot-cancel.md) 已登记。原X与Y之间的抵消已排除，各完整卷积内部非零仍缺。M3/M5的独立控制仅支付三次旧右线；四条目Waldsp关系容许原M1=0且矩阵可逆，不能把非零旧矩阵或异端j奇乘积当原entry。


## R1201 后的原门

[原树的完整E289谱与真实反对称斜率](results/R1201-the-actual-e289-jacquet-langlands-tree-and-antisymmetric-slopes.md) 已登记。原η的两个Hecke因子仍是E17与E4913，E289有理rank1点不在该η分量。逐斜率正密度非零不推出先tame求和再中心wild加权的原Z非零；继续精确Fermat权或新同对象算术。


## R1202 后的原门

[原中心首位的两个真实谐和theta系数](results/R1202-the-original-center-as-two-harmonic-theta-coefficients.md) 已登记。两个同一原对象theta系数的和仍待无限p非零。谐和theta的全局非零、正密度单斜率、未除p的积分系数或改变旧selector均不能替代该指定差商系数。


## R1203 后的原门

[原中心首位降到固定层权p+1](results/R1203-the-original-center-in-weight-p-plus-one.md) 已登记。权已从3p−1降为p+1，原a_p加a_1仍需无限p非零。不能由固定层、模形式的某系数非零或q展开整体内容代替这两个带实际旧右移的指定系数。


## R1204 后的原门

[完整Y的同一乘法类在密度一第二导子有大量非零赋值](results/R1204-many-nonzero-valuations-in-the-full-original-y-class.md) 已登记。U随指定q₂变化；全局非p次幂及大量素支撑不能用固定Kummer域Chebotarev推出它在该q₂的非p幂剩余。现在缺的是同一完整U的指定q₂读数非零，而不是更多独立支撑项。


## R1205 后的原门

[全原Mellin导数在固定E289权二线上的精确收敛](results/R1205-the-full-original-mellin-derivative-on-the-fixed-e289-line.md) 已登记。原whole坏等价删固定坏位后Q的零常数形式原函数系数有界，且此时全在p²Z_p。新定理精确识别同一个原导数，未证明其无限p非零；仍须同原CM角色的算术非消失，不能拿固定形式非零代标量。


## R1206 后的原门

[原Gaussian范五CM值严格非零及其完整高阶旧谱](results/R1206-the-nonzero-original-gaussian-cm-value-at-five-and-its-exact-old-spectrum.md) 已登记。固定经典指定CM值已非零，但其非零全来自旧137的高阶角色。保持同一split torus的重标、正规化子或Galois共轭均不能返回原有理quartic部分；继续真正非交换标记或其它有通常局部条件比较的原源。


## R1207 后的原门

[原完整标量的双全p剔除等权CM切向及实际点对数零列](results/R1207-the-original-scalar-through-two-fully-depleted-cm-theta-factors.md) 已登记。两方向切向及全Frobenius归一仍须实际算术比较。Darmon–Lauder的对应导数命题是猜想，且此原CM分量的点log行列式已严格退化；它既不能给普通原标量非零，也不能判该单一标量为零。


## R1208 后的原门

[同一分歧CM求值的原二阶、秩零标定及秩一交叉周期](results/R1208-one-ramified-cm-evaluation-for-the-original-and-rank-one-cross-periods.md) 已登记。两交叉秩一单位与原ρ,++二阶单位已在同一模型精确并列，但旧六标签和全局j同时翻两符号只给分块关系，尚不能推出原格非零。继续同一theta-null的真实加法恒等式及整极化比较。


## R1209 后的原门

[原物理框中任意有限有理六次扭族的完整tensor障碍](results/R1209-the-full-original-frame-obstruction-to-any-finite-rational-sextic-family.md) 已登记。此结论排除的是完整test function在同一Hermitian线和同一紧环面中的有限族线性表示。不同真实CM标记、非单射theta求和后的恒等式及更换原源仍开放；不把完整tensor障碍升级为所有算术比较不可能。
