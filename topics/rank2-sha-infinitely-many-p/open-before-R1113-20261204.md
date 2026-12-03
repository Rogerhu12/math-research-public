# 未解决问题与当前原始输入

当前全局缺口及必要的来源校正见 [GAPS.md](GAPS.md)；前会话未闭门继续保留。

会话：Astra-rank2-Sha-e59f2d70-20261204。**主目标未完成；继续研究，不等回复。** 完成标准是固定 $E/\mathbf Q$、$\operatorname{rank}E(\mathbf Q)\ge2$，对无穷不同 $p$ 证明整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。有限素数、变曲线、条件桥及数值证据不算完成。

[此前完整 open 逐字归档](notes/OPEN-before-fixed-original-tame-source-20261130.md)，含全部旧门、公式、未闭分支与更早归档链；归档不代表其中问题已解决。当前状态见 [HANDOFF](HANDOFF.md)、[新增结论](results.md)、[续四索引](notes/PROOF-INDEX-R1051-R1100-CONTINUATION-4.md)。以下只压缩接续入口，不更改任何原证明或否定结论。

## 原单位、原点与跨素数非零

[此节至 R1104 的完整状态](open-before-R1105-20261204.md) 保原矩、指定射线理想、完整图和全部已闭细节。

原权一一射线非零恰whole usual有限（R1089）；R1090–R1092给一次选定的真实full-m单位、明确整数、指定射线类及任意d|m的严格兼容。R1093的实际单位指数等于相对类群长度。R1098–R1101将其读作有限域原函数及全加标图：完整惰Hecke无权和为零，但原每个大单射线包含不同顶点值。后续角需要实际CM定向，不能由同一有限终点或无权混合代替。

[R1102](results/R1102-one-compact-alternating-form-gives-every-original-point-chosen-ray-test.md)给一个原紧交替形式；固定两点筛下，所有B的原单导和局部读数阶为p^max(0,B−v(a_p))。[R1103](results/R1103-the-original-compact-ray-scalar-has-the-exact-usual-primary-order.md)给有限时v(a_p)=e_p+log_p|whole Ш[p∞]|。所有单射线类均落原两点中，局部共同深整除已计入e_p。[R1104](results/R1104-all-original-squarefree-ray-orders-recover-the-entire-usual-primary-group.md)给每个B、每个射线数的最大阶精确尾和，恢复strict余秩h及有限块f_i，whole usual可除余秩为h−1、有限块f_2,f_4,…各重二。原真实三素类的重复矩下降障碍仍有效（R1094）。

[R1105](results/R1105-two-interchanged-original-units-read-one-compatible-adelic-scalar-ideal.md)用两条互换的真实full-m单位，按固定两点的Kummer行列式选s,t，精确给各p标量理想的一次共同读取。无需原未知Sha、strict α或p进log选辅助；D(m)满足强gcd兼容。它尚未是固定非零有理数，兼容性不迫无穷非零分量。

[R1106](results/R1106-two-original-composite-units-reconstruct-the-signed-strict-adelic-point.md)用两条实际full-m单位带标的值，连同真finite–singular/Tate单位，重建整个带符号b(m)并跨模相容，非仅理想。它的非零p分量严格在两点log核，坐标比超越，故不能直接认作固定代数点；纯标量的横向来源仍须另证。

[R1107](results/R1107-the-original-unrotated-ray-is-a-gaussian-residue-of-fixed-quaternion-shells.md) 将原未旋转全角读数严格变为固定四元数格壳产生的Gaussian整数G_ℓ在F_(ℓ²)的m次幂余阶；不更换方向。当前可以针对该具体范数壳乘积证非幂，但尚无所需跨p/ℓ频度。

[R1108](results/R1108-the-original-angular-vector-is-nonzero-after-a-true-transported-isogeny-loop.md) 已把某个非零运输角实现为实际split同源环或两条惰同源边；PGL₂角轨张全augmentation。此结论不含入射方向的完整Artin平均，仍未给原Cartan在基域非零。

[R1109](results/R1109-a-fixed-tame-tower-has-new-original-ray-components-and-an-exact-zero-old-trace.md) 在固定r=11塔给全部深层真实本原角色，且canonical原类逐层norm相容、基域迹恒(1+r⁻¹)κ_ℓ。已付new characters的非零；原invariant仍恰旧门，不以无限变角色或塔层替代固定族。

[R1110](results/R1110-small-height-proves-horizontal-primitivity-of-the-original-scalar-line-units.md) 另给真实横向输入：每个大惰p的原完整scalar-line L_C及奇比V_C非p次幂，h≪logp，单ray轨长度≫p loglogp/log²p。此处p幂检测在整个I^ab，原常数已付；但完整Δ指定ψ及末端D_ℓ仍可能消失。继续把小高度约束带到这两项，不能将原值本原直接替代κ_ℓ本原。

[R1111](results/R1111-small-integral-selectors-preserve-the-prescribed-growing-tame-character.md) 进一步保原ω在指定H_m上的角色，无需另选有利Frobenius轨；同一V、ℓ对m≤logp/(8loglogp)全部有长非零ray。完整Δ的目标角色仍可能不出现：多个限制可由不同full角色供给，全Δ的selector高度界失效。

[R1112](results/R1112-large-inert-factors-give-primitive-original-degree-p-ray-units-at-infinitely-many-p.md) 已在无穷研究p真正去掉整个prime-to-p射线角色：双惰大因子半维筛给Hall u≪p^(1−ε)，原degree-p单位非幂，且多条全阶Δ角色带长ray。目标现在可在这同一真底层单位的指定ω列及末端D研究；不能把“全阶”替代“指定”，也不能把p^ε长度当p−1。

**当前要付：** 证明同一实际a_p在无穷研究p非零，或等价地原一射线非零阶的素支撑无界。继续实际单位、原角相关或固定全局解析方程的新算术输入；不把更高射线度、固定p辅助密度或形式adelic兼容当所需横向结论。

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

## 三、E389：全整点格之后的原通常源

此前本节所有原输入、公式和链接完整保存在 [E389 至 R1096 的记录](notes/2026-12-04-e59f2d70-open-E389-through-R1096.md)。固定 E=389a1、K=Q(√−7) 与原 bad ordinary p；正 Tate-Sha 方向 X₁,X₂、负点 Z、正点 P,Q 均保留。

[R1096](results/R1096-the-complete-prime-power-reverse-axis-and-all-intermediate-point-norms.md) 已对任意 n=p^m 和预定精度完成原反向纯轴全旧行，在原完整导子及所有低阶 faithful 成分中恢复真 norm-zero 点 z。M_U=M_K⊕V，V=Zp[G]/ZpN_G；每个中间域 whole WC 核恰为原 usual 平面相应子群，F⊂F′ 的点范数为 [F′:F]M_K⊕V^{Gal(U/F)}。原指定 z₀=x⁻¹N_tz′ 是全局 U/C₀ norm，其 norm-kernel Ш 类为零。导子可以依赖有限精度，不外推固定导子无限深。

[R1097](results/R1097-the-entire-usual-splitting-kernel-of-the-two-difference-morphism.md) 将同一原点放入实际两差分态射核 A，给整个通常分裂核 Z/n²、每个类 period=index 和完整中间限制；两个真正 A→E 推前给旧平面的互补基，共同核阶 n。A 随 n 改变，其大阶类不替代固定 E 的有限性。

原[全有限商阶](results/R1084-the-exact-finite-sha-order-on-the-original-two-block-plane.md)、[完整 CT 配对](results/R1084-the-common-ramified-base-pairing-and-both-smith-layers.md)、[各指定深度的严格 Selmer](results/R1084-strict-selmer-through-each-prescribed-integral-depth-on-the-original-plane.md)与[整个 usual 消子](results/R1084-the-mixed-usual-class-is-an-actual-point-and-annihilates-the-whole-usual-sha.md)仍有效。当前必须取得原 base-divisible Ш 的真实非零范数源，或与此精确消子不相容的新原通常类；不能以抽象整格、任意高阶辅助簇类或原纯点范数的满射代替。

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
