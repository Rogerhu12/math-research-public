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

[此前完整未闭门及本卷新结论](OPEN-before-api-original-full-depth-supersingular-critical-selmer-bound-20261201.md)，逐字正常归档；旧未闭问题不作已解。

## 本卷新结论

原输入已加强为整个p^B层估价：同一A_(p^(B−1))的v≥2B+log_p|Sha[p^B]|。只需无穷p各存在某B满足v<4B即可whole有限，v≤2B+1即可whole为零；原h_(p²)估价2或3均充分。C₂任意有限非零估价又界整个Sha阶≤p^(vC₂−2)。需原g的实际估价上界或C₂非零，有限阶存在和改选unit仍不能代替。[完整证明](results/R1082-one-complete-supersingular-critical-value-bounds-the-full-usual-selmer-group-at-every-prescribed-integral-depth.md)。

原完整div g的有限Gaussian算术augmentation解释已排除：显式L对每个拉回eigenα，原值24h(n₀²−n₀)非零，故不能以任何有限差分分解解释其真实Mellin二阶零。该L在研究p塔不有界；当前仍需原completed二阶的非零，有限除子专化不直接给它。[完整证明](results/R1082-the-full-marked-robert-divisor-survives-simultaneous-arithmetic-specialization-under-every-prime-to-conductor-gaussian-pullback.md)。

不同新t的次有限比例已把实际norm域完全分开：δ_JZ在每个pure C_i消失，在所有含两个不同rho的mixed degree-p图域存活。不能把pure的point norm搬至mixed图域。实际Xi−Xj给mixed图域的z^(e−2)T_J norm，须保该精确费用再找同源配对。[完整证明](results/R1082-distinct-second-finite-readings-separate-the-actual-norm-fields-in-an-inert-pencil.md)。

原C的可见整个socle已在同一JL/L同时获得实际norm与cap，L还保护原whole群；真实dual检验在JL仍非零。下一门是同一个对偶头的真点化或别的原算术冲突。不能再以存在aux对偶、不同斜率norm或ordinary父首值不为零代替：零父斜率也已核全有限群。[完整证明](results/R1082-the-original-inert-socle-simultaneously-transfers-and-capitulates-over-one-regular-step.md)。

原短C若有长于2的忠实块，已得保持同一t与局地圈的实际Hall深度严格下降；最小global混合圈whole Sha恰(O/z²)^(d−2)。此步骤没有使w=0，也没有在原global C消除长头。继续从实际两槽头及同源norm寻找矛盾，保所有Euler和Hall标。[完整证明](results/R1082-descent-of-the-actual-hall-depth-at-a-fixed-inert-mark-and-the-exact-whole-group-on-a-minimizing-mixed-circle.md)。

两槽固定惯性圈的全usual辅助Sha已可在有限pure regular合成域点化，每个负头可用一个次数p域。控制Qχ^t和Cthetaχ时保所有实际盒；尚须突破同χ残余norm对该头的强制正交，不能把辅助cap作为原E/Q的有限性。[完整证明](results/R1082-every-negative-head-on-a-two-slot-fixed-inert-circle-capitulates-in-a-single-regular-degree-p-field.md)。

原global C的S_C[z²]已整体点化，Qθ恒零（所有原块≥4）也已处理。形式抛物线仅作用于已由原二维完整Hall点网格证成的多项式恒等式，系数仍真点组合。下一闭门是原第3槽以上及能保非零配对的实际来源，不能把前两槽当整个长块群。[完整证明](results/R1082-the-entire-two-slot-group-on-the-original-fixed-inert-circle-capitulates-including-when-every-finite-block-is-long.md)。

旧A_J负障碍在同一两惯性标的每层mixed域上有精确有限可除高度j，并有order恰p^(j+1)的实际对偶norm源。高度随域增长本身兼容，不能因此断言原Sha有无限可除元；继续寻同域实际cap与非正交norm的结合。[完整证明](results/R1082-the-old-usual-negative-norm-obstruction-has-exact-arbitrarily-high-divisibility-on-mixed-inert-fields.md)。

同一mixed D上的两侧usual whole norm像已可非正交（j<a），不再只有条件性source；但它们在这个D均未进入可除核，点化δ的pure circles是别的域。下一步须在实际相同域保持该dual source又得到cap，不能把不同域的两结论拼接。[完整证明](results/R1082-nonorthogonal-whole-usual-norm-images-on-both-sides-of-the-same-mixed-extension.md)。

原完整Hecke同一权已经同时携带所有p²−1|n的whole p^(1+v_p n)-Selmer下界，特殊p幂权限制已去。强迫坏因子总量与该标量阶乘arch主项仍差量级；须控制原标量额外算术消去或真正C2，不把任意m推广本身当infinitude。[完整证明](results/R1082-a-single-fixed-hecke-weight-carries-the-whole-integral-selmer-bounds-at-all-of-its-supersingular-arithmetic-primes.md)。

原SS p的whole residual维数得p/2+O(p/logp)全局上界，真算术Mellin零阶得p²+O(p²/logp)，两者包含原固定函数所有标记。它们不达常数2，不得用误差项冒充严格半p。继续查原C2或首位的实际非零输入及可连到Hall深度的更强门。[完整证明](results/R1082-global-upper-bounds-for-the-original-supersingular-residual-selmer-dimension-and-arithmetic-mellin-order.md)。

原global C的whole S[z4]已由真四阶form、真实整盒和末槽q修正点化；q在附加域前已定义，后点化不代替下降。待查任意高偶槽归纳及所有complementary graph上的实际点重标，同时仍须保同源非零norm，不能以四槽/辅助cap冒充原E/Q有限性。[完整证明](results/R1082-the-full-four-slot-group-on-the-original-fixed-inert-circle-capitulates-over-regular-fields.md)。

原global短C的整个usual faithful Sha现已可在有限pure regular合成域真正点化，原长头门已解。下一要核其all-complementary-domain加强并接actual非零dual norm；所选纯正则点化域的whole dual norm必与所有原群正交，不能宣称已有矛盾或主E/Q有限性。[完整证明](results/R1082-the-whole-usual-group-of-the-original-fixed-short-inert-norm-kernel-capitulates-over-a-finite-purely-regular-compositum.md)。

原global C的whole faithful通常群已在同一CF的每个C-complement D上真cap，whole dual norm_D=0，不只是socle或某阶。下一实门：在这些相同D中至少一个给独立构造的非零whole dual norm，需保原C、全Hall、usual各place，不把别的mixed A_J域或terminal C_x源拼入。[完整证明](results/R1082-the-entire-original-faithful-group-capitulates-on-every-complement-of-the-same-fixed-inert-circle.md)。

同一深塔的真实上层Hall点已得更强下降，任何更早原零角给高层旧深度至少一阶下降；glued实际点与单一faithful点之间的地方费用已区分。仍须把terminal C_x、原C0经真实F比较后的源接到298的C0-complement，不能以local unit或terminal点rank替代原usual类。[完整证明](results/R1082-earlier-zero-hall-components-lower-the-actual-higher-mixed-depths-and-price-the-glued-point.md)。

deep terminal的glued local额外损失b已证0，真高槽B的pointification阈值eh−m_h已精确且有actual P_h差分。此B底是新t的横截β，非原usual x；有限层后半的非零Div源也未声称transport F后幸存。继续原C0所有complement中actual donor门，不能仅以任意高新横截point槽替代。[完整证明](results/R1082-the-true-divided-deep-derivative-fixes-the-glued-finite-reading-and-the-exact-pointification-threshold.md)。

原bare h_(2p−1)普遍unit与整个H²_ω^(2p−1)消失已证，固定模方向简单零也已付。其角不同于通常ω、ω^p，首层所有实际isogeny方向weighted精确取消；继续原C₂及其估价/非消失桥，不能用这个unit替换原角。[完整证明](results/R1082-a-fixed-transverse-derivative-makes-the-original-supersingular-critical-value-of-weight-two-p-minus-one-a-unit.md)。

whole all-complements cap已进一步压住同域原elliptic有限norm和Div最大限制核：cor_D Sel_p⊂ky_C、p^(m−1)kerDivres⊂k[y_C]。原类在proper小域cap不足以达到p^m指数；仍须真正全D上的高除法/非pullback源，不能把N_D/K和N_U/D互换。[完整证明](results/R1082-the-divided-elliptic-point-norm-and-the-maximal-splitting-index-on-a-mixed-complement-of-the-original-inert-circle.md)。

同一完整g的所有循环p^s商/对偶核生成affine纤维已有精确非零及log估价，Gross局部变形费和全部tame labels已付。尚需把实际各方向数据接到原ω或ω^p二阶矩，不能把单纤维非零或分点域生成当C₂非零。[完整证明](results/R1082-exact-valuations-of-every-full-marked-affine-norm-at-every-supersingular-cyclic-division-level.md)。

两真实good center同域夹住norm后，整个mixed elliptic finite cor已经0，302的唯一y_C最大指数例外也消失。pure D=F保持真正transverse source；不偷换ordinary。继续实际higher-slot transfer与Hall整点Norm，而非从formal lattice/rational多重数推不存在的高除法根。[完整证明](results/R1082-the-entire-finite-elliptic-corestriction-vanishes-on-every-mixed-complement-at-one-original-inert-prime.md)。

真实high-slot全norm现已消至原最大even块b，所有1≤j≤b source独立处理。单个Hall norm深w_C仍可≥b，形式格已可模拟各补域点同余，不能据rational rank或全同余生造p^m root。继续把实际Hall/full local input推进至b以上或另原usual源。[完整证明](results/R1082-genuine-finite-corestriction-vanishes-through-the-maximum-original-faithful-block-on-every-complement.md)。

新文献输入已核：[Castella–Sano 2611.34704v1](https://arxiv.org/pdf/2611.34704) Th2.6要求ordinary、在Heegner K分裂及ρ|G_K满GL₂；Remark2.7与§7.1先设通常Sha[p∞]有限。E137的CM像及指定SS p不满足这些假设，leading equality本身也未给regulator非零。Th8.10所在§8.2又先设Sha[p]=0。故该新预印本未闭本题原有限性门；不能反用所需有限性。[Chang–Xiao 2611.38422v1](https://arxiv.org/pdf/2611.38422)仅有限范围p<30000且曲线y²=x³+39x，不能作本题无穷p结论。继续原同域actual norm和原C₂路线。

原算术零阶现有真正同ω盘的更强上界e_p≤(3/4+o1)φ(p²−1)，并有定量o(p²)子列。其固定权3 S_p完整且非零，global degree/ramification费均付，未丢tame角；尚需在同S或原C₂首位逼精确最低估价，不能以次二次阶界充作e=2。[完整证明](results/R1082-a-fixed-weight-torsion-fourier-sum-bounds-the-order-of-the-original-arithmetic-zero-by-the-cyclotomic-degree.md)。
