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

## 本卷新结论

已证明：每大p的指数多最大CM包中，完整原137属一次迹同零等价真实F属于Σim(Lℓ−2γℓ)；用整个有限étale类代数、两32旗及全局唯一常数的η_d，无逐Frob轨重设原点。任一包违反包含式即原E137整个usual Sha[p∞]=0；无限失败仍待。 [完整证明](results/R1082-the-complete-signed-hilbert-class-moments-as-a-spherical-hecke-image-test.md)。

已证明：cofinite坏假设下，同一S-primary父提升同时用于每p|m，实际W₂=D_C²Y_q可除m²；唯一T_q=σW₂/m²满足NT=0、cT=−T及(σ+σ⁻¹−2)T=16Y。两圈真修正与J_q=D_q²/p^j整系数付二阶下降，未宣任意阶迭代。 [完整证明](results/R1082-e137-one-integral-laplacian-for-the-whole-minus-959-auxiliary-ray.md)。

已证明：第三真d-Kummer类在q的奇异值是−M₂的归约，保该类可非零；与固定P/Q全局互反给ord(T̄)_odd·|〈P̄,Q̄〉|_odd | (q+1)/4。双独立点的高度计数使相对密度一q有ord(T̄)≪√q logq；没有给该指定点阶的下界。 [完整证明](results/R1082-e137-third-tame-inertia-and-the-order-of-the-second-division-point.md)。

已证明：实际137分点nilpotent Weil符号恢复原属标；整Frob同源类含全部奇导子及两32旗，其完整一次迹等于最大order原迹乘显式Hecke因子。每p、n=p^k有≫p^(n/2)不同F=1包，因子严格1且[p]阶恰n；原完整非零仍待。 [完整证明](results/R1082-full-frobenius-isogeny-class-and-the-original-137-genus-derivative.md)。

已证明：每p及k有≫p^(p^k/2)原137属最大CM域，χlog(a)=L(α)/m modZp是真完整类群特征，χlog(pβ)=2L₀(2B)/p^k阶恰p^k。ring-class整扩张给反圆分塔前e≥k层处处未分歧及指定非零d_K；未给椭圆首迹非零。 [完整证明](results/R1082-a-canonical-arbitrarily-deep-unramified-anticyclotomic-label-on-the-moving-frobenius-packets.md)。

已证明：真unramified algebraic Λ_w与单一level32 Gaussian新形式f₂w给完整toric period P_w∈pO，P_w/p modp=Σγ d_K U_+；原双旗donor为4b倍。全部class、Hasse-one transported frame与主ideal尺度相消均保留；估值一仍待。 [完整证明](results/R1082-one-classical-gaussian-eigenform-reads-the-complete-logarithmic-hilbert-derivative-mod-p-squared.md)。

已证明：固定−959与X0(32)，只改2处导子/实际循环32旗、取γ或γχ−4：深a≥3全fiber整消；a≤2全部16旗由真实Q(i)自同构还原，生存Hall读数只差Gaussian单位和augmentation1的整群环单位。没有新独立原q源。 [完整证明](results/R1082-the-split-dyadic-conductor-and-both-gaussian-quadratic-twists.md)。

已证明：固定p只用weight p²−1、level32的一张真新形式，全部e和移动K共用；Eisenstein v=(1+p)^(1/p^e)的所有p^e embeddings给完整未分歧twist periods，N(T)/p modp=−w M_K。故原首迹非零恰当整norm估值1，bad迫p²；此估值未证。 [完整证明](results/R1082-a-fixed-weight-gaussian-toric-norm-for-every-unramified-depth.md)。

已证明：固定−959全有界Hall经四条真7/137退化映射与Pila–Tsimerman证明每非平凡奇圈(g−1)Y_q非挠；Baker–Silverman给原Lap整点平均高度≫最大prime-power³。全球高度不冒充q处阶下界。 [完整证明](results/R1082-the-full-bounded-hall-packet-and-the-heights-of-its-integral-laplacian-points.md)。

已证明：完整模多项式轨道Mahler平均给hhat(Y_q)≪logq，故p≫√logq时每(g−1)Y_q在X(Dab)非p倍；固定r的真圈平移在p≫(logq)^(r/2)时独立，Linnik给无穷实际p。其它p′Hall与顶层导数仍须另证。 [完整证明](results/R1082-the-original-genus-packet-modulo-moving-study-primes.md)。

已证明：正密p、充分大偶k下，B7纯四元conjugation及四元格coset theta供≫p^((1/2−ε)p^k)不同最大CM域；唯一Gaussian惰判别素7，保137一次、两32旗、[p]与规范log精确p^k阶。原完整toric norm估价1仍待。 [完整证明](results/R1082-deep-maximal-hilbert-packets-with-one-gaussian-inert-discriminant-prime.md)。

已证明：固定尖点F=θ16·g°959的真首迹A(1103)=2，经Bogomolov共同标量、Deligne短值与有限校正多项式筛，正密p的p^(p^k)壳有完整E959参考属点全Hilbert母非p除。去squarefactor保K/β；原p类精确阶、log首位和137首迹未由此推出。 [完整证明](results/R1082-a-nondivisible-full-rank-one-genus-point-on-deep-frobenius-norm-shells.md)。

已证明：D=−959s允许额外Gaussian惰素；四阶Artin ξ修中央字符后，两全primitive RankinL互换，双Waldspurger比逐处消全部变Euler及global adjoint。原两full periods的平方比等同一τ在1/j7的对偶乘积比，指定p位保留；两个值不被局地unit或global normalizer自动等同。 [完整证明](results/R1082-two-full-hilbert-genera-on-the-same-definite-gaussian-test.md)。

已证明：固定K=−959用真Kummer/Chebotarev给任意m=p^a环类商，p处Frob生成而aℓ为单位及ℓ处H¹=0。普通三辅助类加一次J-cohomology除法保两p处全usual；原一次moment任意非零即Sha[p∞]有限。参考moment阶≥p^(a−s_p)，未传原属。 [完整证明](results/R1082-a-regular-inert-ring-prime-with-prescribed-study-prime-frobenius.md)。

已证明：固定K的正常基与Newton多边形使参考full Fourier最多s_p个坏层，其余层本原值估价≤s_p；同weight κ_N真实Gaussian form逐点经Coleman因子p+z^-2读两属。全部非平凡周期无1/m返原moment，保原ℓ+1质量与两flag。 [完整证明](results/R1082-full-primitive-fourier-periods-and-the-original-regular-ring-moment.md)。

已证明：固定weight2 F在辅助ℓ≡−1 modp的primitive norm系数严格化为完整Frob幂迹；Serre统一homothety与真实Kummer/Chebotarev共同给正密p及任意深ℓ同余，D_{p^k}≡A(ℓ)非零。所得E959全HK参考非p倍；此ℓ在移动K分裂，不冒regular惰标或原属非零。 [完整证明](results/R1082-full-rank-one-genus-references-on-powers-of-a-prescribed-auxiliary-hecke-prime.md)。

已证明：B=∏坏层Φ_{p^i}只去≤s_p层，(BP)^2 mod(Z^m−1)的二阶binomial读数为p^{2e}W_γ²。真实全primitive Fourier核接同一τ的1/j7对偶乘积比及reference平方，无独立±选择、无净1/m；至多2s_p固定损失。该完整迹非零仍待。 [完整证明](results/R1082-a-quadratic-reconstruction-of-the-original-moment-from-the-two-local-tests-at7.md)。

已证明：bad下原regular层y_t对每普通t均零，J²首负类由其正child和正tester互反杀掉；原A落J³，全部0/1/2 binomial矩在E(L)被d除。精确wrap给Norm零真点B、X²B=P；无三普通类零或盲迭代假设。 [完整证明](results/R1082-the-complete-second-binomial-moment-on-the-regular-inert-ring-class-ray.md)。

已证明：每预定d=p^a可同时固定p-Frob生成、精确ℓ+1深度和旧局地χ，借全mixed Heisenberg中心指定使整个正Sel_d usual一阶提升。闭cochain含k_v∪Z−χ∪w；全unequal lengths、SS有限平坦与joint abelian radical成本均保，ℓ随a选。 [完整证明](results/R1082-a-regular-ring-prime-with-the-full-first-order-usual-selmer-lifting-property.md)。

已证明：特殊regularℓ上用整个正usual一阶lift减真实z_t，保t处原FS奇异值与全部usual条件；负Z互反使第三首类0，A落J⁴。实际D₃ wrap给Norm零C、X³C=P。每a独立选ℓ，不把有限深度推广固定ℓ无限迭代。 [完整证明](results/R1082-a-cubic-integral-difference-on-the-original-complete-genus-packet-at-the-prescribed-regular-primes.md)。

已证明：真Whittaker矩阵由完整字符表给群环常一阶；全乘法律defect=((ℓ+1)/m)N_C，故mod(p^a,I^(p−1))为真表示，深2a给全圈。整split toric线为两水平边差；固定B7交叉嵌入ρ可处方primitive角，但增广一输入与双差I²代价明分，未宣原global非零。 [完整证明](results/R1082-the-complete-local-circle-and-oriented-gaussian-edges-at-a-regular-prime.md)。

已证明：逐CM标签Coleman给完整群环一阶(Aγ⁺A1⁺)'=unit·aℓℒ(Y′0)Wγ，仅损固定s_p；reference可改Z^h。实际quarticν将两属乘积作同π的CFJ未平方mixed period，保两torus质量/dual相位/YZZ全域尺度；原unit-det Schwartz非整shell首权恰d(A/Ā)，不宣全局非零。 [完整证明](results/R1082-a-linear-first-ring-class-moment-from-one-mixed-gaussian-period.md)。

已证明：ρ在同K之5素的两I分支赋值±1，区别任意K-radicands，故同ℓ可保研究p生成、指定endpoint primitive及整个正usual一阶lift。MS真commutators固定所有F上abelian radicals，bad下完整原点X³根与该角unit同ℓ；尚欠全局输入比较。 [完整证明](results/R1082-the-primitive-horizontal-endpoint-and-the-full-usual-selmer-prescription-at-one-regular-prime.md)。

已证明：原双球在真实格中的幅为ΔfΔg，Δf单位、Δg=±(ℓ+1)/√ℓ；mid Weyl−与中心−给原Wℓ²+。全Hilbert质量后Ichinoβ=(ℓ+1)^−2、各toricβ=ℓ/(ℓ+1)²，raw双trace平方比ℓ²(ℓ+1)²。H⁺在ℓ²+17系数单位，仅判全product，指定CM投影仍待。 [完整证明](results/R1082-both-spherical-arrows-and-the-exact-local-period-factors-for-the-original-cm-triple.md)。

已证明：原目标全环类与最大阶完整参考给(AℓAmax)'=unit·ℒ(Y′0)Wγ，只损固定s_p。CFJ真单侧Hom(O,Λ)与u∈ℓ⁻¹O×同时移动；rank1首权d(A/B̄)。同两depth-zero类型的Ichinoβ=1/ℓ，恢复唯一裸圈后paired比ℓ²；不省全域Shimizu/Petersson/CM尺度，不宣原矩非零。 [完整证明](results/R1082-a-maximal-order-companion-and-a-one-step-gaussian-test-for-the-original-ring-derivative.md)。

已证明：不同深零角的真Borel intertwiner给全q+1方向：两I水平值1、余值−2/(q−1)，full torus保N/(q−1)。h2的paired费用仍q²N²；finite Hom维1−r/2使(3/2,−1/2)无τ1或τ2商，不能拼接单型三阶坐标。h0同型Schur费精确q²单位。 [完整证明](results/R1082-two-depth-zero-theta-factors-and-the-single-moving-torus-normalization.md)。

已证明：同原CFJ Hom(O,Λ)在双W(d(q⁻¹))的真实orbital值为+q/N；非平凡两新矢compact平均读数1，恢复full裸N后线性+q。平凡角是纯St，双W=(q−1)/q、θ倍数q²/[N(q−1)]；两真实depletion三线(q−1)a_f/q²补N精确回a_f。全局固定处与非零仍待。 [完整证明](results/R1082-linear-shimizu-multiplier-of-the-complete-regular-prime-orbit.md)。

已证明：137 nilpotent线与完整两32旗在满proper包中选±A0，属值相同；真实Whittaker插值无一次项，missing η±迫S_h=−(h²−1)k²X²。类型内部(M(u0)−1)输入和所有真Artin偏移给全signed三次2γh(h²−1)k³，h2单位。仍是marked divisor坐标，非指定JL eigenperiod。 [完整证明](results/R1082-a-third-angular-coefficient-in-the-full-marked-cm-divisor-with-both-slots-in-the-genuine-cuspidal-type.md)。

已证明：正密度principal study ray给norm p的真g，ρ28在5的±2保持原joint ℓ处方；全cubic用d(g)=±1。对1/j7同一真值，ℓ平移等于2/p/∞联动；2转真实共轭toric线，p恰p+1温和投影且1/(p+1)单位。∞完整Sym^m保共p^−m/2；双指标尚独立，未识别global eigenprojection。 [完整证明](results/R1082-a-study-prime-principal-generator-realizes-the-complete-marked-cubic-by-a-global-translate-with-only-tame-study-angles.md)。

已证明：双负137/−7研究ray仍有原regular ℓ及whole-usual首矩判据；两个p位raw Fr=−shift，真√137扭框消号，Fr²/Coleman不变。真weight1两普通根±i Z^{±1/2}分离，Z^e=−U_p²；a_{p^r}给完整m维CM q-exp格的整坐标和饱和性。BD仅给各特征0点etale，不替ambient投影。 [完整证明](results/R1082-a-distinguished-study-prime-ray-and-the-integral-cm-hecke-action-on-the-original-ring-derivative.md)。

已证明：负137/−7正密度ray选(π)=𝔭𝔯5并右除同mod5 kernel的Gaussian v，g=ι(π)v⁻¹ norm p且5整单位；ℓ的v逐字固定D新矢。联合处方d𝔭=1,d𝔯=0与ρ28 primitive兼容，full cubic单位保；2共轭线、两7及137真单位、完整p/∞类型均计，不宣JL投影。 [完整证明](results/R1082-a-gaussian-prime-above-five-removes-the-extra-local-angle-from-the-negative-genus-study-ray.md)。

已证明：可同ℓ要求实F单位为p^a次幂；ad⁰=χK⊕χF⊕χ−7的实际全ordinary一阶形变乘固定p^{s_F}后来自真K/F Artin族。F inert-p根不变，U_p′单位独读K。真Cartier恒等U(A·VB)=(UA)B使原C Gα与C Gβ普通输出相同，†首阶反实；不声称二output projection或原矩非零。 [完整证明](results/R1082-integral-ordinary-tangents-and-the-two-input-refinements-of-the-gaussian-product.md)。

已证明：新K′=−7类数1，Pic(O137ℓ)=136标×完整ℓ圈；quartic ν²=γ真回E137。X0(32)四cusps与11/23/43 reductions证唯一max CM父的E7负部非挠；完整γ137父由GZ及固定rank≥2为挠。全部137/2/p/aux usual已核，首矩非零仍足以Sha有限；先2(1−c)后D，真全导数为2(1+c)Σγd x。 [完整证明](results/R1082-a-single-maximal-cm-point-and-all-136-flags-for-the-original-137-genus.md)。

已证明：真整协变格A(y)给所有p角/∞权同一顶点数组B_t的DFT；原Gaussian q-exp同余的linked角权恰只读同一Fourier系数，不能覆盖其它角。完整G t⁻¹ adj(G)矩阵在t=1为pI，全角整分子p^m与共p^−m/2逐字保；不据单项单位给原全局非零。 [完整证明](results/R1082-the-simultaneous-study-prime-and-archimedean-translate-on-the-integral-quaternionic-coefficient-lattice.md)。

已证明：固定A(z)=Σχ(b)φ(z+b/137)给Φ137:X0(32·137²)→E137/Q，微分常数仍cφ；实际两有序水平边的其余136邻点逐个对齐。Weil框经degree f搬运给εf=ε1χ137(f)，故每个Artin标签的点群等式兼容真norm、全Hall及2(1−c)先行。 [完整证明](results/R1082-the-complete-136-term-genus-sum-is-an-integral-point-on-the-fixed-twist-at-level-32-times-137-squared.md)。

已证明：新ℓ split K−7、inert I、χ137ℓ=−且p^a∥ℓ−1；一侧ray对β/barβ digit=1/0，真环digit1。固定E137 split norm保两Fr，下降后−2（原136属模型+2），ℓ全H¹=0且usual首矩判据不变。χ1=νΛρ、χ2=ν(ρc)⁻¹给原γΛη及固定Λ；两theta ℓ-conductor恰1、Satake比−1为TW-distinct。 [完整证明](results/R1082-a-split-regular-ring-prime-and-two-single-prime-theta-characters-for-the-class-number-one-input.md)。

已证明：固定137 split Hom(O,Λ)真双Whittaker值137/136与紧平均136/138给线性137·138/136²；恢复全136后p单位。7处完整两U不变坐标给平均1/4及+4倍数。2处保原length5旧箭和2⁻5/2 ξ+(2)^5，反旗交换坐标；全部相位明确。 [完整证明](results/R1082-the-three-fixed-finite-theta-tests-for-the-class-number-one-137-genus.md)。
