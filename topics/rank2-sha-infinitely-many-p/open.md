# 未解决问题与当前原始输入

会话：Astra-rank2-Sha-0b097461-20261127。**主目标未完成；继续研究，不等回复。** 完成标准是固定 $E/\mathbf Q$、$\operatorname{rank}E(\mathbf Q)\ge2$，对无穷不同 $p$ 证明整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。有限素数、变曲线、条件桥及数值证据不算完成。

[此前完整 open 逐字归档](notes/OPEN-before-fixed-original-tame-source-20261130.md)，含全部旧门、公式、未闭分支与更早归档链；归档不代表其中问题已解决。当前状态见 [HANDOFF](HANDOFF.md)、[新增结论](results.md)、[续四索引](notes/PROOF-INDEX-R1051-R1100-CONTINUATION-4.md)。以下只压缩接续入口，不更改任何原证明或否定结论。

## 原超奇异低阶候选已排除

已证明：原 E137 的完整混合函数 K 对所有充分大 p≡3 mod4 满足 [z^p]K≡[z^(2p−1)]K≡0 modp。先前单Fricke、全二步树角、P¹留数和绕行首p商中等价的低阶单位判据，均不能在充分大惰素数给出所需实例；旧文的条件比较公式保留，非零频率问题由此消去，主目标并未完成。证明来自每一极小global列的实际finite local row与完整Coleman Γ作用，见[全低系数消失](results/R1082-the-true-finite-local-row-forces-both-low-coefficients-of-the-original-mixed-critical-series-to-vanish.md)。新的原整读数是 R_p=[z^(2p)]K2+2Bp[z^p]K；Bp估价−1，必须保Kp/p，bad维至少4迫R_p≡0，rank2下未自动消失。继续原全标记的更高读数及真实双Γ方向，不把辅助单位或抽象det当非零。

已证新的实际原全局类：令D_j=a_(p+jN)、B_j=a_(1+(j+1)N)，R=D_(p+1)−D₁−D_(2p)是usual局部直线的非零坐标；R_X=(D_(p+2)−D₂)/2−B_(p+1)^p+D₁满足ΔγR_X=cγR。原完整椭圆单位g在真实第二分点方向除一次变量所得κ_X确属原usual Selmer，R_X(g)正是其局部Kummer坐标；非零则整个usual维为2，原Sha[p∞]=0。[全整系数与全局条件证明](results/R1082-a-complementary-ordinary-local-coordinate-and-the-first-derivative-of-the-complete-elliptic-unit.md)。当前必须证明这个同一原类在无穷p的实际非零，不能用另选局部单位或另选点替代。

另一个已严格落到原全局算术点的读数是第一分点圆盘二阶C₂。原ψ算术点的最大余子式整向量∈Iψ^(r−1)，真正local reciprocity令前r阶消失。原全部g的primitive Schneider–Teitelbaum Mellin函数M_g满足C₂=pM_g″(0)/2；同一盘U=1的完整临界值h_(p²)非零，故其零阶e有限且e≥r。现在需证明无穷p的C₂≠0（允许任何有限估价），或真实e≤2；e有限、其他高权非零和不同点的非零均不替代。[全部比较及精确p因子](results/R1082-the-primitive-supersingular-mellin-moment-and-the-finite-order-of-the-original-arithmetic-zero.md)。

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

[本卷此前完整新增记录](OPEN-before-terminal-fixed-level-sharp-angular-weight-20261130.md)，逐字正常分卷；原证明与未闭门不改。

[本卷此前完整新增记录](OPEN-before-terminal-full-signed-hilbert-spherical-hecke-test-20261130.md)，逐字正常分卷；原证明与未闭门不改。

[本卷此前完整新增记录](OPEN-before-terminal-fixed-level-shimizu-complete-marked-pair-20261130.md)，逐字正常分卷；原证明与未闭门不改。

[此前完整未闭门与新结论](OPEN-before-api-full-two-star-double-inert-trace-20261201.md)，逐字正常分卷，保留全部证明和旧档链。

## 当前K=−7原标记的新双惰射线

固定E137、p≡7(mod8)、χ−7(p)=+、χ137(p)=−。新q同时惰于K、I且pa∥q+1，F=Q√7在q分裂。原136属、两32旗、全部Hall和先2(1−c)后导数保持。

- [整个通常Sha判据](results/R1082-an-inert-kolyvagin-prime-in-both-cm-fields-tests-the-entire-usual-sha-group.md)：原生FS为sing=Fq finite，全a；bad迫完整κq零。
- [同q本原参考](results/R1082-a-study-relaxed-class-makes-the-companion-derivative-primitive-and-recovers-the-original-second-coefficient.md)：E1 rank0 relaxed β+和E7负点joint选q，PT迫参考W′单位；真二阶为固定单位×WγW′。
- [全部双端迹](results/R1082-the-complete-two-star-trace-at-a-ring-prime-inert-in-both-cm-fields.md)：全O[C]无分母(q+1)²-neighbor，零行列迹后原读数−Σd(a)d(b)B(g_a,g_b)。须证指定原完整读数非零，generic/local/改torus或变角色值不够。

原split q−1旁路也继续：四次Katz中心二矩、真实K0≠0及垂直变量恢复全原阵列已证；固定lowcritical/Eisenstein–Kronecker槽的全q加权非零仍待，不能从单shell非零推得。此前所有精确条件见上方完整档。

新增普通研究素数入口：[p完全拆KI的完整usual判据](results/R1082-a-split-ordinary-study-prime-and-the-complete-heegner-derivative-at-a-double-inert-ring-prime.md)仍保χ137(p)=−、双惰q、全136/两32与同q参考单位；真实整群环等式2c_jb_j^κA_j=(p−uε_jZ⁻¹)P_j恢复原球，二阶仍是单位×目标导数。[两p位四种真实普通方向](results/R1082-either-ordinary-orientation-at-each-split-study-place-preserves-the-complete-two-star-toric-test.md)已将原全群环周期精确乘单位，二阶可无损回原球；指定全球系数非零仍待。

[此前完整未闭门与新结论](OPEN-before-api-exact-gaussian-katz-every-tame-depth-20261201.md)，逐字正常分卷，保留全部证明和旧档链。

[此前完整未闭门与新结论](OPEN-before-api-original-mixed-second-positive-usual-class-20261201.md)，逐字正常分卷，保留全部证明和旧档链。

[此前完整未闭门与新结论](OPEN-before-api-original-supersingular-fixed-torsion-square-20261201.md)，逐字正常分卷，保留全部证明和旧档链。

[此前完整未闭门与新结论](OPEN-before-api-original-every-mixed-whole-selmer-descent-20261201.md)，逐字正常分卷，保留全部证明和旧档链。

[此前完整未闭门与新结论](OPEN-before-api-original-fricke-fixed-path-angular-return-20261201.md)，逐字正常分卷，保留全部证明和旧档链。

[此前完整未闭门与新结论](OPEN-before-api-original-fixed-short-inert-two-point-readings-20261201.md)，逐字正常分卷，保留全部证明和旧档链。

## 本卷新结论


已证明：保持已供应的同一短惯性t不变，借全部最浅正则父点的真有限张成选择J使u(t)、Z(t)同时非零。其首惯性导出v_t为非零正号通常严格类、B_J(v_t,Z)非零。对同一全部137标与双32旗的整点Y，原Hall分解和实际增广格给res_J v_t=κ_zC(Σ binom(−i,r−1)s^iY)，以及δ_J(v_t)在固定C_t上由实际A_J点表示；两向共用同一Y和同一类。坏素假设经原完整Kolyvagin消失真正给短Hall的z_C整除，再显式扣除整迹项使第一点同时具两条零范数。未借增强精度更换原短t。 [完整证明](results/R1082-the-specified-short-inert-circle-and-a-least-depth-regular-circle-give-two-integral-point-readings-of-the-same-derivative.md)。

已证明：原完整超奇异Coleman两分支的每个系数及未变形临界值均满足v_p a_(i+sN)、v_p h_(i+sN)≥d_p−s（i=1,p）。Γ−1的整上三角作用提高混合估价一格，原global有限首行补齐缺因子，真LT对数与逆代换保此估价。前p项的指数母函数确由第二分点群的c、c^p两个真实加性角色给出；在同一完整Galois复形加真局部行，其首可存项是残核到余核的一阶Bockstein行列式。未证明该原行列式的非零频率。 [完整证明](results/R1082-integral-weights-and-the-two-additive-characters-of-the-second-gaussian-division-field.md)。

已证明：在原第二分点方向上，实际LT形式群到(p+2)圈给R=D_(p+1)−D₁−D_(2p)的Γ不变性；用真norm coherent多项式单位及互异q-Frobenius指数轨证明(D₀,R)是完整剩余局部对偶基，R在usual Kummer直线上为同构。R_X=(D_(p+2)−D₂)/2−B_(p+1)^p+D₁满足ΔγR_X=cγR。原完整g的极小global向量确可除第一次变形变量，所得κ_X的所有usual局部条件均成立，R_X(g)就是其local Kummer坐标；非零即d_p=2、原整个Sha(E137/Q)[p∞]=0。仍须证明无穷p上原g的该读数非零。 [完整证明](results/R1082-a-complementary-ordinary-local-coordinate-and-the-first-derivative-of-the-complete-elliptic-unit.md)。

已证明：对原给定短惯性圆C，真实A_C残余局部条件在旧t正是横截平面，整个Sel_z=严格正超平面H。新增惯性导子域H_n在旧t完全分裂，故原完整137/32标Kolyvagin点在旧位降下仍保持真正点条件，无额外z费。实际初Kummer深w_t+1给O秩1及whole usual Sha(A_C/K)=M²有限；H全正与整signed CT迫全部非零有限块偶长，故half length≤w_t<(p−1)/2，整个群被p杀，且d−2≤length M。此为同一指定短C的完整辅助群，不宣称原E/Q已完成。 [完整证明](results/R1082-the-full-usual-group-of-the-specified-short-inert-norm-kernel-is-finite-and-its-even-blocks-have-half-length-at-most-its-actual-hall-depth.md)。

已证明：固定原短惯性t₀及其C，不抬高p∥t₀+1：原最浅J的横截Selmer有一个长度h+1的长块及d−2个真二槽短块，h≥e−r，故其实际三槽底恰kv₀。新正则χ可保持全部普通一级/二级矩阵，而任处方真正横截混合二阶行；原全部Hall导数在每个η+aχ上的深度统一≥r−1，最低项P_t(a)为次数≤r−1的实际多项式。真三槽配对的次数<p恒等式令其导数模kv₀遍历H/kv₀。因此任指定x∈整个严格H可在单个新增正则平面中由实际首导出值张成，原固定A_C的整个z-Sha socle在一个正则合成域点化。未把短t的长块冒称满p块。 [完整证明](results/R1082-spanning-the-whole-transverse-space-with-the-original-derivative-at-one-fixed-short-inert-prime.md)。

已证明：保持同一最浅regular J和原短惯性C，对任正号D_J(x)可选pure regular L，使整个通常Sha(A_J/K)[p∞]在L上单射而该类在固定CL上消失。真实t₀惯性作用于横截二槽上项sσ，和严格负底平移的一次交换子处方横截行，同时固定全部ordinary A_J^∨[p]及完整box治理资料；full finite norm因此对旧整dual Sel_p满，CT给整个旧群单射。原完整娘点在CL基变后则给同一D_J(x)的真点化。多类可在共同regular合成域同步，未把水平保留与竖直消失移到不同强素数。 [完整证明](results/R1082-preserving-the-old-faithful-group-and-splitting-a-specified-class-after-adjoining-the-fixed-inert-circle.md)。

已证明：同一指定短C、同一真实regular J、同一完整137/32/Hall点Y的导出v_t，在CJ所有p个异于C的度p子域上都给实际A_C点。对h=gs^a、ab=−1，整点Q_a=z_h(b_j(s)Y/z_g−b_j(g^b)Y/z_g)由真Kummer不变性和b_j(1)∈p证明整，且(p/z_h)Q_a=(p/z_g)b_j(s)Y−pR_a；无需bad或v_t来自基域点。其真实norm=(b_j(1)−b_j(g^b))N_sY保原Euler。结合已证固定t张成，在一个regular F中每个与C互补的D都使固定A_C整个z-socle cap，真正dual cor像因此落z_C^∨Sha(A_C^∨/K)。未提供该像外的dual norm。 [完整证明](results/R1082-the-same-inert-derivative-is-represented-by-an-integral-point-on-every-complementary-cyclic-graph.md)。

已证明：在真正ψ算术点，原全局relaxed类由非挠点局部log和完整互反均为usual，原最大余子式整向量∈I_ψ^(r−1)，r为整个原usual Selmer余秩。第一分点圆盘s=w^(p²−1)/p上真norm给F(1)=(p+1)F(0)、LT给L=(1−s)V且V(0)=V(1)=1。原未剪临界值的精确归一A_m=p^(m−1)h_(1+Nm)/binom(qm−1,m−1)有逐阶统一尾估，首行A₀=(p+1)a₁；原g前r阶恒消。其真实二阶C₂为保全部2/137标的显式收敛对数积分，C₂非零即可r=2、原whole usual Sha[p∞]有限，允许任何有限估价；未证无穷p非零。 [完整证明](results/R1082-the-genuine-arithmetic-point-taylor-expansion-of-the-complete-supersingular-elliptic-unit-on-its-first-division-disk.md)。

已证明：由Schneider–Teitelbaum真正局部Fourier同构，原f=dlog g/dz给唯一Φ-解析分布μ；完整q点norm严格给μ|pO=−p⁻¹[−p]_*μ。原primitive M_g(U)在同一个闭权盘解析，实际Euler因子与factorial/Ω/binomial比例J_(p^a)的极限恰p，故原C₂=pM_g″(0)/2=pN²μ(1_O×log²〈x〉)/2。辅助真实norm-fixed β−w只校准共同因子，不代原g。U=1的完整h_(p²)由绝对Euler积非零，故原真算术点零阶e有限，且e≥usual余秩r。仍须无穷p的e≤2或C₂非零。 [完整证明](results/R1082-the-primitive-supersingular-mellin-moment-and-the-finite-order-of-the-original-arithmetic-zero.md)。

已证明：同一原完整g的权p²最高临界值h_q=a_q总在p²内，且真算术二阶满足C₂/p²≡h_q/p²≡a_(1+3N)/2≡−a_(1+2N)/(3p) modp，比例严格为1。由F(1)=0、已证低系数消失及真一次积分=0，F/p³的残多项式被迫为c·s(1−s)(1/2−s)；完整过收敛尾与log端点的两次分母均已控制。于是v_p h_(p²)=2给原C₂非零及usual Sha有限，但零digit仍允许char0 C₂非零，频率未证。 [完整证明](results/R1082-the-value-of-weight-p-squared-and-the-leading-digit-of-the-true-arithmetic-point-second-derivative.md)。

已证明：原h_(p²)/p²（亦C₂/p²）的首位严格满足2·(h_q/p²)^(1/p)=A²([z^(3p−1)]K₂+2B_p[z^(2p−1)]K+B_p²h_p) modp。三项实际对应同标L(barψ^(3p+2),3p)、L(barψ^(2p+1),2p)、L(barψ^p,p)，所有2/137、周期与平滑因子沿原公式保留。真实LT群律混项指数皆被p整除，且总度1 modp²−1，延长H比较至3p；未知纯p次系数恰由原两个普遍整除消掉，两处分母都已付。没有证明指定三项剩余和在无穷p非零。 [完整证明](results/R1082-three-mixed-gaussian-critical-values-of-linear-weight-read-the-first-digit-at-weight-p-squared.md)。

已证明：在原lemniscatic参数t、真二挠平移A(P)=Z(P+T₀)、Frobenius变量w=t^p中，特征零椭圆对数的整个p²以下整截断满足z(t)≡A(P)+a(1/(2w)−S(w)) mod(p,t^(p²))。每个被p除的原系数由一进位付分母，Wilson精确给(c_r/p)c_m=2及c_r/p=−ka，故Frobenius校正的尺度和符号均保原differential。p²项恰首次估价−1。本式不宣称原Selmer判据已非零。 [完整证明](results/R1082-a-frobenius-expansion-of-the-original-lemniscatic-logarithm-up-to-its-first-nonintegral-degree.md)。

已证明：保持p∥t+1的原短t：所有t分支的global relaxed局部像L=L^⊥，finite交F₀=Rlocg⊕kZ使横截余商A为单循环J_e。L/F₀是A→A^∨的交替图，实际G和c皆等距；在c本征循环生成元上不变性与交替性强迫整图恒0，所以全部A都是真transverse局部像。global不变元必须降至严格H，故生成元为满p块；原浅娘保留的≥3槽已足以读其真norm=kv_t，整个M^t=R⊕J₂^(d−2)。同一δ_C(v_t)还得到来自Sha(A_C/J)[z_C]的真实cor源。此处不再需268的更深精度。 [完整证明](results/R1082-dihedral-duality-gives-the-full-transverse-finite-norm-even-at-the-original-shallow-inert-prime.md)。

已付原短C的完整ordinary norm=ky_C，以及同一J的实际negative两槽norm测试；仅有ky_C为范数不自动给其负号提升。当前需使(g+ker cor)∩rad B_(J,C)非空（可解必y_C∈K1，且不会三槽提升），并保该源在所需第二transfer中的配对。[完整证明](results/R1082-the-fixed-short-inert-circle-supplies-an-ordinary-norm-with-a-two-slot-test-for-a-negative-faithful-norm.md)。

新t的实际二阶有限读数已给δ_JZ在该C的真分裂（等价Z为JC/C点范数），其H恰K1；这同时令普通有限cor像正号落K1，故并未给与δ_JZ非零配对的同源范数。继续保同一实际点来源寻找该配对，不能挪用原t₀的u(t₀)单位。[完整证明](results/R1082-a-new-inert-prime-detects-the-second-finite-coefficient-and-makes-the-fixed-negative-point-a-true-norm.md)。

原固定短C的整个负椭圆Sha已明确为忠实负群，且对z²保各偶长块一半；若原忠实首类y_C不等于严格正点X₀，则实际β_X₀≠0并有真正负CT对偶。下一门仍是该同一对偶从指定CJ的通常cor来源，不能以有限非退化替代norm。[完整证明](results/R1082-the-full-negative-elliptic-cassels-tate-group-over-the-original-short-inert-circle.md)。
