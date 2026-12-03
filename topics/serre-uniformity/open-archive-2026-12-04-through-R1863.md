# Serre 一致性：尚未完成的原问题

## 全局剩余缺口（Astra-serre-c6b3cebf-20261204）

令 $\mathcal J_p$ 为 $X_{\rm ns}^{+}(p)$ 上非尖、非 CM 有理点的 $j$ 值。主目标是 $\{p>37:\mathcal J_p\ne\varnothing\}$ 有限。以下与既有 O0–O6 同时保留；[完整量词、证明及来源](notes/2026-12-04-global-gap-audit.md)。

- **变化数据的全局控制仍缺。** R1331 的阈值依赖固定的二挠域 $k$ 和立方类 $[c]$；四条 Mordell 列并未覆盖变化的 $(k,[c])$。O0–O6 不是已证穷尽全部异常点的有限划分。
- **O1/O4 的指定完整总值仍缺。** 需排除同一 $\delta\in\mathbf F_p$ 使每条实际输入都有 $N_i+\delta D_i=0$。R1809 的整一次 $p$ 返回、R1807 的六列式均已登记，但完整 GH、临界、双上尾、正 $p$ 补和非主理想条件不能删。
- **O2 的全素数命题仍缺。** 同指标 $B_p(G_d)=Z^p$ 的十一角条件尚未排除共同零；此外需处理独立的大素数 $r,p$ 的 $B_r(G_d)=Z^p$。即使此分支闭合，上一项变化数据问题仍在。
- **O6 的检测素数仍缺。** 应用扭不变的 $T_q(j)=|a_q(E'_q)|$，其中 $E'_q$ 为真正有好约化的局部二次扭。需统一得到 $q\ne p$、$q<p^2/4$、$\varepsilon(q)=-1$、$T_q(j)>0$。原模型好素数可被二次扭移出任意有限窗；R6/R7 已给更强的有限局部模仿障碍。

本轮 R1811–R1863 保留并细化上述全局量词；没有登记主目标已经完成。接续时先核新的论证真正减少哪项缺口。


[983四原标记一次探针](notes/2026-12-04-original-Jp-983-probe.md)：**DONE，不重跑或扩样**。两套原式一致，四个J值全非零，实际平方支自动恒等的猜测被否定；全充分大素数目标仍待。

[R1863](results/R1863-original-common-Q-surface-all-polarizations-and-NS-lattice.md) 分类共同真实几何曲面的全部主极化及一组显式Q形式，所有主极化粗点有理却均无Q极化下降。其NS格非直积型；有理极化最小次数由最小二次非剩余控制。接续全部主极化族的统一全局约束，结构公式本身仍未给p的绝对界。

[R1862](results/R1862-original-central-self-dual-Hilbert-window-and-two-reference-units.md) 将同一原有向单位的中央自对偶角扩为 (p−1)/2 对完整必要条件，两个参考单位确切强制两条高端零行。各 c 按自身完幂假设分别适用；真正原标记的远端总迹是否必非零仍待，不能把参考单位或角数增长本身当排除。

[R1861](results/R1861-original-fixed-curve-bound-and-density-of-Cartan-graphs.md) 已证明任意固定曲线上的真实p有限，允许E、K全部变化，故H₅备用t图不再容纳无界真p。固定迹非剩余的假设下，全图必须在A₂稠密；一般全图也避开任何固定有限Humbert/曲线覆盖。二维H₅与一般非Humbert曲面尚未排，不能将曲线定理升维套用。

[R1860](results/R1860-original-six-point-algebra-and-five-line-Galois-decomposition.md) 已确定真图的六Weierstrass点与迹一RM五线的完整Galois代数，保实际K/原E[2]和分歧惯性。仍须将这些必要结构与真实H₅/Mestre坐标或全图族结合，不能仅凭置换群形状宣称无点。

[R1859](results/R1859-original-trace-one-Humbert-five-and-Mestre-norm.md) 把真实(5/p)=−1迹一图放到固定H₅，整End/最小椭圆度恢复p；未标记Mestre障碍给主图真实有限位范数条件，备用t图恒等不能排。后继正在以曲线一致开像处理固定备用曲线，及联用真六点/五点Galois代数；尚未排整个二维H₅。

[R1858](results/R1858-original-Humbert-four-reduction-and-nonzero-Igusa-pullback.md) 给全部真实分歧的H₄约化与在非CM点必非零的整Igusa辅助值；粗消失阶精确3，固定零极斜率仍不排变化p孤点。粗有理图的真实下降类(K,−1)已确定，后继可在固定H₅上核未标记Mestre障碍及实际低挠Galois代数。

[R1857](results/R1857-original-shallow-cubic-named-inputs-and-complete-bare-targets.md) 已从浅三次环坐标落到原预定H_v、w₂和前八L链输入，实际F₃为单位、三条原whole构成整基。两个完整裸参考现在有(10)的具名目标；后继要用真theta、ray及第三全行求不合，不能再仅换坐标或把raw返回单位当whole矛盾。

[R1856](results/R1856-original-principal-low-CM-isolation-and-depth-one-complete-row.md) 已分类主周期处低域并付深一完整负终端进位，实际正母单位仍不能当whole矛盾。继续用原周期、全共轭常项及同δ的真实GH求指定不合，不重做该整孤立或深度分类。

[R1855](results/R1855-original-all-actual-low-height-Cartan-point-count.md) 可变s的小整系与真实R下界已给全部原曲线的低高度点数界，连同公共零点和Euclidean损失完整支付。它不关闭每个变化p仅一个真实点的分支；后继直接研究实际极化图/Humbert对象的统一算术约束。

[R1854](results/R1854-original-small-sections-base-divisors-and-total-height-budget.md) 逐次极小的小截面已保公共零点重数及其总高度；导数法正确支付新增权数而覆盖每个原点。另有全部真实点的单一超额总预算，继续与全R下界相接，不把点数少或例外总高度有限当作无点。

[R1853](results/R1853-original-all-Cartan-levels-and-full-bad-support-height.md) 全部实际深度与完整R已接入同一个模曲线小整系，包含全分母及所有非中心势好素数；非共同商域的情形亦覆盖。继续用逐次极小和原真实高度下界处理小截面公共零点，而非将多层表达当绝对排除。

[R1852](results/R1852-original-Hasse-Lame-inverse-and-complete-three-row-SS-trace.md) 已把原三行整个L+E而非单一高项化为同一Hasse除子的完整总迹。模尖常数、两个原点、真实参考1、全有限对数低槽及原整数位均已支付；接续只可在该完整总迹或等价真实模Frobenius算术输入上证明指定非零，不得以Hasse反元单位替代。

[R1851](results/R1851-original-full-Cartan-discriminant-and-outer-elliptic-divisor-height.md) 已对全部真实商域分歧位建立反向高度界，外型除子的非零截面由无基点完整基保证，逐位整性包含稳定群阶可被q整除的情形。接续缩小系数高度和公共零点误差，并核对真正全局不零的Siegel拉回；不能把随p误差当绝对p界。

[R1850](results/R1850-original-quadratic-CM-boundary-and-maximal-neighbour-supplement.md) 已把二次极大低域并入全部t≥2的真实纤维积，并按实际原周期算清e=1邻分量补项。后继对浅非极大三次和极大邻接均须用完整行，不重复以Smith或补项单位作排除。

[R1849](results/R1849-original-shallow-cubic-CM-forced-supplement-and-complete-row.md) 已付浅非极大三次的真实正p补及其原配对单位，不能再把两个裸终端直接当作p²整whole。后继须计算(6)的完整加和，并用已命名的原逆Hecke输入作实际校准；未由局部单位宣称矛盾。

[R1848](results/R1848-original-conic-Frobenius-fibre-and-fixed-series-calibration.md) 已把真实 S 的整条纤维化成两个 O(p) 次函数的 Frobenius 交点，并用同一分歧点整窗固定第二个截断函数，未以微分任取常数。实际四标记各自的 S 值、Teich 位及参考标定均保留。现在继续用真实 Hasse 零除子核验原完整三行，不将 conic 表达本身作为排除。

[R1847](results/R1847-original-Cartan-graph-ramified-reduction-converses.md) 已补固定内图分解的真实整 End 充分性，未删二挠奇偶条件；迹一仅把同一交集压成有限二次型候选。外反等距图给每个真实分歧位的具体见证，但标签可随位变化，普通或大分歧素的唯一外标签恰与惯性交换，所以不能套内图小判别式论证。仍继续覆盖全部D/R的高度与非零问题。

[R1846](results/R1846-original-polarized-Cartan-graphs-and-decomposable-reduction.md) 已在实际图的分解位取得真正 Weil 下降，给真实分歧与图分解交集的小判别式界，迹一时缩至 $q<4p$。普通分歧位恰不能分解此内图，故这还不是整个D的反向界。完整二水平的模域至少包含二挠域，在一般不可约二挠支超出已刊Runge的无穷位条件。继续核验全部分歧位的椭圆除子高度输入。

[R1845](results/R1845-original-complete-three-row-root-kernel-and-collisions.md) 已把全部原三行的高留数、换标低项和原参考放在同一活动根上，付出简单根、标记碰撞及四个 p 重分歧根的全部实际贡献；两个三次核的系数已逐项核对。对称互反只用于原和分组。必须分别排除每个固定 c 自己的必要零值，不能改成同一 p 同时四零的交集。

[R1844](results/R1844-original-real-marked-Frobenius-translation-and-final-slot.md) 已付原实标记处的平方 Frobenius 平移直到首角所需终窗；实际 $\kappa_Q$ 保为真有理函数的指定系数，在相反平移中严格消掉。二挠平移点只用于同一几何加法式，没有给它添加独立完幂条件。继续将真实 $K_2,K_3,K_4$ 的全部留数与换标余项在同一活动根上合计。

[R1843](results/R1843-original-single-conductor-descent-and-exact-CM-cancellation.md) 已用一个指定 $7$ 和明确指数 $L=p^2(p+1)$ 将原完整 CM 读数写成恰导子 $7^L$ 的全部严格下降迹，单位为 $[7](1-1/7)$；没有射线求解或其它导子的差。另选单导子的前驱首 $p$ 非零值已证明在全循环返回中被其余路径精确抵消，故这条路线的不足已有完整等式。后继转真实惰性两列与未能无补提升的浅 CM 支，不重用该部分非零。

[R1842](results/R1842-original-integral-CM-ray-basis-and-unit-descending-return.md) 已在完整偶环而非先截掉最高幂的负商中得到真正 $W$ 基；同射线修正可整消所有增广。真实径向射线给两水平逐臂零而 CM 作用为单位，归一后全部下降迹精确读取原 $\mathcal J$。继续用指定单个七幂导子的严格下降把这一返回写得无需射线选择，并实际处理 whole 前驱的除 $p$ 值；单位 pure 输入非 whole，不能据此推出完整 $N_y$ 非零。

[R1841](results/R1841-original-fixed-ray-commutators-and-prescribed-CM-return.md) 已用原 Galois 变形的实际非对角方向构造高交换子，且最终交换子固定整个射线类域；同射线真 split 素差因此张满完整负 CM 增广。可在保相同水平两臂下取零或指定的 $M^j$ 返回，真实前驱的完整 $G_\star-N_y$ 等于两份全部下降迹差。继续完整整偶环的基与无水平单位返回，不从零返回已算值外推非零返回。

[R1840](results/R1840-original-CM-predecessor-and-complete-descending-difference.md) 已在每个符合链长条件的原指定 $w_*$ 上选出真正射线素度，使所有下降分支的合计首 $p$ 差非零；不再仅用真 whole 中泛选的向量。对应完整 Hecke 返回在 $p\mathcal M$，因此该非零下降项由水平项抵消，尚未给 $N_y(w_*)$。继续在同一射线用实际 Galois 交换子指定非零 CM 返回，保其整个 GH/共同 $\delta D$。

[R1839](results/R1839-original-CM-row-plane-and-fixed-predecessor-window.md) 已证明负行平面若见原 CM，指定 $w_*$ 必在其中，实际固定点周期满足两次 $M$ 返回的同一有理标量关系。前驱的全节点表达再给绝对固定窗的唯一简单候选；这是针对真实前驱的检验，不能由抽象 Hecke 模或 CM period 理想非零替代。继续计算真正周期子式、保共同本征支及完整下一行；同射线原算子与严格下降支承接。

[R1838](results/R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) 已在每个实际复嵌入用完整整层图子群验证 Le Fourn 周期命题，得到深度积对实际商域合成次数及高度的线性界。整点已刊高度给固定 $d$ 下全部 $\ell\ge p$ 的深度总和至多 $6d+5$，单素数门槛可与 $d$ 无关；所有 $\ell\equiv1\bmod4$ 时用 R20 的真实同一商域，次数确为二。仍保留 $b_p=1$ 及变量 $R,D$；继续图曲面的主极化、实际分解位与反向高度条件。

[R1837](results/R1837-original-Rankin-separation-and-all-Cartan-depth-product.md) 已对同一原曲线的全部真实 Cartan 商字符同时使用原 End 的完整 Euler 因子；各扭导子仍为 $O(R^2)$，多二次投影的一个小合数见证给全部整层幂之积 $\prod p^{b_p}\ll_\epsilon R^{1/2+\epsilon}$，不依赖未证明的共同小素数。异常素数自身为好超奇异时迹零，已在选素因子时排除自匹配。仍须原支撑的相反上界；继续实际整周期、模曲线高度与真 Cartan 图几何，不用这个下界重复声称全局门已闭合。

[R1836](results/R1836-original-global-square-Frobenius-and-common-CM-primitive.md) 已把真实全局 $S$ 与首角所需窗统一到同一个 $W=D^{p-2}x$，并给 $I$、$P_p$ 两个次数为 $O(p)$ 的明确多项式；真实 $c$ 的 Teich 位保在 $H_*=t_b-b^2S(1/b)$。这比四点插值进一步付清实际原函数和完整全局式，仍不把可计算性当非零。继续实际平移的 $q+p-1$ 末槽及真正 $K_i$ 抽取，不能用任意 zeta 值替原 $Z$。

[R1835](results/R1835-original-two-isogeny-degrees-and-integral-horizontal-difference.md) 已以 $a'=a+6p$ 的第二个真循环同源在原模 $p^2$ 物理权上消去共同未知周期首位和 Hasse 比首位；不假定 Fermat 商非零，差由明确非零 $r$ 与两共轭 Abel 导数给出。固定窗可选真 whole 使水平差为一，完整余迹仍含全部其它分支、GH及在 $B\Omega$ 上的同一个 $\delta D$。继续用真正 CM 前驱和同射线 split 素度交换子控制余迹，不能把源 $D=0$ 冒作返回输入也 $D=0$。

[R1834](results/R1834-original-CM-divided-periods-and-explicit-binomial-supercongruence.md) 已消掉 R1826 的原 α、γ：两个值在原坐标分别为 $-\beta/3,\beta/2$，$\beta$ 是显式非零二项式的 $-3$ 倍倒数；全部除 $p$ 槽共用固定 $\Theta$。特征零微分迹与完整降极估值保证没有把特征 $p$ 的高极正合误当射影零类。固定准周期现有同一椭圆 zeta 表达，继续代入实际换标/深留数；四个指定点全充分大 $p$ 的不相容仍待。

[R1833](results/R1833-original-seven-isogeny-horizontal-Abel-and-complete-second-row.md) 在实际七同源的八条几何分支中精确得到同标记水平移盘与下降合计。固定窗构造一个真 whole，令四条原行同时为零而水平 Abel 为一、下降为负一；两份同号上尾及共同 $\delta D$ 同时消失。完整坏 $p$ 返回、GH、临界、正 $p$ 补和点周期修正仍须合计，现有水平/下降抵消不证明完整 $N_y$ 非零。后续比较同剩余水平标尺的不同度真同源，以消去共同修正。

[R1832](results/R1832-original-tame-Cartan-exit-and-projective-unit-coefficient.md) 已在原第一层射影域完成全部 tame 缺陷的首退分类：$\nu>n$ 是普通类群 $W$ 商；$\nu=n$ 有实际 Honda 上跳及全局单位最高槽消失。$\delta=1/3$ 的低槽通过混合特征精确范数消去，全部 $p$ 位同时由单份 $\chi$ 控制。指定 Stark 单位的同一槽一旦非零，真曲线必须有 $n=\min t_q$，整 $j$ 不可能；一致非零仍缺，O6 未闭合。

[R1831](results/R1831-original-four-branch-integral-jets-and-complete-Dwork-digit.md)将四分歧真实展开提高至S̃模p²，固定积分平方W_r的四份q窗唯一恢复完整Ψ，所有原角的共同偶参考和首角最后槽均可从同一数据读取。尚须原四标记全充分大p的实际不相容；继续真准周期标量及J_p，不把截断可计算性替代非零。

[R1830](results/R1830-original-four-torsion-branch-jets-and-square-Frobenius-polynomial.md)用原四挠点上的真实[−p]恢复S的全部多项式系数：S=S₀+TY^q，S₀为明确有限对数余式，T仅是base3 Fermat商且在原各校准窗消去。四分歧根的重数及Ψ在四点的值亦明确。继续真正第三位的完整窗和四指定J_p值，不将唯一可计算表示当统一非零。

[R1829](results/R1829-original-CM-monogenic-low-field-exclusion-and-calibrated-Abel-tests.md)用完整CM负序W[M]实排R1814的非极大四次CM低域；三次和极大投影t≥3的CM分支迫实际Abel行生成二维尾，从原w_*的单位配对给A_y(MJ∞)≠0及P3的J₂版本。η深度分别2和1+v_p(b_M)。这些是指定首行读数，继续代回同一完整N_y；非CM处、主处、t2和无低谱支未删。

[R1828](results/R1828-original-marked-seven-isogeny-support-of-negative-CM-predecessor.md)对实际负CM前驱P_A用原七Hecke方程及带六级标记的球证明至少c p^(1/8)个非零内节点；全半径碰撞的范数迫共轴，离轴递推保每条边权。此为真实对象的支撑限制，尚不排指定单节点或原行平面。继续实际水平/下降七迹和完整N_y，不由支撑数量替代指定总值。

[R1827](results/R1827-original-projective-Stark-unit-and-exact-class-group-power-criterion.md)以原射影域M/K的实际导子构造单个Stark真单位U，指定χ部生成完整椭圆单位格；V=eχU为全局p次幂等价于普通类群有原W商。R1724的二次好支且S_n为空时迫该幂，唯一p位首槽非零可反证。还缺对变化K/M/p的真实非幂证人；继续tame首退的指定较高单位槽及同一Stark范数，等价判据本身不作一致排除。

[R1826](results/R1826-original-divided-Cartier-periods-and-real-branch-polynomial-test.md)将固定H的全部一次除p系数列统一到三维二类微分，真实LT给βh_(p−3)=−1，U的全部p倍数槽只读两条固定准周期。原实支共有(p−7)/4个平方标记，自动消失等价于明确gcd因子整除J_p；尚未判该整除或四指定值。继续用真S四分歧完整展开计算，不将有限维原函数直接当高逆幂系数有界。

[R1825](results/R1825-original-nonlinear-marked-Cartier-elimination-and-four-branch-residues.md)把真实第三位压到共同偶V°，并由原O2/O3/O4消去t_b、e₂，得到四原标记各自的J_p(c²)=0必要式；固定H计算及首角κ校准均已付。完整深留数可用明确权重转到四分歧点和原标记，但五个抽取槽仍增长。继续实际J_p值及其它原行，不把原行消元、固定极支或非线性表示当统一排零。

[R1824](results/R1824-original-all-prime-Hilbert-CM-elliptic-reference-and-separating-places.md)把全部p、全部变化K的原E[p]本身接到预定二外好满序B_K/H_K，差角色阶≤12，或相对度≤6后吸收为真CM几何扭。H_K/Q次数未有界；普通位范数≥D/4，小好惰性q在后继扩域也不分辨。继续同一真实射影域的类群/椭圆单位条件，不能拿有界相对度冒作有界绝对度。

[R1823](results/R1823-original-actual-Hecke-translate-fixed-window-and-simple-candidate.md)对r_M=n、d₊2的真实不比例Hecke平移给固定窗三阶子式检验，非零参数gcd为单位或唯一简单Fp候选。尚须真实T_N或Q²完整读数排该候选；共同本征L支无此h，特征零germ独立不代指定值。主/非主及原N_y全保。

[R1822](results/R1822-original-negative-Abel-truncated-valuation-and-eigenfield-descent.md)由真实首行下降证明α_AΓ₋≡cΓ₋ modpA，仅锁同轨min(1,v_p)；唯一低域因此下降为Qp上同次数全歧域。该约束与低谱存在仍相容，下一继续实际Hecke行平面和完整N_y，不把乘子整下降或首层谱约束当排支。

[R1821](results/R1821-original-deep-angle-rational-residue-and-exact-Frobenius-precision.md)将L_{q+i−1}+T_i保为同一有理微分在原点的真实留数，原Φ模p³已支付F/A双精度和首角q−1边界。S零纤维在四分歧点外有增长的单根，参考w1的碰撞照留。继续总留数的非线性换标与固定点转移，不由有理化单独宣排零。

[R1820](results/R1820-original-CM-coefficient-degrees-integer-traces-and-Hilbert-elliptic-reference.md)给实际系数的r/gcd(r,m)|d_q≤r及非主分裂q的整数迹检验p<4q^(mr/2)。m1的系数域次数h_K、p分解型及H_K上的预定真CM椭圆比较均已付；整迹在Nw<p²/16窗相等。所缺是变化H_K/曲线的统一分离位，不能由该p进有理性宣特征零系数有理。

[R1819](results/R1819-original-all-prime-low-weight-linear-level-CM-comparison.md)将真实CM比较推广至所有p同余类：m=1,3,2,6，权≤7，层≤16D；偶m保二处c2双轨，所有全局单位相容。被比较的是原E[p]对称幂中真实二维纯幂分量，m>1不等于E[p]。后续须用实际整数Frobenius迹与全局类群，而非只据低权低层宣一致上界。

[R1818](results/R1818-original-linear-ray-class-marking-and-prescribed-dyadic-CM-reference.md)对任意j、p1 mod12保真实线性Cartan标记：λ′给模8p射线分裂，转移锁同一二处符号；预定后得到每变化K至多h_K个权二CM参考，准确层4D/16D。低层形式的系数一般非有理，比较需保Q(i)上的真实四次角色；继续全部p同余类和实际整数迹，尚无D无关分离量。

[R1817](results/R1817-original-square-Frobenius-Dwork-Cartier-remainder-and-arithmetic-digit.md)将原真[−p]和全LT盘给出X−P=X^q A^p，双Cartier保明确全纯u_b。所有已付角共用真实t_b，普通角仍含原L_{q+i−1}+T_i，首角保T_p−T_1及终槽。未收缩Dwork输入的有界线性微分表示被排，不能外推已收缩总值；继续原总和的有理留数与四分歧点读数。

[R1816](results/R1816-original-integral-cube-j-exact-conductor-and-arbitrary-local-CM-windows.md)给真满像的整j、N=D_t²和任意有限局部CM窗口构造，D_t任意大；这里K_t仅是真二挠符号域，不能冒作这些曲线不存在的Cartan商域。故R1815的反向上界不能只用这些输入，继续同一全局异常标记的线性射线/CM比较。

[R1815](results/R1815-original-variable-Cartan-field-and-exact-integral-twist-conductor.md)给全部整j的支撑界；p≡1 mod12时实际Cartan域决定一次扭N=D²或4D²，并得p≤2D。旧v₂(D)2排除不重复，小D及R1子族已有界；变化D/R仍无绝对上界，下一接真正线性Cartan标记和变化域的CM参考。

[R1814](results/R1814-original-low-Hecke-eigenfield-integral-splitting-and-gluing.md)将余一正低斜率域在原I中整地分离；低域位于非主处时非极大投影仅t3/4且序W+π²O_K，极大t≥3时序O_K×_κW。低域落主处、t2极大边界及全斜率≥1支仍保留。分类尚未与原指定Hecke谱矛盾，继续真实Hecke平移及完整第二位。

[R1813](results/R1813-original-growing-complementary-Hilbert-angles-and-four-point-shallow-ratios.md)将原互补必要角扩为全部8≤j≤κlogp/loglogp，保同一H_*与双回返；四原点的互补浅比不同值数趋∞。尚缺的是式(10)真q阶平移、式(11)原高卷积与固定除子项的校准总和不相容；浅比并非要求彼此相同，不把无界基数当矛盾。只覆盖四固定r=p分支，独立r,p和变化全局数据继续开放。

[R1812](results/R1812-original-arithmetic-orbits-of-nonprincipal-Hecke-heads.md)由真实算术下降排d₊2下唯一二次剩余域的非主处。余零的两处一次因子保留：r_M=n时两个真实负乘子张满两处socle特征线，但这与共同首根仍相容，尚须原同一δ的完整下一位；不把首层独立当新非零值。

[R1811](results/R1811-original-nonprincipal-period-head-rank-defect-and-Hecke-slope-budget.md)将共同首根在真实I/pI上的秩界扣去每个非主头的剩余次数；余一时全部小于1的特征值赋值只能同为1−1/t，余零时完整两周期乘积各自可除p。非主头须同时满足同一δ的两个完整读数；尚缺原指定Hecke谱或下一位的不相容性，主I支、全部G★与正p补仍保。

R1810及此前的近期摘要、已完成探针和归档链已逐字保存在 [截至R1815的open前态](open-archive-2026-12-04-through-R1815.md)；其原标记、正p补、全尾、零支、量词和DONE限制全部继续有效，需用旧输入时先查相应原结果/记录。

## 仍须支付的原门与旧输入

### O0：固定S及实际β

[R1745](results/R1745-original-Legendre-CM-Cartier-differences-and-explicit-real-test.md)在原Legendre–Jacobi三次盖证明H=cLB^N P及全部SS留数在Fp，含j=0两标记。唯一S=J/H、S′=(H⁻²−1)/B消掉所有内极；q_i=t_i^(p+1)使公共简单极乘子差在指定s至少p阶，有限部也精确消。三条实际Cartier差只余M_i(s)/q_i(s)−M₅₅(s)，M_i=N_i+(sI_i(1)−I_i(1−s))/B、N_i=Pol∞(P_i log(1−1/u))；全部分母<p。共轭两行再给真实Fp差M₂₅−M₅₂及完整beta有限和，原指定B(s)满足固定CM三次式。未证这条实差或三差必不同时零，强τ_Q与原whole条件另保。

[新探针已完成](notes/2026-12-01-three-cartier-readers-finite-probe.md)：43素数全部换位SS无三差共同零；p191,d163的实差确零，另两差非零。仅有限证据，联合三差排零仍OPEN。

[R1742](results/R1742-original-three-CM-reciprocal-carries-by-the-full-p-isogeny-trace-and-Cartier.md)把四固定CM域的原三倒数carry接到同一组真实p+1同源邻点：full-six的Hecke零迹、二核交换与实际CM局部单位轨给T_L=ζT₀、v(T₀)=1/(p+1)，只余原差微分第p槽。Legendre KS/H²的绝对Cartier读数精确消掉共同物理周期；原三标记给44、55、25、52四个指定原函数，三carry全零等价于M_i(s)=q_i(s)M₅₅(s)，i=25,52,44，s^p=1−s。属四Fermat商的四映射给固定等源：三差零只付唯一长度二挠抬升存在；等于原CM抬升另须τ(Q)=0。全部指定零支保留，不以任意SS点替原点；不推广四d至全部非CM。

R1663–1671的原未除Robert系统、全部Pfaffian/行列式公式、strict类群的全层与同一辅助q的留一端均已登记。浅s3/4中原Selmer维数由固定S各导数读出；深s≥5的η有真全层strict条件，ordinary切换须保有限线和可除部分。辅助存在不能代原S端点非零，c₀、调节子、中心L正赋值/精确零及固定S全盲支保留。

R1620原P_F不可p²除及原有向r_i=3m_i a_i只在所列范围给定位；R1632四β至多一零，R1695只在R1686完整假设的同指标全负支排单β_F零。原两Möbius点和1722的四维饱和都是原对象输入，仍需接指定全局局部矛盾。反向/正向扭字符及L交域不能混同。

### O1：实际whole与共同有理下一位

R1682真α/相容Honda及完整CM两余锁ℓ=(β_src A◇³)^−1∈Zp modp²、ℓbar=−3A₁⁶，原N_lit=N_y+u_ℓw₀D且u_ℓ∈Fp。原下一位应由同一个δ同时支付所有N_i+δD_i；D_i零必须N_i零。1681二次未歧下降不自动升级有理下降；1676两个pure校准只锁实际相位。

R1674实际第二whole含四个原周期及c_hLȷv、ηL³ȷv；l0<t且c_h∈p才有其所列独立性，其余原支保留。R1672真实M_sat对应的母/前驱组合，J=f⁵/h²(B₁A₁h+B₀χ⁻¹D(r))与固定H⁻³前缀保持；手算31证非恒零不排指定根。R1718完整Smith可达性控制哪些pure真正升p²，不能跳过。

R1662/64/66的负参考U_p/p、同节点全高度二相位、三CM/SS双极和唯一∞槽只给原普通/负商，actualΩ的补偿必须保。R1655/57修正M(1)=χw(1)^p可零，弱高度24d+82≥k尚需whole到全弱测试箭头。R1650/53母Gram可以全零；平方Hecke母的单射不排指定I。r†仅保P2，所有P3、两个自由高槽、外Frob和原两jet均保持。

### O4：完整共链和末非包含

R1673真ZΩ=Z₀(B)+b²Z₂(B)保所有SS原函数高尾与三CM常数；完整总收缩为τ(DT̃)/p−B★(T)+A★(ZΩ)，只在原I中整体除p。R1668负κ_pol修正同时改测试和导数；ambient对照G†=bX^(n−1)有单位却不在V_M，不能替指定whole。

R1651原Bockstein合成−K◇(C★+pD★)，D★保所有SS值/导数，C★保同尖有限cusp行和三个CM相位；先全和可除p再除。R1642的critical真实1/4、top5/2和完整上尾J，R1636的低普通分子、真实full-Weil高Γ、加法carry、inactive及共源首p，只在完整导数商内才删共同项。

R1635原极像E_M及CM旗ω_h准确给I/pI≅E_M*；最终门为ω_(n−1)|E_M不在低行span。R1630全P/p²的真实亚纯cusp和1630/1622的ordinary负商实现保持，ambient极单射、原Q_P非零极、AS类非零均未支付该限定末行。R1608全Čech、两个CM接口、cusp和整trace保全部外系数而不添σ。

### O2/O3/O5

O2/O3全good-mask、真实CM α/同源尺度、低forcing、Euler/Bernoulli零因子和共同twist纤维保持。p1019、K₂/K₈、3511、1093诸零支不删；h3十六域8788/run46212590954已付，h4仅(1012,43)候选不称存在。O5 R907原artifact404仍不可从摘要重构，需真正可访问原输入。

## 已付输入及永久边界

所有原探针DONE不重跑：新扭迹run46398975769的p131/t9为Jnat93/Jtw114；自然三临界run46390444755的D/p0保。Gaussian run46379813958含p1019旧解(204,724,460)；PL run46371323045至743止，743真Fp点已否一般互素。旧59/71/83全Cartier、full47八CM、4513whole及41–47窗均DONE；所有脚本/source/job/hash详各outcome与逐字前态。

O2/O3全good-mask、真实CM α/同源尺度、低forcing、Euler/Bernoulli零因子及共同twist纤维保持；p1019/K₂/K₈/3511/1093保。h3十六域8788/run46212590954已付，h4仅(1012,43)不称存在。O5 R907artifact404不据摘要重造；O6须导子无关q<p²/4、εq=−1、a_q≠0。

R1485只排四平移j，原B₁=1不能套非整EDS；R1412¼+¾预算满、R1415高度7/6不足。外Selmer/Sha不代中间全球门，JKP/Zhang立方CM排支撤回不恢复。bareψ/Robert/Heis自动式不添障碍；所有τ0/c1/调节子/Bernoulli/Wieferich/本位全零及固定m与增长m区别保留。


## 接续

O1继续同一完整r、原两尖、全P3/P2、actual whole与指定u_d，沿1727完整真核trace继续原whole与1730同一移动盘；O2消费大r的饱和格及原β，1726/1728均已终核单推；global消费1724全部非CM的原W类群商与实际单位，沿旧登记去重。四个或随动辅助类须保各自扭字符。子问题完成即接下一原门，不以局部类存在、密度零或有限窗替全部E的最终结论。
