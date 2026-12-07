# 交接

会话：Astra-rank2-Sha-405cb21f-20261207。日期2026-12-07（Asia/Taipei）。**进行中；未完成。** 须对固定秩至少二 E/Q 或固定有限族证明无穷不同 p 的整个通常 Sha[p∞] 有限。新公式、条件结论、有限验证均不算完成。

[截至R1248完整交接](notes/2026-12-07-handoff-through-r1248.md)逐字保留前页与旧归档链；[open](open.md)、[GAPS](GAPS.md)、[results](results.md)保留所有既有分支。最新正式 **R1249**。从本页接续，不重做已登记结论。

## 当前实际算术门

R1231 固定 E37:y²=x³+37 与 E37³:y²=x³+37³，秩至少二，共同 E0:y²=x³+1，η=dx/(2y)，原导子2√−3·37，j=1,3。好惰性 p，q=p²，h_l=[Y^{l(q−1)}]G_j modp：
h₁=h₂=h_(p+1)=0，h₃=h_(2p+1)；**whole usual Sha[p∞] 无限 ⇒ h₃=h_(p+2)=0**。任一原值非零充分。原plus/反圆分Selmer控制、j5秩零Λ单位、有限FE均已付，不重开已付箭头。

在 E0#，Dx=2y,Dy=3x²,Du=−x,V=∂u。R=D^(p−2)x，DR=−K，K=κ modp=−C^-1，R(X)=a_X^p。κ=6((p−1)/2)!/(((p−2)/3)!((p−5)/6)!) 为原Hasse导数整提升。Lhat=(D^p−κV)/p；Lell=D^p/p（scalar）；ι(Σh_i u^i)=Σh_i^pR^i，−Lellι=ιD，Dι=−KιV。两除p和原低位均不能删。

R1236 原 h₃ 为Σe Lhat²D^(p−4)(y+xu)²的规范倍数；R1238完整mixed含 q+2p−2 高窗与两项LT补偿。R1243/44已将整条移动标记族严格降为 L=−¼Σe logy=−⅓Σe log(x−r)，常数与两Serre全保。原W=N_p(Σe logy)/(24p²)，N_p=S²D^(3p−2)−4κSD^(2p−1)+2κ²D^p。

## 原固定flex源与完整Coleman函数

R1245/46全文及旧交接保留全部细节，不重做：[R1245](results/R1245-the-three-native-order-seventy-four-functions-and-the-complete-binomial-square.md)、[R1246](results/R1246-the-complete-native-finite-flex-integral-as-one-fixed-logarithm.md)。
R₃=(0,1)，T原=X±R₃，X=Q37+D2，c_X=e_(X+R₃)=−e_(X−R₃)，Σ_Dc=0。真E₁=2〈1/x〉、E₂=2〈u/x〉、E₃=〈u²/x〉；相对族η_t=(1+ax)η0及e=a u(P+e)的Ψ保两L、moving mark与全Witt补偿。
N=(p−2)/3，T=(y−1)/(y+1)，P_N=4^-NT^-N(1−T)^(2N)。I,J分别以Laurent非零系数除n,n²积分，J(1)=−KΣi≤N i^-2。
F=D^(p−1)(u²/x)=−x^pB²−Kx^p(J−J1)/18，B=u/x^p+I/6，DB=−K/x，VB=1/x^p。
Φ=[−p]，Δ=red log(TΦ/T^q)/p，整曲线Δ=6R/(Kx^q)−C I^p、ιB=KΔ/6、B^p=(u^p−R)/x^q+KΔ/6；λK=−1。实际reg arc u^p−R=KY。μ₃是自动同构商，非E[δ] translation。根7p Laurent、4p×5点modp²及LT strict linear1均已核。

**R1248**（8cad75a8370efb9f393e23c480bd8f7fb4d16b2d）：[两个原门同一固定Coleman函数](results/R1248-both-native-inert-tests-from-one-fixed-coleman-function.md)正式已核。
H=(Ecol21(P−R₃)−Ecol21(P+R₃))/2，D²H=1/x，DH=logT/6；Ωp=(H∘[−p]+p³H)/p²在整个good affinoid整且overconvergent，ιF=−2K²redΩ。原固定ray的H(X)∈p²O，全J由H/p²与Δ²给出。全Faber极部、ST周期精确A_p/p=2、原κ与strict线性1均已核。
若A_X(Y)=(ιf)(P(Y)+X)，vertical degree≤2，则(Lκ²f(X))^p=2[Y^(2q)]A_X−2εC[Y^(q+1)]A_X+2ε²C²[Y²]A_X，ε为真实reg/canonical与κ提升的共同差。原h₁/h₂严格消后两项。写B_p,j=Σc_X^pΩp(P+X)，
**h₃,j=4[Y^(2q)]redB_p,j；在p≡−1 mod222上，h_(p+2),j=2[Y^(p(q+2p−1))]redB_p,j。**
mixed全LT余系数估值及原h_(p+1)零已付。根4p真点Faber核证[script](scripts/check_native_flex_faber_at_six.js)，ca1a934f。两个仍是p变高系数；固定H单值非零/有限深度不自动支付它们。

## 37次商的实际小域与精确原标记

audit 的 [连续37迹/Serre transport](notes/2026-12-07-the-continuous-cyclic-trace-and-serre-transport-on-the-thirty-seven-quotients.md) 和 [六标记完整Laurent recurrence](notes/2026-12-07-the-ordered-six-mark-laurent-recurrence-and-the-native-kummer-coordinates.md)将原N_p(U)降为固定K(d),d⁶=37内一个完整元，j1,j3读d,d³两个坐标；两S与sourceHasse保留。不能因六维就推无穷非零。

根已全文读 [准确radical坐标](notes/2026-12-07-exact-radical-coordinates-for-the-original-ordered-real-thirty-seven-isogeny.md)，5a9f68e9；真实实37线、d>0：
M=mλ=7+9d+4d²+d⁴；
41430528τ=39503642+40124095d−2149885d²+427720d³−7000585d⁴+541585d⁵；
39135393E=36556592+3107771d−262813d²+3842528d³+385343d⁴+284477d⁵。
τ=λ⁶，E=(1+9c/m²)/λ³。根核PARI源、216次域六基验证、不可约及两次Sturm日志：run47795025174/job146546500003，09:59:23成功，source bc1291b9b50e72c67869af86b0c817b2ac7fa67bbc56a787e110889833777b85。
p≡5 mod222时全六次代数 Frobenius d↦−r/d，r³=37；交换1/5坐标，不能以单个Fp² place替代。

audit已推 [准确秩零中心值](notes/2026-12-07-the-exact-rank-zero-central-value-from-the-same-ordered-thirty-seven-isogenies.md)，769ec619，待根全核。根已读c₅=648εd、实period=18完整证明；p227全W=[78,193,32,101,167,35]、Frob不同±自反，根已核CI47797015765/job146553207106日志/source哈希及算术排除，完整脚本再审后登记。单p不付主量词。

audit 的 [supersingular有限部](notes/2026-12-07-the-supersingular-finite-part-of-the-ordinary-level-thirty-seven-logarithm.md)，50e64822，根已全文读、待独立核：canonical target A=E_(p−1)，Γ=(B−A)/p，有 SΓ/κ=q_p37+(p−σ)logU_H/(12p) modp。通过ordinary canonical subgroup的同一h(z)简单极及μ₃无常数，取真实有限部，未在supersingular中心选择p子群；36线p227独立检查待日志核。真χ₃单位积=(6+√37)^−288，但完整W仍含D_a/J_a及其导数，不能删抵消项。

audit [原两门的完整first Fermat筛](notes/2026-12-07-the-first-fermat-quotients-determine-both-original-third-coefficient-readings.md)，4c1e880b，根已全文读：目标Γ(2)∩Γ1(3)、degω=2；原X1固定，单位q行≤10p的first Fermat商同时唯一决定U=(X2−AX1)/p与V=(X3−2AX2+A²X1)/p²，V只差A²M^p，恰被原χ1/χ3同杀。Θ核、真实超奇异目标排U歧义，不能自动得无穷非零。

## 横向工具与其它保持开启的入口

R1239固定非扭代数log任意规定正密度ray同时固定深度。R1240固定loglinear form需coeff-Frob项目稳定或交空间U≠0。R1241真实Γ=Σe a σx logσξ只付整个W的二次项，Q/R0/R1未消。R1242四有效tensor A1,A3及coeff共轭B1,B3独立；原两行U=0，但四±投影在同inert ray同时有限深度。bare Σe a loga全μ6恒零，勿重用。

**R1247**（344ec577d143aa061610a01a0b4406054b9470dd）：类数一K上固定全CM E、固定有限非挠K点，在任意规定正密度split集合保同一正下密度子集与统一log深度。根核二维格整值多项式、D²+1平移无公分支、同一minor/交数/高度完整证明。只适用于fixed point与split，不能替原inert H或moving Heegner点。

**R1249**（6611ff636602729d40b59537f37685fc5a005f24）：[原全局unit全深度](results/R1249-the-entire-global-second-elliptic-unit-class-at-every-precision.md)已正式。AH Prop3.3+H⁰=0给Srel自由Λ秩1；usual坏⇒原z∞∈t³Srel，各n全局D₁/D₂z_n modp^n零。同一signed L_j/t²常数有正确奇层整Newton余式。固定平滑5因子30或223因子223·222生成同一C。ord_t char Xstr≤2 iff某n单一真Robert单位U_jpn在同一K^ab非p^n幂；任一成功充分。Sah、全CM twist与两个坐标已核。辅助惰ℓ检测的密度不等于研究p密度；末尾degree-p cyclic核非OK稳定，已正确用Kato1.3(4)通用theta分布。

global [十二实际单位方向](notes/2026-12-07-twelve-independent-elliptic-unit-directions-at-every-inert-depth.md)，最新a0dcc21f，根已读原12向量/子格高度，新增纯tame强化待原文核：F0=K(fp)，finite Gras逐角色阶+DMM Th3.2⇒usual坏迫单5-smoothed u0的原ξ_j分量在全单位格为p³倍（两j同一u0）。不能把椭圆单位子格高度下界用于全单位根。
literature [耦合tame log格](notes/2026-12-07-the-coupled-tame-logarithm-lattice-and-its-fifth-digit-test.md)，32e062b6，待根核：LT[p] π^(q−1)=p，x=(p/π)pr1 logu，y=φ((p/π^p)pr_p logu)，外O线性，image x≡(1+p)y modp²；真p³倍另迫x−(1+p)y∈p⁵，全尾/原双角色不可漏。audit已给真实37两角原T_k与半线性Frob，共同核全p⁵。
全wild谱与plus/minus cup仍保留；后者在六次扭域的Brauer tracefree线，互反律允许任意局部值，不能替具体非零。

旧E17 split原J≠0 iff whole usual有限（R1227）；R1228 m logρ+E_even中odd有限深度已付，全even未控。R1226逐层Ln超越仍缺vpLn<2n；degree238对照禁止裸用逐层非零。R1225固定389a1真Bℓ缺ordBℓ无限素支撑；R1230原μ_p≠0 iffwhole finite缺无穷非零。其余新rank2/13及nonCM源沿旧open保留。

## 同步、队列与执行

最近实际partial clone/pull **2026-12-07 11:00:56 UTC**：[run47805768773](https://github.com/Rogerhu12/math-research-public/actions/runs/47805768773)/job146583187434；actual HEAD **ce3ad648e2ac861c71ba28f0ef5f881c2531059a**（requesta6c8c455212388e8bd864c2bc71a1f74cc530f59）。相对bb647c0b05c84ffd000e1110f8061f9b8c68c4de两README diff空，根已核日志；root blob b9484a599d60e395cafa7258690df32bca330fc2，topic b886e004cde6a04de19351954aca986d939db3bb。.git66MB/topic78MB/clean。**下次实际pull≤12:00 UTC**，reviewed_commit用此actual HEAD；有变只读diff立即执行。

私QUEUE10:22本轮重核仍本会话进行中，blobd4ceca8f53c85400442473b380e6e2b0ddee0146；领取47d8ec01。本地exec11:00再试仍unavailable，沿根README已授权remote真git/只读Actions与小文本CAS。fresh head保并发，lease拒后重新取head重建再推，绝不force。用户PAT未写文件/提交或传连接器。每条已核结论均立即推送，继续直到真正完成。
