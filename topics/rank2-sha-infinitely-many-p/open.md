# 未解决问题与当前原始输入

会话：Astra-rank2-Sha-0b097461-20261127。**主目标未完成；继续研究，不等回复。** 完成标准是固定 $E/\mathbf Q$、$\operatorname{rank}E(\mathbf Q)\ge2$，对无穷不同 $p$ 证明整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。有限素数、变曲线、条件桥及数值证据不算完成。

[此前完整 open 逐字归档](notes/OPEN-before-fixed-original-tame-source-20261130.md)，含全部旧门、公式、未闭分支与更早归档链；归档不代表其中问题已解决。当前状态见 [HANDOFF](HANDOFF.md)、[新增结论](results.md)、[续四索引](notes/PROOF-INDEX-R1051-R1100-CONTINUATION-4.md)。以下只压缩接续入口，不更改任何原证明或否定结论。

## 原超奇异低阶候选已排除

已证明：原 E137 的完整混合函数 K 对所有充分大 p≡3 mod4 满足 [z^p]K≡[z^(2p−1)]K≡0 modp。先前单Fricke、全二步树角、P¹留数和绕行首p商中等价的低阶单位判据，均不能在充分大惰素数给出所需实例；旧文的条件比较公式保留，非零频率问题由此消去，主目标并未完成。证明来自每一极小global列的实际finite local row与完整Coleman Γ作用，见[全低系数消失](results/R1082-the-true-finite-local-row-forces-both-low-coefficients-of-the-original-mixed-critical-series-to-vanish.md)。新的原整读数是 R_p=[z^(2p)]K2+2Bp[z^p]K；Bp估价−1，必须保Kp/p，bad维至少4迫R_p≡0，rank2下未自动消失。继续原全标记的更高读数及真实双Γ方向，不把辅助单位或抽象det当非零。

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

## 本卷新结论


已证明：原χ137移到X032的136条真实Mellin路径，untwisted θψ1^(p+2)以rankzero W单位归一；mixed原值同样vΦ(Wχ)=1+v([z^p]K137)。真J=w32/32逐γ_a将L_a^pY送d^(1−p)YpL_b，保χb=χa及d^(p−1)；J高line modp=−1，antisym Wwedge的系数1−d^(p−1)j_p≡2。低sym整固定，det余链Dχ在genus1 absolute plus homology因原L(E137,1)=0字面零；一条固定scalar Manin filling给exact Wwedge=p Cp，不需高权projector。全Q_P=-½P_YY，Fermat×linear的普通角为−ab(m+nt)/(2t(a+bt))，0、−a/b、∞三旗及根项逐式保；Teich完整resultant给两log式，Dickson差普通核为dlog(tγ′/γ)。仍须原完整角和∞非零。 [完整证明](results/R1082-one-fricke-return-at-level-32-and-the-complete-rational-angular-kernel-for-the-137-winding.md)。

已证明：固定原短split J0及其A0、原始Heegner T0，每个k0存在新regular V/K群Cp^k0和真完成点P，使N_(V/K)P=T0且整个A0(V)_p=O[Gal(V/K)]P。全原标记W的norm=z^(w0+1)T0；M(F)/z的socle由原whole usual Sel维统一界，嵌固定份数k[G]后CW逐全fiber矩选商，每次真实norm整除一z并由Kummer限制单性下降。全graph原Heegner保持非零和同深、residual类同一，逐忠实秩一给整orbit饱和等于全格；整个Sha(A0/V)[p∞]有限，所有中间层whole WC限制单、点norm满。V为所选商，不能附加任意预定非零配对方向。 [完整证明](results/R1082-a-primitive-norm-point-and-the-whole-integral-mordell-weil-lattice-over-selected-regular-extensions-of-any-rank.md)。

已证明：原正usual基与负真实Z的Weil杯积由Brauer局地全域零化；联合Heisenberg交换子在保所有旧位split、FrobV=−1、p∥q−1及全radical/cyclo条件下，可处方新regular双分裂支的全部一级障碍行。真usual两槽lift的闭全域cochain给B0(u,Z)+ΣaBq(u,Z)=0，旧p处贡献全保。原全137/32数组的首系数P(a)仍是固定usual空间内deg≤w+1的真实点Kummer，若w奇则只在Z线；degree<p的乘积恒零强迫正密新q有更浅真斜率。因此最小深必偶、B0必非零；负δZ为唯一长度1负块，给任指定正κ(P)选择同深真圆上非零实际有限CT(δP,θ⁻¹δZ)。未压偶深至0。 [完整证明](results/R1082-a-prescribed-regular-prime-obstruction-and-strict-descent-from-every-shallow-odd-heegner-depth.md)。

已证明：固定最小偶深原regular圆J，原负Z的长1块给L2=kerB0正维d−1；真point两槽与reciprocal有限两槽的top Weil cup可Brauer零化。利用旧J惯性使旧类底不变而top平移独立，再用top/bottom交换子，可保全部一级行Bq=0而任处方d−2个二阶行。原全数组Θ/s^(w+1)在同U的真三槽点Kummer中微分；若P′有三槽usual lift，减该Selmer lift后除s，在每处finite系数内给所禁双变形。故L3=ku，整个有限Sha(AJ/K)[p∞]精确为(O/z)^2⊕(O/z²)^(d−2)。实际同深正首类张成kerB0，再一新B*(u)非零行给整个原正usual空间；同一有限初等regular合成域分裂原whole Sha[p]，未给基域有限。 [完整证明](results/R1082-the-full-second-variation-of-the-marked-split-circle-point-and-the-exact-two-slot-faithful-group.md)。

已证明：固定最小原圆J，原点三槽与完整旧/新Heisenberg给单q全部F=(Bq(u,Z),Cq)独立处方。全真实137/32产品数组删除新素的Euler常数恒aq−2，归一后的残余多项式及导数在所有有限合成域兼容；D:χ→P′ modku为固定线性映射。Dχ=0时减真center三槽lift除s给Fχ=0，维数迫D=L F唯一同构。任正usual x可由正密单q使同J,Jq线的真实同深P(a)张成；同一A_J在Jq上与所有图核真实相同，故δ_J(x)在pure度p Jq cap，原x在JJq度p²cap。非零CT对时Bq(u,Z)=−B0(x,Z)≠0，禁止把同负Z norm并加；原whole基域有限未证。 [完整证明](results/R1082-one-regular-prime-prescribes-a-tangent-of-the-original-heegner-line-and-splits-a-selected-fixed-circle-class.md)。

已证明：可选同一纯regular阶p角色χ，同时令原whole Sel_p(E/K)全为Sel_p(E/Lχ)的通常cor并保最小J0允许的任指定二阶标记行f、全部一级行零。保留旧J0惯性：所有新tensor测试及其Brauer primitives在该位可真修为unram，双交换子只调旧top读数；order-two补群含同一c兼付两共轭位零、cyclop层另分。逐阶对全tensor盒做真实finite lifts，所有mixed总j项已齐，余pure缺陷在固定PT有限空间；鸽巢取同缺陷并权Σa=1、Σa^j=0清除，直到k[s]/s^p真Shapiro。upper Sel为k[Cp]自由模rank dimS；负δJ0Z来自同L上的whole usual辅助Sha之cor。未称point或compact norm，也未给Bχ非零方向。 [完整证明](results/R1082-a-pure-regular-character-with-prescribed-marked-second-variation-and-surjective-finite-selmer-norm.md)。

已证明：对指定非零正残compact类x（或负真Z），可构造真实regular循环p扩L，使faithful compact O-rank精确1、其本原底恰kx，且任指定base compact lift本身是cor上层compact类。先处方一级B杀x；对kerB的真两槽reciprocal lifts，用旧惯性双交换子处方全部混二阶交替C，259全finite norm构造令新增η的纯Qη=0，三槽真cross保θη项，得到Qθ+η=Qθ+C。最大交替rank只留x（负案只留Z），MR6.3加全residual usual维奇给忠实compact恰1。真diagonalκz方图使res xhat−(p/z)That在p compact内，除p得到exact cor xhat；有限Sel cor像也恰kx。此compact源未断言为真实点或原whole Sha有限。 [完整证明](results/R1082-a-specified-compact-elliptic-class-as-a-norm-from-a-regular-cyclic-degree-p-extension.md)。

已证明：原全部2/137 Robert标记在真实T0−P下闭合，g下降同一t=−x/y的P¹；Y²=1+4·137²t⁴，K dz=R dt/Y−(ζ−1/2t)ρ dt。原[z^p]K精确是t0留数(VR−S0ρ)/(t^(p+1)P(t⁴))dt。真双中心A=Z(P+T0)=a(YH−1)/(2t^p)，全标记P(u⁴)=a u^(p−1)(eT eT+T0)^p unit；Lin–Wang原文及i轨证明固定e非零，故额外p−3根全simple且避旧极。三条精确有理微分恒等将消极数h转成degree(t^p/V)=p或原函数极阶≥p，得4h≥p−C。原p≡3高斯分量ρ0不恒零，s=t⁴下仍至少(p−C)/16个真非零留数轨；t0全和未控。 [完整证明](results/R1082-a-positive-proportion-of-the-supersingular-residues-of-the-complete-137-robert-divisor.md)。

已证明：同一最小regular J，K1/ku的positive socle经唯一负z-lift b_a再i:A→ResE得原椭圆类β_a。完整通常norm-kernel exact及旧负Sha0给whole Sha(E/J)[p∞]⁻≅K1/ku≅k^(d−2)，非只若干testers；zβ_a=res[a]_WC。真正quotient→augmentationφ满足φi∨i=z，故原E/J CT(βa,βb)=CT_A(b_a,φ⁻¹zb_b)为全非退化交替。全finite M=Sel_p(E/J)的各z^l核由actualA[z^l]和局地WC单反映，等l+2+(d−2)min(l,2)；末槽用原elliptic极化奇偶迫唯一full p块，M=k[Cp]⊕k²⊕(k[z]/z²)^(d−2)，actual finite cor恰ku，无需u可除。 [完整证明](results/R1082-the-entire-negative-elliptic-cassels-tate-group-and-full-finite-norm-at-a-least-depth-regular-circle.md)。

已证明：固定最小原regular J和父κ深r=w+1，选同枚true strong inert t使p^a∥t+1、b=ae>r+3、父正u与负Z的finite值均unit；原逐label Fr_t⊗id FS给完整κ_{J,t}在t的奇异深恰r。定义全H¹整深s后真WC包含反映usual、localtransverse整除，故底在修改Sel(t)=strict S=正ker loc且s<r；真实D_t共轭给r−s奇。若≥3其头三槽usual落原K2=ku却t strict，与u_t unit矛盾，故s=r−1。归一导出首类v_t是正usual t-strict，第二槽σ=unit·FS_t(u)奇异；闭globalcochain给B_J(v_t,Z)=−inv_t e(σ,Z_t)≠0。因此v_t在K1外且与u独立，完整原137/32/FS不换。 [完整证明](results/R1082-an-inert-derivative-of-the-original-marked-point-has-exactly-one-less-slot-at-the-least-depth-regular-circle.md)。

已证明：从同一原全Robert高斯角的固定F=(rH−uJ/2)/P读a_(p−3)/4≡[z^p]K。原primitiveW的邻项必有p分母，不能直接套整性判据；固定L,c mod4L，对S与V=∫ρ0/z按µ4L角逐对shuffle，选较晚遇p分母者放内积分，构成不随p的W^[L,c]。j_a+j_b=4L+1使内primitive直到>(2L)p整；真P及1/P在任固定Cp范围的潜在4j+1分母由binomial进位消去。shuffle差在第p项为p乘整系数，故原a_m=0 modp iff该固定germ到2Lp全部Taylor系数p整。增加L确换germ，尚未用此推出频率或p-curvature结论。 [完整证明](results/R1082-integral-taylor-blocks-for-a-fixed-primitive-on-each-supersingular-ray.md)。

已证明：原两变量global unit在专门化前等极小矩阵全部最大子式乘同一Λ单位，故全Coleman两分支∈m^(d−1)；modp每个γ−1至少升N=p²−1，bad d≥4迫a_(2p²−1)、a_(p+2N)零。原单极Z给C(Z²η)=a^(2/p)b2ω+λω（O处全pole由parity付），LT全二元群律与µN使H=(w−Z)^(1/p)=−a^(1/p)(ζ−Bp z^p)+b z^p至2p−1，缺边项再由i符号消。由真C(wη),C(w²η)回原完整K和K2=b2−2ζb1+ζ²b0，得bad⇒[z^(2p−1)]K=0、R_p=[z^(2p)]K2+2Bp[z^p]K=0 modp；R_p整，Bp一次p分母不能丢。固定K2系数给原mixed L(barψ^(k+3),k+1)连全period/137/平滑。 [完整证明](results/R1082-two-further-mixed-critical-values-from-the-full-supersingular-coleman-series.md)。

已证明：对原E137全部充分大惰p，两原mixed低系数[z^p]K与[z^(2p−1)]K均恒0 modp。原global极小D尺寸(G−1)×G、闭点H¹=k^G，经唯一真正finite row切为usual维d，故G=d或d+1。G=d时每一local列首a_p及共轭a1零，G=d+1多一m因子；真Γ pullback每次升N并杀常数，Cartier²给ω列a_q=a1，推出a_(p+sN)=0(s<d)、a_(1+sN)=0(s<d+1)。已证rank2使两旧低候选普遍消失，原char0公式/全角比较仍成立但其unit路线无大p实例。bad的下一整R_p涉及K2与Bp Kp，Bp有一次分母，保Kp/p而未自动被rank2杀；主门继续。 [完整证明](results/R1082-the-true-finite-local-row-forces-both-low-coefficients-of-the-original-mixed-critical-series-to-vanish.md)。

已证明：在原最浅正则圆J的整个通常Sel_p(E/J)=k[C_p]⊕k²⊕(k[z]/z²)^(d−2)上，原二槽系数的整包含j=z^(p−2)及其真有限对偶q₂给出完整一阶提升配对。若新角色在K上全部普通一阶配对为零，则唯一可能非零行是满块g与原标记负头之间的F_χ；满块自配对、全部短块互配对及一槽项都为零。F_χ非零时整配对恰秩二，根式精确等于真正通常二槽可提升子群；未由一阶根式冒充高阶范数或任意WC代表。 [完整证明](results/R1082-the-complete-first-order-lifting-pairing-on-the-elliptic-selmer-group-over-a-least-depth-circle.md)。

已证明：在同一最浅正则J和一枚检测u、Z的强惯性t上，若实际精度满足a(p−1)−r+1≥p−1，普通椭圆Selmer有限局部像为R·loc(g)⊕k·resZ，严格核为(R/z²)^(d−2)⊕k·resv_t；每个原负号通常Sha类都可用真点Kummer修正为同一严格代表。完整导数给横截像的p−2槽，Mazur–Rubin真实自对偶奇偶补最后一槽，从而整个横截Selmer为R·g_t⊕(R/z²)^(d−2)，其实际cor像精确为kv_t，与普通cor像ku独立。未把原短t的不足精度混作此完整结果。 [完整证明](results/R1082-the-full-transverse-norm-of-the-original-elliptic-selmer-group-at-the-marked-inert-prime.md)。
