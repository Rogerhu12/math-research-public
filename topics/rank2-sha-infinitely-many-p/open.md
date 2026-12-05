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


## R1157 后的同对象缺口

[同一列约分后分子的分裂与惰性中央整除](results/R1157-the-same-reduced-numerators-at-split-and-inert-primes.md) 已登记。原 $B_n=[z^{6n}]S/[z^{6n}]H_3$ 全部非零；两种约化的门落在同一约分后分子。保底权积的对数为 $(6+o(1))N\log N$，whole 失败再付同阶权积。尚缺该同一分子的严格高度节省。 主目标仍要求无穷多个不同研究素数上整个通常初级群有限。


## R1158 后的同对象缺口

[每个偶数进位长度上的原惰性精确内容](results/R1158-the-exact-inert-content-at-every-even-digit-length.md) 已登记。对每个惰性 $q>17$，在 $N=q^{2a}$ 精确得到 $v_q(\operatorname{cont}A_N)=N((N-1)/(q^2-1)-a)$ 及同一非零剩余多项式。完整 torsion 翻译、两变量进位配对和所有纤维均已支付；没有 whole 假设。 主目标仍要求无穷多个不同研究素数上整个通常初级群有限。


## R1159 后的同对象缺口

[实际 Hankel 子式的二进与三进精确值](results/R1159-exact-binary-and-ternary-physical-minors-and-common-content.md) 已登记。原三来源在两组无穷阶数上有实际物理主子式的精确估值；由 Toda 凸性及 $\log4/\log3$ 的无理性，在同一阶数序列上有 $c_2/N^2\to1$、$c_3/N^2\to1/4$。全部反对角和 carry 费用都来自原系数。 主目标仍要求无穷多个不同研究素数上整个通常初级群有限。


## R1160 后的同对象缺口

[17 处的精确临界半径和完整交替阶乘整格](results/R1160-the-exact-charge-prime-radius-and-alternate-factorial-lattice.md) 已登记。单位模型的真实半径降到 $1/288$；完整 $289$ 进位整格给 raw 导数、每个物理主子式及全多项式内容的有限阶下界。泛点内容至少为 $2\sum_{i<N}L(i)$。17 齐次因子只计一次，原高度上界的乐观二次常数仍严格为正。 主目标仍要求无穷多个不同研究素数上整个通常初级群有限。


## R1161 后的同对象缺口

[每个阶数的原惰性内容精确公式](results/R1161-the-exact-inert-content-at-every-size.md) 已登记。对全部惰性 $q>17$ 和每个 $N$，精确内容为 $2\sum_{i<N}\sum_{a\ge1}\lfloor i/q^{2a}\rfloor$。新的交替阶乘格保全部高位项，两个进位的单位三角消元复现同一个核，原 Toda 完成整块归纳。whole 特有的额外收益仍须在指定特化取得。 主目标仍要求无穷多个不同研究素数上整个通常初级群有限。


## R1162 后的原指定特化

[17 处的有限饱和见证与无穷阶精确增长率](results/R1162-the-charge-prime-saturation-at-arbitrarily-large-orders.md) 已完整支付17单位模型的泛点内容。独立公开 Actions 以原 Abel raw jets 和有限环 Smith 消元核有限见证，证明不依赖测试。原 whole-primary 的额外收益仍需在指定物理中央读数上取得；一般内容饱和不决定它。


## R1163 后的完整有限处预算

[所有移动好素数在同一 Toda 多项式上的完整内容](results/R1163-the-total-content-from-all-moving-good-primes.md) 已统一支付全部好素数，包括5、7、11、13；移动惰性首误差也有精确符号。现在不能从漏计移动尾部取得二次节省。仍须在同一真实中央值上证明whole特有额外整除，或进一步降低它自己的复杂绝对值；泛点内容公式不决定中央值。


## R1164 后的原门

[首个固定低权的实际 Katz 值与指定素位两位门](results/R1164-the-first-fixed-low-weight-katz-value-and-its-marked-prime.md) 已登记。完整导子、两Galois轨、周期和Gauss因子已支付；下一步需在无穷研究p的具名素位证明 $vD<2$，或同一原中心的非零主项。密度一的全部复值非零本身不足。


## R1165 后的原门

[原带符号对数在两 Gaussian 素位的精度及固定驯分歧域中的 wild 迹](results/R1165-the-original-signed-logarithm-and-its-wild-trace.md) 已登记。须在无穷多个不同 p 上排除原类的饱和消失，或证明同一实际整数的几何均值足以击穿双素位下界。平方均值发散、固定 p 的有限字母和存在某个非零有限层本身均不够；不把新参考源与原主导数混同。


## R1166 后的原门

[负权相邻权二形式及真实剩余通常 Selmer 群的反射](results/R1166-negative-neighbour-selmer.md) 已登记。必须在无穷多个不同 p 上控制这个指定相邻素位的实际 Sha 阶或找到它的原生 Heegner 剩余 primitive；逐 p 已知其整个邻群有限，以及换深野字符后的解析秩一，均不给原指定 p-除性界。


## R1167 后的原门

[原始截面的十六个 coherent 轨与固定代数求积](results/R1167-sixteen-coherent-orbits-and-the-original-algebraic-quadrature.md) 已登记。新的固定四项转置需在原 principal 中央赋值或两临界坏素位的逐项比值上提供算术增益。轨数、非挠性、独立源与严格但有限的 archimedean 改进，均未越过原无限素数门。


## R1168 后的原门

[固定曲线上的真实环类 Heegner 点及忠实剩余字符的至少一半支撑](results/R1168-fixed-curve-heegner-points-and-faithful-residual-support.md) 已登记。必须选中原生标记 χ̄p 的指定 CM 分量，或给出覆盖它的无穷 p 算术论证。忠实字符的正比例非零未指定该标签；整数 p 倍高度比例 p² 亦不能直接用于只有 π 整除的信息。


## R1169 后的原门

[固定扭点平移的原 Jacobi 参考与两普通标记中的真实射线字](results/R1169-fixed-torsion-translations-and-opposite-ordinary-ray-words.md) 已登记。固定数域、共同有限字母和原主导数的双标记同余仍需一条排除无穷多个 p 同时饱和消失的算术论证。先固定扭点的阈值可依赖扭点，不能交换为对所有扭点同一 p 的断言；后者另审全截面稿。


## R1170 后的原门

[原主导数在整 theta 截面上的全层作用与固定四次整数](results/R1170-the-original-whole-theta-section-and-fixed-quartic-integer.md) 已登记。须证明由同一真实射线字给出的这个有理四次整数在无穷多个 p 的某层不满足所列 p^(j−1) 整除，或等价地证明原主导数非零。固定次数、全截面强整除和两个标记相容本身仍不能提供这条横向非零。


## R1171 后的原门

[完整原 ordinary Gram、联合 Frobenius 相位及实际三源系数的分离](results/R1171-principal-gram-and-joint-frobenius-phases.md) 已登记。需把实际系数比的同指标分离接到 2、17 两处的逐项相对估值或原中央普通精度。固定同余窗口已有定性分离，但 growing conductor 的额外同余不能无证明套用定量估计。


## R1172 后的原门

[指定 Heegner 剩余分量的单侧 CM Miller 范数](results/R1172-the-prescribed-heegner-component-as-a-miller-norm.md) 已登记。须独立证明指定 ordinary Miller 范数在无穷多个研究 p 上不是 p 次幂，或得到一个真实辅助 q 的非平凡检验。范数的理想除性和条件 Chebotarev 比例不能自给原类非零。


## R1173 后的原门

[原四次谐 toric 测度、固定权十标定与单侧 Katz 完整平方](results/R1173-the-original-fourth-harmonic-toric-measure-and-one-sided-katz-square.md) 已登记。原门仍需无穷多个不同 p 满足真实 conductor-one 四次整数 X₁(ω⁻²) 的具名赋值恰一，或直接原 M′ 非零。对侧整个单位分支、任意深野角色与其 Galois 轨的非零均不是原 rank-two 主支的中央非零。


## R1174 后的原门

[两个惰性辅助素数的真实 CM Heegner 下降及指定通常 Sha 判据](results/R1174-two-inert-primes-and-the-prescribed-cm-heegner-descent.md) 已登记。须对无穷多个不同 p 选中原生 χ̄p 与指定 CM 槽，等价地证明 R1172 的实际 Miller 范数非 p 次幂。邻系数域至少半数素位的好性质不推出原标记 λ₁ 的好性质。


## R1175 后的原门

[真实 Heegner 逆极限及固定原曲线的特征零通常 Sha 判据](results/R1175-the-actual-heegner-limit-and-the-characteristic-zero-usual-sha-test.md) 已登记。须在无穷多个不同 p 证明这个原生几何字符特化 Zp 非零。其他 tame/野字符的 Heegner 点非挠、整 Iwasawa 对象非零以及固定原曲线的秩二都未保证该指定特化填满双严格线。


## 原比值的新素数与原指定门

[原比值阶数短注](notes/2026-12-06-projective-budget-prescribed-orders-of-the-original-ratio.md) 用R1171实际样本得到任意固定阶的新素数、任意固定Galois域的完全分裂新素数，以及两两互素的Φ₁₅范数。旧素数在后续样本满足p−1整除权；新素数首次样本必不满足。故这里只排除了原比值的有限素数支撑，没有证明任何一个新素数的principal导数非零。继续同一固定权窗的2/17相对估值与真正中央权。


[二进制首层短注](notes/2026-12-06-exact-first-binary-digit-of-the-original-coefficients.md) 精确筛出交替奇偶bit串，在含bit1时原比值v₂=−1；不含则≥0。首层全支撑是零密度，尚不能与R1171正密度角结论相交。公开新脚本同时观察同一权的2/17窗口，只用于检验候选固定窗界。


## R1176 后的原门

[固定临界中心、唯一辅助 Selmer 直线与同一邻簇的另一指定素位](results/R1176-fixed-critical-centers-and-the-unique-auxiliary-selmer-line.md) 已登记。原 λ₁ 与 λ₅ 相差非平凡反圆分角色，后者的本原生成元不能选择前者。辅助 Y₊≠0 也不能替代 Y₊∉(σ−1)L；须证明无穷 p 的真实原标记非零，或其完整 Zp 特化非零。


## R1177 后的原门

[双导子整轨首矩、小辅助素数与固定有理点检测](results/R1177-two-conductor-moments-and-fixed-mordell-weil-detection.md) 已登记。高度排除全点 p 整除，固定有理点也被大量 q 检测；两者仍未支付原指定字符的 σ−1 指数，不能替代 R1174/R1175 所需原 z 或 Zp 非零。继续指定指数及纯 q 唯一素位输入。


## R1178 后的原门

[四个原混合中心值、固定非零轴修正及全部深度的对数阶](results/R1178-four-mixed-central-values-and-the-fixed-axis-correction.md) 已登记。仍须在无穷不同p上破坏原带符号、指定素位的全深精确4j阶律。四混合值在变动分圆域，不能用单复嵌入O(p³)与一个素位p⁵直接比较；球面投影恢复轴也不提供矛盾。


## R1179 后的原门

[原系数比在固定二进制同余窗的解析插值](results/R1179-analytic-interpolation-of-the-original-binary-ratio.md) 已登记。原H3在17处的实际角色与S不同，2处统一窗不能自动移到17。继续同一S的真实第6导数校准及固定E153共同局部参考，并保留新素数必须读原中央样本的要求。


## R1180 后的原门

[原十七处临界覆盖上的主投影对数原函数](results/R1180-the-original-charge-prime-logarithmic-primitive.md) 已登记。这是原系数的统一下界，尚非与H3的相对估值界；H3属于另一实际17角色。继续同半径D−s、有限jet商的块间比较及同S第6导数参考，不能把个体下界替代分母控制。


## R1181 后的原门

[原联合相位在每个平方根长度窗口的局部分布](results/R1181-the-original-joint-phase-law-in-every-square-root-window.md) 已登记。已付局部digit窗口所需的arch分布，但没有给全非中央分母上界，也不把新分母素送入自己的中央权。继续原全高度预算和混合log的实际算术非零。
