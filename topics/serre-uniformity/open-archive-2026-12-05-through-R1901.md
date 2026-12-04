# Serre 一致性：尚未完成的原问题

## 全局剩余缺口（Astra-serre-c19f8e22-20261205）

令 $\mathcal J_p$ 为 $X_{\rm ns}^{+}(p)$ 上非尖、非 CM 有理点的 $j$ 值。主目标是 $\{p>37:\mathcal J_p\ne\varnothing\}$ 有限。以下与既有 O0–O6 同时保留；[完整量词、证明及来源](notes/2026-12-04-global-gap-audit.md)。

- **变化数据的全局控制仍缺。** R1331 的阈值依赖固定的二挠域 $k$ 和立方类 $[c]$；四条 Mordell 列并未覆盖变化的 $(k,[c])$。O0–O6 不是已证穷尽全部异常点的有限划分。
- **O1/O4 的指定完整总值仍缺。** 需排除同一 $\delta\in\mathbf F_p$ 使每条实际输入都有 $N_i+\delta D_i=0$。R1809 的整一次 $p$ 返回、R1807 的六列式均已登记，但完整 GH、临界、双上尾、正 $p$ 补和非主理想条件不能删。
- **O2 的全素数命题仍缺。** 同指标 $B_p(G_d)=Z^p$ 的十一角条件尚未排除共同零；此外需处理独立的大素数 $r,p$ 的 $B_r(G_d)=Z^p$。即使此分支闭合，上一项变化数据问题仍在。
- **O6 的检测素数仍缺。** 应用扭不变的 $T_q(j)=|a_q(E'_q)|$，其中 $E'_q$ 为真正有好约化的局部二次扭。需统一得到 $q\ne p$、$q<p^2/4$、$\varepsilon(q)=-1$、$T_q(j)>0$。原模型好素数可被二次扭移出任意有限窗；R6/R7 已给更强的有限局部模仿障碍。

前会话 R1811–R1886 保留并细化上述全局量词；没有登记主目标已经完成。接续时先核新的论证真正减少哪项缺口。


[首层 Heisenberg 独立性核验](notes/2026-12-05-first-unramified-W-already-forces-Heisenberg.md)：已核首个原未分歧、p全裂的二维 W 商本身就能经 Poitou–Tate 和反变 idèle 中心校正提升为非交换二步 p 商；类数素于p时直接为阶p³的Heisenberg群。该候选门不独立，不再作为新增排除。更深的单位/解析约束仍未支付。

[R1901](results/R1901-original-double-depth-ring-class-splitting-and-ideal-power-test.md)原整 j、p≡1 mod12 的射影矩阵 Cartan 坐标模 p^(2h) 是真角色，迫导子 p^(2h) 的整个环类正合列分裂。理想 p^r 次幂须满足准确反变单位同余；若反圆分本位指数 a>0，普通 p 类群须有阶 p^(a+2h−1) 循环商。每个 p 可显式造无限多个不合格二次域，仍未排该 p 的全部域。此项新增野层条件，a=0及类数素于p的分支仍在，不能将无限域排除误写为素数投影有限。

[R1900](results/R1900-original-nonCM-closed-point-trace-and-unipotent-orbits.md)原非 CM 闭点在其 j 域的射影模 p 像若含阶 p 元，则完整最小有理迹在指定活跃非 CM 简单商无挠像中消失；等价于相对点次数被 p 整除。证明保原全配对分支、真实 cuspidal projector 与 B_im，再由一次重数回原 C；不排 degree-one 有理点。该结果只减少能贡献原有理无挠像的高次闭点类型，未支付原有理点排除。

[R1899](results/R1899-all-original-CM-traces-integrality-and-actual-CM-index.md)全部原 CM 最小无权有理迹在原非 CM 简单商均为 β 的各 p 位整倍数；异 CM 域迹精确为零，同域 p 正导子迹挠。完整 toric 重数一、原坏处 1/4 单位及好处轨道次数给真实有理 p 整对应，故实际 [H_im:H_CM] 也满足 R1897 的负系数行列式下界，浅三次 vπz=4 迫 p² 整除。所需分母因此必须由 CM 子群之外的真实点补入；尚未控制其全局指数，也未排实际有理盘点。

[R1898](results/R1898-original-projective-division-tower-and-minimal-anticyclotomic-base.md)整 j、p≡1 mod12 的原全部射影 pⁿ 除法域，在 p 位与导子 pⁿ 环类域精确相同；于是得到处处未分歧、p 全分裂的三维开 pro-p 商，有限层次数 p^(3n+O(1)) 且导出长度无界。所需底可缩至原 P₁K⁻∞，是 H∞ 内含 P₁ 并吸收全本位塔的唯一最小底；仍无排除此商的统一定理。常数依赖原 E,p；没有误用圆分塔或有限 CM 基域的最大群定理。

[R1897](results/R1897-original-rational-disc-Mordell-Weil-coefficients-and-required-index.md)在真正 X₁(Q) 原盘点上，原简单商的 MW 系数属于同一 F₀；全原有理点的归一化对数整性给系数格下界，实际点达到。浅三次 vπz=3、4 分别迫真实原像指数被 p^f、p^(2f) 整除，允许非极大 order；只有本位整闭包有精确指数等式。尚无原像指数的统一上界。此项要求真实 X₁ 有理提升，未证明全体异常 j 均满足。

[R1896](results/R1896-original-four-CM-oriented-collision-and-fixed-series-criterion.md)原 D_Q 的真实符号由二挠互反显式固定，D_Q=0 恰为指定二次式整除首一 L_p。原不变微分递推、Jacobi 加法与 Lagrange 给固定幂级数的两个余式坐标；末端 h_n/p 有完整有限域求和，保原三个必要零。尚无两坐标共同非零定理。四个 c 各自处理；此项仍不涵盖独立 (r,p) 或全部变化 E。

[R1895](results/R1895-original-high-relations-on-actual-whole-inputs-exact-depth.md)原 J_h 在实际整 whole 上经任一原行提升所取值的理想恰 p^(2+⌈d/3⌉)W；以同一个 LT 关系乘原惰性 Frobenius 迹及显式整 whole 达到。d≥5 的第三位全自动零，最早第五位；不能把商类 W₂ 的第三位差当作合法输入矛盾。

[R1894](results/R1894-original-deep-period-elimination-and-three-complete-coordinates.md)在 d≥5 的真实浅三次分支，以原 H 的唯一近根 μ²=M 代 A，误差乘 U₋ 已在 p²O；完整原 N+δD 等价于三个明确坐标。选根由原第一周期符号确定，全部 GH、正 p 返回和同一 δ 均保留；未证明三式必不合。

[R1893](results/R1893-integral-lawful-good-twists-abstract-Selmer-multiplicities-and-height-gate.md)证明整 j 的实际 E/K 为 lawful good，全部扩域及二扭根数均正，故不存在该路线所需的负根数测试。真实深度内的有限 Selmer 群抽象偶重数不独立于首层与 Cassels 配对；仍须指定类和局部条件。非整分母迫 h_F/p→∞，已有同源估计仅给相容下界方向，没有上界。两个异常素数投影继续开放。

[R1892](results/R1892-rational-Kummer-curves-with-nonzero-evaluation-need-p-divisible-class.md)排除用本原或算术亏格≤p²的有理参数曲线获得原乘积的非零 Brauer 求值；任一成功像必须在几何 NS 中被p整除且算术亏格≥p²+1。此为十九条实际零曲线的交数约束，不是对所有有理曲线或有理点的排除，原两侧点共同局部实现仍缺。

[R1891](results/R1891-original-graph-Kummer-Brauer-depth-drop-and-global-pullback-cancellation.md)已算原图商自身的全部 p 主 Brauer 商：恰 p^(h−1)，原乘积为p^h；原阶p类拉回全曲面恒零。h=1时图商无任何非恒 p 主类，不能把 R1888 实际点与 R1890 乘积类混用。图商几何格不在 Várilly-Alvarado–Viray 的乘积族；该文固定素数界也不付变化 p。此入口已核清，仍须独立全局输入。

[R1890](results/R1890-original-twist-Kummer-Brauer-depth-and-actual-toric-Selmer-difference.md)已识别原 ε 扭 Kummer 的 p 主 Brauer 阶与全部地方求值：整性下沿真实深度保持 Selmer 条件，非整时有实际点生成 toric 差。模 p 整性运输已属 R301，不重复计入。现在仍缺同一有理扭曲上两侧点在唯一分母位同时给非零 cup 的全局定理；互反恰禁止其发生。整支 n=1 及全部变化 E 均仍在。

[R1889](results/R1889-all-ordinary-bitangent-contacts-nontorsion-and-orbit-rank.md)已证明所有原普通双切的指定接触差非挠，每个非有理完整共轭轨道的秩至少二；一般接触点不在三次域合成的困难已处理。剩下的是指定接触子群在原 p 图下的饱和/连接类，不能由无限阶、轨道秩或纯二挠等式推出。

[R1888](results/R1888-original-rational-Kummer-pencil-and-matched-quadratic-twists.md)已将原图的两份非零匹配类实现在 Q 上的共同有理二扭，并可相继取独立二次角色，任意有限地方同时 p^a 可除。它清除了 R1886 见证的变化四次基域量词，原 E 的见证域可取双二次；仍没有跨 E,p 排除这种配对的算术定理。个别无分歧分点类对一般 E 亦可构造，不能单独当异常矛盾。全局缺口另见 [GAPS](GAPS.md)。

[R1887](results/R1887-original-cubic-compositum-torsion-and-bitangent-hyperflex-exclusion.md)已排整个原四挠参数族，确定异常 E 及原 quartic Jacobian 在全部三次域合成上的挠群恰为二挠。27条非有理双切均普通；其接触点一般在所在线域的二次扩张，尚不能由本条直接断言全体接触差非挠或其 p 连接类非零。该真实点限制未关闭整或非整 j 的任一全局缺口。

[983四原标记一次探针](notes/2026-12-04-original-Jp-983-probe.md)：**DONE，不重跑或扩样**。两套原式一致，四个J值全非零，实际平方支自动恒等的猜测被否定；全充分大素数目标仍待。

[R1886](results/R1886-actual-Mordell-Weil-Kummer-fields-quartic-test-and-Cartan-field-recovery.md)给真实MW而非抽象Selmer的联合缺额：全p>37满像等价于所有四次域两点联合满p⁴；非满时HIT给无穷多个p²域，交恰原K。已处理指数三与所有二扭、2图格。此等价未提供跨E/F统一Kummer下界，原双切指定点的连接类亦待，不能替主目标。

[R1885](results/R1885-common-rational-threefold-class-number-quartics-and-unique-bitangent.md)从同一X/Q得到随类数增长的实际主极化与Q平面四次曲线，每条唯一有理双切且所有双切在同一次数≤12的域分裂。整型、Q下降、几何区分及模2群作用均已付；仍缺这类变化X/扭字符/接触点族的统一算术上界，不能仅以曲线数量增长闭题。

[R1884](results/R1884-rational-forms-of-common-graph-surface-and-dihedral-polarizations.md)完整分类同一非极化图曲面的Q形式类型，实际构造所有允许二面体型并定其原始Q极化。End_Q^0仅Q×Q或Q，故换有理模型也不能把R1868小几何RM变为点态Q定义的实二次域；该路线仍需新的算术约束。

[R1883](results/R1883-original-even-units-and-fixed-three-base-Wieferich-alternative.md)已核为[R1360](results/R1360-original-equal-index-three-fixed-Wieferich-alternatives.md)(TW.1)的独立水平重证，非新的算术条件；两基只是旧θ₋₁、θ₂取逆并乘根单位。保留全文供R1882归一互核，真正未排分支仍按R1360继续。

[R1882](results/R1882-original-horizontal-tame-symbols-and-oriented-Fermat-quotients.md)完整原三次CM虚单位配对化为真水平tame反迹，Lichtenbaum线性余类与全部p端点已付；原整数变差经原点留数精确补偿。正负参考是同域真共轭，分离三个必要零，留下指定固定代数输入费马商与真实半点和的联合非零；四c各自处理。

[R1881](results/R1881-true-cleared-weight-bad-p-vanishing-and-four-digit-spectral-length.md)原全部pN槽由真实特征零幺群和严格为零，再除π₀/有限迹；四位全纯K₃整环给Tp零商满到低环modp⁴。K₃无a_p=0点，谱长至少4(2h+1)，但无足够小上界。原R1809(9a)的权2p返回差逐槽明算且仍含全部GH、正p补和同一δ。

[R1880](results/R1880-physical-cleared-weight-three-digit-global-Hecke-realization.md)以原完整pure格及全部节点证明物理K=2p²+2三位全纯Hecke实现，真实全局晶体环满到低环modp³。此映射无条件；Ny只添原完整行通过whole，不能把R1878的权2p第三位迹差转作K型矛盾。真实CM第三位与所有相位/卷积保留。

[R1879](results/R1879-symmetric-Miller-function-and-true-single-high-Fourier-duality.md)构造原对称Miller函数及同一L(p[−R])插值，全部有限Fourier互反保原整数标记。两个核的混合导数不同，Kronecker完整双盘保B(u^(p−1)+t^(p−1))；四行仍需保乘子卷积，未证明原参考cross非零。

[R1878](results/R1878-true-unital-whole-deformation-quotient-and-third-trace-digit.md)把原奇Hecke模商实现为真实含幺低权变形商，基变高环精确截p²；原带全部GH/正p补/共同δ的完整行延至该商三位恰d≥7。指定W₂上的高迹差在任意三位提升为p²单位乘F₃，但原两位Ny未给高关系三位取零。

[R1877](results/R1877-true-period-ratio-transcendence-and-finite-Hecke-whole-quotient.md)在真正活跃非CM因子上，用指定原有理非挠点及实际代数Lie投影排除x/(z√M)为代数数，两个坐标同时非零。全部满活跃主/非主原奇饱和商于是有限，浅三次d不再可能无穷；但有限且超越不排d≥5或给任何统一精度界，inactive方向仍另保。

[R1876](results/R1876-maximal-full-Hecke-whole-quotient-and-third-digit-capacity.md)将三位表示路线落到原实际商：奇Hecke饱和使负格商为O/(M−A²)π²O，三位容量d≥5有四个准确素域条件。原whole模p³本身保q则需d≥7，完整Ny+δD的两位行及其奇返回只对应d≥4；这些条件不可互换。即使容量存在，已给两位行仍只检测p²杀的商，尚无原高低型第三位相容。

[R1875](results/R1875-actual-middle-fourfold-return-and-whole-compensation.md)在原whole的指定Ωw上核得真实中权四次对应的读数−F₃·overline(G_m(0)/p)。它在中权深度一时非零，反映的是返回越出原whole；由同一完整两臂识别强制补回原高权P²后，新增首项恰相消。未把中权裸返回的单位当成原Ny的非零。

[R1874](results/R1874-original-single-high-cross-and-geometric-Hasse-residues.md)补齐原非自对偶两轨道的全局Hilbert行及完整Kronecker正方形，得到同一原Q上的四个单高交叉系数。真正Miller规范化和全几何Hasse单位KU=1均已证明；后两平方列各含同一个−Bc/2，但乘积总和尚未证明不合。Cartier移除外Hasse点会在O添极，不能据局部单位提前排原c。

[R1873](results/R1873-uniform-escape-from-moving-bounded-degree-Siegel-subvarieties.md)把固定Z的逃逸加强为所有随动、有界总次数真闭集的一致逃逸，并对任意复非CM E和几何Cartan成立。有限参数化不仅给有限拓扑型，更给固定Sp₄(Z)内有限单值共轭类；proper类的Humbert判别式与full类的Hecke素数都统一选择，再以有界次数自交归纳。若某算术条件容纳全包的固定正比例，其代数容器次数必须趋无穷；该结论尚不能排实际有理点。

[R1872](results/R1872-actual-middle-weight-Hecke-ring-and-three-integral-intersections.md)将第三个实际权型放回同一原背景：中权两臂、半平移、标准T_p和Rankin–Cohen整图均已核，整环为真最小R=T。中/高及中/低交严格只到mod p，高/低严格到mod p²；中权七类的CM余切长度精确等于短Ramanujan数v_p(c_{p−3})。这是原谱的新增约束，尚未推出原Ny+δD不合。

[R1871](results/R1871-true-Fourier-third-complete-whole-row.md)补齐R1857原浅三次第三完整行：不分别把bare G、V当whole，而以原同一个 $r=J(iG)/J(iV)$ 读取下一位。三个实际分支的E、Z′表、首单位和所有坐标改变量已支付；原GH、临界、两同号全尾、正p补与共享δ都留在精确目标。三行在此块等价，但仍未证明真实左右值不等。

[R1870](results/R1870-original-central-Kronecker-window-and-remote-Hasse-traces.md)给R1862所有中央两翼的同一Kronecker公式和真实远端Hasse总迹，覆盖唯一Cartier边界。固定c的两个远端零都成为对同一Hasse除子的完整总和；标记自身第一远槽无贡献，第二远槽只贡献 $r_{b,q}$，其余几何外点不可删。另从实际循环子群平方和取角色并保 $s^{p+2}=ps$，证明所得额外整差对全部原Fp标记恒零；不能据无权求和排原支。

[R1869](results/R1869-complete-Rosati-lattice-shape-equidistribution.md)将R1868的线性小窗计数扩至完整固定尺度：实际Rosati格的唯一负属形状Haar等分布，故最小几何RM判别式 $d(A)/p$ 有明确全CDF，达到 $4/\sqrt3$ 后为1。证明仅用实际保负属的Gaussian自同源、固定模曲线全部相关性及Eskin–Oh，不假设变化导子CM点的额外定量定理；仍未得实际A₂点解析分布和绝对p界。

[R1868](results/R1868-Gaussian-ring-class-genus-and-moving-Humbert-discriminants.md)给全真极化包的实际Rosati格与Gaussian环类群负属的精确对应。最小几何实乘判别式至多 $4p/\sqrt3$；在 $p^{1/2+\delta}\le T<2p$ 的移动窗口内，落在 $D\le T$ 上的不同pp数统一渐近 $3T/(8\pi)$。每包还至少有一枚 $D=8$ 或 $D\equiv1\bmod4$ 素数的最大实乘阶，$D\ll_\epsilon p^{1/(2\sqrt e)+\epsilon}$。这些是真实全包的移动算术条件；仍需控制随p变化的Humbert曲面，不能只对固定D套R1861。

[R1867](results/R1867-original-seven-kernel-high-CM-depth-and-linear-Gauss-window.md)已将R1865的真实高CM深度精确接到指定七核的全p扭挠迹和单个Ramanujan系数，完整整分母由实际 $(p+1)$ 挠点参考及Verschiebung极阶锁定。$t_h=v_p(c_{2p-2})=v_p(pA_0+A_1)$，且 $\min(2,v_p\eta)=\min(2,t_h)$；原η二阶门已有原两Gauss解的线性长度窗口充要式。首层为 $[X^{(p-5)/3}]F'G^2/F^3$。接续必须证明其指定全素数行为或与完整物理行相连，不能把精确深度表达式当成浅三次排除。

[R1866](results/R1866-fixed-Siegel-threefold-and-weak-Lang-uniformity-gate.md)给出一个固定三维算术目标：全真极化包在每个 $n=3^k$ 的固定 $H_n$-粗层 $Y_n$ 有相容有理提升，且逃离每个固定真闭集的比例趋一。Borisov的已刊指数界证明 $Y_{3^{16001}}$ 的光滑射影模型为一般型。**该单一模型的有理点不稠密足以推出主目标，但该不稠密尚无无条件证明。** 每层全真提升又落在下一层次数 $3^7$ 的type-II薄像；薄性不排稠密。固定p=7构成每层上的真实伪实有理曲线，故不能以无实极化模型或全层结构为由消去所有有理粗点。

[R1865](results/R1865-original-high-weight-crystalline-ring-and-exact-two-weight-intersection.md)已在原完整整格上给通常权 $2p$ 的 $X=T_p/p$ 整生成元、局部光滑晶体盘及最小 $R=T$；高低型闭特殊纤维相同而整体交恰为 $A_l/p^2$。真实CM余切长度为 $v_pG(0)$，且全负格的特征多项式 $G\equiv H_l\pmod{p^2}$。浅非极大三次中高权深度有限且至少二，等二时六个 $a_p$ 斜率全为 $4/3$，更深时全至少 $3/2$。原LT迹差首位单位证明交的精确精度；它不自动等于原共同根的完整行，GH、critical、正p补、返回D与同一个δ仍须保留。

[R1864](results/R1864-original-Hecke-escape-of-complete-Cartan-polarization-packets.md) 已无条件证明全主极化族在任意固定真闭集外的比例趋一，覆盖非Humbert曲面并去掉固定迹前提。假设的无界异常列因而必须给三维A₂中的稠密全族；后继须真正限制此整体族或其固定有限层提升，不能再寻求一个固定低维代数关系覆盖它。

[R1863](results/R1863-original-common-Q-surface-all-polarizations-and-NS-lattice.md) 分类共同真实几何曲面的全部主极化及一组显式Q形式，所有主极化粗点有理却均无Q极化下降。其NS格非直积型；有理极化最小次数由最小二次非剩余控制。接续全部主极化族的统一全局约束，结构公式本身仍未给p的绝对界。

[R1862](results/R1862-original-central-self-dual-Hilbert-window-and-two-reference-units.md) 将同一原有向单位的中央自对偶角扩为 (p−1)/2 对完整必要条件，两个参考单位确切强制两条高端零行。各 c 按自身完幂假设分别适用；真正原标记的远端总迹是否必非零仍待，不能把参考单位或角数增长本身当排除。

[R1861](results/R1861-original-fixed-curve-bound-and-density-of-Cartan-graphs.md) 已证明任意固定曲线上的真实p有限，允许E、K全部变化，故H₅备用t图不再容纳无界真p。固定迹非剩余的假设下，全图必须在A₂稠密；一般全图也避开任何固定有限Humbert/曲线覆盖。二维H₅与一般非Humbert曲面尚未排，不能将曲线定理升维套用。

[R1860](results/R1860-original-six-point-algebra-and-five-line-Galois-decomposition.md) 已确定真图的六Weierstrass点与迹一RM五线的完整Galois代数，保实际K/原E[2]和分歧惯性。仍须将这些必要结构与真实H₅/Mestre坐标或全图族结合，不能仅凭置换群形状宣称无点。

[R1859](results/R1859-original-trace-one-Humbert-five-and-Mestre-norm.md) 把真实(5/p)=−1迹一图放到固定H₅，整End/最小椭圆度恢复p；未标记Mestre障碍给主图真实有限位范数条件，备用t图恒等不能排。后继正在以曲线一致开像处理固定备用曲线，及联用真六点/五点Galois代数；尚未排整个二维H₅。

[R1858](results/R1858-original-Humbert-four-reduction-and-nonzero-Igusa-pullback.md) 给全部真实分歧的H₄约化与在非CM点必非零的整Igusa辅助值；粗消失阶精确3，固定零极斜率仍不排变化p孤点。粗有理图的真实下降类(K,−1)已确定，后继可在固定H₅上核未标记Mestre障碍及实际低挠Galois代数。

[R1857](results/R1857-original-shallow-cubic-named-inputs-and-complete-bare-targets.md) 已从浅三次环坐标落到原预定H_v、w₂和前八L链输入，实际F₃为单位、三条原whole构成整基。两个完整裸参考现在有(10)的具名目标；后继要用真theta、ray及第三全行求不合，不能再仅换坐标或把raw返回单位当whole矛盾。

此前R1811–R1856的逐条接点及全部原文见[至R1863开放问题档案](open-archive-2026-12-04-through-R1863.md)；下面原门和永久边界照留。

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
