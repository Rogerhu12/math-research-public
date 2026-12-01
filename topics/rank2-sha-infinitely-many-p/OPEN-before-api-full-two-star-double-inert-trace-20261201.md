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

## 本卷新结论

已证明：原全部136(ℓ+1)标和双方向以物理ξj/Hodge框进入固定Γ0(32) Nelson核；精确〈Θb,fκ〉=Σbij barFiFj。κ>4的cusp projection a_n=(κ−1)n^{κ−1}/(8π)Σdet=n barX⁻κ；首4κ系数给固定有理Hecke functional。壳内无穷复和不逐项mod p，原完整非零未付。 [完整证明](results/R1082-a-fixed-level-shimizu-integral-and-its-first-fourier-coefficients-for-the-complete-marked-cm-pair.md)。

已证明：原C(qℓ)G^[p]逐项为固定I⊕K、Q=NI+NK的全标theta；一次U用Q/p中间H⊕pA，二次U用完整p-neighbors并保Φ(pw)。p²−1有效线各将1/barX在mod p^a改成真harmonic degree φ(p^a)−1，给tame level经典weight1+φ。全ordinary可在有限marked格模块计算；未给指定CM非零。 [完整证明](results/R1082-the-complete-gaussian-product-on-a-fixed-quaternary-lattice-and-its-two-cartier-steps.md)。

已证明：真实单素ℓ theta ordinary模在A=Λ[Δ]上free：fine Δ-cover双H¹消失、cyclic Jordan与trace给整augmentation，Gram和残比−1排ℓ-new。实际q1Δ(v)=1使theta线及商free。BD在固定权1给分离T，商charpoly Q(T)整送theta线，aug Q(t)=固定c_p≠0；原aug0首矩只损v_p(c_p)，不替e_ord或原非零。 [完整证明](results/R1082-an-integral-ordinary-theta-line-operator-with-a-fixed-first-moment-cost-at-the-split-regular-ring-prime.md)。

已证明：固定p/精度/高权后Sℓ=Uℓ²−ε(ℓ)ℓ^{k−2}在bottom ℓ-new真零，整image rank≤2d。全two-jet matrix平方保任意mixed B，image size≤|O/p^b|^{6d}，故固定J给Sℓ²e_ord=T_p^JSℓ²。目标Sℓ≡−2单位；真实系数仍含ℓ⁴p^Jn/ℓ²p^Jn动指标，不能直接fixed-ideal Chebotarev。 [完整证明](results/R1082-a-uniform-finite-ordinary-projection-for-the-first-angular-coefficient-at-the-split-regular-prime.md)。

已证明：原inertℓ四元theta局部φ=1_{a=0,b≠0}Z^{d(b)/2}；全部ℓ²+1真SL2框给全R和hN或ℓZ^{-d/2}+Z^{d/2}。mod(p^a,X²)恰为2(φZ−φ1)。完整circle incidence残kernel仅constant，U平均证首digit脱旧像；非平凡角Smith有ℓ²单位项及恰一ζ−1。保原137/2/p标；无global非零推断。 [完整证明](results/R1082-the-first-angular-coefficient-on-the-full-hermitian-line-circle-incidence-module.md)。

已证明：原split Shimizu row→column经gᵗ=det(g)Jg⁻¹J⁻¹，双腿同时J；真w′全降边L_{−1/u}与horizontal e′正确。Tℓfκ=0，两个输出bare分别λℓ AℓAmax+S A1Amax、AℓAmax−λℓS A1Amax/ℓ；完整ℓ−1质量消，S=hN两jet零。Τ明确定义toric-output，全球Shimizu及Pet norm未偷设单位。 [完整证明](results/R1082-the-split-regular-prime-in-the-linear-maximal-reference-comparison.md)。

已证明：完整newspace kernel Jn双q系数为整Tr(TnTuTv)，真new trace=32−2·16+8；Sturm矩形4κ与整数Gram给原fκ⊗fκ的固定D。p-depletion到32p²可仅用p′同源，1/n求和保全部非循环子群及原微分；双有理核只在8 cusps有界极。全137/Hall/digit逐项p整，D估价保留。 [完整证明](results/R1082-an-integral-hecke-trace-kernel-for-the-complete-genus-weighted-cm-pair-at-level-32.md)。

已证明：真W=(S1/4−S−1/4)/(2i)正规化16/32且按系数乘χ−4，保new、杀V2旧部。唯一fixed newform为I-CM fκ（π³导子/µ4强制）；故Trnew(W TnTuTv)=a_n(f)a_u(f)a_v(f)，全层32−16给原f⊗f整核且无D。W不与所有goodT交换，绝非ambient幂等投影。 [完整证明](results/R1082-the-fixed-quarter-translation-removes-the-projector-denominator-from-the-level-32-trace-kernel.md)。

已证明：splitℓ真product系数a_j=uω a_{j−1}+Pj，Sℓ²读u²(ω−1)²a0+u(ω−2)P1+P2，fixed a0项在first jet全消。P1/P2逐向量等唯一一/二步非返回ℓ-neighbors的固定范数n有限genus和；首边rank1 functional、全部2/137/p及高权标仍保。裸全reverse quadric角和=d(y+/y−)−d(n)，未代带终点权。 [完整证明](results/R1082-two-quaternary-neighbor-sums-of-fixed-norm-in-the-actual-ordinary-fourier-expression.md)。

已证明：inertℓ取ref Z⁻¹使高θνΛ固定。原End(O+ℓOs)经真距离2球，even含v0的frame给ℓ²；binary尺度−ℓ⁻1及low完整norm修与两(ℓ+1)裸质量合成−raw Tr_{ℓ²/1}，无ℓ+1分母。两coset壳中Fourier项首digit在固定有界指标按完整circle乘积rational而零；余原完整angular neighbor，不宣其非零。 [完整证明](results/R1082-the-inverse-reference-angle-and-the-complete-trace-to-the-fixed-upper-theta-form.md)。

已证明：完整q²+1邻居保真标与F(qx)=sF(x)；三类向量所见邻数分别q+1、1、q²+1，故每个指标均有(Tq^O−q)Θ=s⁻1Tq²Θ。split/inert两源真实s和det分别保留；在固定上theta处给单位，但不与加权首边或移动primitive投影交换。 [完整证明](results/R1082-the-full-nonsplit-quaternary-neighbor-operator-at-every-fourier-index.md)。

已证明：同q两single-ray的真S²差在所有n零增广；逐向量两digits差−d(Nt)去path scale，全部端点交数消去得S²(h+−h−)=Y u Uq²Gq，Gq=(1/8)Σd(Nt)Θ(Mt)在固定层。固定原根系数uα³/(α−β)单位；crossed toric输出含原torsion parent而零，仍保全局归一缺口。 [完整证明](results/R1082-the-two-conjugate-split-rays-give-one-fixed-level-angular-form-through-the-entire-first-order.md)。

已证明：S±在X0(32)为[±i]，原奇导子CM双2格斜率±a/d mod4，marked end order恰O4c；H4c=Hc(i)。完整D′=D(1−e)给D′2(1+c)[i]x=2[i]D2(1−c)x。奇Hecke保持dyadic conductor，原packet与twisted fixed locus在char0及split-p ordinary reduction均不交。 [完整证明](results/R1082-the-marked-conductor-four-correspondence-on-the-complete-genus-packet.md)。

已证明：固定p/e先以primitive Hida theta线Q(W,T)支付c=v(c_p)，完整2-compact平均48不拆重根。raw q-trace后两p-Cartier在固定权/层有限模给统一U_p大阶乘；故同一有限指标真读Q(x)=q²n完整有标角和。固定Z相位及zero-angle第二壳的q+1整除均保；只证普通Fourier coordinate，外部Petersson/CM因子仍保。 [完整证明](results/R1082-a-fixed-finite-fourier-functional-on-the-inverse-reference-angular-shells.md)。

已证明：原one-sided target含trivial旧标：PSL-index norm B=2Γ(k)/(√7·4^kπ^k)·(7/8)((137−1)/(137+1))(q/(q+1))L_K^(137q)(1,δ)。KatzΨ=δN付factorial/π及两p Euler；两删q因子aug皆1+q⁻1，完整群推前不除m。fixed γ椭圆单位线log非零，目标norm成本固定；Gaussian全局归一另欠。 [完整证明](results/R1082-the-actual-one-sided-petersson-norm-and-the-two-omitted-katz-euler-factors.md)。

已证明：d=5,685的Tian图各一棵树给analytic/rational rank1；35/4795完整Monsky矩阵核0，BT rank0二逆给L(1)≠0。CST精确GZ保同水平32旗、全部6/816点及deg f，故Y5,Y685非挠且同c+、各本地log非零。原上νΛ、下νχ5真cuspidal给两genus校准；5处test与common scalar尚须付。 [完整证明](results/R1082-two-nonzero-fixed-genus-periods-with-the-original-upper-theta-character.md)。

已证明：原完整inert角壳逐项是F=Q√7上Π=JL(BCθνΛ)同一表示的邻居评价；t↔z=−s/bar t及χI similitude、2/7/137全部标记已付。H=F(i) torus给精确(ℓ²−1)全和及两全L因子；局部Gauss为ℓZ^(−d(u))−hN，u=1首阶零，固定u=4+s的独立Kummer可定单位首阶，仍不等原global投影非零。 [完整证明](results/R1082-the-hilbert-base-change-representation-and-the-torus-of-the-complete-inert-angular-shell.md)。

已证明：高斯全adelic新向量R(n₂(∓1/4))φ=±i χI(det)φ：2处Kirillov 1_units及全部奇处/∞Whittaker给精确相位。相同Haar与CM frame保全群环，P_gu(Ωδ)=±iχI(det g)P_g(Ω)。全导子4d属迹为2[±i]Yd（d5/685，12/1632标记）非挠c−；上theta和所选α_H保持，下refinement α_h变−α_h，不能自行换已规范的2向量或原137矩。 [完整证明](results/R1082-an-adelic-quarter-translation-and-two-negative-genus-periods-on-the-same-upper-line.md)。

已证明：固定f₂与导子5/685两原genus校准，实际2/5/7/137 Schwartz及双Whittaker自由轨付同一linear Cκ。general Ichino配DLR完整∞/p取消；star先于p细化，两支分别选α/χ，最小tame adjoint trace保固定整格。全系数fκ^[p]≡d^j f₂^[p]及全[Δ] p-Euler单位给−b_p≤v_p Cκ≤c_p，独立q/深度/N；无Taylor除法或单位部收敛假设。split原首矩归一费用固定，指定Gq真实CM投影非零仍欠。 [完整证明](results/R1082-a-fixed-two-test-calibration-of-the-gaussian-linear-comparison-on-the-minus-seven-ray.md)。

已证明：同一inert原壳换H′=F√−137的真实两极A,B，AB=7，旧137/∞格按index137坐标输送。原权K(w)=d(w−a)−d(w−b)在每个p′ Hall陪集整和0；四次χ=ωNorm给Aχ=(χ(a)−χ(b))DlogTχ。完整Davenport–Hasse行列式平方为(barπq/πq)^(p+1)，与原Kummer射线独立的Gaussian首digit使非零；全塔每primitive p^j估值=e/φ(p^j)，共同奇1≤e≤p−2。它是原权的换基系数，尚非原global投影。 [完整证明](results/R1082-a-primitive-quartic-fourier-coefficient-after-changing-the-torus-of-the-original-inert-shell.md)。

已证明：q可同时在F0=Q√137固定窄2^7射类全裂并保原Gaussian/Kummer射线。q=y²−137z²显式D4扩张给I′=Q√−137上导子恰q的C4反圆ξq；K′=Q√−959完整环类p部给η′。两真实Norm legs使H′局部角色恰ω(N(w1/w2))η(w1/w2)，保uniformizer相位。固定2导子λ1/λ0供所有允许∞权；Π所有有限位principal及两个ram实位给完整八次CM Hecke L根数+。未推原标记周期或全角收缩非零。 [完整证明](results/R1082-a-quartic-ring-character-with-exactly-the-moving-conductor-and-the-complete-toric-root-number.md)。

已证明：I′=Q√−137、K′=Q√−959各有精确137环类导子的固定阶137角色，能指定真实两F处加性标签(1,3)。原相邻Gaussian球的Borel四次半差在实际有限主系列给(1−(j/l|137))/137；两个完整分歧torus的素元投影各付1/2，连同原Borel质量得±1/(4·137·138)，为全部研究p单位。全局带号邻居和非零仍未证。 [完整证明](results/R1082-the-two-fixed-ramified-characters-at-137-and-the-antisymmetric-principal-series-coefficient.md)。

已证明：将原137两中点向量移回新线时Gaussian真为d(137⁻¹)v，对应完整矩阵试函数1_{M12=0}μ(M11/M22)且det必为单位。两个ramified单位的(1,3)投影有逐矩阵Salié公式；n非平方、C≠0时全部为研究p单位，n平方全灭，C=0例外精确保留。实际Hilbert有限型与同一标记相容，两素元投影各保1/2范数；全局有号周期非零仍欠。 [完整证明](results/R1082-the-adjacent-gaussian-ball-at-137-and-the-two-ramified-characters-on-its-full-toric-projection.md)。

已证明：原split射线有单一四次CM域H的整Katz阵列Kq，和完整原elliptic阵列满足B0 Kq=K0 Uq Aq²，其中B0为真685非零log平方、Uq为15/(2q)乘真实Fricke/Artin单位。逐处导子、两个study Euler、周期4(j+1)/体积2(j+1)、平凡q角两删Euler及γ父属零均已付，特征零下消去全部范数项。usual bad迫Aq真属X²O[C]，从而B0Kq在模(pa,X³)全灭；实际二阶角矩非零仍待。 [完整证明](results/R1082-the-second-angular-coefficient-of-a-single-quartic-katz-measure-on-the-original-split-ray.md)。

已证明：固定685四次Katz边界K0≠0：一般weight2 BCST/BDP函数的非零椭圆log边界与KHT在raw CM周期比较，A⊗OF至OH的2/7次isogeny及同一代数微分给逐权p单位比，连续性保非零。c_p=vK0−vB0有限；中心二矩Lm精确杀范数且(B0/K0)Lm(Kq)≡Uq(1)M1(Aq)² mod pa，无q−1或m除法。实际Lm估值<a+c_p即可排usual bad，所需q仍待。 [完整证明](results/R1082-a-nonzero-quartic-katz-boundary-value-and-the-centered-moment-of-the-original-split-ray.md)。

已证明：原split固定层Gq在真有理Gaussian轴J=(3i+j)/4有全部邻点恒等式，两个新轴权±d(7)及旧极点均保。四次Hall×p角系数精确为−(Z^(−2d7)−1)(Jχ(Z)+6d2−d7)，Jχ(1)=−6d2，故首阶−2d7²；原Kummer/二进条件可同时令d7单位，每primitive p^h值估1/φ(p^h)。exact-q四次角色来自I(⁴√−q)，但原完整全角收缩与CM投影非零未证。 [完整证明](results/R1082-a-rationally-conjugate-gaussian-torus-and-the-square-of-the-discrete-logarithm-of-seven-in-the-split-angular-shell.md)。

已证明：实际Π_q=Ind(1,1)球邻居等于q⁻¹1+(q²−1)q⁻¹δ_z，故完整torus Fourier的q²−1分母精确抵消；开轨道向量完整split Mellin值1，每primitive p^j仍估e/φ(p^j)。真实7球、137双ram测试、两∞权1的binomial²与Γ比已付单位；固定原2向量至少一有限unit型全Mellin非零，真全域角色及joint K′dyadic Kummer可避其有限根。仍需octic中心值与原有号全角收缩非零。 [完整证明](results/R1082-full-local-toric-tests-for-a-primitive-quartic-component-of-the-inert-hilbert-neighbor-vector.md)。

已证明：固定K素生成元α用2/7/137射类同余构造i″=ai+bj、a²+7b²=137，使新旧2环面在原双32标架稳定子内共轭且137试函数原样。仅添一个全分裂l分母，两F球各离新apartment一边；真(l−1)邻边式及固定残值2√l−z0−z0⁻¹证明全部p角的两个归一球比为单位（只排有限研究p）。真dyadic unit型由I′/K′角色分解实现，joint Kummer可避Mellin有限根。全局中心值和原有号收缩仍待。 [完整证明](results/R1082-a-rational-change-of-embedding-matching-the-physical-dyadic-orientation-and-both-spherical-neighbors.md)。

已证明：在真ST/BDP格保留反圆权W，完整horizontal trace为aug Pq=([π]²+[barπ]²)Pr；Hsieh在原Teich分支给固定Pr的μ=0，虽Pr(0)=0。归一四次Katz全阵列精确Qq=Pq²+((q−1)²/(qm))[q]²Pr²N_C，修正每系数被pa整除。以Pr局部化后由增广EP_r唯一选平方根，因Λ/pa上Pr无零因子再返回原整格，随后W=0恢复全部m个原Aq系数和首矩，无m除法或错误特化Pr⁻¹；仍未给q非零。 [完整证明](results/R1082-recovering-the-full-elliptic-angle-array-from-the-vertically-deformed-quartic-katz-measure.md)。

已证明：新q同时惰于K=−7、I=−1且pa∥q+1时，完整136属/两32旗/全部Hall的通常κq在whole usual bad假设下为零。直接由N_uP′=0、F_u²=[−u]和真下降cocycle得sing=F_u finite，两个本征线上±1，不套Darmon特设a_u条件；四维正tester在q,t双零后仍本原，第三u异号/异阶满配对矛盾，原a不损。原全log/p首矩非零即整个通常Sha有限；非零仍欠。 [完整证明](results/R1082-an-inert-kolyvagin-prime-in-both-cm-fields-tests-the-entire-usual-sha-group.md)。

已证明：秩零E1/Q的usual Sel_m=0经PT给仅p relaxed的正β，和固定E7负点α在完整coefficient及δp/δ2 Kummer场上联合独立；可同选双惰q、pa∥q+1、d𝔭=1、d𝔭₂=0及两有限值本原。原生FS与全局配对迫参考κ′q在p处本原，真unram ring的log/p仍单位。保全部136/两32/完整Hall和Coleman常数后same-q反参考二阶=−(p+1)²WγW′/(4cγc0bγ^κb0^κ)，与原首矩同精度等价；原二阶非零未证。 [完整证明](results/R1082-a-study-relaxed-class-makes-the-companion-derivative-primitive-and-recovers-the-original-second-coefficient.md)。
