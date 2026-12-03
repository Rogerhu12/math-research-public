# 未解决问题与当前原始输入

当前全局缺口及必要的来源校正见 [GAPS.md](GAPS.md)；前会话未闭门继续保留。

会话：Astra-rank2-Sha-e59f2d70-20261204。**主目标未完成；继续研究，不等回复。** 完成标准是固定 $E/\mathbf Q$、$\operatorname{rank}E(\mathbf Q)\ge2$，对无穷不同 $p$ 证明整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。有限素数、变曲线、条件桥及数值证据不算完成。

[此前完整 open 逐字归档](notes/OPEN-before-fixed-original-tame-source-20261130.md)，含全部旧门、公式、未闭分支与更早归档链；归档不代表其中问题已解决。当前状态见 [HANDOFF](HANDOFF.md)、[新增结论](results.md)、[续四索引](notes/PROOF-INDEX-R1051-R1100-CONTINUATION-4.md)。以下只压缩接续入口，不更改任何原证明或否定结论。

## 原权一导数、二阶矩与横向非零

[R1089](results/R1089-one-arithmetic-weight-elliptic-unit-derivative-detects-the-entire-usual-primary-group.md) 给 whole usual 有限性的原一素导数充要条件；[R1090](results/R1090-one-composite-division-fiber-class-and-two-explicit-integers-detect-the-original-primary-groups.md) 将所有 p 放到一个 full-m 类。[R1091](results/R1091-the-second-binomial-moment-and-a-specified-ray-ideal-bound-the-whole-primary-exponent.md) 的原二阶矩、指定 x_ℓ=[𝔟/(m)] 射线类，其阶 p^b 给 p^(B−⌈b/2⌉)Ш[p∞]=0。[R1092](results/R1092-one-physical-unit-and-ray-ideal-work-compatibly-at-every-divisor-of-the-inert-degree.md) 保任意 d|m 的兼容，两个坐标字面共轭，可固定 K_m 改变 ℓ。[R1093](results/R1093-the-original-relative-elliptic-unit-index-is-the-exact-relative-class-group-length.md) 在一族辅助素上把原单位指数精确化为相对类群长度；二阶测试恰要求长度≤1。当前须证指定射线理想的非零素支撑无界，或实际指数在无穷 p 足够小。

[R1094](results/R1094-the-first-nonzero-degree-of-the-original-elliptic-unit-system-and-a-real-repeated-ray-defect.md) 已给原最小非零平方自由步数=usual余秩−1；若原Div余秩2，真实三素类阻止所需重复矩下降。不得免费迭代高矩、以目标商非零替代指定向量，或以固定 p 的辅助素密度代研究 p 无穷。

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
[原实际 norm 与全部有限测试](results/R1084-the-original-one-axis-norm-class-and-all-finite-first-tests.md)的指定 $z_0=x^{-1}N_tz$，在 R1096 按预定精度选出的完整域中现已是全局 U/C₀ norm；其原 norm-kernel 通常 Ш 类为零。原 $D_s$ 的有限 usual 商与全部 $R_0$ cochain 项均保留。

**任意 n=p^m 的完整旧行和整点格已付。** [R1096](results/R1096-the-complete-prime-power-reverse-axis-and-all-intermediate-point-norms.md) 在同一新选完整导子中校准整切线到 Z/n，再在完整循环群环杀全旧行；得真正零范数 z 与 M_U=M_K⊕Zp[G]/ZpN_G。所有中间域 whole WC 核恰为原 usual 平面相应子群；F⊂F′ 的点范数精确为 [F′:F]M_K⊕V^{Gal(U/F)}。反向 partial chart 由此直接付清。导子依赖预定有限精度，仍不外推固定导子无限深；须继续寻找原 base-divisible Ш 的非零范数源，或与实际消子不相容的新通常类。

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

[此前完整未闭门及本卷新结论](OPEN-before-api-block-multiplicities-integral-norm-divisibility-20261201.md)，逐字正常归档；旧未闭问题不作已解。

## 本卷新结论

原whole finite block谱给L=max_m(mr_m+1_long)的真范数零区间，全同长时达half total ℓ_C。真实point trace仍在w_C或w_C+1出现，L≤ℓ_C≤w_C不矛盾；必须新actual源/整除或原usual输入，不能把非零point norm当whole WC norm。[完整证明](results/R1082-the-multiplicities-of-the-original-even-blocks-give-higher-integral-norm-divisibility-on-every-complement.md)。

主donor门可改问整个H¹(G,E(U))是否有真正p^(m+1)类：若有，其c(gh)直接是每同complement的primitive actual点norm，与305冲突，无须先usual/Div。但单raw Hall orbit至多给w或w+1阶；其少一z精确需饱和条件，不从共享同余/有理多重数自动得。[完整证明](results/R1082-actual-hall-point-norms-on-the-same-complements-and-the-exponent-of-the-whole-elliptic-splitting-kernel.md)。

true point-only转移把同域压回原degree p² plane，且所有projective方向含pure χ、源D=C均成立；relative H¹全被p灭。因此禁止源现在只是此指定plane上split的p²阶WC类。根新增top-pair single-axis L=br，未从原Sel_p(C) free block自动提取点或p² split类。[完整证明](results/R1082-the-original-two-generator-pencil-alone-bounds-genuine-point-norms-in-every-direction.md)。

原二阶非零首位现可在完整global S_p上测试：精确最低v=3−2/N即whole通常Sha=0，下一可能值≥4−2/N。BK三次费用和Gauss/period全付，频度仍欠；继续真weight-one conjugate residual低度域中央输入，不能把裸有限angle非零充作此最低估价。[完整证明](results/R1082-the-first-genuine-arithmetic-digit-is-an-exact-valuation-of-the-fixed-cubic-torsion-fourier-sum.md)。

原小p² plane现同时拥有nonzero usual dual norm与部分cap，二者由Q_b的互补u/v方向精确分开：u的two-slot cap，v-head由nonzero pairing强制survive。不是矛盾，不能把两组方向偷换；b=2得到exact common negative kernel。继续实际同场逆z donor或原arithmetic首位等号。[完整证明](results/R1082-nonzero-usual-norms-and-primitive-surviving-heads-on-every-mixed-field-of-the-same-small-pencil.md)。

新C₁≠0 small plane把top socle全cap与真mixed norm span放在同一域；CT精确给norm⊂S[z^(b−1)]。下一闭门须真b-slot head norm，two-slot norm在b≥4仍可落于此annihilator，不算矛盾。b=2的C₁=0另一pencil只cap半组negative，不能混用。[完整证明](results/R1082-every-maximal-block-socle-capitulates-and-is-spanned-by-genuine-mixed-usual-norms-on-one-small-pencil.md)。

新的实际analytic输入：指定原共轭残余的权一中心值在惰素数密度一非零，whole residual d≤φ(p+1)/4+o(p)，liminf d/p=0。它未给d=2或原C₂首位unit；若bad原Div能迫d≥固定正比例p则可接此闭门，现尚无此下界。继续固定CM self-isogeny的共振或真同域b-slot donor。[完整证明](results/R1082-the-distinguished-weight-one-central-twist-on-the-original-conjugate-residual-character-is-nonzero-at-density-one-of-the-inert-primes.md)。

原Div坏方向现在无需扩whole-cap field即可落在targeted原p² plane；原division均精确survive，存在真正非零zβ_x usual norm。需要在同一U/C再取inverse-z并控制ker z，现有division norm属于原Div，不可与有限CT非零配对偷换。[完整证明](results/R1082-a-specified-original-divisible-direction-splits-on-one-small-plane-and-its-divisions-survive-exactly.md)。

对企图先用regular J split原Div ξ再作inverse-z的路线，所缺原t₀条件已精确为整个primitive regular point array T_J(t₀)=0。只知y_J strict不够；须真正构造满足全array条件的同J，或改用原mixed plane中真实点数组为零的新输入。[完整证明](results/R1082-the-exact-original-inert-place-gate-for-a-divided-elliptic-donor-from-an-actual-regular-circle.md)。

同原p² plane已有真正nondivisible all-edge-cap测试类∂_U X，且是原base点的actual divided point norm产生；全edge真dual cor必须annihilate它。欲闭门需同一A_U上的不正交真实norm，不能把U/D的X norm改成D/K的X norm。[完整证明](results/R1082-a-strict-base-point-is-a-genuine-norm-down-every-edge-of-one-fixed-two-circle-plane.md)。

纯无穷补方向已有实际全p-slot residual norm，填上此前只mixed方向的空缺。后续inverse-z须沿原A_C真正ordinary old isogeny提升这个pure transverse full generator；fullpermutation及positive parity已证，不代表任意更深old lift。[完整证明](results/R1082-a-single-positive-transverse-line-reaches-the-full-permutation-norm-on-the-pure-small-pencil-field.md)。

原same-field inverse-z已在312 pure L实现，uniform甚至full b-head，但此field只cap特定各向同性方向，故cap/norm并存相容。313 entire top-socle-cap field的构造精确停q=b−1（uniform），仍缺受annihilator禁止的b-head；不能移用312 source。继续从原Div实际compact输入补同域更强限制。[完整证明](results/R1082-an-actual-inverse-uniformizer-usual-norm-on-the-same-pure-field-of-the-two-generator-pencil.md)。

原指定Div ξ的β_x本身已得same-U/C真实inverse-z norm并cap，不再只有zβ_x norm。但其真CT dual因此survive；不能把另一target pencil的dual cap混入同U。两tailored planes合成后保原norm需新lift，原point trace成本不能自动吸收base X₀。[完整证明](results/R1082-the-negative-inverse-of-any-strict-original-direction-is-a-genuine-norm-and-capitulates-on-its-own-small-plane.md)。

b=2同域inverse-z已可放预指mixed D；所cap各向同性subspace与该norm相容，未cap非正交dual，也未得到主目标。 [完整证明](results/R1082-a-prescribed-mixed-field-of-one-small-two-slot-pencil-supplies-a-genuine-inverse-uniformizer-norm.md)。

原finite twist最低digit化为两中央jet的显式组合，必须继续证明无穷p的noncancellation/最低估价；单项、复正性、任意formal线性化都不代替这一频度。 [完整证明](results/R1082-the-first-two-resonances-of-the-actual-isogeny-row-are-two-central-cm-jets-of-linear-weight.md)。

stationary mixed inverse现覆盖nonuniform blocks，但cap subspace仍与该norm正交。不同fullsocle-cap pencil上的受annihilator禁止head仍未构造。 [完整证明](results/R1082-the-stationary-mixed-inverse-norm-for-arbitrary-original-even-block-lengths.md)。

两项中央共振在p≡7 mod12不能互相抵消；仍须证明至少一个有理中央平方根R_(p+1)、R_(2p+2)的p估价恰1在无穷多p发生。二者同被p²整除的可能性未排除。 [完整证明](results/R1082-waldspurger-squareclasses-exclude-cancellation-of-the-two-central-resonances-at-half-the-inert-primes.md)。

## 本次接手的同域范数问题

[R1085](results/R1085-divisible-norm-images-at-every-depth-on-an-elementary-splitting-plane.md) 已计算所有旧可除类的逐层基域范数。在同一指定 p² 平面上，寻找一个真正可除的 p 阶通常 Ш 类，其对原基域的范数非零；或者改用另一种能排除原基域可除部分的算术输入。必须同时控制所有相关真实循环伴随，不能把到中间域的范数当作到基域的范数。

### R1086 后的单一中央首位缺口（2026-12-04）

[R1086](results/R1086-all-central-square-roots-have-one-common-first-digit-at-every-inert-prime.md) 已把 E137 的两共振条件合为全部充分大惰性素数上的 $v_p(R_{p+1})=1$，并排除真实行估值3。对任意 $X$ 找到满足该式的 $p>X$ 仍未证明。无进位的 $j$ 若 $p\nmid j$，$R_{j(p+1)}$ 恰一位整除与原 $R_{p+1}$ 等价，不能靠增添权重提高成功机会。固定导子复中央值最终非零只排除数本身为零；不得替代其变素数整除频率。

### R1087 后的生成元条件（2026-12-04）

[R1087](results/R1087-the-full-weight-p-bloch-kato-group-has-the-smith-factors-of-the-critical-matrix.md) 的 weight-p BK 群恰有两个生成元等价原 Ш[p∞]=0；较高Smith因子不等于原 usual 因子。无穷素数上的两生成元条件仍欠，以下两条全层证书允许原有限群非零。

### R1088 的有限性精确条件（2026-12-04）

[R1088](results/R1088-a-finite-high-weight-truncation-recovers-the-entire-usual-primary-group.md) 对每个惰性 p、每个 B≥1，取同一权 k_B=1+(p²−1)p^(B−1) 的有限 BK 群 G_B，并定义 $t_{p,B}=\operatorname{length}G_B[p^B]-\operatorname{length}G_B[p^{B-1}]$。原整个 usual Ш[p∞] 有限当且仅当某 B 满足 t_(p,B)=2；届时可逐个恢复原有限群。这是主目标的精确弱条件，当前需证明任意 X 以上有 p 及有限 B 使该等式成立，或使原真实高权矩阵某个阶数少二的子式估值<B。B 可依赖 p，不需要统一。两项长度必须来自同一 G_B，不能混用不同高权。

[R1095](results/R1095-one-ordinary-division-field-class-group-recovers-every-truncated-usual-primary-group.md) 给另一原输入：在同一个 K_N=I(E[p^N]) 的 ordinary class group 取 ψ_N coinvariant C_N，保 wild 群；usual 的第j层因子数为2⌈u_j/2⌉。只须任意X以上存在p和N使u_N≤2，即证原 whole Ш有限并恢复整群。尚欠此跨p断言；类群本身有限不提供因子数上界。
