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

## 本卷新结论

已证明：原分子在固定X0(32)全Pic及真2旗交上，权Φp的degree2p−2且单p分母下最小；两次1/2逐标保留，原−959无角读数零、−7比较本原。 [完整证明](results/R1082-fixed-level-32-sharp-even-angular-weight.md)。

已证明：双旧norm连通交核B的真实投影格像为π I_C，除一π得整满射f及连通核B′；f全局点像π²Q_C，Q_C/π²Q_C处处usual，真注入有限Sha(B′)。 [完整证明](results/R1084-the-connected-mixed-norm-kernel-has-a-two-step-usual-class.md)。

已证明：同一四标签原源有2维neutral面与各向异性二次Q，全部neutral真faithful为(O/π²)²、WC核0、norm modp为Z，其余一阶；完整原Heegner Hessian在整个neutral面为同一λQ Z，含两缺标轴。 [完整证明](results/R1084-four-label-anisotropic-quadratic-symbol-and-original-heegner-hessian.md)。

已证明：三新真label的squarefree三阶可使Q∤T；原Z为每个cyclic及所有地方之norm，却非neutral plane全局norm，pZ真norm，故δZ为实际范数核usual Sha恰阶p类。 [完整证明](results/R1084-four-label-every-cyclic-norm-and-the-genuine-bicyclic-norm-obstruction.md)。

已证明：新neutral plane的完整cor Sel_p(E/N)=0，δZ不在p Sha(A_N/K)，每个cyclic基变cap；真faithful isogeny给Sha有限，故有负order-p dual与δZ的CT非零。 [完整证明](results/R1084-neutral-plane-norm-obstruction-is-primitive-in-ordinary-sha.md)。

已证明：旧T0†→T0的真kernel为原E[p]，目标所有global Kummer整零，三保护类真注入usual Sha(T0†)[p]；新中性连通norm两层生成元经真fiber product返回指定Z类。 [完整证明](results/R1084-the-neutral-norm-class-returns-to-the-old-double-norm-isogeny.md)。

已证明：同一原两轴T0的whole usual Sha[p∞]=k²，index-p格T0†为k⁴；全β-kernel恰原Xi₁/Xi₂/Z三维，像一维非零。旧各处真Kummer与φ=0逐项相同，非平坦系数全图保持。 [完整证明](results/R1084-the-whole-usual-sha-of-the-two-original-double-norm-lattices.md)。

已证明：原neutral图选ωQ=0、ωT=N_G后b=ωe1全旧mark严格零、supp singular恰对Z的diagonal；经B[p]→A∨[p]给真负usual η，I³η=0且CT(δZ,η)非零。 [完整证明](results/R1084-explicit-marked-dual-for-the-neutral-plane-norm-obstruction.md)。

已证明：同一完整W与res S固定后，(W+res S)∩Re₁=kN_Ge₁；显式norm tester的两一次及两二次差给四个独立全旧严格usual坐标，可在真split transvection素处逐一指定。 [完整证明](results/R1084-four-marked-differences-on-the-neutral-plane-norm-tester.md)。

已证明：正密度子射线上，原j端点两字符K₂的全水平tame估值经原S、偶反转和负共轭投影等于原−959完整属除子的p单位倍；全部p²/p³导子行在除p前整消，两导p修正保留。 [完整证明](results/R1082-two-character-tame-symbol-for-the-original-minus959-divisor.md)。

已证明：原三标签全faithful范数簇B₃及联通neutral核B₃′的整个通常Sha[p∞]分别为D₂²、D₂³，D₂=k[ε]/ε²；多出的一份D₂由实际neutral点连接群给出。 [完整证明](results/R1084-the-complete-usual-groups-of-the-three-active-labels-and-their-neutral-kernel.md)。

已证明：同一原四标签真图可使Q各向异性且T₁,T₂模Q·k[a,b]₁独立；五新标签的真实squarefree commutator使余式行列式ABCDE系数为d⁴单位，p≥53可保所有旧条件。 [完整证明](results/R1084-independent-cubic-entries-in-the-two-positive-slots-of-the-neutral-plane.md)。

已证明：两三次独立选择下，真双active范数簇B_N的整个通常Sha[p∞]=A⊕A∨≅k¹⁰，其中A=k[[x,y]]/(Q,(x,y)³)长5；补充H₂=A∨，不擅自识别物理点轨。 [完整证明](results/R1084-the-complete-usual-group-for-the-two-active-neutral-directions.md)。

已证明：原完整Heegner系数的双差在充分预留的有限深度给真Bst点z；其完整整轨Λz在真实M_Bst中余商k⁵，index p⁵。证明使用共同J+1→J真图，不把逐character单位当作Λ内单位。 [完整证明](results/R1084-exact-index-of-the-physical-heegner-orbit-in-the-two-direction-point-lattice.md)。

已证明：全原tame数的D范数/共轭比恰为±w_p^a w₂^((a+b)/9)，仅2/p支持；同一q保原affine及本原分母且令ell(w₂)=0,ell(w_p)=1，原完整加权除子读数=2d₀u_p·S e₊D*。 [完整证明](results/R1082-two-split-prime-units-and-one-residue-map-for-the-original-tame-symbols.md)。

已证明：ω₂Q=ω₂T₁=0、ω₂T₂=N_G给原E/N的全旧严格负usual类ξ；其在真实mixed dual中的WC像与η像独立非零，皆在pure度2socle，故ξ不在可除部。 [完整证明](results/R1084-specified-old-strict-ordinary-class-over-the-neutral-plane.md)。

已证明：同一完整物理z轨的三个顶配对乘子给res_N(X₁),res_N(X₂),res_N(Z)的实际双partial-norm-zero点；两正类同N cap而无cyclic cap，实际Y的两个部分范数均为Z，完整范数pZ。 [完整证明](results/R1084-both-protected-classes-in-the-complete-neutral-heegner-point-orbit.md)。

已证明：两active全usual群的严格有号Koszul分解给I² Sha(B_N)^+=0；原完整四block三矩经真正小lattice与Shapiro下降为该固定B_N的usual正类，二次差就是原res Xi。 [完整证明](results/R1084-both-protected-positive-classes-capitulate-in-the-bicyclic-neutral-field.md)。

已证明：真实M_B=I⁻¹z且I I⁻¹=I，M_B/Λz=A∨z；预定J≥4真图用|G|=p²平均保整同构。H¹(G,M_B)为正2负1，WC像恰原两Xi，负线由实际Y消；每mixed H的H¹=k²且N_H M_B=π³Q_C。 [完整证明](results/R1084-the-physical-two-direction-overorder-and-its-entire-cohomology-image.md)。

已证明：指定原E/N负strict ξ在Sha(N)/(pSha(N)+Σproper C res Sha(C))非零，且所有proper C的finite corestriction为0；每个C的整个p-primary像在同一mixed target都由真点消去。 [完整证明](results/R1084-specified-strict-class-survives-all-proper-cyclic-restrictions.md)。

已证明：两个原cyclic norm-Z见证(Ps,Pt)的真边际连接类阶p并推primitive δ_N Z；usual当且仅当每个旧mark的每个对轴split分支点余类可p除。若usual则与η_st配非零、与ξ_st配0；否则保指定非零local障碍。 [完整证明](results/R1084-two-cyclic-margin-witnesses-and-their-exact-local-and-cassels-tate-test.md)。

已证明：同一完整标与q上，真特征零Hecke主函数特化给两个proper H¹(μp)类，geometric值各为负原Kummer；与原norm数杯及trace恰ζ⊗Λ^(2d₀u_p)，完整q+1边/Hecke修正保留。 [完整证明](results/R1082-proper-finite-curve-triple-cup-from-the-original-hecke-functions.md)。

已证明：在同一惰q添一真边，上symbol两个DR分量分别是原下层两字符及全角色共轭的q·ψ(C)倍；全部q+1准典分支给c_q(1+T_q/(q+1))原M，p进整lift的specialization为c_q M_bar。 [完整证明](results/R1082-auxiliary-inert-edge-two-component-symbols-and-divided-hecke-norm.md)。

已证明：同一split r可逐标读取全部未norm上层tame数的q估值到p^(j+1)，并保原两参考点本原Weil读数；split Hecke真函数需取special-fiber p^s根，全q+1分支的p^j成本精确付清，输出仍原H′。 [完整证明](results/R1082-second-split-prime-unnormed-inert-edge-boundary-at-extra-digit.md)。

已证明：原E/N有两个负usual阶p类ξ,θ配对1/p，均有全旧mark严格零的真实Sel_p lift且都来自Bst；其辛平面注入Sha(N)/(pSha+Σproper res)，θ全proper WC cor=0，ξ有限lift cor亦0。 [完整证明](results/R1084-strict-negative-symplectic-plane-of-ordinary-elliptic-classes-new-at-the-neutral-plane.md)。

已证明：冻结原Rb₂且保X₂/Z单位的真split r，完整单圈B_r的ω₂ moment恰u b₂、u为even R单位；完整第二圈全p² local互反经极化给Rω₂ B_r⊂Rb₂，非零旧norm钉住u(0)。 [完整证明](results/R1084-complete-split-heegner-derivative-detects-the-neutral-plane-new-elliptic-class.md)。

已证明：一批三真split circles的2单/3双/1三导数给mixed relaxed全六基；ξ由首圈ω₂ moment，θ由同六原导数的xy倍组合给出，保真实old strict、全部usual与互配1/p。 [完整证明](results/R1084-one-batch-of-three-complete-split-circles-supplies-the-strict-symplectic-plane.md)。

已证明：整个M_N的真两边际T⊂F满足pF⊂T，kernel Sha(B)→Sha(N)=F_loc/T，usual精确为所有原split branch点p除；不变边际usual像0。全norm参数d_N∈[0,2]使每mixed C的真whole cap维数h_C=1−d_N+r_C、1+d_N≤r_C≤3。 [完整证明](results/R1084-the-two-partial-norms-on-the-entire-neutral-field-point-lattice.md)。

已证明：同一四标签加强选择同时使Ps/Pt通过全部对面旧标每个split branch的p除测试；Q各向异性与两三次独立同构造保留，δ(Ps,Pt)是真ordinary阶p类，推到δ_NZ且保两实际CT值。 [完整证明](results/R1084-two-cyclic-norm-witnesses-simultaneously-in-every-marked-local-point-norm.md)。

已证明：每个mixed C的两真负strict类都同像i_*S₂，预推到B的映射各是S₂同构；两pure原full WC前像也存在。若j_N是S₂核维，则d_N+j_N≤2且1+d_N+j_N≤r_C≤3。 [完整证明](results/R1084-the-common-image-of-the-negative-strict-pairs-from-all-mixed-neutral-subfields.md)。

已证明：同一同步local选择下，F_loc/T=D₀=k[x,y]/(xy,Q)δ、F/T=D₀⊕k²_+；全norm=p²W+pZ，d_N=j_N=0。每mixed H的整个WC核恰两Xi，whole norm slice=πQ_C；全G的整个WC核亦恰两Xi。 [完整证明](results/R1084-complete-neutral-point-margins-under-the-two-opposite-block-local-tests.md)。

已证明：全M_N在所有cyclic上限制零的H²恰负k²，由实际ordinary共同负像i_*S₂的两个transgression生成；原点分除的双线性χ⊗Xi映射同k₂乘法，无非零decomposable核。 [完整证明](results/R1084-the-essential-second-cohomology-of-the-full-neutral-point-lattice.md)。

已证明：任意选素前固定b，两pure faithful轴的同一完整图核都等于真A_C∨ Sel_{p^b}，长度be+4；深Ps regular和两个旧三链冻结覆盖全部点及π²余类，pure t深tester条付全部旧local。 [完整证明](results/R1084-both-inactive-axis-specializations-equal-the-true-ordinary-faithful-selmer-groups.md)。

已证明：原完整负Heegner coefficient先不乘xy即在预定深度是真点w；扣实际uY_Z得到norm零w₀，保xyw₀生成T₀z。真K₀=Rw₀+M、交额外仅p/(xy)一条，K₀/Rw₀=k⁴；再用Y_Z的index p给整个M_N。 [完整证明](results/R1084-the-full-integrated-neutral-coefficient-and-the-entire-norm-zero-point-lattice.md)。

已证明：原q上未norm各tame值的Fr_q²读取是同一affine斜率；起端全部消，终端给完整Σkσ^k原Heegner导数。输出1+c保原输入负属，全部constant、p′分支和起点变化已在真J中付清。 [完整证明](results/R1082-angular-inert-edge-tame-residues-and-actual-conductor-q-kolyvagin-derivative.md)。

已证明：实际N旧箭把原角向读数送固定X₀(32)/χ137的一次Heegner c_q；若此指定类非零，则两额外惰测试和完整局部比较给dim Sel_p(E137/Q)≤2、整个usual Sha[p∞]=0。此类无穷p非零仍未证。 [完整证明](results/R1082-fixed-elliptic-quotient-angular-derivative-and-usual-selmer-bound.md)。

已证明：固定q的原全属α_q∈kerN/(σ−1)kerN独立于所有child起点；同一W_q modp非零等价α_q的p部满v_p(q+1)，supersingular及ordinary研究p均给usual Sha[p∞]=0。有限成功p会迫正密度q的真4Y=(σ−1)Z、NZ0与reflection式。 [完整证明](results/R1082-one-integral-order-for-all-primes-of-the-original-elliptic-derivative.md)。

已证明：若p^j∥q+1且b=v_p ordα_q>0，固定E137有rank2且p^(j−b)Sha[p∞]=0。全精度原Hall圈与两tester保b′≥b和d=j−b+1；只需整阶有任一p因子。有限成功p将迫整条Dirichlet射线4Y=δZ，无需平方自由。 [完整证明](results/R1082-partial-integral-order-bounds-the-usual-sha-exponent.md)。

已证明：同一B=0选择，原mixed三slot图中g₃恒等0的真usual子空间长2e+5、真point交长2e−5，故满射整个k¹⁰ Sha(B)。真实xy inclusion令全部旧branch strict；全group上任意Sha并未都称B像。 [完整证明](results/R1084-the-whole-ordinary-sha-group-on-the-two-direction-norm-variety-has-representatives-in-just-the-two-positive-horizontal-slots.md)。

已证明：任意前置有限j，同一完整R_j三slot核逐branch等于old-strict usual Sel_{p^j}且不损位。两pure全圈核阶p^{j(p+2)+2}由真strict点和原Xi/b_i填满；残WC正6负4，负部恰mixed像。 [完整证明](results/R1084-the-entire-marked-residual-kernel-on-the-neutral-field-is-strict-ordinary.md)。

已证明：真实full node functionals给两正strict类，其两partial cores为(+X,−X)；加真Div同向两类与mixed正两类恰六维。它们在B∨的真实像独立并辛对偶于mixed正像，四维有限非退商与两维Div radical均确定。 [完整证明](results/R1084-two-strict-positive-classes-with-opposite-traces-on-the-two-cyclic-axes.md)。

已证明：同一预定深度的全old-strict负usual群为k²⊕(Z/p²)²，I⁴杀之。两个p²真根的p倍就是所有proper共同负平面；每cyclic H满足N_HΓ=pΓ。所有结论在原E/N，主bad尚未排除。 [完整证明](results/R1084-the-complete-strict-negative-ordinary-group-on-the-neutral-plane.md)。

已证明：同一真实Γ_x/Γ_y的CT阶恰p²；全strict负群在整个usual负Sha中为非退直和因子。proper共同负两线的每个非零类在整个usual Sha(N)都不能p²可除。 [完整证明](results/R1084-a-primitive-order-p-squared-elliptic-cassels-tate-plane-from-the-two-strict-roots.md)。

已证明：同一完整split圈原Heegner源多读一位，逐branch除实际p横截行后的全读数由真CT强迫非零；carry降次至I^(p−4)，Rb+I^(p−4)Rz含res X2或res Z，尚不判哪一个。 [完整证明](results/R1084-nonzero-divided-complete-split-fiber-reading-of-the-original-heegner-point.md)。

已证明：真θ可选old-strict有限z第三横槽字面零，Rz=k[[x,y]]/(H,I^(p−1))长2p−3；最高I^(p−2)Rz恰res〈X1,X2〉，不含res Z，I³以后全真point。 [完整证明](results/R1084-a-strict-symplectic-companion-with-exactly-two-horizontal-slots-and-its-entire-long-heegner-label-orbit.md)。

已证明：同N六维正strict群的所有proper cyclic traces恰X(c0+τχc1)，τχ遍历k2 norm-one；全共同核为真mixed正两线，其每一真有限代表可取全部coefficient projections字面零。 [完整证明](results/R1084-the-simultaneous-traces-of-all-positive-strict-classes-to-the-proper-neutral-fields.md)。

已证明：在同一原N的usual WC中，规范真weight-four根满足xΓ(v)−yΓ(λv)=res Xi(v)^(2)；全正strict六维由负深1/2的odd differences生成。未给负P_N任何第二除法。 [完整证明](results/R1084-exact-odd-differences-of-the-elliptic-roots-give-the-protected-divisible-classes.md)。

已证明：一次真实第五块选择保原三完整横轨及四support局部脸，使三元Q/T1/T2为(2,3,3)regular；每实际cyclic conductor深仅2或3、whole faithful Sha被p杀。 [完整证明](results/R1084-three-neutral-directions-with-a-regular-quadratic-and-two-regular-cubics.md)。

已证明：三元W真free rank18且m⁶=0；全marked整coker tors=k³⁴，actual cor/res在共同Koszul框为(a,b,pc)/(pa,pb,c)。whole usual负Sha(M)另有p⁴界，两群未混。 [完整证明](results/R1084-integral-transverse-torsion-for-the-three-neutral-directions-and-change-of-plane.md)。

已证明：真实B′=Res_Cu B新标strict usual群k³⁶，旧B全部restriction核和该strict norm像同为A e0长5；P_N两线同时cap且p阶norm，res Γx/Γy为真p阶辛平面。 [完整证明](results/R1084-true-five-dimensional-norm-and-capitulation-on-the-two-direction-abelian-variety.md)。

已证明：真五标M有negative strict σ∈Sha[p]，corσ=µ_N；qσ覆盖P_N两线，xσ/yσ给正mixed范数。res每非零Γ根及ν均非p可除。 [完整证明](results/R1084-a-strict-order-p-norm-from-the-third-neutral-direction-to-the-original-elliptic-roots.md)。

已证明：同M的旧负strict全restriction核及whole ordinary norm交都恰L=kµ⊕pΓ(维3)，已由p阶strict源实现；whole正ordinary norm交=J⊕D。M有真六维p辛直因子，但ν/真正p²根绝非任何usual norm。 [完整证明](results/R1084-the-exact-three-dimensional-strict-norm-and-a-six-dimensional-elliptic-pairing.md)。

已证明：原−959全属迹由一个固定tame模曲线到X0(32)的真map读出；满q标完整Σkσ^k的微分在每个physical p位/每个component皆有unit尖点系数。指定最大CM值仍待证不p除。 [完整证明](results/R1082-e137-integral-genus-map-and-the-primitive-differential-of-its-all-line-derivative.md)。

已证明：每大p有≫2^(p/2)真不同最大CM域保137属标，2类恰p；任意p-primary classgroup的双B迹恢复原完整Hilbert导数，任一非零即fixed E137 usual Sha[p∞]=0。仍欠指定属Hall非零。 [完整证明](results/R1082-e137-moving-maximal-cm-horizontal-two-cycle-and-hilbert-derivative.md)。
