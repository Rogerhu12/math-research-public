# 未解决问题与当前原始输入

会话：Astra-rank2-Sha-0b097461-20261127。**主目标未完成；继续研究，不等回复。** 完成标准是固定 $E/\mathbf Q$、$\operatorname{rank}E(\mathbf Q)\ge2$，对无穷不同 $p$ 证明整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。有限素数、变曲线、条件桥及数值证据不算完成。

[此前完整 open 逐字归档](notes/OPEN-before-fixed-original-tame-source-20261130.md)，含全部旧门、公式、未闭分支与更早归档链；归档不代表其中问题已解决。当前状态见 [HANDOFF](HANDOFF.md)、[新增结论](results.md)、[续四索引](notes/PROOF-INDEX-R1051-R1100-CONTINUATION-4.md)。以下只压缩接续入口，不更改任何原证明或否定结论。

## 一、E137：固定 K 上原完整二阶矩

固定 $E_{137}:y^2=x^3-137^2x$ 的秩至少二已证。D4 路线的研究素数满足原 N1，特别 $p\equiv627\bmod137^e$，所以 $(137/p)=-1$；下节 proper 路线要求 $(137/p)=+1$，两条不相交，不能混用。

原 $L=\mathbf Q(\sqrt{-627p})$、$K=\mathbf Q(\sqrt{-33})$ 的双诱导表示、三个非原因子的整个 usual Sha 消失、原完整 genus 单位均已付。原两个 Kato 系统给本原 $Z$；实际 Miller/Picard 杯的研究素数返回值仍未知，辅助 Heisenberg 非零不决定该值。两因子 BF 的系数域比较与 Hilbert 稿另审，不能用未付的整周期标架。

原未平移 theta 乘积在 2 和 137 的旧投影都恒零，此输入已经关闭。只继续真实修正源
$$H^M=G_L(Mz)G_K(z),\qquad M=8\cdot137^2.$$
全部原 dyadic、137、研究 p 第二尖点、辅助 Euler/depletion、非平均 trace 指数已付。两变量分别倒置不变，中央、一次和混合二次项都为零；只余纯 L 和纯 K 二阶项。

[纯 L 完整比较](results/R1082-the-marked-original-pure-l-axis-and-its-two-integral-periods.md)保真实两端、Schwartz、$4\cdot16$ 质量与未平方 seesaw；其 complementary genus 因子为单位。[纯 K 母包](results/R1082-the-original-split-trace-and-one-fixed-unweighted-k-packet.md)已消去研究 p 的 moving torus 标，得到
$$
 \Theta_{\ell,K}=2\sum_{u\in\mathbf F_{\ell^2}^{\times}/\mathbf F_\ell^\times}
        h_K(z_*g_u)[\operatorname{rec}_\ell(u)].
$$
这里 $K,h_K,z_*$ 及全部 2/137 测试都固定，$h_K(z_*)=0$；必须保全部 $\ell+1$ 邻点、原 Artin 标签和质量。四个 proper 类由真 Gaussian self-twist 杀两类、余两类同标签相等。它与原 $P_{0,K}^M$ 生成同一整理想。

**当前要证明：** 对无穷研究 $p$，存在原允许辅助 $\ell$，使此同一完整元素的二阶 augmentation 系数非零。一般 toric 角色非零、某一邻点非零、母函数固定，都未证明此二阶非零。

[未分歧 usual 下降及原反射](results/R1082-unramified-usual-descent-and-the-fixed-row-reflection.md)已经完成。[固定 tame 双 theta 读取](results/R1082-one-fixed-tame-node-and-the-original-two-fourier-coefficients.md)固定一次 $p_0$，在 $N_*=32\cdot137^2\cdot3\cdot11\cdot19p_0$ 保全迹，取原 order-$p^b$ 商并使辅助 $\ell$ 同时 inert 于 $K,L_p,L_0$。它以两个完整系数 $\widetilde F_{\ell^3}-\widetilde F_\ell$ 读取同一原母包乘整单位；指标仍随 $\ell$ 增长，尚未证明原二阶非零。

## 二、E137 proper：同一首平方与真实下一位

在 $p\equiv67\bmod168$、$(137/p)=1$ 的原射线上，原 bad 条件给完整 $B_{p-4}=0$；所有 proper、Betti/Weil、middle arrows、137 全 crossing 与水平修正已连到原三权整投影。$d_0=0$，$d_1,d_2\in p^2$；同一真实 $p$-new 线与整格给
$$u_r^2=137^r d_r/c_r^\circ,\qquad c_r^\circ=(-1)^rC_p,\qquad u_r\in p\mathbf Z_p.$$

[共同原系数](results/R1082-one-physical-mixed-matrix-coefficient-for-both-original-squares.md)保全部 Hecke 路径和 137 权，给
$$
 (d_2+3d_1)/p^2\equiv24C_p(K_*/H_*)^2\pmod p,
$$
其中原 $-3$ 基准 $H_*$ 为单位，原 $-411$ 加权恒定项为零。**要证明无穷 $p$ 的 $K_*\ne0$**；任意路径切向、单个 Fermat 商或非零算子均不代替这个全和。

[全短权](results/R1082-the-common-mod-p2-representation-in-all-original-short-weights.md)已说明 $1\le r\le p-2$ 只读同一 $K_*$ 乘 $r(r+1)$；增加权数不是新的非零来源。$r=p+1$ 的旧 Dickson 平方首项相消，关闭。

[两组三边 CM 环](results/R1082-two-original-length-three-cm-cycles-at137.md)在 $-411$ 的 class-order-three 正密度子射线上保全部 proper 类、2 型、137 type-I、两方向和质量。真实 adjoint cocycle 的迹精确读环；Tunnell $a(411)=4$ 给两半同一固定单位。$K_*\ne0$ 恰为 $S_+/S_-\not\equiv1\bmod p^2$。完整 $T_3,T_7$ 垂支仍只给原差的单位倍。

[原 division 表示与 ramified CM 下一位](results/R1082-the-original-division-packet-and-the-ramified-cm-second-error.md)已把 $B_{p,\infty}$ 上同一 $h_1$ 的首 radical 坐标逐标对应到 $H'b_\Phi^p=c f_1$。真实两结构 CM lift 的归一对数差 $\mathscr L$ 精确抵消首位，完整 137-genus 点由 GZ 为 torsion，故其全对数和精确零。原整残余 $\mathscr E_\Phi$ 的全和恰为 $g'_{137}(-5p)/p^2$；其模 $p$ 非零即可给原 $v_p(u_1)=1$。**该完整残余和仍未知。** 晶体三次式及完整有号交点的已证公式保全；固定 $-3$ 父 torus 的 137-conductor 全包是另一个输入，不与 ramified $-5p$ 包混为一物。

[原两个真实二维Miller类](results/R1082-two-actual-two-dimensional-miller-classes-strict-at-the-study-prime.md)及全奇异转置已保完整原轨。现在[真正三边雅可比上的p²差](results/R1082-the-difference-of-the-two-integral-lifts-in-the-three-edge-jacobian.md)把原h1与固定椭圆格的Baer差具名实现为ker N0²，β_h−β_X=−2∂N，原Miller连接值非零。这证明实际变形非零，但没有给出特定属点的坐标。

[负扭全整格](results/R1082-full-negative-weight-four-selmer-lattice-and-the-divided-minus959-cycle.md)中Z959=t_pZ7、t_p∈pZp；[原中央周期](results/R1082-the-divided-negative-heegner-graph-and-the-original-central-period.md)满足4t_p²=u1²。[实际J0(32p³)的全双支整Heegner比](results/R1082-an-integral-heegner-square-root-of-the-three-edge-winding-ratio.md)H∈R给完整Betti比W=4H²及t_p/p=−2(m_D/m7)H′(0) modp。当前必须证明无限研究p的这一具名H′(0)非零；完整加权导子p环类和、Betti第三读数与负959图首个整商都是同一门。

## 三、E389：原完整积分点的反向纯轴

固定 $E=389a1$、$K=\mathbf Q(\sqrt{-7})$，在原 ordinary、split、nonanomalous/full-image 的大 $p$ 上，bad usual corank 至少四。原正 Tate-Sha 饱和方向 $X_1,X_2$、负点 $Z$、正点 $P,Q$ 全部保持。$R_0,R_1,R$ 三顶都是真 noncore；各 actual faithful 因子秩一、finite usual quotient 为两个 simple 因子。整格全局直和不可免费替代有分母的角色分解。

[原两轴域](results/R1084-two-original-sha-directions-and-all-intermediate-fields.md) $U/K=(\mathbf Z/p^m)^2$ 的整个 usual 核恰为 $\langle\xi_1,\xi_2\rangle$，whole WC 核杀于 $n=p^m$；各中间域消去的平面子群大小不超过其次数。[全循环成本](results/R1084-both-original-axis-fields-and-the-exact-total-cyclic-cost.md)给每循环 $C/K$ 阶 $d$ 的 $NM_C=dM_K$ 与整个 WC 核阶 $d$。[第一 chart](results/R1084-all-partial-characters-on-the-first-original-affine-chart.md)已付所有 $a$ 单位、$b$ 任意方向的 whole WC 核恰为原 usual 线；反向 partial chart 不能交换先后块后直接引用。

[完整原积分轨](results/R1084-the-original-integrated-orbit-and-exact-mixed-point-lattice.md)中，保持所有 Artin 整数、wrap 与 Euler face，真积分系数 $w_L$ 的轨为
$$
 (\mathbf Z/p^B)[G]/(\mathbf Z/p^B)N_G\ \hookrightarrow M_L/p^B.
$$
两个原 secondary 是真实双 socle。单个 $w$ 只先下降到有限 cohomology；$xyw$ 经完整当地 usual 条件、真实 $pn^2e_\chi$ 整 morphism 与饱和成为 $U$ 中真点。mixed Mordell--Weil 格唯一非单位 Smith 因子恰为 $n$，显式新增 $U_sU_tz/n$。此格与 bad 相容，不能按维数称矛盾。

[一侧完整点格](results/R1084-the-original-one-sided-integrated-axis-and-full-point-lattice.md)以所有真实低根的全 Fourier 反演付 $m$，证明 $N_tw_L$ 在 $C_0$ 为点至任意预定深度，随后把 $xw$ 恢复成 $U$ 点。整个 $\ker N_s$ 的秩为 $n(n-1)$，唯一缺口为 $n$，新增
$$
 \frac1n\frac{N_s-n}{x}N_tz.
$$
[原实际 norm 与全部有限测试](results/R1084-the-original-one-axis-norm-class-and-all-finite-first-tests.md)已把 $z_0=x^{-1}N_tz$ 的首次 $t$ 障碍对所有真正底层检验杀掉，且 $\delta(z_0)$ 是通常 Sha 类；这尚不使它成为全局 norm。原 $D_s$ 的有限 usual 商与全部 $R_0$ cochain 项均已保留。

**n=p 的原早行已付，当前门移至全通常群。** 对任意预定有限B，[完整整深选择](results/R1084-the-complete-earlier-local-rows-at-every-prescribed-finite-depth.md)在同一新选完整导子中消去原e全部R0行；[整个积分点](results/R1084-the-whole-original-integrated-point-and-exact-mordell-weil-lattice.md)给真实零范数点及M_U=M_K⊕Zp[G]/ZpNG。导子依赖B，不能外推固定导子无限深，n=p^m的一般原向精度仍按旧文保留。

[全有限商阶](results/R1084-the-exact-finite-sha-order-on-the-original-two-block-plane.md)已保可除费用d，给|S_U|=|S_K|p^(2pr−2d)、p²S_U=res S_K及I^p Sha(U)=0。[同一基域WC源与完整CT配对](results/R1084-the-common-ramified-base-pairing-and-both-smith-layers.md)将所有混合C识别为同一完美配对L，两pure源交叉秩δ给两层维数d+2g+2δ与2pr−3d−2g−2δ（g=dim S_K[p]）。[原全严格Selmer群](results/R1084-the-full-ordinary-selmer-subgroup-strict-at-every-original-mark-of-the-plane.md)及其[每个预定整深度](results/R1084-strict-selmer-through-each-prescribed-integral-depth-on-the-original-plane.md)已给真实基Q,v0,v1,Z；[原精度混合点与全usual消子](results/R1084-the-mixed-usual-class-is-an-actual-point-and-annihilates-the-whole-usual-sha.md)进一步给xyα usual即真point，双norm仅一位，选择B≥exp_p(S_K)+2后xy消整个Sha(U)[p∞]。这些实结论仍与bad相容；当前门是用具名来源获得与此精确消子不相容的真实usual类，或在新三标签输入付完整整点格和所有地方条件，不把抽象Smith或额外Frobenius自由当来源。

[各循环符号Smith](results/R1084-the-exact-signed-finite-sha-groups-on-all-original-cyclic-branches.md)与[原U全负群](results/R1084-the-entire-negative-finite-sha-group-on-the-original-two-block-plane-is-elementary.md)进一步给兼容初始first-coefficient/quadratic选择的同一U上Sha(U)[p∞]^−=(Fp)^(pr)，正有限商阶为|S_K^+|p^(pr−2d)。旧R0的全Tq^-冻结是此负号指数结论的实际输入；它未消除基域正号可除部分。

[三标签全导中性与原整轨](results/R1084-full-conductor-quadratic-neutral-and-exact-three-label-original-orbit.md)已用真相邻core精确指数取出同一F的两正首层及负Z二层，残轨p³−2、dual余格k[ε]/ε²。其neutral cyclic全WC核0且norm多出Z。此处F在L是真point、在D是有限cohom；仍须付遗漏旧块的全finite行和真D整点格，再找与bad不相容的实际关系。

## 四、仍保留的其它原问题与计算入口

原 E389 supersingular 路线的完整 Cartan 算术读者 $B$ 满足 bad $\Rightarrow\operatorname{FixSum}(B)=0$，而 $C^2(Bf_*)\ne0$。原群环迹、真实 $P(U)$ 包络、全部 horizontal mass 已付；仍欠同一个原算子的 trace 非零或合法算术反向对应。非零作用不能代替 trace。细节及原固定标签都在本次逐字归档和此前链。

O7/E17 原高阶共同整除、E63 真 Robert 两变量读数、R295 原 $S$ 的 $J'$ 与外分母、R1073–76 固定有限族/负二路线、R1078 完整双槽/全局 norm 障碍、R1079 原父环类导数均仍开放。前卷明确恒零、旧谱杀掉或严格回到同一原槽的输入不重做。

原 306 图/1156 格生产：v22 的 21000 秒超时、完整 2255 商链及部分 306 乘法均不等于终门 PASS。仍须原完整 $rB=h$ 与其余生产门；新输入或新实现解决原风险后才跑，不原样重跑。数学执行只用公开 Actions；launch 前检查账户未完成 jobs，守 4 CPU/16GB/6h、同时不超过20任务；不保存可重算输出。

每次真实 pull 后的根/课题 README 读点、执行状态和原生推送回执见 HANDOFF。每条完整结论独立推送；非快进立即 pull --rebase 后重推，禁止 force。

[本卷此前完整新增记录](OPEN-before-terminal-weight-four-two-sign-order-and-the-auxiliary-miller-ray-20261130.md)，逐字正常分卷；原证明与未闭门不改。

## 本卷新结论

已证明：证同一原Miller辅助射线能指定真权四迹，保全非幂与P本原，并得两符号good Hecke整像与实际未分歧H¹阶。 [完整证明](results/R1082-weight-four-two-sign-order-and-the-auxiliary-miller-ray.md)。

已证明：每个去一标群给负号有限测试，完整中心交换子保持Wsmall全轨与旧校准；同一新R1使全部原早行整除y³，故j≤n−2。 [完整证明](results/R1084-simultaneous-vanishing-of-the-first-earlier-singular-coefficient.md)。

已证明：完整Miller有限值指定一条全域strict参考伴类的真实奇异留数；其物理权四连接像只在原q非零，并保实际a_q(h1)/p单位。 [完整证明](results/R1082-singular-transpose-of-the-original-inverse-miller-value.md)。

已证明：各预定深度以一素数同时清除全部其他局部杯；原全轨道Milnor符号等于固定有理点调节子，比例是真Weil配对唯一单位。 [完整证明](results/R1082-original-miller-milnor-symbol-and-the-fixed-mordell-weil-regulator.md)。

已证明：全除点推前扭子与原符号给X上的H³，q留数是真Pic⁰/n类；两退化箭与原Iwahori中间商在模p送入原h1、Wp负分量。 [完整证明](results/R1082-original-miller-leray-class-on-the-weight-four-middle-grade.md)。

已证明：真CM图√−7保持原p水平线，交格中间值为单位；全退化及Wp后归约为固定非挠点x−cx真Kummer，得物理权四负七扭本原全域Heegner类。 [完整证明](results/R1082-a-primitive-physical-weight-four-heegner-cycle-of-discriminant-minus-seven.md)。

已证明：实际负七Heegner图乘负959域反循环射线单位，给原h1χ137的全深度物理调节子；仅q处阶p，模p为完整Miller符号唯一单位倍。 [完整证明](results/R1082-physical-heegner-graph-and-anticyclotomic-unit-for-the-miller-residue.md)。

已证明：原负七扭全Bloch–Kato整格为Zp·Z7；完整负959属字符图Z959=t_p Z7且t_p∈pZp，固定主除子给残余零，真trace零模p²射线检测v_p(t_p)=1。 [完整证明](results/R1082-full-negative-weight-four-selmer-lattice-and-the-divided-minus959-cycle.md)。

已证明：同一完整新R1以真实双数杯积、惯性嵌套交换子和所有标记的符号选择，同时杀早期二次奇异系数；e早行属y³、原反向投影属y⁴，j≤n−3。 [完整证明](results/R1084-simultaneous-vanishing-of-the-quadratic-earlier-singular-coefficients.md)。

已证明：同一完整分裂圆先在整点格除p^{2b}，保留被p^b乘过的三次项，得到原三导数的四条实际Bockstein关系与原字符特化。 [完整证明](results/R1084-actual-split-heegner-polynomial-and-mixed-bockstein-lift.md)。

已证明：原primitive transvection的单循环p^a域全WC核恰为两条通常方向Z/p^v⊕Z/p^{a−v}；每个高忠实因子真π-Selmer一维且Sha全零，点性只付a层。 [完整证明](results/R1084-one-cyclic-field-capitulating-both-original-protected-usual-directions.md)。

已证明：小合成域Γ=Cp²×Cp的实际norm-kernel点格、真正Res身份和Sha消失给出一条阶p²全WC根；此篇保留全部分歧usual检验给下一条。 [完整证明](results/R1084-actual-order-p-squared-root-in-the-compositum-of-the-two-splitting-fields.md)。

已证明：保强whole-C0 freeze和旧标p²局部层后，全部ramified评价零理想为(y^{p−1})；小M/K全usual核恰Z/p²·X1⊕Z/p·X2，原根确实usual。 [完整证明](results/R1084-the-actual-usual-root-and-complete-unequal-depth-original-sha-kernel.md)。

已证明：原相对同源的整点Kummer像恰y·k[t]e⊕k·resX1；τ=res_U e为非零G不变usual类，usual降至C1当且仅当j=0，且始终在强freeze小M中存活。 [完整证明](results/R1084-the-reverse-kummer-map-and-the-invariant-usual-class.md)。

已证明：全同源图的算术HS集中、完整迹矩收缩及无零theta Wronskian，给真正codim2 étale Abel–Jacobi权5/2系数模性；方法注明Du，所需特例逐项重证。 [完整证明](results/R1082-isogeny-diagonal-and-unconditional-etale-abel-jacobi-modularity.md)。

已证明：判别式−7完整属权在原32p权四分量得到实际向量系数模性；唯一7处因子a7(h1)²−56²为p单位，原good Hecke保全部非本原向量。 [完整证明](results/R1082-genus-weighted-abel-jacobi-coefficients-at-the-original-level.md)。

已证明：同一物理h1与四水平根给严格4t_p²=u1²：完整负959图一次p可除等价原充分判据；无需负扭复高度或L′非零。无限p的第一次非零仍欠。 [完整证明](results/R1082-the-divided-negative-heegner-graph-and-the-original-central-period.md)。

已证明：原U/K上全usual Sha满足p²Θ=res corΘ且pSha(U)被G固定；原整三槽的补偿行Ω在预留一层后全usual，残余为原保护p²类的限制。 [完整证明](results/R1084-the-whole-old-sha-transfer-and-the-high-usual-three-slot-row.md)。

已证明：n=p时对任意预定B，可选一完整导子使原e全部R0局部行模p^B为零；真松弛群环图、惯性嵌套交换子与有限加法群环顶系数付全整数窗，再多留两层得原反向投影真点。 [完整证明](results/R1084-the-complete-earlier-local-rows-at-every-prescribed-finite-depth.md)。

已证明：原完整w可成为U上精确零范数点，M_U=M_K⊕Zp[G]/N_G，完整WC核即原通常平面；两轴compact全部对方旧标冻结在同域成立。 [完整证明](results/R1084-the-whole-original-integrated-point-and-exact-mordell-weil-lattice.md)。

已证明：同一M的每个循环D_i/F使有限Sha的全部既有Smith指数恰升一且不添p块；M/U既有指数升一，全部新p块由原标记数R和可除余秩d精确计数，完整Brauer比p^{(p−1)(d+2)}。 [完整证明](results/R1084-the-complete-finite-smith-comparison-in-the-same-compositum.md)。

已证明：原完整负959权四图的首个整商等于实际J0(32p³)双端加权完整导子p属轨的Kummer；全旧主除子与模p²系数包含均付，非零精确检测v_p(t_p)=1。 [完整证明](results/R1082-the-divided-weight-four-graph-on-the-three-edge-jacobian.md)。

已证明：同一真双支整代数R有Heegner比H∈R，完整Betti比W=4H²；原t_p/p=−2(m_D/m7)H′(0) modp。局部模p变形与原第三Betti读数同一非零门。 [完整证明](results/R1082-an-integral-heegner-square-root-of-the-three-edge-winding-ratio.md)。

已证明：真coaugmentation负号wedge虽在每个循环子群消失，却由原B_t(X1,Z)单位检出于H¹(G,Sel∞U)，不能推出额外有限负Sha。 [完整证明](results/R1084-the-essential-negative-wedge-survives-in-infinite-selmer-cohomology.md)。

已证明：真全仿射线isogeny点指数与可除核均付，得|S_U|=|S_K|p^(2pR−2d)、p²S_U=res S_K，且I^p消整个原usual Sha；两初始Smith层和精确确定。 [完整证明](results/R1084-the-exact-finite-sha-order-on-the-original-two-block-plane.md)。

已证明：两个真实反射固定域isogeny给有限通常Sha的正号Brauer商p^((p−1)d)、负号商1；所有未知可除费用归正号。 [完整证明](results/R1084-reflection-signed-masses-of-the-finite-usual-sha-quotients.md)。

已证明：真p² Baer差通过(E₂a−d₊b)/p同构实际ker N0²，底顶比−2；所有good Hecke首变形与β_h−β_X=−2∂N逐式成立，原Miller连接非零保持具名源。 [完整证明](results/R1082-the-difference-of-the-two-integral-lifts-in-the-three-edge-jacobian.md)。

已证明：所有真混合C由同一基域WC群L给出且完整CT配对相同；两pure真交叉秩δ精确确定dim(pS_U)[p]=d+2g+2δ和dim S_U[p]=2pr−3d−2g−2δ。 [完整证明](results/R1084-the-common-ramified-base-pairing-and-both-smith-layers.md)。

已证明：每真循环C的负有限群为(Fp)^rC、正p核维rC−d；全U正号质量|S_K^+|p^(pr−2d)，负号质量p^(pr)，整对偶反号费用完整保留。 [完整证明](results/R1084-the-exact-signed-finite-sha-groups-on-all-original-cyclic-branches.md)。

已证明：兼容原初始B选择的同一U，全负usual Sha恰(Fp)^(pr)；原已冻结Tq^-全基消掉两pure跨配对，完整Burnside范数消去p。 [完整证明](results/R1084-the-entire-negative-finite-sha-group-on-the-original-two-block-plane-is-elementary.md)。

已证明：两组原 $32p^3$ 水平旗的端元在同一阶 $p^3$ 循环群上交换，由此给出良 Hecke 短范围内全部有限水平交数为零的界。 [完整证明](results/R1082-short-hecke-separation-of-the-two-horizontal-cm-packets.md)。

已证明：对实际固定导数R及order-p字符，若真通常Selmer为 A⊕(O/π^k)^2、M=(p−1)J>|R|+2k，则新选一个相邻原ordinary core给出完整字符Heegner点非挠及 vπ(Wχ)≤|R|+2k；全部旧脸Euler项与Howard真finite–singular单位均付，条件是该实际R的精度预算，不把抽象KS非零倒推点。 [完整证明](results/R1084-a-primitive-adjacent-core-detects-the-actual-point-of-a-higher-selmer-character.md)。

已证明：原真平面 Strict_p=W⊕kv0⊕kv1⊕kZ、维p²+2；原完全split transvection对全部实际λ的双纤维二次恒等式给正商两条Bockstein，整essential wedge排除负余线。W旧处完整零由U内两norm及额外一位证明；兼容负Sha的全部旧finite读取为同构。 [完整证明](results/R1084-the-full-ordinary-selmer-subgroup-strict-at-every-original-mark-of-the-plane.md)。

已证明：同一原U上两条正usual p²类满足pΘ=res b′，在旧两块对真P/Q有指定相反partial charges；纯轴最高循环差有限非零，但实际residual顶属于NtTq、整个点格、紧v0及原保护类，冻结后没有额外独立Frobenius自由。 [完整证明](results/R1084-two-usual-order-p-squared-classes-and-the-exact-tester-norm.md)。

已证明：先定B再选原U，所有1≤b≤B真Strict_p^b=(Q/p^b)⊕(Z/p^b){v0,v1,Z}自由秩p²+2；U内双norm付一位给完整旧零，全global coefficient单射及WCusual反射完成上界，无固定导子无限精度断言。 [完整证明](results/R1084-strict-selmer-through-each-prescribed-integral-depth-on-the-original-plane.md)。

已证明：原U上xyα usual即在原p^b精度已是真点，两个norm以本原整列消v0/v1；双整norm的Smith cokernel指数p，至多一位入共同核。预选B≥exp_p(S_K)+2后，xy消掉完整usual Sha(U)[p∞]，不是只finite商。 [完整证明](results/R1084-the-mixed-usual-class-is-an-actual-point-and-annihilates-the-whole-usual-sha.md)。

已证明：固定−55完整属包、实际四分之一平移β与原−7包给kerN²内真实有限Tate测试点U；Λ0=[NU,D−]为本原p次根，原−959完整属读数Λ=[U,4YDη]=Λ0^(4H′)。原p射线另加χ−11(p)=−，保所有Pic标及剩余域norm；本原性仅属于比较分母，无无限p分子非零宣称。 [完整证明](results/R1082-two-fixed-horizontal-cm-packets-detect-the-original-first-coefficient.md)。

已证明：实际H=A⊕(O/π^d)^2且M>|R|+d时，完整Wχ的精确π阶为|R|+d；同一新core处两finite方向给strict长d，切换群循环，真FS及同一primitive点检测给等式。d+1≤p−1时原全binomial系数P_d modp真实非零，含完整c标架与对角p/π比较。 [完整证明](results/R1084-exact-faithful-heegner-index-and-primitive-full-binomial-value.md)。

已证明：真三标签域包含原U；四支持同时finite/transverse翻转，固定三槽Boolean目标仅添16(p−1)标且先定计数再定深度。全部degree-p子域真faithful点、norm=pM_K、指定正usual一线WC核；唯一中性角色π³双short项，其余π双short。不宣称全三维整coaug格。 [完整证明](results/R1084-a-three-label-extension-with-a-prescribed-cubic-neutral-character-and-all-cyclic-kernels.md)。

已证明：第三标签首向量定为−aL0−bL1后，唯一全导中性ν=(a,b,1)具有非零偶二阶、radical为真负点Z；同一全P_R的integrated F两正一次及真Z二次使dual理想余商k[ε]/ε²，原orbit维p³−2。中性C的全WC核0、norm/pM_K恰Z，F仍只在L真point及D有限cohom。 [完整证明](results/R1084-full-conductor-quadratic-neutral-and-exact-three-label-original-orbit.md)。

已证明：选R2时真冻整T=Q_U+v0+v1+Z，其base交恰保护三维；对全部χ(R2)=0分支保每遗漏Dq并使整个faithful usual Sel局部零，双Artin因子/所有π费用/p² Fourier已付，Nu w在预定深度是真U点，随后w的每个R2完整local行另降一位为0。两束active新标签而漏旧块仍未付。 [完整证明](results/R1084-the-old-plane-norm-of-the-three-label-coefficient-is-a-genuine-point.md)。

已证明：同一−959最大阶两半属在真正Jacobian投影后给4YDη的明确整除子代表；旧无权D点非挠给本原Λ0，e(Sa,Fr a)=Λ0^(−χD(q)H′)。另选q使全水平标逐个SS且Fq²有理；真T3A=2B+C3保两条导3下行，e(Sa,c3)=Λ0^(2H′)。没有无限p分子非零宣称。 [完整证明](results/R1082-one-original-genus-half-and-its-frobenius.md)。

已证明：充分大研究p有固定C，使eS在整个J₀(32p³)[p]上由n≤Cp、(n,2p)=1的T_nS实现。四维系数格保留整粘合，同层模微分与固定分量有限jet界给完整好Hecke代数的线性长度界；没有属值非零推论。 [完整证明](results/R1082-short-good-hecke-on-the-full-three-edge-image.md)。

已证明：在加强的同一三标签选择上，所有p−1个特殊平面的原完整Heegner系数均返回实际norm-zero点；generic轨饱和、全WC核两Xi及norm=p²M_K，唯一exceptional轨指数p、全WC核一Xi及norm=p²M_K+pZ。整连接映射为中性方向的外积。 [完整证明](results/R1084-the-original-heegner-orbit-on-the-special-plane-pencil.md)。

已证明：同一三标签完整源的旧平面真点范数生成整个Q_U，xyw可在D返回实际双norm-zero点；循环轨在Kst中的缺额恰为ν方向两位、指数p²。完整相对点范数NuKst=xyQ_U，Kst,U/NuKst=Fp；不把混合核结论外推到整个M_D。 [完整证明](results/R1084-three-label-mixed-point-lattice-its-two-digit-saturation-and-the-actual-relative-norm.md)。

已证明：中性C的两条全旧标strict负usual类成非退化CT平面，x给两正Xi。例外V/C的真实两层WC核精确挑出共享b，独立b存活且非可除。全负usual范数为共享b正交补，在该显式平面内恰为共享线，给真实norm lift及严格排除另一条norm。 [完整证明](results/R1084-neutral-cyclic-strict-negative-pair-and-exceptional-relative-kernel.md)。

已证明：每个充分大研究p及依p足够大的j可选正密度q，使全J(Fq²)[p∞]=J[p^j]、原−959两半属及−7指定点的准素约化均已在e分量、两旧点本原；κ_{p^j}=−(q+1)/p^j乘整个群的准素投影，无需对有限域点施好Hecke算子。 [完整证明](results/R1082-whole-raw-cm-primary-reductions-without-good-hecke-projection.md)。

已证明：全导中性C的任意指定strict负b、xb=resξ可由完整原单圈系数B_r给NB_r=a resξ、TB_r=−ab，a为单位；相等发生在有限H¹，保全部旧标、两个新圈与各p个split branches，CT非零pair由两个原一阶矩实现。 [完整证明](results/R1084-two-full-split-heegner-derivatives-recover-the-neutral-strict-negative-pair.md)。

已证明：同一C的全部真实split辅助素均满足W_r=l_r z_r Jd_r、TB_r=l_r(−z_r b(Jd_r)+e_r(Jd_r)Z)，J为固定非退化交替映射。可冻结整个M_C同时令d,e独立，得真实strict usual B_r、core=0而第一矩为Z单位倍。 [完整证明](results/R1084-all-split-first-moments-and-a-nonzero-neutral-point-with-zero-corestriction.md)。

已证明：在原C与例外平面上，真实parent V=x²f(σ)P、NP=Z，原中性全数组的二阶系数c₂=f(1)≠0精确给CT_C(b(Jd),b(v))=c₂d(v)。原E[p²]导数T⁻整零于全部旧marks，仅新split circle的一次除p贡献。 [完整证明](results/R1084-the-integral-split-circle-lift-reads-the-full-quadratic-heegner-coefficient.md)。

已证明：每条原Hecke分支与属标的外边移标交权恰−Nrd([A,B])/(4p Trd(AB)²)，三边交重等于中央边交重；仅交换子范数p进赋值1贡献，短Hecke下水平素数为O(p)。 [完整证明](results/R1082-full-outer-flag-intersection-commutator-digit.md)。

已证明：同一三标签中每个V′⊃C的完整Frobenius零群核限制像为R_c(u,0,Y²)⊕R_c(Y^(p−2),0,0)，有限系数维数p，WC恰共享b_a及其正导数；原一阶矩T_C整杀完整像。 [完整证明](results/R1084-complete-transverse-corestriction-on-the-exceptional-plane.md)。

已证明：原例外平面Γ上p I_Γ Sha(E/V)[p∞]=0，包含可除部。非中性循环域的真dual-transfer杀增广；中性域真实负norm的导数是已cap共享正线，所有循环norm经Burnside恒等式相加。 [完整证明](results/R1084-exceptional-plane-p-multiples-are-galois-invariant.md)。

已证明：例外平面的真负通常Sha中有z∈Sha(E/V)^−[p]且cor z=b_a；z与res b_b形成阶p²、指数p的非退化辛直和因子，res b_b在全通常群也不可被p除。 [完整证明](results/R1084-an-order-p-negative-norm-and-symplectic-summand-on-the-exceptional-plane.md)。

已证明：原D中全部p+1个V⊃C各使规定共享负严格线cap；完整原W_V=A/(X^(p−1)Y^(p−2))的真socle为共享Xi与Z，完整core一阶矩零迫res b共享∈W_V，再以三实际惯性差的点饱和实现。 [完整证明](results/R1084-every-plane-over-the-neutral-field-capitulates-its-prescribed-strict-negative-line.md)。

已证明：无新增split圈的完整原点混合Hessian Hℓ=−Σνℓgw直接降为b(Yℓ)+kZ并给原非退化CT；真平面cubic Qℓ满足(h−1)Qℓ=−2c₂Z、(t−1)²Qℓ=2Yℓ，任意点解(h−1)m=Z的二阶WC读数均−Yℓ/c₂。 [完整证明](results/R1084-the-original-mixed-heegner-hessians-and-the-exact-cubic-obstruction.md)。

已证明：真中性点NP=Z给唯一相对H¹生成元a=(u−1)P；Kst=Q*+Q_C，交π²Q_C，全部指数p²由同一physical C点补足。沿Hν真点范数为π³Q_C，不变/范数商O/π³。 [完整证明](results/R1084-the-physical-neutral-point-generates-the-entire-mixed-saturation-and-neutral-norm.md)。

已证明（候选整格相容性）：指定R、NH F/p及Z/p+NH F²/(2p)黏合格同时实现两条正负链、每过中性域平面指定cap、旧双norm核指数p²及nu剪切；这是明确候选格计算，未识别为实际M_D。 [完整证明](results/R1084-integral-model-for-simultaneous-neutral-capitulation-and-two-old-norms.md)。

已证明：在原−55子射线，完整Z=S_Z(1+W)(β−β⁻¹)D5的同一整Hecke主除子给α*、α−∈Q(√35)范数1；真实q处下方p幂剩余本原，α*的指数比为4H′(0)，保留全q+1邻点与p^(2j)整修正。 [完整证明](results/R1082-two-real-quadratic-primary-hecke-kernel-values.md)。

已证明：固定Q(√35)中可把全部单位及任意预定有限S上的素理想权同时杀掉，并保原分母本原；原period恰为全水平有限理想和之比Bq(D*)=4H′ Bq(ND−)。式中无悬空垂直、单位或无穷修正。 [完整证明](results/R1082-finite-ideal-ray-sum-for-the-complete-original-cm-period.md)。
