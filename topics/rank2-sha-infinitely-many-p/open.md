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

## 本卷新结论


已证明：同F的−p与−137p在ST2022 Th9.2同2/∞型、同真rational quaternion line给b_137p=b_p r_p²，b_p≡−1/4unit而b_137p≡0 ⇒r_p∈pZ_(p)。原endpoint J=d^(p−1)√d L(Fχd,p)/L(F,p)∈p²，2U≡χd(p)J/p²−(r_p/p)²。完整固定d除点/∂^(p−2)wp式与原CLS normalizing J=d^h c_p⁺(E137)/c_p⁺(E1)；真σ(5z)/σ(z)^25、SS D^p=0与Wilson给参考c_p⁺(E1)≡1/4，故非平方c_p⁺(E137)/p²即原whole Sha有限。无穷非平方未付。 [完整证明](results/R1082-a-square-obstruction-from-fixed-gaussian-torsion-for-the-supersingular-quadratic-coefficient.md)。

已证明：补#202可早停而非已到末点的缺口：指定原ξ代表x，当y=x时冻结x、探独立正类，并用同一primitive T的真κ_z²交换子在新t留非零socle；旧全数组顶少一位，完整pW=ΣBc与整导子除法给新w≤w+1。y≠x照常检测不增w。首q全部Sha socle正，odd CT迫socle⊂zS，故d−2≤r_q；初步x≠y零费，最多d−3次加1，总w≤r_q+d−3≤e−3。真实到j=d−1、H_n=kx；无穷私标可避，未证明ξ不存在。 [完整证明](results/R1082-carrying-each-prescribed-original-class-to-an-actual-one-dimensional-final-hall-vertex.md)。

已证明：同一指定ξ真末H_n=kx，深t检测x/负Z而冻结全正MW至p^a（真mixed-precision Kummer/Nakayama）。各pure L_i的全部nt横向H_i=Fp[G_i]一free块；固定一个old v的全split singular数组有unit系数，故H_i注入WC且与usual Sha交0。≥e−w−1真高支C′/L_i的A残Sel恰一维及真非挠点给O-rank1、whole ShaA=0；long Hall使全H_i成点，H¹(Cp,M)维上界p^i达到，故整个WC限制核恰H_i、whole通常Sha注入，M(C′)=M(L_i)⊕A(K)、真norm=pM(L_i)。t高阶归约及冻结正MW迫同ξ各纯层及这些mixed层存活，旧C却分裂它。 [完整证明](results/R1082-one-old-place-detects-the-full-restriction-kernel-in-the-deep-mixed-fields-of-a-prescribed-class.md)。

已证明：原F=θψ^p、同Ω=−4L(F,1)在137p²全endpoint行Y_r，中心k≡½log⟨32⟩modp²、r∈[−h,h]。每条真整P_(a,r)/p²、actual Γ0(32)W32 matrix交换a↔−(32a)^-1，全部137/χ−p中央行C_-r=C_r精确相消；B_r=(A^-rY_-r−A^rY_r)/p²∈Z_(p)，B_r≡2hU_r。PR(11)及全野行质量0给L⁻≡χ137(p)(1+T)^(-k−e137)TΣ(1+T)^rB_r/(2h) mod(p,T^(p+1))，故指定ΣrB_r非零即whole usual Sha有限。所有primitive角endpoint Euler非零不决定此和估价。 [完整证明](results/R1082-the-supersingular-minus-quadratic-coefficient-from-the-full-fricke-paired-array-of-endpoint-values.md)。

已证明：实际奇数标H_n^−=0，固定正x及真usual z²升α；新v冻结x、探独立正类且α留下非零finite socle。若两个distinct mixed slopes均有x的usual二阶升，先校同一global底cochain，再affine组合消χv得到旧coef升α′且v-Frob=0；此处Frob对全length2系数1，coboundary不能改它。α−α′/ε与新负sing β仅v配对非零，PT矛盾。故至多一slope，选低child可使所有偶数结点y≠x、下一步零费；指定真末w≤r_q+(d−4)/2≤3r_q/2−1<3e/4，true WC核高支有线性数量。 [完整证明](results/R1082-a-fixed-protected-class-has-a-true-second-lift-on-at-most-one-mixed-slope.md)。

已证明：对原E137所有充分大惰p，v_p c_p⁺≥dim_Fp通常Sel_p。原两变量unit分支ω₂^p的global perfect complex取Λ^(m+1)→Λ^m，追加真实局地Coleman l_p；JLK主猜想逐height-one使方阵det=单位·l_p(z)于Λ中。SS D^p=0与Wilson给l_p modp=Frob∘l_1∘scalar conjugation，权一互反律和onto行精确识别通常Kummer；bad地方全H¹0、其余usual均保。原始未去p Euler的所有阶unit公式读c_p⁺，残方阵nullity即完整usual维数。恰2推出整个原Sha[p∞]=0；无穷恰2仍待。 [完整证明](results/R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md)。

已证明：一次选同一组d−1私标，保d条实际路径：指定正基x_i的Kronecker finite值、Z零、各旧负非零和各冻结点κ_z²socle可共同Cheb实现（少于p超平面）。所有遗漏面C_i有真原点、H=kx_i、whole辅助Sha0；完整D有负β奇异每私标、strict首q，故原whole usual Sha注入D。D,C_i字符三角基生成全U，U/D=(Cp)^(d−1)处处不歧且所有标记全裂，各DC_i/D联合无交并分裂对应原基类；仍未排原divisible。 [完整证明](results/R1082-simultaneous-original-hall-points-on-all-single-omission-faces-of-one-set-of-marked-primes.md)。

已证明：完整原137²除点与dyadic标记给固定R(X)=∏((1+x_bX)/(1−x_bX))^γ_b∈Q(X)，H=R′/2R。T0−P真保γ，ζ加法及v=y/x的v′²=v⁴+4给exact c_n⁺=−[X^(n−1)]H C(−X⁴/(64·137²))^n/2。设B=log C、D=1+X∂，单一固定F=−(D⁻²H+D⁻¹(HB)+HB²/2)/2，则所有充分大惰p的[X^(p−1)]F整且modp=c_p⁺/p²；用完整和保两层分母，非逐项modp。此系数非零即原whole Sha[p∞]=0，无穷频率仍待。 [完整证明](results/R1082-one-fixed-rational-torsion-divisor-and-one-elliptic-logarithm-read-the-supersingular-critical-quotient.md)。

已证明：保同一原非点x和所有旧惰标，加q split K/inert I、χ137(q)=+、p∥q−1，原全Hecke norm U_q aug−2 unit且H¹(q,V)=0。旧整conductor除法保全数组，至少e−w新混支w不增。全regular方向取最小r，任affine line完整norm矩给首b次数≤r，augmentation polarization/Nakayama推总degree≤r；Chevalley–Warning选任意维constant非零flat。每graph真点秩1，真实Sel_z(A_C/L)^U≤kx由逐处usual反映，点秩|U|迫全Sel_z=k[U]，M=O[U]且whole辅助Sha0。故所有graph整norm满至primitive，可造嵌套相容塔；仍不排原divisible。 [完整证明](results/R1082-a-whole-affine-family-of-split-auxiliary-directions-and-surjective-relative-norms-for-the-original-prescribed-class.md)。

已证明：同一deep inert U=C L_j、每mixed D中固定负点Z地方均norm而全局非norm；δ_DZ∈whole usual Sha(A_C/D)[p]。原J/p^j在t全p支数组单射，唯一constant socle正而Z负；若δ_DZ=p^(j+1)η，构造真实Sel_{p^(j+1)} norm preimage，经s−1与Sha(A_C/K)=0成真Y，再整多项式(p−N)/(s−1)消p，回同数组矛盾。因此δ_DZ不p^(j+1)可除，CT真有限阶检测；这是辅助A_C，未证明原ξ非可除。 [完整证明](results/R1082-a-fixed-negative-point-fails-the-global-norm-in-every-mixed-unramified-extension.md)。

已证明：同一pure L_i直到顶i=a，原ξ仍非零：末度p norm-kernel点的真(h−1) Kummer在Fr_t²零，若ξ成点则下层点余值正unit，与p^a冻结及norm矛盾。old-strict usual S_i的socle仅res x且t值非零，故整个S_i=k res x。于是全部旧fiber联合检测MW/p，N_(C L_i/L_i)M=pM、真格直和；整个通常限制核恰k res ξ（所有i≤a）。 [完整证明](results/R1082-the-only-usual-class-lost-from-each-pure-deep-layer-is-the-prescribed-class.md)。

已证明：同一strong inert t任深a：MR6.1/6.3给全部mixed residual1支Sel corank1；实际finite顶G_a不变量2、x有限值split trivial、剩单块≤p^a，再even finite quotient迫dim=p^a。真compact S_i=OT⊕O[X]/F_i v，Nt v由old全数组迫p^iJ而可整调零；下层第二summand norm整满。实际MW=OT⊕D_i O[X]/F_i v，D_i真缺MW角积，Sha全可除corank B_i=degD_i。完整N_(U_i/D_c)M=pure N_(L_i/L_(i−1))M ⊕π_i^(1+B_i)J_c。原同一W_a的全层零角因子各在首ζ_p^b费一z，首norm再费一z，故全部层原Hall无非挠分量的角总数≤w，非逐层O(w)。 [完整证明](results/R1082-the-integral-strong-inert-lattice-the-complete-mixed-norm-and-a-uniform-zero-budget.md)。

已证明：E1上原p=4m+3构造A′=(x³−x)^h、C=A(1)的真p单位beta式，Z=F(P+T)仅O有p阶极且dZ≡ω。真实加法差a·slope^p；全部原137除点权和T_p(U)≡aH(U)^p，H固定rational各−P_b真极，原weight1和0且ΣγY_b由固定最高L(ψ̄³χ137,3)绝对Euler非零，故ord_O T_p≤2p。首除p加法误差的t^(3−p)系数严格等于同一ΣγY_b，所有大惰p为unit。已付的是完整原polar系数，尚无将其移到ω₂^p原点临界商的单位映射。 [完整证明](results/R1082-a-single-pole-lift-and-a-nonzero-coefficient-of-the-first-divided-addition-error-on-the-complete-137-packet.md)。

已证明：原E137全部p+1真度p商同源保完整2/137挠点Robert单位，仿射纤维norm及有向ω⁻¹行构成整转移T。完整character矩阵C_j仅ω₂、ω₂^p两支非unit，各恰p且C₁=C_p≡p modp²；其余C_j=(-1)^(u+1)u单位。原ω₂^p全和严格为(p²−1)C_p eχ z₁。原两变量整global复形的maximal minors与同一unit cocycle差Λ×，整个usual residual维数r迫eχz₁∈p^(r−1)底层全局units，故真商单位全和∈p^r。个别商同源unit不能消除这两项整因子或原全和的高可除性。 [完整证明](results/R1082-the-two-elementary-divisors-of-the-actual-first-supersingular-isogeny-transfer.md)。

已证明：固定原非点usual ξ的真实终点C，任意指定regular分裂圈L上全部图C_a的真Sel_z=kx。MR6.3与实际局地unram范数反射给S=T_zSel∞(A_C/L)=O[C_p]，whole辅助Sha全可除。若J为原ξ仍存活的图标，d=|J|，饱和实际MW格严格等于∏_{j∈J}(t−ζ^j)O[C_p]，T_zSha=O[t]/∏(t−ζ^j)。对每个有点图，到其忠实点格的真norm恰z^d倍；单prime且p∥q−1时完整Hall norm给d≤w。此为同一指定L的精确式，不依赖另挑零费flat，也未断言d=0或原负点可范。 [完整证明](results/R1082-the-exact-integral-norm-at-a-prescribed-regular-ring-prime-and-the-components-where-the-original-class-survives.md)。

已证明：同一strong inert t每层1≤i≤a及每个混合D，整个usual Sel_p(E/CL_i)沿两条真corestriction的t有限值严格相同：到L_i的全旧纤维norm都strict，故由pure层全usual计算落k res x，另一条到D的t值也在同一正线。固定负点Z的κ_p因而不在该全cor像。实际normkernel cochain证明δ_DZ∈p Sha会产生被排除的usual preimage，所以所有层（含顶层和原Hall零角）δ_DZ都不p可除，且有阶恰p的真正Cassels–Tate对偶类检测。该辅助边界的本原性尚不等于原ξ非可除。 [完整证明](results/R1082-the-negative-hasse-norm-obstruction-is-primitive-modulo-p-at-every-mixed-depth.md)。

已证明：原E137/K−7完整136属及双32旗组成单固定代数map。7-spherical a7=0与Ratner分块排除任意固定Cayley progression全零；固定普通r的真depletion Mellin在n=0可有有限阶零，仍得所有深固定倍数的全代数jet A_n非零，norm高度O(nlogn)。在split q的真ST盘先截断到h<q−1，再代ζ_q−1，Hall全和首项unit·A_hπ^h，双旗因子1+b^h永非零且全norm严格0。Fouvry Lemma7全moduli例外界取θ=13/25，扣所有移动jet素因子及a_q=2，给无穷p与q≪p^(25/13)，原完整signed Y非挠且(σ−1)^jY不p可除至j<c logp。p自身无需普通；尚非末p−2阶。 [完整证明](results/R1082-short-split-primes-with-a-nontorsion-complete-137-genus-hall-trace.md)。

已证明：对同一原全136属/双32旗短split零norm点Y，整条p轨的s子集点和平均高度恰s(p−s)/(p−1)·ĥ(Y)。至少半数子集高度≤2s ĥ(Y)，任两差非挠（Q[ζp]简单），若8s ĥ(Y)<b p²则Baker–Silverman排除其在整个固定域最大abelian扩张中modp碰撞，故p^L≥½ binom(p,s)。以ĥ(Y)≪p^(24/13)logp取s∼p^(2/13)/logp，得到原循环模长L≫p^(2/13)/logp，严格加强逐(σ−1)的logp界，但仍未达末p−2阶。 [完整证明](results/R1082-a-power-lower-bound-for-the-modular-orbit-of-the-complete-signed-137-genus-hall-trace.md)。

已证明：短split供给对每个dyadic [P,2P)除O(P/log²P)个p外，逐p有≫p^(12/13)/logp个原完整136/双32非挠零norm regular圆。Fouvry例外之外，全部jet坏q和a_q=2使失去一半候选的p仅O(P^(12/13)log²P)。在原惯性q_-供给p=P⁺(q_-+1)、T^.67<p≤2T^(1−ε)中，Brun–Titchmarsh逐dyadic扣这些坏p仅损O(T/log²T)；再去少圈p，保留无穷同一p同时有≥p^δ惯性原长轨圆和≫p^(12/13)/logp的split圆。原初始q及严格条件原封保留，各不同导子degree-p字独立，不把两无穷集合擅自相交。 [完整证明](results/R1082-common-study-primes-for-the-complete-inert-and-split-short-hall-points.md)。
