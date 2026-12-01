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

## 本卷新结论


已证明：双惰q使F=√7在q分裂，完整raw trace在特征零O[C]恰等于所有(q+1)²个isotropic q-neighbor之和，全Fourier指标/零角/非本原范数不删。真实双端像核标满足d(y)=d(a)−d(b)，两Hilbert球Satake(1,−1)分别零行列迹；HY rational scalar−1抵原outer−，故二阶精确−Σd(a)d(b)B(g_a,g_b)，无q+1除法并保原137/两32。给原指定全局读数，未证其非零。 [完整证明](results/R1082-the-complete-two-star-trace-at-a-ring-prime-inert-in-both-cm-fields.md)。

已证明：更正原完整Katz比较的精确固定实质量：对primitive toric测试β_v=v/(v−χK(v))²，乘完整Pic两质量(v−χK(v))²后恰v。惰素5必须保6邻，故Uq实因子5/q（旧15/(2q)纠正）、Ur固定5；所有估值、中心矩和垂直范数式保持，Ur/augUq=q[q]²固定改正全约。新增HT原文Th5.1(5.6a)支持同母imprimitive测试，全文含零范数项处理。 [完整证明](results/R1082-the-second-angular-coefficient-of-a-single-quartic-katz-measure-on-the-original-split-ray.md)。

已证明：KS固定CM母E−7²及真实tame/单位轨道上，原boundary权准确为g(t,s)=1/(tσs)，(3)-smoothing=72；整多项式σ(t)s(NtNs)^((p−1)p^(b−1)−1)读全角模pb，零阶EK partial Fourier逐项含p^(2b)真分母。modp恰取Fp²×²的特征(t,s)↦ts^p，Cartier或其它shell非零不迫该槽。原HT母另可经显式整Fourier系数改写为固定有限个真(2,1)critical输入，任意b无精度损失，原同q全加权非零仍欠。 [完整证明](results/R1082-the-complete-two-coordinate-eisenstein-kronecker-test-at-the-split-ring-prime.md)。

已证明：双惰原两star的任一整diagonal-invariant零行列矩阵只有matching/off两轨，差必含N=q+1。固定(X,y)=(1,6)、Norm37处完整相关SY=−d(∏(1−αζ^j)^j)/2，C=−1/36；37上(0,1)/(1,1)赋值给全m Kummer独立，保持old参考/ray可使SY单位，故diagonal局值估值恰a。恢复完整Flicker–Rallis Euler后N费用仍在，不能用于原模pa非零。 [完整证明](results/R1082-the-exact-depth-of-a-diagonal-period-on-the-two-marked-inert-stars.md)。

已证明：同原identity/上θνΛ/136与两32上，双端真实标d(y)=A−B、d(X)=A+B−d(t)，零行列迹给K角二阶=−Gaussian角二阶，无N除法或换global值。Gaussian full W_Z保qO的hN_C，完整系数Fκ,Z≡∂⁻¹F2,Z⁻¹^[p] modpe；原有限test随共轭保留。κ=0的两个H Euler乘积形式上降为Gaussian E1/E7/E137/E959四因子，但不套惰p上的ordinary Katz特化，所需原二阶仍待非零。 [完整证明](results/R1082-moving-the-full-second-angular-coefficient-from-the-heegner-plane-to-the-gaussian-plane.md)。

已证明：同一完整2·137·q模数HT母同时给无角色参考Kq,1与原γ行Kq,γ；四137 Euler monomial全部保留且E137为整群环单位，双惰q真实质量q而非延用split公式。sameq的完整参考首矩为单位，故中心二矩估值恰c_p≥0；whole usual坏条件迫γ二矩估值≥a+c_p，于是实际两属陪集各自估值c_p并同余至a+c_p。整低critical替换逐fiber沿用，未推出两陪集之差非零。 [完整证明](results/R1082-the-two-genus-rows-of-one-quartic-katz-measure-at-the-doubly-inert-ring-prime.md)。

已证明：原固定c=685标架上BDP的完整π/Γ/周期幂与HT(5.6a)逐embedding抵消；Serre张量2/7次isogeny保整微分和Igusa单位，各剩余有限因子为固定p单位。除固定有限坏p，vK0=vB0，即c_p=0，无需假定固定log本原。双惰sameq参考完整二矩已modp为单位，坏条件下两真实137陪集皆单位且modpa同余；目标差仍未非零。 [完整证明](results/R1082-the-quartic-katz-calibration-is-a-unit-multiple-of-the-actual-fixed-elliptic-square.md)。

已证明：显式λ((b))=bχ−4(b_l)、导l²，ξ=λᵘNH/K在H所有有限位未分歧且ξ|F=εH/F；Poisson与尾界严格证L_H(1/2,ξ)=|L(θλ,1)|²非零。上α=(νΛ)NK取η=αξ匹配真四元表示；同一个nrd X=q的有理四平方元把双q邻同时送回原GU+分支，全2/7/137/p/∞组件一起运输，保原角与identity。没有声称特定marked值非零或援用未刊Hida本原性。 [完整证明](results/R1082-a-conductor-28-splitting-character-for-the-definite-unitary-model-of-the-complete-two-neighbor-test.md)。

已证明：H类数一将真Chan范数一theta积分化为保全137投影的紧平均；同一X与Smith框下每份实际digit向量Φ_D在q⁻¹单位壳为完整加性Fourier变换，整且本原。紧模型为−(q+1)D/√q，原球Jacquet值为(q+1)/q，归一后逐全部z≠0精确W_D(a(qβNz))=−|Nz|^(1/2)Φ_D(z)，包含球内N/q项；双处亏损恰抵消，原全局marked值仍待。 [完整证明](results/R1082-the-compact-norm-one-theta-integral-and-the-normalized-whittaker-scale-of-both-inert-neighbor-transforms.md)。

已证明：移动Gaussian有限cuspidal type任一整格的约化是绝不可约Aug(k[P¹])/k1；Hall分量Nakayama给O[Y]/((Y^m−1)/((Y−ε)(Y−ε⁻¹)))。真Cartan原始向量r和对偶λ满足λ(r)=m/((1−ε)(1−ε⁻¹))，投影分母估值M−2/φ(p^a)，约化真读全circle数位与两端差。Nelson任意Eichler水平的经典Shimizu核经两侧独立实际整平移生成r⊗λ；改概率尺度时仍保q(q+1)，未声称全局CM评值本原。 [完整证明](results/R1082-the-exact-integral-cartan-projector-in-the-moving-gaussian-cuspidal-type.md)。

已证明：真实compact三线范数J=(q+1)/q³，含全部Ad/ζ后βtri=1/(q+1)²；两本原Cartan配对各为cη(q−1)/(q+1)。保原raw trace q(q+1)与Gaussian新向量真实Whittaker/Rankin范数后，相对平方=[q(q+1)/((q−1)cη)]²，估值4/φ(p^a)（单局部幅度2/φ），无隐藏额外moving Ad因子；其余全局137、∞相位与原γ周期仍待。 [完整证明](results/R1082-the-squared-moving-prime-comparison-for-two-old-spheres-and-two-primitive-cartan-tests.md)。

已证明：真实level32q²模形式整同余fη≡f+q^(κ−1)Vq²f，把midpoint newvector映到原两端s0−s∞；绝不可约约化证同一实际curve上饱和。完整T迹除h(1−ε)(1−ε⁻¹)给本原r_g，其约化是全digit旧球和的共同单位倍，保所有136/双32及每父Artin原点。PT已付sameq参考使每个η的原max-CM值单位，未除T迹估值恰2/φ；target值modp非零恰原导数非零，不从平方取相位。 [完整证明](results/R1082-the-primitive-moving-gaussian-form-on-the-maximal-cartan-cm-packets.md)。

已证明：新增p完全拆KI且χ137(p)=−的正密度射线，q仍双惰、pa∥q+1。分清全ring field无全局p扭、degree-pa residue非anomalous及任意unram Hall field的CM étale torsion提升；全136/双32/Hall后的log/p整格与usual桥保持。split normalizer及联合Kummer重付，同q参考W′单位。完整去p算子(1−T/u)为群环单位，精确消去得2c_j b_j^κ A_j=(p−uε_j Z⁻¹)P_j，原二阶为−(p+u)(p−u)WγW′/(4cγc0bγ^κb0^κ)。两p位可整交换单权端；目标全局非零仍欠。 [完整证明](results/R1082-a-split-ordinary-study-prime-and-the-complete-heegner-derivative-at-a-double-inert-ring-prime.md)。

已证明：在新全split研究p射线上，原完整双星每角恰N²乘同一Ω-toric周期，保所有137/双32与零角。两p位的正反Borel普通向量v0−p^((κ−1)/2)U_v⁻¹π(t_v^±1)v0作用于原全群环，精确乘E_v(Z)=1−p^((κ−1)/2)U_v⁻¹Ω_Z(t_v)^±1；其增广模p为1或1±u⁻¹，四组合全为单位。原0/1角项零，二阶只乘增广单位，两平面角都适用；跨CM型Katz和目标非零未因此得到。 [完整证明](results/R1082-either-ordinary-orientation-at-each-split-study-place-preserves-the-complete-two-star-toric-test.md)。

已证明：以HT真正各层ray测度及原Euler/Artin平移定义允许137零坐标的整Dq，逐stratum保全部轴。实际136²剪切f_t=χ(u(u+tv))的平均Euler=(1−t1)(137t2−1)/136、增广单位；原参考Katz二矩单位因此使同表无权和单位，固定一对可用于无限p。χ(tt′)加权和恰原γ二矩。双St对称测试另有真实分子3584=2⁹·7；未以St轨非零替代指定γ线。 [完整证明](results/R1082-a-primitive-double-steinberg-component-at-the-two-fixed-primes-over-137.md)。

已证明：逐真137剪切施原χ投影恰−χ(a)χ(uv)/136，双投影只给原目标的单位倍；未投影仍含真实order68角色，Jacobi系数p单位。保持原外tame标、用Gaussian-only规范代表时，四单位地方型迫θ=θ′、ordθ|4，只得y²=x³−137^e x四类；odd e完整2同源下降给秩≤1，e1点(−4,22)非挠，唯一可rank≥2者仍原e2。另同时改变两侧属扭是新source，未被该局部分类排除。 [完整证明](results/R1082-the-elliptic-components-of-the-137-shear-tests.md)。

已证明：原双惰q及完全split研究p下，交换后的critical Gaussian型HT边界逐真实η分解为L(πd,η,1)L(πd,ηχ−7,1)，level=32·137^(0或2)·q^(0或2)给根号比−1，d=1/137与平凡η全覆盖。因此完整整Katz阵列恰零；原K型noncritical测度并未同一化，ordinary reduction也不能把不同CM场的椭圆平方等源。 [完整证明](results/R1082-the-critical-gaussian-katz-row-vanishes-at-every-angle-after-the-plane-swap.md)。

已证明：同一split研究p、双惰q可另施Gaussian p处完全split并同时检测E7/E959两实际点，保原K环digit与E1 relaxed参考。原Robert smoothing(11)恰−132单位；native rank1有限–奇异及PT迫真正critical Katz首矩估价bD=sD−tD≥0，独立q和深度。保全部tame p商后Yager–Coleman真整同构无1/p^a损失；a>max sD时至多bD个完整order层消失，足够深共同中央角非零。 [完整证明](results/R1082-two-simultaneous-gaussian-katz-first-moments-on-the-complete-double-inert-circle.md)。

已证明：对E7/E959原未缩放点格，共轭把两connected局部指数同一为t。strict-w/relaxed-v通常变体由PT恰有p^(2t)阶，独立证明Γ控制与无coinvariants；Castella已发表4.3.1（不套§5 conductor-exact假设）给同一noncritical Katz值估价2t。AH真实Coleman值估价s+t，故s=t；a>max t时两完整critical阵列均X·unit，每个非平凡η精确一uniformizer，仍未给固定E137角。 [完整证明](results/R1082-exact-primitivity-of-both-gaussian-first-moments-on-the-double-inert-ray.md)。

已证明：同一q每非平凡η的真weight2 primitive Cartan微分模λ恰原全neighbor digit和；去p的Coleman恒等在真实Jacobian给(p+1−εj ap)log/p≡固定单位×Wj。参考W′单位迫每个真max-K Heegner点非挠，W32与q normalizer双负给有理正向；普适GZ及原q根号给L′(gη,1)L(gηχ−7,1)非零。原136目标点同模λ读Wγ，仍欠非零。 [完整证明](results/R1082-a-nontorsion-weight-two-cartan-heegner-point-in-every-nontrivial-gaussian-component-on-the-same-ring-prime.md)。

已证明：同q任意m=p^a的Gaussian L/I全usual结论：E1点格恰(Zp[G]/N)^2，E7/E959点格全从I来，三个曲线的整个Sha(L)[p∞]均零。E1用真实每阶Cartan点给rank下界、全球WC capitulation注入q处m²范数核给上界及整coaugmentation格，再杀全部不变Sha；秩一两曲以基点在q的双primitive Kummer坐标及PT得Sel_p不变，Jordan块排除增长。仅辅助域结论，固定E137尚未完成。 [完整证明](results/R1082-the-entire-gaussian-ring-field-of-the-companion-prime-and-its-three-usual-sha-groups.md)。

已证明：真critical Gaussian F1,q的角增广Euler恰1+q^-1(1+W)^−b，b=log(q²)/log(1+p)，v b=a−1；固定E1基值单位使每角cyclotomic Weierstrass次数恰p^(a−1)。a=1时完整R中F1=(W−(W*/p)N)·unit，W*=(1+p)^−1/2−1；同一个正规一次因子整除原137行，故F137=F1·Jq整且Jq(1,0)=0。每非trivial角Jq(η,0)为两真cyclo导数比，参考unit；原首角矩仍欠。 [完整证明](results/R1082-an-integral-cyclotomic-quotient-on-the-full-tame-gaussian-circle-of-order-p.md)。

已证明：固定E219有显式P=(−144,−1980)、Q=(8833/16,−762047/64)，完整二下降连同两2挠像独立，rank≥2。K−23类数3且2/3/73split；E73真Tunnell计数16/12给中心值≠0，E1679在Elkies已证Heegner非exceptional范围，中心导数≠0。因此E73在K的完整三class最大CM负迹非挠，提供固定reference；原E219导数未证。 [完整证明](results/R1082-two-independent-points-on-E219-and-its-fixed-rank-one-companion.md)。

已证明：真Gaussian (2,1,1)三tuple λ0=ψ137uη, λ1=v, λ2=uvη整分成E137、E1、E7η²、E959η²；p-distinguished和各finite signs逐核。后两真relative norm核用global trace点商及q处残曲线检测使整个usual Sel零，整Tate轴无需角色分母；两moving q-Tamagawa各O/π，全部三aux usual Sel严格零，中央值皆非零。Castella已接受Theorem B适用每η；指定原GKS类非零仍欠，未以局部成本或形式直和代替。 [完整证明](results/R1082-a-gaussian-diagonal-triple-with-the-fixed-rank-two-summand-and-zero-auxiliary-usual-selmer-groups.md)。
