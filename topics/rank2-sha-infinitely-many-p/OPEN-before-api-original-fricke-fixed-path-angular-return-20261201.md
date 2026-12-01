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

[此前完整未闭门与新结论](OPEN-before-api-original-supersingular-fixed-torsion-square-20261201.md)，逐字正常分卷，保留全部证明和旧档链。

[此前完整未闭门与新结论](OPEN-before-api-original-every-mixed-whole-selmer-descent-20261201.md)，逐字正常分卷，保留全部证明和旧档链。

## 本卷新结论


已证明：同一任深strong t每条D_i,c/L_(i−1)到顶层，原E的whole usual Sel_p余限制恒0：旧所有fibers及t均总分歧p，norm逐处strict；pure层old-strict=kx且x(t)unit排余类。真compact Sel的norm恰pS_F、invariants恰res S_F且整直和。对任意斜率，整个通常Sha(E/F)[p∞]→Sha(E/D)[p∞]均注入：真正(h−1)-Kummer边界在每旧标及t由总分歧点的逐坐标p-array同时finite/transverse，故strict全零，无需long Hall条件。若该faithful支有非挠点，其整个辅助Sha=0使核compact norm恰真实点格J，进而原E两域的最大可除Sha经限制整同构。 [完整证明](results/R1082-vanishing-of-the-whole-elliptic-selmer-corestriction-and-integral-descent-on-every-mixed-branch.md)。

已证明：共同p下固定同一short regular L，其原完整Heegner点经CH6.1/7.7在独立大系数素ℓ的真rank界给A_L(K)的O秩1。若本原y非点，保旧short首q严格，以原非零正P调x=y+κP，真实D=CL点格仅一份胶Q=T_C/z_s−T_L/z_t−P/p；若y是点，原ξ在L存活、无此胶。指定regular MW理想及uniserial交给每图whole norm严格为z_s^d忠实点格 ⊕(pE(K)_p+Z_pP_*)，d≤w<e，特别nonpoint情形正P各图可范而负Z各图不可范。完整WC限制核亦由实际分数点cochain证p杀，不将adjustment P丢掉或替换初始q。 [完整证明](results/R1082-the-original-mordell-weil-norm-line-on-every-graph-of-a-short-split-circle.md)。

已证明：同一指定short split L及任意原usual ξ所建真实终点C，整个p-primary WC核K_(CL)恰K_C+K_L，全都为原usual类。独立两线由uniserial不变维≤1取等；同线时实际−P/p胶迫cocycle的t方向胶系数p整除，交换律使s方向落被胶消掉的唯一socle，故无额外类。独立时whole point格=M⊕E(L)_p、每图原点norm恰pE(K)_p。反向CL→L，完整旧惯标的全部split fibers的局部norm条件准确检测整个全域point norm，按point/同线/独立三种真实格逐项为等号；graph箭头则处处local norm满，不能混用两方向。 [完整证明](results/R1082-the-entire-relative-weil-chatelet-kernel-on-the-specified-split-pencil.md)。

已证明：同一strong t全部混合层及斜率，实际A₁=kerN_(D/F)的本原compact Sel类给y∈Sel_p(E/D)，其t点余数T_v为正unit；真A₂[π²]=E[p]⊗k[ε]及whole局地Kummer比较后，选coordinate norm字面0的cochain。Morgan–Smith实际isogeny CT经Shapiro/全域reciprocity只剩t项：在最大unram closure选p除点Q，丢失的真实norm NQ=T_v使e_v|I=−χT_v，与负Z有限值配非零。top无需D_t内p除点；无点斜率用同一本原compact类。Cartier双格z整同构给实际order-π∨ detector，故δ_DZ不在π·whole辅助Sha。有点时该dual来自原完整Hall点的精确本原化；未声称原ξ非可除。 [完整证明](results/R1082-a-primitive-faithful-selmer-class-computes-the-negative-norm-obstruction-by-one-local-cassels-tate-term.md)。

已证明：指定原短split L/K保完整137属及双32非挠Hall，忠实A_L在同一研究p的whole usual Sha[p∞]有限，含p在K惰性及原E超奇异。直接用Castella–Hsieh §7.1–7.2取消psplit的抽象7.3：原32 CM division field与实际K_(137q)按ramification无交，真CM残像绝对不可约、scalar及matrix span齐全；actual point Euler system付E1/E2/E4。所有研究位取Serre tensor真实point Kummer，ring-class derivative extension未分歧，dual point norm由Lang及formal trace满，local Tate dual使WC restriction单，逐precision付E5。完整character corestriction非挠给usual rational Sel唯一point线，故整个study-primary Sha有限。原E的usual群未由此消去。 [完整证明](results/R1082-the-faithful-short-split-circle-factor-has-finite-usual-tate-shafarevich-group-at-the-study-prime.md)。

已证明：同一指定短split L的完整原Y=z^wT_L，忠实A_L的whole usual Sha[p∞]=M⊕M且len_O M≤w+1≤e=p−1，因此整个群被p杀掉。真正raw weighted trace经quotient→augmentation的(t−1)整同构，首κ₁恰深w+1，无1/p。逐项付Howard H0–5、真实Cartier dual与p位point Kummer；每精度取同一双惰行v_p(ℓ+1)=a、ea≥2k−1，CM disjointness及scalar给两残符号共同Chebotarev检测。逐Artin标记的实际point reduction给局地Fr_ℓ⊗id可逆关系，不误把非二次χ当复共轭本征；Howard1.6.4仅两次用zero iff，沿同一行全部小精度归纳得真stub。原s=dimSel_p(E/K)则M有(s−1)/2块，最大块长≤w+2−(s−1)/2。未消原E的通常群。 [完整证明](results/R1082-the-complete-short-split-circle-heegner-point-bounds-the-length-of-its-faithful-usual-tate-shafarevich-group.md)。

已证明：同一强惯全部mixed D/F到top，任意f∈whole Sel_p(E/D)由cor0有唯一norm-zero A₁[p] lift c_f。真label X^(p−2)c_f=b_f在old+t均横截，其corF/K落既知负β；t惯性T(f)=P̃−(NR)̃必为正线。全isogeny CT_(π²,B)(f,res u)仅此一处χ·T(f)对u有限值，指定faithful类实现非零，整个双线性映射rank1。因第一变量已是whole Sel_π(B/D)，MS右核定理给准确iff：父层u的res有usual dual π² lift恰当t值在正线，Cartier整同构回同B。原保护x不假div也真升此箭头一层；其唯一diagonal c有NR=P，T=0，而faithful检测源NR0、T正unit。若ξdiv另有真p−N/X方图产生compact lift；不能把两个源或两个辅助箭头混同。 [完整证明](results/R1082-the-mixed-cassels-tate-pairing-on-all-elliptic-inputs-and-its-transverse-class.md)。

已证明：固定指定短split A_J/K保持不变，在原已选每条首strong mixed D/K上，whole cor Sel_p(A_J/D)=0，compact norm=p且S_D=res S_K⊕S_R。原finite usual Sha(A_J/K)限制到上层nd商仍单：若res入div，compact分解的唯一relative lift是diagonal原类，old+t有限迫全strict0。dual同证，CT给nd cor满。真实C_p²整数Σ_H N_H=p+N_G在I_J上，除基箭头外每项经residual1的真A_C′（whole Sha只可除），故上层nd上p id=res cor。因此p S_D=res S_K、p²S_D=0；每个原非零类在同一A_J/D有实际order-p²根且该根cor回原类，不能再除p。无需全部mixed有点；根仍在D，未变成原K usual根。 [完整证明](results/R1082-a-fixed-regular-norm-kernel-gains-one-exact-power-of-p-on-the-same-strong-mixed-fields.md)。

已证明：指定split短圆完整Y=(1−c)H=z^wT使真实z-Kummer本原线符号(−1)^w。actual quotient B/diagE→kerN由z给整anti-selfdual同构θ，故finite usual Sha上的b=CT(·,θ⁻¹·)对称、c反等距、z反伴随。exact长度n层P_n的b_n完美；n奇须正负等数成对，n偶各符号各自偶数重数。原负Sel只有Z线：w奇时全部s_+块至少长2，lenM≥s_+；w偶时唯一负块长b_-奇、正同长一块，其余正偶长配对，lenM≥b_-+s_+−2。合真lenM≤w+1得w奇s_+≤w+1、w偶s_+≤w+2。任一原短圆w≤1即原E/Q whole Sha[p∞]=0；无穷浅圆未证。 [完整证明](results/R1082-complex-conjugation-measures-the-length-of-the-original-faithful-short-circle-group.md)。

已证明：固定原short split L₀及w₀≤e−2不换输入，任意多独立regular split新轴取全Artin原点Θ(a)，每π^j系数总deg≤j。关键整eigentensor b↔真A_J点T的diagonal式b̄=−ptT/(t−1)，故κ_p(b̄)=−res_U κ_(t−1)T；所有逐层除π后的完整首向量都在固定dim s的原usual Sel_p(E/K)，不随上域MW维膨胀。逐j至r=w₀+1用至多s个多项式条件及CW取任意维过0线性flat，使低项0而完整首向量等同L₀。原minimal-conductor完整Hall深仍w₀、residual同一线；每真faithful A_J whole Sha长度≤r且p灭。所有地方point norm满给真实Sha exact sequence，故原E/J whole usual上p(t−1)=0、(t−1)^(r+1)=0、res cor=p。若共同首类非点则所有实际degree-p子域分裂同一个原类；若是点则保同一MW norm线。未证明w₀可降。 [完整证明](results/R1082-the-same-residual-kummer-class-on-arbitrarily-large-affine-families-through-a-specified-short-split-circle.md)。

已证明：固定短regular A及同一strong mixed D，双normkernel R的Sel_X[z]嵌原H_nt=kβ，整Sel_X≤O/p；e个真实mixed compact秩给等号、whole Sha(R)_nd=0，故上层S_D被h−1杀。missing时div部分无trivial字符，H¹(G,div)=0；每nd类有actual G不变usual代表。HS障碍M_A/p由old+t点评值注入local norm商，故代表可降基域WC。定义W=res_D⁻¹Sha；W→S_D核恰真Sel_X(R)=O/p横截WC块，不是猜missing。全部local rows L=(O/p)^(2r)，MilneI6.26(b)及基whole finite给image=Ann(Mdual/p)；点线与横截核行均primitive，故exact 0→S_K→S_D→(O/p)^(2r−2)→0。合pS_D=resS_K，若基块长λ_j，则全上层块长e+λ_j另加2r−2−b个e。每非零p根的old行模唯一横截块必非零，WC下降并非usual下降。 [完整证明](results/R1082-the-complete-tame-local-obstructions-and-the-finite-smith-group-of-the-fixed-regular-kernel.md)。

已证明：原E137 SS首division F=I_p(w₀)、w₀^(p²−1)=p，以真实LT[-p]w=−pw+w^(p²)定义A=pw₀⁻¹log_ω、B=pw₀⁻p log_(ωp)。完整local ωp unit格的两坐标(A^σ,B)像恰a≡(1+p)b modp²，两个真整坐标B和(a−(1+p)b)/p²。保完整原Robert g、h_j=j[z^j]logg，q=p²,r=q+p−1：A≡h_q、B≡h_p+p²h_r/r modp³；原global unit的p^(d_p−1)整除给(h_q^σ−h_p)/p²≡h_r/r modp，bad d_p≥4迫h_q∈p³,h_r∈p。原single-pole Z的C(Z dlogg)无holomorphic余量（−1奇偶）且全torsion residue给完整固定K=Σpair n_T e_T x′/(x−xT)−ζ dlogg；LT截断和Cartier严格得h_r≡a([z^p]K)^p。原坏p必该固定系数零，∞非零仍待。 [完整证明](results/R1082-two-logarithmic-coordinates-of-the-original-supersingular-unit-and-the-fixed-cartier-coefficient.md)。

已证明：原固定K对任odd k>2严格[z^k]K=−24(n₀²−n₀^k) f^(k+1)/bar f ·π/Ω^(k+2) L_f(barψ^(k+2),k+1)，全原2/137射线、period及smoothing保留。以P(u)=x−E₁*²，∂barP=2cE₁*及唯一polar2c bar u/u推原mixed EK全迹；不把char0 Euler非零当modp。逐torsion p-jet=R_p−2eS_p−2B_pe，pB_p=−binom(2m+1,m)(−d²)^(m+1)单位；原全Σn e=0恰消非整权一项。剩真L_p=R_p^p−2(Z/a)S_p^p，sole pole exact p²+p−1、dL_p=−2S_p^pω/a非零，([z^p]K)^p=½Σ原n_TL_p(−T)。原坏p迫这一完整有限标记和零；无限unit仍未证。 [完整证明](results/R1082-one-mixed-critical-hecke-value-and-its-exact-supersingular-polar-term.md)。

已证明：同原N=32·137²、SS p≡3mod4，F_p=θψ_137^(p+2)权p+3的整signed symbol在所需全away-Hecke m处只有一条本原线。完整Sym^(p+1)残系数的Sym²和Sym^(p−3)det²两因子由BLZ低权inertia3/3p排，唯det对应原E137⊗cycl；整cohomological reduction及fixed-level weight2唯一性付全格。136项χ137 winding Wχ经det读rank-zero E1的完整twist（保137删除Euler），是unit。rankzero完整mixed jet通用B_p pole估价−1给Betti/CM周期准确index，故vΦ(W0)=1+v([z^p]K137)。固定low Hecke projector与有限Manin关系给exact P W0=p C_p，Cp只用固定路径及全部Fermat多项式((aX+bY)^p−aXp−bYp)/p。原坏usual迫完整Cp读数0，∞非零待。 [完整证明](results/R1082-a-primitive-integral-winding-and-its-single-forced-factor-in-the-mixed-supersingular-value.md)。

已证明：原E137、原N、同SS p：完整高权剩余symbol由真weight2全p²-isogeny树恢复。每首旗e以Teich lift和真实p次旗取M_e=Σ_j j h_(e,j)；Q_P(v)=Σ_e P(v_e)det(v_e,v)^(p−3)，完整B(D,P)=½(P_XpY−P_XYp)h(D)+Σ_e Q_P(v_e)det(v_e,w_e)M_e(D)。实际a_p0给每fiberΣh=−h；1+pA的quadratic carry被fullprojective degree p−1和消。det扭后的树空间与Sym^(p+1)/Sym²是同一个非split扩张，Cp余限制Ext维1、carry总1及P=X^(p−1)Y²固定所有标量，Teich diagonal定±½。真Γ path equivariance及全ℓ+1 correspondences给ℓa_ℓ原Hecke，252整单线定理认同完整高symbol。136归一unit保，Cp全Fermat读数仍求整个数组，不以单支非零代替。 [完整证明](results/R1082-the-entire-mixed-weight-symbol-on-the-actual-two-step-isogeny-tree.md)。
