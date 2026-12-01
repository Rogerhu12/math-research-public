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

## 本卷新结论

当前指定非零仍欠：原E137完整Wγ/同源GKS specialization，或Gaussian cyclo整商Jq的首角及原K型比较。两真实辅助Katz在所有a≥1皆X·unit，whole Gaussian域三条usual Sha及relative核已付；辅助消失不计固定rank2完成。E219/K−23新增固定rank≥2点证与E73真三class参考，3下降原差仍欠。


已证明：同q两Gaussian辅助真usual Sel(A)=Sel(A′)=0使locétale:H¹global(T)→H¹local(T)整同构，唯一q贡献H²global=O/π。JLK已发表等变整主猜想的原Robert determinant，保全tame p群并derived specialization，给真实cη恰πH¹；AH同格Coleman得每η critical值恰一π。故所有a≥1（包括p∥q+1）两完整阵列皆X·unit，与同q cyclo整商兼容，无原点log深度限制。 [完整证明](results/R1082-exact-gaussian-katz-valuation-at-every-positive-tame-depth.md)。

已证明：原E219参数化经虚Gauss扭同构精确为E73两真3下降之差，完整h=3父类及全部q Hall均保。原32旗给γ(n)=−1，Fricke及digit双负迫cV+=V−、cW=W；全四3邻迹a3=0给V++V−=−2W，原有号目标4εχ(q)(V+−V−)。故target零可与参考unit相容。base两3-sheet在固定消挠后均=−Y0真实非挠点；移动差仍待。 [完整证明](results/R1082-the-two-signed-descending-three-isogenies-for-the-twist-from-E73-to-E219.md)。

已证明：K−23显式α=23+2√−23的quadratic ξ真导为一3位及ram23，ξξc=γ3；D4 signed-permutation同时AI_K ξ=AI_I′ ϑ，I′=−3、ϑ精确cond23的C8中quartic角色，level3·23²。取χ1=ξcΛη、χ2=ξ固定，在每moving角保同低theta，原二阶正WγW′。ε=(25+3√69)/2与原p/2/73 radicals及两真实Kummer类joint独立，sameq可兼ε digit及参考W′本原；尚无ε到原下降差的几何等式。 [完整证明](results/R1082-the-discriminant-minus23-quadratic-character-and-the-class-number-one-quartic-theta-form-at-23.md)。

已证明：K−23的X0(32)最大CM三点有两非挠cubic分量：CM torsion的S3交仅quadratic，(r−1)x若tors则落K[3]而3处无tors。真实A=E1⊗Aug(C3)、J=r−r⁻¹给正点JY；native FS为F_E⊗1，实际配对矩阵[[0,2],[6,0]]在Jα线上恰零、独立类可检测，故正usual Selp=FpJα。p≡7 mod8、2 mod3、splitK时同q两完整cubic一阶log/p皆unit，可兼ε/p/2/73 digits。固定C0=ξν73λ的旋转比Γλ⁻¹阶6，原Γ与unit λ两toric因子保全；仍未给原Γ矩非零。 [完整证明](results/R1082-a-primitive-cubic-hilbert-class-reference-for-the-discriminant-minus23-system.md)。

已证明：固定F:y²=x³+35x导子39200；2-isog降给rank1/Sha2零，精确odd-sign AFE主项>2.8、其余<2.75，故L′F(1)>0且全Sha有限。same ordinary p加χ5=+，同q联合P7/P959/P5/P685真finite本原；四个moving relative核usual Sel零，BT2025 Th3.1给各中心非零。固定f=θψuw，g=θuvη，h=θwvcη⁻¹的四积为137/7η²/5η⁻²/4795；h′=θwvη⁻¹改为1/959η²/685η⁻²/35。后者全非零但属另一137标，原GKS非零仍待。 [完整证明](results/R1082-a-fixed-rational-quartic-twist-of-analytic-rank-one-and-its-two-gaussian-triples-at-137.md)。

已证明：K−23的两真3下降点Q=P−jP有非挠cubic分量。模3 X0(32)的8cusps C=(1+i)^3核、8SS=X[4]∖C，(f/A)^2拉回X/C上degree2函数；三父在F27给其值平方非F3。Serre–Tate参数ζ3±的真实切差为±2f/A，故rQ≠Q；CM torsion交C3固定及e3=2不能含height2 formal3tors排挠。E3⊗AugC3与E1 cubic、E73三对真实classes可同q本原，冗余3/73 Euler全保。C0系数Frob仅共轭第二因子后给(γ3λ,γ73)两参考，完整二阶unit；未等同原(Γ,λ)二阶。 [完整证明](results/R1082-the-two-descending-lifts-at-three-give-a-second-nonzero-cubic-heegner-component.md)。

已证明：原ψ137/ψ959的真实odd/even AFE用完整Gaussian格线平均；任意H=Q^(1/3−ε)小index同时删O(Q^(1−c))异常，α^h−barα^h的短方向总权H²Y，长方向H/Y及off-row H/√Q皆衰减。精确Möbius本原筛保全部Hall，给q3mod8最大odd阶每角L′137≠0且L959≠0；p>Q^(2/3+δ)时同给全order-p角。完整137的136邻居Gauss test、原双32、q Cartan及7ram torus均非零，GZ作用于同一真实genus divisor，全Galois角点非挠。仅特征0非零，未付研究p归一log的ϖ-index或随p Kummer交集。 [完整证明](results/R1082-the-original-137-genus-cartan-heegner-point-at-large-gaussian-orders.md)。

已证明：对每固定M，用固定残类−1的mean Brun–Titchmarsh于Mℓ、BV小模与KPS积分∫_.5^.6759 C<.49999，严格得≫_M x/logx个q≡−1(M)有p=P⁺(q+1)>x^.67。M28迫q惰I/K；删原AFE O(x^(1−c))异常后，真全Hall纯p商每η均ord Lψ137η=1、Lψ959η(1)≠0，原136/双32 Cartan genus点非挠，p∥q+1且无界。筛未给χ137(q)负、研究p普通或moving Kummer处方，ϖ-index/原首矩仍欠。 [完整证明](results/R1082-infinitely-many-prime-order-angles-of-the-original-137-genus-heegner-point.md)。

已证明：固定F35共轭h′的四普通branch真GKS分别落ψ1/ψ959η²/ψ685η⁻²/ψ35，三个非选usual分量全零，故四类独立。逐Katz临界ν⁻¹插值含两相等非零p Euler，W1=W2=0；2处g principal cond2、f/h′ supercuspidal，显式diag(2^(2−n),1)新section支集K0(2^n)直接unfold非零，补足Hsieh打印cond≤1缺口。Castella5.1.1在(1,1)真exp*给实际类非晶；原h的所有该局部读数仍零，未推原strict κ非零。 [完整证明](results/R1082-four-noncrystalline-diagonal-classes-in-the-conjugate-137-tensor.md)。

已证明：原E137/K−7导q的完整136属/32/Hall迹S，对正比例q及p>x^.67真非挠，并在整MW格模p有≥(p+1)/2长轨道。固定CM Cayley系数高度O(n log n)，Pila五对独立与r=11去r ST有界测度给c10s最终非零；q处原isogeny分支与一层quasi-canonical uniformizer保全角，删除o(x/log x)分母后直接证原点非挠。真正Gauss算子A#A=p及Baker–Silverman固定E/K^ab高度下界，给S∉X^((p−1)/2)M_p；仍不推出r=0/原首矩。 [完整证明](results/R1082-a-long-residual-orbit-for-the-complete-hall-trace-on-the-original-elliptic-curve.md)。

已证明：原全136/32/Hall迹S的r=vX(S)<(p−1)/2，首个非零真二项导数恰D_(r+1)S，唯一下降为H¹(K,E137[p])非零类y。对同一正比例q/p删O(x^.99)固定点坏约化后，P137与E959负点在q读满有限二维面。逐处unram norm/Kummer证明y在q外usual；q处D1T实际cocycle读−T且纯transverse。全局PT迫loc_q y=0，负usual仅已知rank1线又排r奇，故r偶、首非零阶奇，y为正usual且strict q。r=0及Sha像仍未付。 [完整证明](results/R1082-the-first-surviving-original-hall-binomial-is-positive-usual-and-strict-at-q.md)。

已证明：存在δ>0及无穷不同p，每个p有至少p^δ个不同q的原全136/32/Hall迹，残轨各长≥(p+1)/2。Pollack统一二余类Brun界剔h≤x^ε成本O(εx/log x)，从正比例large-p族保留足多长h并鸽巢；没有使用随p增长的Chebotarev。各真p次环类域由唯一q惯性线性无关，合成域无E[p]。不同轨道间关系只能落在各一维socle，精确维数=Σ(ℓ_i−1)+dim span(y_i)，没有把这些通常基域类的独立性当作已证。 [完整证明](results/R1082-many-complete-original-heegner-circles-at-one-study-prime.md)。

已证明：固定一次q0/η0后三重积低两腿取权2，研究p沿固定正密Cheb射线变化。实际τ=Teich(ψ/ψc)阶p−1，原cc=A1=barψ χ137 τ解析rank1，B1=barψ χ959 τ及C1=(ψ³/N)χ4795 τ⁻¹中心非零，除幂次稀疏p例外。完整split Gaussian格AFE同时筛全部j≡1 mod4本原角，三sign−/+/+、2处µ4、两p轴与重量4权函数均保。原32、水平p²、137完整136真test给GZ原Heegner点非挠；Galois+Kolyvagin–Logachev得移动新商在Hecke域rank1和Q/I整个Sha有限。研究p处整除深度仍未知，不能算固定E137主目标。 [完整证明](results/R1082-a-split-study-prime-produces-a-rank-one-heegner-component-of-the-original-137-branch-at-weight-two.md)。

已证明：在189同一固定tame q0/η0与split研究p族，原h标的真实GKS在(2,2,2)的137分量BK log非零。实际W1=p、W2=0及Tν=ν⁻¹给cc=A1、11=C1；三临界Katz因子由189/固定aux非零。cc超出经典区间，先以Fuchs–Pham真Hecke特征微分log非零、通常rank1两局部读数及PT证reversed Selmer零，再在初始ψ137反圆MC以W−p控制得第四Katz非零。真实互反律5.1.1给actual diagonal非零，与Heegner类在一维通常空间成比例；比例整估价和(2,1,1)原strict类仍未付。 [完整证明](results/R1082-the-original-diagonal-class-at-weights-two-two-two-has-nonzero-logarithm-on-the-137-component.md)。

已证明：189的真实rank1新商B_p在指定p嵌入的饱和整模模p恰E137[p]。所有局部条件在p外完全相同；p处两个rank1 potentially crystalline Hodge条件经H0/H2控制真实传播为互补Kummer坐标。PT的二维对称split平面给dim Sel_𝔓(B_p)=d+1−2e、dim Sha(B_p)[𝔓]=d−2e，d为原通常Sel_p维数、e为其p局部像维数。该有限Sha分量亦等同固定E137在真Pic(O_2p)全p−1域的指定τ等型分量。其消失足够令原whole Sha[p∞]=0；原nonfinite则无条件p-parity迫左边≥2，尚未证该消失。 [完整证明](results/R1082-the-residual-sha-of-the-rank-one-split-prime-component-measures-the-original-usual-selmer-group-exactly.md)。

已证明：K−23/I/√69的八次CM Katz测度，在p≡5 mod12、K split非主的ordinary射线上保同q全类标、双32与平凡角。HO逐嵌入同周期和Artin公式给K_L,ω=(cL/cM²)K_M,ωK_M,ωγ3，常数为单位指数比/3；BDP全class及HT校准得K_M,ω=Uω Aω²+tωN、Uω整单位。三真实参考同q首矩unit，故λ行四阶unit，γ73行四阶=unit·原E219首矩平方，不能互换两行。核hK3、Serre tensor index23和每处Euler。Monsky矩阵手算另得E219 exact rank2及整个2-primary Sha零；无穷p原矩仍未付。 [完整证明](results/R1082-two-complete-angular-moments-after-base-change-to-the-real-quadratic-field-of-discriminant-69.md)。

已证明：E219/K−23的正密ordinary p≡1 mod12射线删O(√X logX)异常，逐深m取q全split KI、class Frob r、Gaussian根ζ(1+m),ζ⁻¹(1+m)，故p^a∥q−1。原Γ两q处整个H1零；保全marked横边的aug=(a_q−2)κ_S，先三aux再J除法及p normal basis证明原usual坏⇒原一阶矩零。三次参考在两q处真FS为(a_q−R−qR⁻¹)Y/m=−R⁻¹det(F_E−R)Y/m，两个轴均单位；joint affine PT迫λ或λ⁻¹至少一个首矩unit。p处log/p及d([p])=1均整兼容。满足ACR辅助素集，未把其HZ类或rank定理移给原Γ。 [完整证明](results/R1082-a-split-auxiliary-prime-with-different-euler-factors-for-the-target-and-its-cubic-reference.md)。

已证明：原split研究p的秩一137分量已在固定E1/I全136属、真dyadic test及完整p−1非水平点上实现；Waldspurger给完整ST微分a0=0，Cartier给a_(p−1)∈p，真Teich Gauss除法给Y∈p及Y/p的有限第二位式（必须先取a_(p−1)/p）。第二位无穷p非零和GKS整生成元比较未证。 [完整证明](results/R1082-the-complete-split-prime-heegner-logarithm-on-the-fixed-gaussian-curve-through-two-integral-digits.md)。

已证明：原K−7、p次Lq真范数核A上的完整Hall导数族直接落在A，增广格zR与余商经z整同构、z/p逆different给Howard对称扭曲自对偶及全部usual Kummer；真FS两端为−((ℓ+1)/p^d)B及其可逆行Frob像，原stub归纳给A(K)^∧p为O秩一、整个通常Sha(A/K)[p∞]=J⊕J且length_O J≤r<(p−1)/2。故p杀此全辅助Sha，原Sha(E/L)满足X^(r+1)Θ=0、NΘ=pΘ；r=0的无穷p未付。 [完整证明](results/R1082-the-complete-original-hall-orbit-bounds-the-full-usual-group-of-the-prime-degree-norm-kernel.md)。

已证明：原E137混合范数标签在p处的真实Kummer过滤已逐式下降：未分歧共同域F′无V不变量，formal log给pO_F′⊗I，整正规基使z²M诱导并使不变量与商交换；res H_Kum(A_i[z²])=(H_Kum(V)⊗Λ_i)^D，D用每个真实slope。因此同剩余类两lift的线性插值若为第三标签cocycle，即仍usual。z/p给整Cartier配对，二阶迹泛函−Tr(w/(pz))在socle非零；实际有限usual Sha上的CT′对称而c反号，正socle在zS内。 [完整证明](results/R1082-integral-study-prime-local-descent-and-signed-duality-on-the-faithful-norm-label.md)。

已证明：给定原q圈与首存usual类，可同一次真Kummer/Chebotarev选择无穷t，使full qt点在p−1混合p次域中至少e−r条非挠。实际t归约长e−r，支撑消去多项式逐项为真群环算子。若各完整B_c均可除X^(r+1)，用p−N_v=U_v(v−1)^e在真整点格证明无1/p投影的恒等式，所得各根在t归约是次数≤r、常数非零的全多项式；q端最高系数由负固定点PT读取。原预指定方向与r=0仍未付。 [完整证明](results/R1082-most-mixed-cyclic-fields-over-one-study-prime-have-a-nonzero-original-heegner-point.md)。
