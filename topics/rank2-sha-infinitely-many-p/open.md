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

## 本卷新结论


已证明：若原E137的p-primary Sha无限，由完整范数核whole Sha的正socle及实际CT反号取得真负二阶lift；用q惯性交换子固定剩余读数而指定其在t的socle值。PT排纯q二阶lift，同残余负线在不同真实slope的lift经整p处Kummer下降可线性插值，因此至多一条混合非挠方向为奇阶。至少p−2−r条给正usual且strict q,t的类，逐条独立于旧y_q；另有某非挠阶≤r。新类彼此独立、原r=0和主目标未证。 [完整证明](results/R1082-a-second-original-positive-selmer-class-from-the-mixed-hall-points.md)。

已证明：原q圈真实r<e/2不增的满导子迭代已证：先以无1/p的整消去式计至少e−r条混合阶≤r+1，再用各stage真二阶lift/commutator、p处filtered下降和Howard逐符号switch，选even阶≤旧r。若d=dim Sel_p(E137/Q)，d−1个实际aux初始段各有degree p原完整Heegner域；其本原socle类与一固定Q点合成整个正usual Selmer的基，WC像生成全Sha[p]，末支范数核whole Sha=0。d≤2、原无穷p有限性仍未证。 [完整证明](results/R1082-a-basis-of-the-original-positive-selmer-group-from-successive-complete-hall-points.md)。

已证明：原固定E137的两实际有理点由四个根差平方恒等式核定，其full二下降像(−1,2)、(−1,1)在四2挠像外独立；137≡1 mod8的Monsky 2×2矩阵全零，整个usual Sel2四维均由真点填满。因此exact rank2、whole Sha[2∞]=0，所列两点在自由MW中odd index。该有限素数结论不代无穷奇p主目标。 [完整证明](results/R1082-exact-rational-rank-and-the-entire-two-primary-sha-of-the-original-curve.md)。

已证明：同p原q_i圈若距半阶j_i=e/2−1−r_i在1到p^η，可用Weil完整加性和构造O(j_i)项真整群环乘子，任意指定socle标量；二次Gauss付精确p高度。任≤p^τ条且τ+2η<1/67时其WC像在原Sha[p]真线性无关：小整数倍与固定MW盒道去掉有理点、不同q正交，真p除点高度o(1)违Baker–Silverman。j=0只保完整2子集和界。窗口出现频率未证，不能由全q多重性代入。 [完整证明](results/R1082-a-height-bound-for-independence-in-sha-of-near-midpoint-original-circle-classes.md)。

已证明：对每个原Sha(E137/Q)[p]非零ξ，可固定同一个strict q usual代表x；在原满导子基迭代中逐stage令x(t)=0并探旧point/负线，真z²-Kummer修正使指定底x精确保留。所得无穷jointly disjoint degree-p C_i/K各以单个全Heegner点本原socle实现kx、even r_C≤初r，q外导子两两互素；ξ各在C_i及其c固定的degree-p F_i/Q上分裂，F_i亦jointly disjoint。提前命中不声称辅助Sha零，也不消去原divisible类。 [完整证明](results/R1082-prescribing-an-individual-sha-class-by-independent-complete-conductor-heegner-fields.md)。

已证明：固定原136/完整dyadic toric微分的整ST测度A_p满足A_p(−1)=真实Gauss归一全Heegner log Y；Waldspurger逐有限测试、真实raising范数及D=4周期消去给A_p(s)^2=C K_p(R_s^-1)K_p(R_(s+1)^-1)，C为一次校准的固定非零代数数。原augmentation MC给首因子ord≥usual Selmer corank；A′_p(0)≠0或Y/p单位任一即可证原全Sha[p∞]有限，无需parity。后者等价单个未deplete代数CM值δ₂^(p−1)f(i)恰一位p整除；无穷p满足仍未证。 [完整证明](results/R1082-the-fixed-gaussian-serre-tate-measure-two-katz-factors-and-a-single-algebraic-cm-value-for-the-original-usual-group.md)。

已证明：固定一次k≡1 mod8及B_k≠0，取真实ordinary CM族g_s的全dyadic/137测试后固定θ^k评价J_p。逐Satake配对、变权Petersson/raising、真实p-Euler与周期给J_p(s)^2=C′K_p(R_k^-1)K_p((ψγD_p^s)^-1)；整个第一因子在充分大p为单位。故原单Katz增广阶=2ordJ_p，完整单侧J′_p(0)≠0或v_pJ_p(−1)=1即付原whole usual Sha[p∞]有限。已知非零特化只保J非零函数，不保导数；无穷p条件仍欠。 [完整证明](results/R1082-one-marked-gaussian-hida-family-isolates-the-original-katz-branch-up-to-a-unit.md)。

已证明：真满导子j轴Hall点的每个degree-p商可用固定整群环∏(t−s^a)及cyclotomic unit逐轴除z，得到P_C/z^(j−1)的实际点与全Euler族，whole usual Sha(A_C)=J⊕J上界改进为length J≤w_C=r_C−j+1。新标至少e−w低枝w′≤w；同sign则严格降阶，交替可稳定。两轴真Kummer恒等给全局首项b_c=Σ_(i=1)^ρc^iv_i、无常数，ρ≤w+1；稳定阶v1有非零新sing。未宣称所有稳定轨道可排。 [完整证明](results/R1082-integral-removal-of-the-conductor-factors-in-the-complete-hall-system.md)。

已证明：固定j标全部满方向首项b_c=(c₂⋯c_j)P(c₂,…,c_j)，P为总次数≤w<p−2的真H_n值多项式；p^(j−1)W=ΣB_c中逐项整除p^(j−2)后作Kummer，故至少(p−1)^(j−2)(p−1−w)方向取最小阶。稳定加标时c⁻¹权抽取v1、同时字面消Σc a_c b_c，得到其旧系数z²真lift且新sing非零。若父群有独立同号z²-test，commutator+通常PT即强制某子w下降，允许任意维旧反号群；平衡群是否供给该test仍欠。 [完整证明](results/R1082-the-global-leading-polynomial-and-the-inactive-endpoint-lift.md)。

已证明：在含所有合法新素和低阶满方向、保持Selmer总维数D的真Heegner树取最小w_*。端点z²插值迫每个最小结点同号可lift群仅真实point line；CT给a−1≤b，任一低子反号再给b≤a−1。故a=b+1且socle配对完美，U∩zS=0推出整个usual Sha(A_C)=(O/z)^(D−1)，w_*≥(D−1)/2；所有后续合法低枝稳定如此。两符号可都非零，未据此排原bad。 [完整证明](results/R1082-the-least-excess-and-the-perfect-residual-pairing-on-the-original-norm-kernel.md)。

已证明：四个真实3-isogeny给Sym²F3≅四line置换的sum-zero部分；E1[3]惯性order8排3-new，故原weight4 minus residual eigensymbol恰一维。中央137-cycle的真P_a=Y(137X−aY)映至−χ−411 weight2符号；固定Néron/imaginary period3-unit，Tunnell原公式及手核r8(411)=72,r32(411)=40给period-normalized值4。故L(θψ³χ137,2)≠0且primitive中央符号3-unit，单Hida比较可明确取k=1；原变p权零导数仍欠。 [完整证明](results/R1082-the-first-fixed-gaussian-weight-from-four-actual-three-isogenies-and-tunnells-411-coefficient.md)。

已证明：原θ^k marked Hida评价J=c_pH有整个disk固定Euler单位c_p=1−γ(p)π^k/barπ^(k+1)，且可固定k=1。H(ζ−1)逐相位等于weight k+1、exact level32p^(a+1)的本原单侧Gaussian ray新形式真CM评价，保全136/2与determinant字符。原导数H′(0)≡Σ_(ζ^p^b=1,ζ≠1)H(ζ−1)/(ζ^-1−1) modp^b，整Fourier反演无残留群阶分母；任深非零即付usual Sha有限。已知H(w*)非零只排有限个整层零值，未推出首矩非零。 [完整证明](results/R1082-fixed-weight-primitive-gaussian-ray-forms-recover-the-weight-zero-derivative-at-every-finite-precision.md)。

已证明：在E219/K−23同一splitq与cubic参考unit上，保一真32旗及全3/73/q标。真实det1 Shimizu首Fourier展开依U=L^j u regroup；选η=73+ω、U*=(η−219barη)/(219√−23)和大非principal L排全部非principal父。全格计数恰三map、实际属sign和为±1或±3；局部109独立Kummer符号使c_q(U*)的quadratic coefficient=−2Σsign为unit，可兼两原affine测试。完整holprojection在任预定高权倍数列无限非零，但此系数不等指定Gaussian槽或权零unit。 [完整证明](results/R1082-a-nonzero-coefficient-in-the-determinant-one-kernel-of-the-two-marked-split-cm-packets.md)。

已证明：原E219/K−23一真32旗、三父及全部3/73/q非水平signed数组构成同一B²真theta section。相同面积框下Mumford local平方line Gram严格正给全section非零；(t,it)角过滤用K(i)仅µ4、实际Heisenberg紧商及Leibman全水平轨道消cross mean，故指定Gaussian θψ^(κ−1)本征线在任M倍数无穷κ非零，literal p-depletion同样。FRV一般theta测度给真实权函数非恒零、权零重数有限；未证明重数0或原椭圆读数unit。 [完整证明](results/R1082-nonvanishing-in-arbitrarily-deep-weights-on-the-specified-gaussian-theta-line-of-the-complete-split-cm-array.md)。

已证明：固定X0(32)的原Gaussian weight-zero函数G=θψ^(p−2)/A满足dG=(1−a_p/U²)ω，在全部4(p−1)个超奇旗真简单极，r_S=a_p/(∂ωU(S))²非零且Σr_S=0。genus-one加法核给G=Σr_SC(·,S)；BP真正ψ=(φ−pu)log/p给原全Γ/三父/32/3/73/q读数Fr(W)=−a_p^-1Σr_SΣw_i C(P_i,S)。亦给AJ除p后的Miller log-differential等式；完整标记与一次Fr保留，原总和非零未付。 [完整证明](results/R1082-all-the-supersingular-poles-of-the-original-gaussian-weight-zero-function.md)。

已证明：原Gaussian ordinary companion G∞的Up特征u=α^-1、θG∞=f−αVpf。Coleman全W1、Katz同一整补格与xY=r约化范数、真noncanonical quotient height t/p给M(t)≤1+M(t/p)≤p/(p−1)，故v(Bj)≥jp/(p+1)−p/(p−1)。模p^a只需A^J分母，J=floor((p+1)/p·(a+1/(p−1)))；a≤p−2时J=a，总极度≤4(p−1)J，独立q/Hall/标记。BP给真(φ−pu)W=−uΣwR_pa modp^a且左算子整可逆；不能由q−1大于极度推指定trace非零。 [完整证明](results/R1082-a-linear-pole-bound-at-every-precision-for-the-original-gaussian-weight-zero-digit.md)。

已证明：固定原度p父点excess w<e/2，任a≥2选真p^a∥t+1；全nt/Hall和固定旧整operators给Cp×Cp^a上W。至少e−w条高方向B_c在真top norm-kernel有π阶≤p^(a−1)(w+1)：完整pW=N_uW+ΣB_c，删所有低枝后除旧X，余low项由整等式真整，其t归约阶≤p^(a−1)，左顶实有p^a阶矛盾。旧浅惯性在长度≤p^(a−1)虽系数trivial，真Kummer仍整个transverse，split A[p]中x^(el−h)真实除点给Frob=0及2h维。 [完整证明](results/R1082-arbitrarily-deep-faithful-mixed-hall-points-with-all-shallow-marks-retained.md)。

已证明：同一真深t的全部高C_c，其A_c[π^l]（l=p^(a−1)）有同一pure-t系数但保所有旧transverse局部条件；研究p处真整normal basis反映finite。完整F_h=(u−1)π^{l(e−1)−ρ−l−lh}(s−1)^h杀low，pF_hW全矩经同一split coordinate及其t_0 translates的注入读者给Σd^h b_(1/d)=0。故b_(1/d)=Σ_(i=1)^(1+ceil(ρ/l))d^i v_i于整段长度l同一Selmer；次数≤w+2且至少一残类非零，不声称残类独立或跨t无限提升。 [完整证明](results/R1082-the-bounded-degree-polynomial-of-long-selmer-classes-on-the-deep-hall-branches.md)。

已证明：同一已选p^a∥t+1，真全norm W_j在t顶点有精确p^j阶，故每j≤a同时至少e−w支非零faithful B_(j,c)、π阶≤p^(j−1)(w+1)。长度l=p^(j−1)的共同系数是真pure-t中间层正则label，Shapiro给原E[p]在L_(j−1)的全部old/t transverse Selmer；每层cor像D_i非零且嵌套，真群含一完整free Jordan块。t处cor横向同构保tame指数(t²−1)(p^i−1)/2，oldsplit处仅各分支之和；若原t双号皆strict则各层t全零，不推原whole Sha。 [完整证明](results/R1082-a-single-auxiliary-prime-supplies-hall-points-and-nonzero-corestriction-at-every-intermediate-depth.md)。

已证明：原E219/K−23 split cubic参考ray在m=p^a下Frob根ζ^±1(1+m) modpm，故a_q≡−1−m、q≡1+2m modpm；真Gaussian a_q偶使|a_q|≥m+1，Hasse给q≥(m+1)²/4及完整Hall h≥m/4+1/2−3/(4m)。又4|h且h≡2modp、p≡1mod4，故h=2+2p+4pj，第一层q≥1+2p+2p²。此前三角height h²logq不能给o(m²)，真signed cancellation仍待。 [完整证明](results/R1082-a-lower-bound-for-the-full-hall-factor-on-the-split-cubic-reference-ray.md)。

已证明：p≡3mod8的原F=θψ^p、level32 primitive St符号由全p+1线和SS inertia真正唯一，plus以d=1中央(1−p)/4定整unit周期。完整137p³中央数组modp是Ver Θ₂；保原Néron β/√137、Gauss和[137]Artin，指定X^(p²−p+2)恰−[T²]L⁺_p。PR(10)/7.3及真usual restriction给此残值非零⇒固定E137整个通常Sha[p∞]有限。另χ137(p)=−1上真Monsky/BT/Tunnell给同F的tame137 minus与ramifiedp plus两个中央unit，未证明原指定二阶非零。 [完整证明](results/R1082-the-supersingular-steinberg-symbol-of-the-full-wild-circle-and-the-original-plus-second-coefficient.md)。

已证明：同一F=θψ^p真primitive plus周期可取Ω_F⁺=−4L(F,1)。每条原137p路径的整平方[((mX−aY)^h−(−1)^hχ_−p(a)Y^h)/p]²给U_p∈Zp∩Q及U_p≡−2h²[T²]L⁺。实际p-Euler去除和FE给p²U=−χ137(p)(1+p^(p−1))(1−32^-h)S0(137)+2S_h(137p)，S0=−√137·137^(p−1)L(Fχ137,p)/(4L(F,p))。χ137(p)=+时endpoint严格正且central非负，故分子char0非零；无穷p估价恰2仍未付。 [完整证明](results/R1082-two-critical-values-on-one-supersingular-gaussian-eigenform-detect-the-original-plus-quadratic-coefficient.md)。
