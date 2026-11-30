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

[新的两个真实二维 Miller 类](results/R1082-two-actual-two-dimensional-miller-classes-strict-at-the-study-prime.md)由全部 $p^2$ 个挠平移和固定 $E_{137}$ 非挠点构造，分别属于 $H^1(\mathbf Q,E_{137}[p])$ 与 $H^1(\mathbf Q,E_{137}[p](1))$，在辅助 $q$ 有完整非零 finite 读取，在研究 $p$ 严格为零。这里的控制问题已具体化为每个额外好素数处的完整 $\sum_T\lambda_T v(B_T)$，以及与原 $h_1$ 具名几何类的真实比较；仅表示同构还没有证明该比较。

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

**当前门：** 真恒等 $N_sW=nW-Q-N_tW\bmod p^{m+1}$ 已使 $N_sW\bmod n$ 成为原 $U$ 点，但其 $C_1$ 点下降以及先选 $R_0$ 的全部局部下降仍欠。固定两旧块后另选新 $r$，完整父类及其 $y^{n-3}$ 高差分可精确读到首次非零层 $p^m$；该 $r$ 非原先选 $R_0$，也没有使新类 usual 的条件。继续真实 norm-kernel 的有限 usual 商、原双轴 cup 与更高系数；首矩消失或抽象 coaugmentation 模不代替所缺下降。

## 四、仍保留的其它原问题与计算入口

原 E389 supersingular 路线的完整 Cartan 算术读者 $B$ 满足 bad $\Rightarrow\operatorname{FixSum}(B)=0$，而 $C^2(Bf_*)\ne0$。原群环迹、真实 $P(U)$ 包络、全部 horizontal mass 已付；仍欠同一个原算子的 trace 非零或合法算术反向对应。非零作用不能代替 trace。细节及原固定标签都在本次逐字归档和此前链。

O7/E17 原高阶共同整除、E63 真 Robert 两变量读数、R295 原 $S$ 的 $J'$ 与外分母、R1073–76 固定有限族/负二路线、R1078 完整双槽/全局 norm 障碍、R1079 原父环类导数均仍开放。前卷明确恒零、旧谱杀掉或严格回到同一原槽的输入不重做。

原 306 图/1156 格生产：v22 的 21000 秒超时、完整 2255 商链及部分 306 乘法均不等于终门 PASS。仍须原完整 $rB=h$ 与其余生产门；新输入或新实现解决原风险后才跑，不原样重跑。数学执行只用公开 Actions；launch 前检查账户未完成 jobs，守 4 CPU/16GB/6h、同时不超过20任务；不保存可重算输出。

每次真实 pull 后的根/课题 README 读点、执行状态和原生推送回执见 HANDOFF。每条完整结论独立推送；非快进立即 pull --rebase 后重推，禁止 force。

## 本卷新结论

R1082（已证明）：原potentially-good companions在任意未分歧扩张的Néron恒等norm与formal trace满、p′分量给whole usual local下降；保真实old Artin平移，不改原study变形方向。j0²=−2在原137与2真toric线符号皆+，固定母行u↦d/u，奇p商整定中心后二阶恰Σh log²；其非零仍欠。 [完整证明](results/R1082-unramified-usual-descent-and-the-fixed-row-reflection.md)。

R1082（已证明）：固定一次p0的真实G*及N*，保原137全Gauss/tame迹和全部Artin标；原order-p^b quotient毋须精确v_p(ell+1)，同时付ell inert K/Lp/L0。one-active特征零P1*=0、P2*=−ellP0*；genus1迹给C*aellP0*≡χ137(ell)(F̃ell³−F̃ell)。companion固定整单位，故真读原Θ同一二阶；两指数仍动，非零仍欠。 [完整证明](results/R1082-one-fixed-tame-node-and-the-original-two-fourier-coefficients.md)。

R1082（已证明）：同一h1转B_{p,∞}、同l1/137，真整Φ先入radical，Hasse/KS和Serre-dual惯性排除给H′bΦ^p=c f1逐SS标。两真实ram CM结构lift的L满足traceΦY/p≡−Tr(cL)；完整−685p/137 genus点由GZ为tors，故全L=0。整余差E的原有号全和恰g′137(−5p)/p²，非零足够原u1价1；全和非零未证。 [完整证明](results/R1082-the-original-division-packet-and-the-ramified-cm-second-error.md)。

R1084（已证明）：同一原xw真点给primitive z0=x⁻¹N_tz，N_t kerN_s=xM_C0^0、缺口Z/n，δ(z0)属通常Sha。R1改transverse后第一真D_s有限Selmer不变；全部实际t底层检验恰落W+s-fixed，R0完整−χ_s∪B保留并由原X2/Z单位pair杀斜率。s不变/对称/c反号使B_t(W,W)=0，故原z0首次t障碍对全tester为零；未称全norm或Sha有限。 [完整证明](results/R1084-the-original-one-axis-norm-class-and-all-finite-first-tests.md)。

R1082（已证明）：在原Φ同一晶体框，两个真实结构CM点的w±=(pC±s)/barE；GM的(p,w)^4 PD厚化与Gaussian形式群给原L模p²三次jet，反不变性补s⁴到s⁵。原E modp精确为Tr(J_A barE+A0C+D1 C²/barE+2D2 CE/barE+D3 E²/barE)，第二Witt标消去、D1逐点unit。全2/137有号和仍原g′137/p²；真Hecke切差的完整平均0，不能推出非零。 [完整证明](results/R1082-the-original-crystalline-cubic-cm-coefficient.md)。

R1082（已证明）：原Y²=−685p、Y′²=−5p碰撞给Z=YY′/p整、j²≡97 mod128及|j|<59，只有±15/±49；−2在p分裂排±15，只余Gaussian Z=±49±32i。每轨奇split处唯一、p两标、2共同公寓长8含8个定向32段；真type-II/137权使两轨同加，完整对角绝对值3136。该raw单位尚非h1投影。 [完整证明](results/R1082-the-full-two-packet-gaussian-diagonal.md)。

R1084（已证明）：原Q=UsUtZ/n与纯轴g=yv1的完整C0 t-bottom同单位X2标，故P=(Q−cg)/y是同U真点，NsP=−cn g/y、xP=nZ/y²。n∈y^(p−1)使其底s-fixed并唯一下降K；usual时全Sha平面、R1点gauges及真unit pairing只留Xi，两个标均由真mixed点供应，可再除。否则留下实际R0/R1奇异WC类；不认作Sha。 [完整证明](results/R1084-the-original-mixed-two-axis-division-and-fixed-bottom.md)。

R1082（已证明）：同一ell可同时inert K/Lp/L0且保两节点所有旧标在degree-p^b商split；p′Frobenius lift平方在F(μp^b)上的radical子域恒等，不必固定E[p]。下一圆分p层核central，而固定全部radicands的a≠1 cyclotomic元对旧Kummer核作用a，排其共同central商；故独立令ell=−1+p^b modp^(b+1)。17新radical的总ram独立亦保。 [完整证明](results/R1082-common-original-auxiliary-frobenius-and-exact-depth.md)。

R1084（已证明）：同一Z=yz的真混合点逐步除至P_(p−2)，每步s-fixed底各自下降K。由实际X1供应Q1及全finite-tester定理，usual支中的X1系数必须0，故始终xP_k=nZ/y^(k+1)。末h=(n/y^(p−1))(0)=−binom(n,p)价m−1；若最后下降usual，则h z0是真U/C0 norm，δ(z0)阶降至p^(m−1)。任一步nonusual均保实际R0/R1奇异WC替代；连m1全norm也不单独反驳bad。 [完整证明](results/R1084-the-original-higher-mixed-division-and-singular-alternative.md)。

R1082（已证明）：原D137完整genus AJ为tors且在e2形式群，故严格0；X0(32)属1使D137=divF，F(∞)=1。两完整除子都按χ−5p变，F(D1)∈Q×。逐盘全交叉比、两Gaussian轨和所有32标给剩余U^±32，U=(49+5√137)/(49−5√137)，除有限p非1；同Gaussian中点的32标端导子为(16,2)/(8,4)/(4,8)/(2,16)。其p′剩余非1尚不付原h1投影。 [完整证明](results/R1082-the-original-rational-miller-value-of-the-two-cm-packets.md)。

R1082（已证明）：原fixed genus η0(t17)=1、a17(E137)=2，全16个离公寓ring-class迹精确(2−s−s⁻¹)Ξ，二阶−j²Ξ(1)。α=(16+√−33)/(16−√−33)在17估值±2，Kummer总ram与旧S/下一圆分层独立，可令原s primitive；每大study p都有无穷真aux ell使该companion二阶unit。全17 torus壳递推及两侧Hom格仍只是原ΘΞ乘整Laurent多项式，不能删除bare二阶门。 [完整证明](results/R1082-the-original-seventeen-genus-packet-and-its-exact-scope.md)。

原有理Miller值的真实p-Kummer实现：固定study p后，由U在2的±8估值与完整Kummer/Chebotarev选无穷q67mod168、χ137(q)=+、q1modp，使全标有理A_q在q非p次幂，故H¹(Q,μp)非零。ram discriminant随q变化，原h1投影及usual条件仍须另证。 [完整证明](results/R1082-the-original-auxiliary-rational-miller-kummer-class.md)。

全部深度mixed-usual来源的两完整secondary读取：B≥5m+1、只假定xyA全usual，真pn²整同源及norm修正把xyA置于已证M_mix格；两个原始有序读取均由一个共同标量决定。额外split辅助ell的全局部H¹确被x杀，但独立实际来源仍须另证。 [完整证明](results/R1084-the-complete-secondary-readers-of-every-deep-usual-mixed-class.md)。

完整Gaussian Miller差：真实J±组件χ−4、全部dyadic/7/q质量给A_q^−≡U17^(±8)U49^(±8)，独立Kummer选q保证非p次幂。所得μpχ−4真类嵌入Ad⁰E137[p](1)，其额外good split分歧和完整Gaussian Hecke比值均明确；未称原h1或minimal Selmer非零。 [完整证明](results/R1082-the-complete-gaussian-miller-difference-and-its-actual-ramification.md)。

无系数损失的原mixed-usual约束：对任意实际A∈H¹(U,E[n])且xyA全usual，完整Shapiro低jet、原R0/R1 tame关系及带号三cup测试直接给cor A=0，两有序secondary为原pair的一个共同标量。无需深系数、点lift或coaug假设；p−1阶首局部carry尚不等于全局非零。 [完整证明](results/R1084-lossless-low-jets-of-every-original-mixed-usual-class.md)。

已证明：同一完整Gaussian类可放在q115mod168、q≡−1 modp^b的真正E137/−7 Kolyvagin素数；7处唯一共同vertex补全。通过7/2估值独立性同时杀有限旧类的局部测试而保持新非幂，得任意长独立有限族；移动奇异支撑和未付Heegner比较仍明列。 [完整证明](results/R1082-the-same-complete-gaussian-class-at-true-kolyvagin-primes.md)。

已证明：固定大study p后，可在原任意正密度辅助Chebotarev集合中排掉全部非零X[p]平移的两完整CM包碰撞：PT有限exemplary含所有异常graph，真ram理想给T685/T5，有限char0交点逐coset有非CM腿，Serre开像使其SS例外密度零。保完整p²标签及J的真实Frobenius作用。 [完整证明](results/R1082-excluding-every-nonzero-p-torsion-translate-of-the-original-cm-packets.md)。

已证明：由固定E137非挠点和全部p²个真正Miller平移构造两类，系数恰为E137[p]及E137[p](1)：原q处−2λ_T0/−2T0非零，原study p逐个B_T属于1+p²而局部类严格零；2/137也零。额外good奇异残数完整保为Σλ_T v(B_T)，表示匹配尚未给原h1或usual比较。 [完整证明](results/R1082-two-actual-two-dimensional-miller-classes-strict-at-the-study-prime.md)。

已证明：原完整积分轨的奇异坐标已精确给出：τ^n整移位与全部旧标的Heegner congruence推出w_b(γ)=(Fr_q−a_q)κ(red B_q)(Fr_q²)，φ坐标严格零。第二块由Nt w真实点Kummer迫所有完整父点在原q处p^b可除，第一块仍须独立匹配原选序；不能用任意新q假称非零。 [完整证明](results/R1084-the-exact-singular-coordinate-and-complete-parent-of-the-original-orbit.md)。

已证明：未deplete第一theta的原三old投影已完全算出：P0=P1=0、P2=P，投影为P(f0−aell f1−f2)/(2aell²)。固定小系数可看到该投影的潜在贡献，但raw非零仍含补谱；标准compact类型U2与ramified quadratic twist重合，不能据此替代全局原f投影。 [完整证明](results/R1082-the-undepleted-first-theta-and-its-three-original-old-coordinates.md)。

已证明：split weak-new的canonical有限转移在整个J[p^B]上精确等于旧两退化之差，Ribet Shimura核与Torti全部前提已付。两真实CM取向给(1−s^±1)w；full-J点来源的secondary仅余真点norm。未假设弱new character提升classical，intrinsic quotient点无有理J-lift时另留边界。 [完整证明](results/R1084-the-canonical-split-weak-new-transfer-on-full-jacobian-classes.md)。

已证明：任意intrinsic新商有理点的原转移WC像精确为−(g|Aold/p^B)∂_q y，旧两退化Gram及prime-to-p Shimura核给真正p整hom。证明保全部点lift核项、符号和除法；full-J点lift时为零，指定非零visible边界与原secondary尚未由同余产生。 [完整证明](results/R1084-the-exact-visible-old-boundary-of-an-intrinsic-new-point.md)。

已证明：完整Miller Weil转置保真实Abel–Jacobi校正；linear挠矩的p²提升障碍为两行完整[p]-norm/cup/corestr，并与原h1物理格相差真tracezero c_h cup Z。额外good处局部障碍是D_h,v作用于全ΣT v(B_T)，未删交点或冒称usual；q非零finite测试与p严格零均保。 [完整证明](results/R1082-the-complete-weil-transpose-and-original-weight-four-bockstein.md)。

已证明：在原两块全部固定之后，以真实反射、饱和C0点/compact-usual格及Kummer–Chebotarev指定一个新惰性r，使每个完整父类分支及y^(n−3)高Artin差分都恰p^m可除；保原FS算子而非抽象读数。NsW=nW−Q−NtW同时付NsW modn的U点性，尚未付C1下降、旧R0局部或新r的usual条件。 [完整证明](results/R1084-a-genuine-first-nonzero-level-of-every-complete-parent-after-the-fixed-conductor.md)。

已证明：原两真实Miller类延伸到(5/p)=−的unram supersingular CM子射线，全部p²标签仍strict-at-p且在同一q有非零finite测试。由同一divF的完整Laurent主部M0,M1,M2,M_(p+1),M_(2p+1)明确读出原积分权四格的g′137(−5q)/p modp²；非零仍须完整有号和，不能用辅助q非幂替代。 [完整证明](results/R1082-the-original-miller-classes-on-the-supersingular-cm-ray-and-the-weight-four-laurent-readout.md)。

已证明：真实split ring-class导数在原I³系数商上存在，保原整P/P′、非恒定Frobenius修正B与真实division；两个split处完整FS为(S⁻¹−F⁻¹)f，纯X²的两不变量相加，even总投影first为(u_r Z,0)。同一非零局部二次项不能lift原全群环，因此尚非mixed-usual来源。 [完整证明](results/R1084-the-split-ring-class-three-jets-and-the-independent-negative-point.md)。

已证明：原L充分裂且椭圆Frobenius为真transvection的单个split辅助素数，给完整H¹(U,E[n]) Heegner源并能指定原正Sha核心制限制。完整奇异数组可恰为两相邻素差；其xy混合差分有六个非零项，不能冒称usual。实际totram Kummer消失使每个零奇异项同时全local零；两处符号给精确交叉公式。 [完整证明](results/R1084-the-full-split-transvection-source-with-prescribed-sha-corestriction.md)。

已证明：对同一SS CM Miller函数逐项取唯一深p根，全部正向矩严格零；反向矩精确落原有理点R/p的通常有限Kummer线上，非零当且仅当(log R/p²)(b_p−b1^p)非零。Teich权筛选、深度p(p+1)−1、break1及真实点除p均逐项证明；未将局部根当全域p²提升。 [完整证明](results/R1082-the-second-local-miller-moment-and-the-actual-usual-kummer-line.md)。

已证明：在每个真实unram SS标，用唯一p′torsion lift和完整Hecke迹消去旧Kummer坐标的逐vertex常数，得到同原h1的二位整误差多项式；每个vertex三次齐次项非零，而原g′137(−5q)/p²是完整divF加权和。保原CM全包与实际旧对数和精确零，没有用单点非零替代周期。 [完整证明](results/R1082-pointwise-old-kummer-subtraction-and-the-complete-unramified-cubic-error.md)。

已证明：全X[p²]真实轨corestriction（含非primitive inverse权pλ）给全域二阶类，其归约严格等于完整N_[p]B低矩，保同q精确p²阶及同study第二局部Kummer读取。参考格β_X全域消，物理β_h仅余c_h cup Z^N；每个非零额外good残数必须完全split CM第二分点，全部原标与pushforward保留。 [完整证明](results/R1082-the-actual-second-division-orbit-norm-lift-and-remaining-weight-four-obstruction.md)。

已证明：同一全split transvection源在新圈仅送阶p惯性的真实近邻循环域上，faithful π-Sel和实际character点付顶分量Sha=0及(u−1)w′点性；原正类在每p^h层的限制却精确保留p^(h−1)阶。完整低根系数即剩余usual非点，保真实域交接p和全部精度成本。 [完整证明](results/R1084-the-actual-order-p-neighbor-and-exact-surviving-usual-class.md)。

已证明：原全split transvection源经cor_U/C0得到真正完整usual类，覆盖每个旧R1子集及每阶faithful父类；真实π_i两次、完整低根反演与WC降m精度证明(s−1)A0成点及A0 usual。它在新增r整local零，norm为单位原X1；没有偷换原顺序或把原α宣为全U usual。 [完整证明](results/R1084-the-complete-first-axis-usual-source-from-a-split-transvection.md)。

已证明：一个真实全群split transvection类可使常数和两first实际为零，其三次奇异profile任取四个系数；完整两split处及旧标互反给三个真实二阶正类的四个配对。P=x³使纯s二阶具有原X2单位方向，保归一唯一性与全三次奇异费用，不声称全mixed-usual。 [完整证明](results/R1084-the-actual-cubic-split-profile-and-quadratic-cross-axis-readings.md)。

已证明：原实际范数Miller类的h1格Bockstein中，Gaussian对角投影由类数一及真实Weber射线域包含在全域消去。剩余反线型在每个实际非零额外残数处非零即满秩，因此物理β为零恰等于该完整支撑全部分裂真实h1二阶系数域；BHN逐坐标保所有地方，不存在不同素数间抵消替代。 [完整证明](results/R1082-the-off-diagonal-obstruction-on-the-actual-normed-miller-support.md)。

已证明：在同一 n=p^m 的 U 上，a=res(v₀ mod pᴮ) 满足 (t−1)a=0，而 cor a=nX₁ 在 B>m 时阶为 p^(B−m)。给出环关系 I/I² 及 Frobenius 条件边界。 [完整证明](results/R1084-exact-coefficient-bound-for-mixed-usual-corestriction.md)。

已证明：同一rank-two split Frobenius在两个素位联检全部保护方向，逐理想系数正合给完整原Heegner类唯一除pᵇ。真实全域核心、单位有限数组及未消奇异数组在同一位同时读出。 [完整证明](results/R1084-integral-division-of-the-entire-rank-two-split-frobenius-class.md)。

已证明：在同一split圈由实际整点除得D₂全域类。逐项计算第二除层及固定Frobenius，奇异数组恰J⁻¹U并有单位坐标，原两处方向和完整局部费用均保留。 [完整证明](results/R1084-second-heegner-derivative-on-the-same-split-ring-circle.md)。

已证明：负三角的完整带号和是非零 Mordell–Weil 点，正三圈补各新奇异方向；理想旗与群环底座证明整个模自由秩 2d，同步覆盖各商。 [完整证明](results/R1084-complete-split-heegner-derivatives-generate-the-full-relaxed-module.md)。

已证明：负三边的有限矩阵是单位单项矩阵，正核由三圈原导数生成。实际 CM 顶角色点支付每个标号后，忠实 Mordell–Weil 秩一且整个该因子 Sha[p∞] 为零。 [完整证明](results/R1084-three-ramified-split-circles-and-the-faithful-rank-one-factor.md)。

已证明：原始p² Hecke包含全部循环商及一个E[p]回边。相对椭圆群律的差由Q有理二变量函数给出。规范微分的全部极项只读原CM质量；实际像上的未求导函数可逐位回收。 [完整证明](results/R1082-universal-hecke-miller-and-complete-supersingular-carry.md)。

已证明：每个原未分歧标的p(p+1)个循环目标组成Eisenstein分支，和唯一回边的整合同理想恰为(p)。两分支交数除以实际回边导数后，恢复原CM坐标；带原四元数截面的全和给出g′137/p²模p。 [完整证明](results/R1082-marked-second-hecke-isogeny-and-weight-four-intersection.md)。

已证明：在 Fp[C_n²] 上剥去单位双曲对，原有符号 Morgan–Smith 读数确定整个奇异矩阵的正规形。两条 n−2 阶源的新惯性为 −N_t、−N_s，混合差分处处 usual。 [完整证明](results/R1084-exact-alternating-matrix-and-high-mixed-heegner-jets.md)。

已证明：整标签用局部 Tor 序列和实际 Frobenius 零反射，允许局部 p 挠。原三保护类使增广矩阵字面为零，两条真实 norm 行在新增素处全有限；反向轴于旧第二块降 m 位后整局部为零。 [完整证明](results/R1084-integral-three-slot-matrix-and-reverse-axis-old-singular-row.md)。

已证明：同一rank-two split素上，真实p次环类邻域的忠实π-Selmer恰为负分歧线。原投影Heegner组合在新圈精确二阶，付出忠实秩一及Sha零。范数和Herbrand商给完整WC核阶p且无usual方向。 [完整证明](results/R1084-degree-p-split-neighbor-and-its-wholly-ramified-capitulation-kernel.md)。

已证明：同一真实二次导数的整圆多项式下放，在每个预定 p 幂层都有相应精度。各层忠实因子秩一且 usual Sha 的 p 部分为零，范数与 Herbrand 商确定全部限制核。 [完整证明](results/R1084-full-split-ring-neighbor-tower-and-ramified-capitulation.md)。

已证明：Liu任意半稳定格与Caruso有限扭全忠实给模p²的未除Frobenius，u=0特化保存迹。Steinberg两斜率1、2排除同模二次扭。Gaussian塔上反线性惯性满，取p次幂和交换子生成完整第二层。 [完整证明](results/R1082-physical-off-direction-and-full-local-congruence.md)。

已证明：从整矩阵核逐项增广，两个范数槽降m全消，真实第一矩固定剩余单位。比较原有限/横截循环模共同核，得同一j；原反向在剩余域通常当且仅当j≤1。 [完整证明](results/R1084-projection-of-the-original-heegner-class-and-the-earlier-local-rows.md)。

已证明：真分解子群上的逐坐标除法保留完整横截面。新惯性算子湮灭全部旧因子，真实二次导数在对应深度成为点。两方向阶的乘积达到 Herbrand 上界，精确确定原 usual 限制。 [完整证明](results/R1084-partial-split-ramification-and-the-exact-protected-usual-kernel.md)。
