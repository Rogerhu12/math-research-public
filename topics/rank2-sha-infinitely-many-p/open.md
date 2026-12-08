# 未解决问题与当前原始输入

会话：Astra-rank2-Sha-405cb21f-20261207。**主目标未完成，继续研究。** 固定秩≥2曲线或固定有限族，证明无穷不同p的整个通常Sha主部有限。

[截至R1266的完整open](notes/2026-12-07-open-through-r1266.md)逐字保留全部旧公式、研究笔记和归档链；[交接归档](notes/2026-12-07-handoff-through-r1266.md)保留执行与审稿历史。本页突出当前经过完整证明的强门，不撤销旧门，也不把有限校准、辅助素数密度或一个新的等价式当完成标准。

## A. 两条固定二次CM源的两个整窗口（R1260–62）

固定K=Q√−7，E_d:y²=X(X²+21dX+112d²)，d=±506。正rank≥2/root+、负rank≥3/root−，原有理点及2下降已证。χ±=χ7(v)χ±2024(Nv)，f2024δ，4,646,400全marks、2,323,200真norm；两globalunit及有限Gras/通常Selmer条件均付。共同模型上的Φ+(P+R)=Φ−(P)、2R=T0及φ−(t)=φ+(1/(ct))为全函数等式。

P(t)=1+at²+bt⁴，h=P^-1/2，I=∫h，J=∂tlogΦ，**f_n=[t^n]J(I/t)^−n−1**。这些是固定曲线的原系数，不能去掉I/t、换原点、删旧marks或只取一个primitive项。令q=p²,M=q−1,s=整个Sel_p维数，r=通常p∞ Selmer corank。
**R1262新整界**，每个充分大好惯p：
- 全l≥1：v_p(p^(l−1)f_(lM))≥max{s,(r−1)(1+v_p l)}。
- 全l≥0：v_p(p^l f_(p−1+lM))≥s。
第二窗口由真正外系数共轭T′=barρ^-1(1)产生；物理形式坐标/单位/旧marks固定。Euler Cartier行c_(p−1)=σ(c0 after externalσ)在残余finite Kummer上零。整缩放逆、完整JLK minors、全derived residual kernel及两smoothing unit均根/audit审通过。

rank2/root+坏usual⇒s≥4；rank3/root−坏⇒s≥5。所以同时坏要求
正第二窗口：f_(p−1),f_(p−1+M),f_(p−1+2M),f_(p−1+3M)分别p⁴,p³,p²,p；
负第二窗口：上述前四项及第五项分别p⁵,p⁴,p³,p²,p。
第一窗口同递减（从f_M到f4M/5M）。
**当前最短充分命题：任意有限素集外有p使正f_(p−1)非p⁴，或负f_(p−1)非p⁵。**
17dd1d34全split稿已根全文审，给v_p(f_(p−1))≥s对每个充分大split p和每个系数位：在𝔭取étale T，finite Kummer=0；drop另一整轴的primitive norm恰Φ(Y)/Φ([b^-1]Y)，CW行真Euler1−b^-p。两曲都有有理2扭，a_p偶且Hasse界排全部大异常，Euler皆unit。故与R1262惯素界联合，单系数门覆盖所有足够大素数。
成功时相应s≤3/4，R1252/parity给rank恰2/3及整个Sha[p∞]=0；两元固定族抽屉给一条固定曲线无穷p。这个横向非零未证。


**R1264：所有素数与固定形式输入。** split全部Hurwitz行还有v_p(m!f_m)≥max{s,r(1+v_p m)}（p−1|m）；缩放CW行v_p(p^(l−1)f_l(p−1))≥max{s,r(1+v_p l)}。同一个local vector在(p,X)^s∩X^r，均保完整norm Euler。
对固定R，令θ=t∂t，
**F_R=Σ_(j=0到R−1)(−1)^j(θ+1)^j[J(log(I/t))^j]/j!**。
这是完全不含p的固定代数系数级数；每个充分大p有 **f_(p−1)≡[t^(p−1)]F_R modp^R**。J偶、J0=0使最大需要的B阶为p−3，(θ+1)^j只乘原系数(n+1)^j不移动degree，故不漏B_(p−1)的p分母。
原充分命题等价地可用F4,+与F5,−的相应prime-index系数测试。固定母级数仍含完整椭圆积分I与log(I/t)，不自动是有理函数；其无穷prime-index非零尚未证明。

第一野p²层另有更强向量门：
z=y^M，R=O[(Fq,+)]，H(z)=M⁻¹Σ_tg([t]y)−g0=A z，m_T=Rz，g=DlogΦ。
**A∈I_R^s integrally**，故所有Σbar a_d d^(i+pj)=0(i+j<s)，及h_l=[Y^(lM)]g=0(l≤min(s,p))。
h4+或h5−任意一项非零足够完成该p，但其无穷非零也未证。有限层integral I^s使用exact augmentation和pI⊂I^p，不能倒推无限Λ中的I^s；无限层loc z仅已知I^(r−1)，exact finite-killing row给I^r。

指定ST Fourier原矩𝓜(g;s′)=∫O×<x>^s′dν_g，ord0 e_p有限且≥r；正m∈MZ有真值(1−(−p)^(m+1)/q)Ω_p^-m m!f_m≠0。真实p^k序列v(p^(p^k−1)f_(p^kM))最终=k e_p+c_p。常数与开始处依p，正权Euler product非零未给e_p跨p上界。

## B. 真normal rows、完整二次补偿与仍需的高精度非零

R1261原mass J0正常阶为2/3，正ψ⁵和负ψ⁷非零均严格证明。R1266用真正Tsuji canonical universal lift而非任意横导数，给m=l(p−1)、j=l−1,l的整行
**v(m! GM^j f_m)≥s**，完整physical unit/外σ/全old marks保留；原flat-b **∂af_low∈p^s**。
固定高motiveV_h=ρ^(h+1)barρ^-h的CEGM双AH有限核给v(f_((h+1)(p−1)))≥rankBK(V_h)。Tsuji global center零→augdet奇异直接给positiveBK rank；JN parity在7 supercuspidal适用，故f_(2p−2),+∈p、负∈p²。

同一CM中心strictY可整延到L=Y+(U/p)Yp+O(Yq)，relativeCartier逐剪切付所有pk分母，U是实际eigen正规坐标。KS k(U)∈O[[U^(p+1)]]×，projected connection起U^p；h<p的GM等unit·h![Uh]。
令J_i(U)=[Yi]∂YlogΦ_U，则
**v([Ul]J_l(p−1)),v([U^(l−1)]J_l(p−1))≥s−l+1**。
这是原s的两条对角；固定V_t另有v([Uh]J_(t+1+h)(p−1))≥s_t−h，s_t属于另一个motive。正V2/负V3在全部大惯p由既有contactunit给s_t=0，不能移用到原E。原mass高normal jet所在对角不同，尚未转成原s上界。

**R1266完整二次窗口已经算清，勿再重复。** c1dd fullW/h同读n=2p与3p−1，两个poly端A+B t²原样保。全PF含每个oldmark acceleration：
4(Δ∂a²+2a∂a+1/4)(dt/w)=d[t(1−bt⁴)/w³]；
κ=5/(14d)，κ′=201/(98d²)，KS_h′/h=2a/Δ。
三个nonbranch项精确写成GM² f_(w−1)、λGM f_(w−p)、λ²f_(w−2p+1)；整体除2p有同界。四branch term的完整primitive为−h(A0+B0t²)，其中2L_r=A0+B0r²，L_r=½Σm_i(vi−r′)²/(ui−r)。

余两端也不是新的横向同余：**D²A=A0，D²B=B0** 在原reciprocal ray恒成立。证明用S=F_p、DS=k=ΔD/2、S(T)=a_T^p（完整ζ加法），F_(p−2)=(S³−3Sx^p−2yp)/(3k²)。全residue及t每fiber两个P,B−P同时保，给D² f_(p−3)=A0−Z，Z=Σm vi²/ui；reciprocal A0+C^-1 B0#=Z完成另一端。单个固定cubic EK值可非零但完全被端部补偿；不得再用矩阵rank或其单项Euler product当目标突破。

任固定d0≥1,b0≥0有完整fixed-strip公式
**k^b0 f_(d0p−b0−1)=−b0!Σm_PH_(d0,b0)(P,a_P)^p modp**。
H由fixed Kronecker coefficients及保持U=A−ζ_c的导数构造；δ真CM恒等式付所有bounded Frobenius coefficients。只覆盖固定负offset和modp，不能当p⁴/p⁵信息。立方W3的全部poly ends已由(d0,b0)=(2,3),(1,2)固定描述；Z在固定范围所有i≥2的[z^(ip)]均p整，单z^p需正规化。
**R1267全两窗口已正式齐全。** K(z,v)=Σ全部m_TΘ_−T（每旧t的两sheet均计），Q_j=j![v^j]exp(Zv)K(z,−2v)固定椭圆函数；
**(ΔD)^j w^(1−j)W_j=σQ_j** 全函数modp，含每个poly/branch/常数。Faber与generic Cartier在一个fixed足量tame集比较，pole bound不依p。strictY在Zp由LT tangent1唯一性降下。
任何fixed Lp范围原 **ΔDg0=−(Z−b_pz^p)+d1z^p**，没有独立3p/5p等项；δ真endomorphism与全LT导数modp²控制，v b_p≥−1。取真实d1整lift，hatb=b_p+lift d1，两个完整readers：
(ΔD)^k h_(k+1)=k![z^((k+1)p−1)v^k]exp(hatb z^p v)σK(z,−2v)；
(ΔD)^l h′_l=l![z^(lp)v^l]同式，均在原integral combination形成后modp。
heat精确 **[z^n v^b]σK=m! GM^b f_m^σ/(n!b!)，n=m+b**。第一reader的ratio为punit，第二恰1p分母、b0质量零；所有项对应原GM^{l−1}或GM^l，界分别s−k/s−l。因此h4+/h5−等没有偷偷留下另一motive的fixed critical unit；要控制的是同一原GM leading combination。没有援用ordinary-only theta整性。
### R1269：跨第p阶的两条真正原normal门

完整证明见[R1269](results/R1269-integral-high-gauss-manin-rows-full-local-cartier-hecke-and-native-normal-coefficients.md)。增强symplectic frame上R整，Tsuji每local unit mass为整holweight1；SS受限幂R^p=−uF、sl2给R^(h(p+1))M≡u^h(h!)²M，fullΓ权回原ω。故 **v R^(h(p+1))M≥s**。

在原整U和Hodge帧m(U)=Σm_n U^n中，horizontal e=A E0+B F0，τ=B/A、K=A²τ′。A,τ/U仅(p+1)倍阶，整connection给degree i(p+1)至多i个p分母；inverse/composition同界。全divided operators在所有local units的系数三角：
R^n f/n!=K0^-n f_n+Σ_i γ_(n,i)f_(n−i(p+1))，vγ≥−i。
原native两行及归纳得 **v m_(j(p+1))≥s−j，v m_(j(p+1)−1)≥s−j+1**（固定j/alllargep，亦1≤j<p−1）。

后一条的增强来自真正全local Cartier–Hecke，而非仅原global Φ的Hecke eigenvalue。physical F=Qp²，原完整weighted divisor/rigidifiedΦ降在F，Norm[-p]Φ=Φ；个别oldmarks仍可在未分歧H。全local canonical lift同样norm固定，任意complete subgroup基的唯一性由finitefree trace modmaximalideal纯不可分给出。全degreep quotient norm与真正quotient lift一致，p+1 subgroups完整计数使T_p M_(φv)=0。relative Cartier formula由两个Tate q-exp terms及RR/finiteflat trace÷p连续延到所有local germs，aux fine N=p+1仅分开Frob点。e_ωp下j<p derivatives exact0，故Cartier读取m_p；相对Frob和diamond位置x=d_p^-1F(y)配准得 **m_p≡0modp在整个local模**。

因此λ=R^pM/(p p!)为原conjugate角色整行；pλ残零，appended原usual determinant给 **v m_p≥s、v R^pM≥s+1**。不得再把λ残余自动当finite-killer。高conjugate行只须乘p^(j−1)，残余唯一可能项是m_p，故归纳提升一位；第一class仍需p^j。

完整central root号为(-1)^n w_E；n=j(p+1)为偶、另一class为奇。当前新的最短normal充分门为：
**无穷惯p使正m_(p+1)非p³，或负m_p非p⁵（负raw R^pM非p⁶）**。
正J=p、负J=p+1是sign强制exact0，不能当测试。上述真实sign+值的估值频率尚未证明。global正在付fixed holweight k的R^(p−k+1)↔T_p Z完整读取如何进入原two digits；仅另一个tame角色unit不够。相对nilpotent Faber及跨Frob高U项同时继续。A节allprime f_low门仍有效。

R1265全cyclic/Igusa/Drinfeld原式见正式全文及归档：cyclic leading raw角非native；Selmer迫两normal residue classes而未杀m_2/m_3；Igusa Cartier高unit仍在r0类；非normalizer Drinfeld unit不等原CM evaluation。所有全标记、1p cyclic cofactor和canonical双零轴已确定，不重复以函数独立或某邻居非零替代原点。

## C. 固定E24：完整原配对与一个指定的 global K₂ 类

R1263以及[R1268完整证明](results/R1268-complete-e24-pairings-a-fixed-cubic-flex-and-one-global-k2-class.md)保留原E24↔E′−648同rank2类、72/2592全部marks、432Q轨、同一个Q有理U。U(O)=U(E2)=1、U(−P)=U^-1、Norm2=Normδ=1。所有大惯p原单列自动p²，原非p³即可整个usual Sha[p∞]=0。

原全Faber五位、同一π、BK高轴及norm losses已付。固定母h=8W−17+9/W和primitive18 B*完整𝒯回U^-2/U^-3；同T Steinberg仅−3{2,U}，其constant2原native角全消。真正独立第一槽UR保完整U，DlogUR0根全432/2592计算71非零；它能读原深位，但未证明深位存在。R1263 six EDS完整求和、Weil ξ=ω²Ψ_(N−barω)/Ψ_(N−ω)、每个ν、幂剩余、432轨及2/3全p可除见原结果。不能拿单一primitive divisor替代完整和。

### R1268：已经付完的几种原全改写

全quadratic half-orbit严格回 (J/M)e1logU，J≡−2p²(1+2p q_p2)modp⁴。它只乘原unit，不给独立深位；不能凭未证的非Wieferich频率关闭本题。
全cyclotomic Weil norm fibres保全部闭点及degree；mixed E2/Eδ六值是固定global units，三个cubic共轭秩2，但尚未由此隔出原native high component。
B=(22,100)的固定Q有理division ratio d_m=h(p^mB)/h(p^(m−1)B)给两个全互反和：后一和的观测p阶严格降到≤p^(m−1)，p^k精度原样保留。H仍在Cm，完整和非零未证。

固定Q=(97,−955)、F=Q(E72,[72]^-1Q)、σ=Frob71，定义T=−4(σ²−1)Qtilde。T∈E6\G且σT=T；指定Frob共轭类中的每个p选择同一place，T∈Qp，Tbar=[(p+1)/18]Qbar。Dlogh(T)mod71=60，故真正first-test slope在全部大study p为unit。原rational marks与±T的p^k近似保完整local cup。div(g)=6T−6O、proper K3{g,H,Ua}把原配对变为两个global units，6是punit，所有支撑/常数/原fielddegree均付。

### 最紧的固定三阶版本：指定端 iff 一个 global class

取R=[4]T，x_R³=2592,y_R²=1944，R∈E[3]\Eδ，h(R)=1，Dlogh(R)非零（71=24）。
设t=3x_R/y_R，则t⁶=2/3，D0=K(t)是六阶Kummer扩域。全Gal共轭正是[λ]R（λ∈μ6）。精确ι(x,y)=(t²x,t³y)送E′至rankzero E_-432、送R至(12,36)，并有
h_E′(P−R)=h_E_-432(ιP−(12,36))。
**这一同构只付第一槽；第二槽仍原E24的U。**

N=p^m，M=p²−1，L_m=K(E′[N])，C_m=KµN，B=D0 C_m，J=D0 L_m，ζ=e_N(P_m,ωP_m)。定义
𝒟(X)=∏_{±Y,e_N(Y,ωY)=ζ}(xX−xY)，
Dhat(X)=𝒟(X)^2592/∏primitive72 A 𝒟(A)。
对γ∈Fq×取a∈6O、amodpγ，Ua(X)=U(ap^(m−1)X)。proper reciprocity在全部divisors给
**2592 Cor_J/B{h(P_m−R),U(γS)}
=−Σ_{[ap^(m−1)]Z=A}m_A Cor_B(Z)/B{Dhat(Z),h(Z−R)}**。
两腿都是global units，包括2、3和p；normalizing constant由完整WR乘积1消。不同a的左边相同，因为p^mP_m=0。sum over γ与Teichγ^-1/(2592M)给原全class B_m,k(R)，全第二槽、output Weil方向、外系数嵌入均保。

Norm-one Galois旋转完整移槽并重排γ给 **B_m,k([λ]R)=λ B_m,k(R)**。D0在study p分裂、C_m/K只有一个全分歧p端，故B恰六个p端而其localizations都是unit倍；非p端两units的Hilbert符号为零，complex也零。degree2 norm-residue与BHN injection（外O/p^k是free）因此给
**B_m,k(R)≠0 iff 指定原place v0的localization≠0**。

剩余充分命题现可准确写为：**无穷不同study p，在m≥3,k=3时，上述完整B_m,k(R)不为零。** 由R1252/58即s≤3、整个usual Sha主部为零。rankzero first test、正密度Frob类、global两unit表达、所有p端等变，均未单独证明这个primitive命题。

接续输入：lit在E37³原rank2源上使用E1的fixed quadratic first test，把原两槽共同corestriction落实至阿贝尔域；必须证明实际cup comparison，不能仅匹配Artin角色，也不能分别Norm两槽后再cup。该路线现已正式登记为R1270，具体原primitive命题仍开。



### R1270：E37³ 的实际阿贝尔下降与精确 Weil 形式因子

完整证明见 [R1270](results/R1270-an-abelian-quadratic-descent-the-complete-e37-pencil-and-the-exact-weil-fibre.md)。原u不变，第一槽来自K√37上固定E1六阶函数V或r_-1，Cor{v_m,u}两p端反号、非p端零；进一步实际下降到Q(√37,μN)或Q(√−111,μN)，选择由(37/p)决定。指定原p端非零 iff 这个全局K₂/pᵏ类非零。k≤3的无穷非零是足够门，尚未证明。

全order74数组严格等于固定r_a pencil全和，并保原(25+ω5)/3、1/7776及physical Frobenius；joint quadratic transfer允许P1、P2两个不同点，不能分别norm两腿或只保对角。

原Weil函数C_N=ω²Ψ_(N−barω)/Ψ_(N−ω)在O的约化阶恰d_m=(p+1)p^(m−1)；唯一形式Weierstrass因子精确识别原norm-one fibre。其他局部因子仍贡献tame标记处的全值。待证是实际p³精度的圆单位/原杯积比较或无穷primitive，不是识别一个形式因子。

## D. 其它原输入继续开启

以下各条的全部公式及证书逐字存于[截至R1261 open](notes/2026-12-07-open-through-r1261.md)及其更早归档。当前较强−7门不使它们失效：

| 原输入 | 已付的完整门 | 尚未证明的横向命题 |
|---|---|---|
| R1259 d11、K−7 | 全2400marks/1200norm；原两坐标七项、low log²、high O(p)、g1=0 | 无穷惯p使正p⁴/p⁵门失败 |
| R1251/53/54/56 E37/E37³ | 真第三/第四位、Euler/Gauss/Cauchy、全ODE和E2迹、全部p分母尾；根全系数复算 | 无穷study p原完整第三/四位至少一条非零 |
| R1255 BSS最小阶 | 同原finite Gras/Stark/KS；s=2 iff某辅高β或两辅低x非零；单辅低x恒零 | 排r≥3时全≤2辅消，不能以给定p条件Cheb密度代替 |
| E17 ordinary，R1227 | 原J非零iff整个usual主部有限；真同一个single-orbit全尾/固定g代数迹实现 | 无穷p同原全迹非零；独立负矩、正权或逐层超越不代替 |
| R1219–21 E289 | 完整原迹与所有深位 | 无穷p v(M0,p)<5 |
| R1226条件均值 | 每层原L_n超越，log(1+p)J−L_n∈p^(2n) | 无穷不同p各有v(L_n)<2n；反例已排单靠超越 |
| R1235–48原标记/p-curvature | 全fixed family/divided operators/74marks Ω、完整尾、原normal方向 | 原值的统一低深度非零；有限维或最高系数非零不足 |
| R1225 389a1 | 真Bℓ∈kerN/(σ−1)²，p^a∥ℓ+1、p^b∥ord Bℓ且b>0⇒p^(a−b)Sha[p∞]=0 | 实际ordBℓ含无穷不同素；阶无界或无穷ℓ不足 |
| R1230实际Heegner标量 | 原μp非零等价usual有限；全球互反及全标记归原 | 排无限零分量 |
| 非CM Ota：原2同源及−47/level11 | 全Farey/Newform二次系数/坏11/四divisor卷积，Baker–Harman大因子供p | 无穷q的完整B_E(q)非零modp；尾相消仍未控 |
| R1102–12/R1154固定全辅射线 | 同adelic标量、交替形式、小高度单位跨p非幂 | 指定原角色与末端导数隔离后无穷非零 |

已关闭且勿重做：一次七邻八曲线全rank0；两步37居中迹消原导数；任意Hecke回归仍须保old全和；双逆角改变零质量。所有新结论先完整证明并立即推送，完成前持续推进。

## E. 固定秩二曲线的原立方杯积、定四元数矩及不定 Heegner 点格（R1280–R1290）

取 $E=E_{-648}$，与有理秩至少二的 $E_{24}$ 有三同源。对充分大好惰素 $p$，$A=E_{-72}$、$B=E_{-8}$ 分别给固定的秩一与秩零参考。原 Rubin 商 $R=\mathscr L_E/\mathscr L_B$ 的二次项 $r_p=[t^2]R$ 能由固定纯三次域的两处 Brauer 类、任意精度有理迹以及定四元数原测试向量的未平方一阶矩读取。证明与所有归一化见 [R1284](results/R1284-the-real-cubic-cup-quotient-and-rational-character-traces-at-all-precisions.md)、[R1288](results/R1288-a-fixed-denominator-positive-integer-trace-of-the-original-first-layer.md)、[R1289](results/R1289-the-signed-quaternionic-first-moment-of-the-original-cubic-cup.md)。

[R1290](results/R1290-odd-layer-heegner-derivatives-on-one-fixed-rank-one-curve.md) 把两个原有向 Heegner 点系运到同一 $A$。每个奇层 $n=2h+1$ 的真全局点格 $S_n$ 由参考 $y_{E,n}$ 生成，其迹为 $p^h S_0$。整商 $F_p$ 满足 $y_{B,n}=F_p(\gamma)y_{E,n}$、$F_p(0)=0$，且 $r_p$ 与 $F'_p(0)$ 的有向二次范数相差已知非零因子。首层参考曲线的整个通常主部为零。其余曲线的主部由各自的原类判断。

**未解的横向命题。** 无穷个不同的惰素 $p$ 各有一个奇层 $n$，在 R1290 的实际群环导数读取中，$b_nP_0$ 模 $p^n$ 不为零。它等价于这些 $p$ 有 $F'_p(0)\ne0$，于是固定 $E$ 的整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。已证的参考点格自由、首层整迹为正和有限角色的几乎处处非零，都保留了这一横向一阶问题。


## F. 原定四元数有向两邻与全深非消失（R1292、R1298、R1306）

取上一节的 $E=E_{-648}$、$A=E_{-72}$ 及原旧向量 $f$。对充分大的好素数 $p\equiv5,23\bmod24$，原环类 theta 分支的一阶导数 $Q'_A(1)$ 非零足以推出整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。任一这样的 $p$，若有 $r\ge1$ 满足
$$
 S_{2r}\not\equiv0\pmod {p^{2r-1}},
$$
则 $Q'_A(1)\ne0$；每个非零 $Q'_A(1)$ 也有如此的 $r$。这里 $S_{2r}$ 是范数 $p^{2r}$ 的原有向球和，归一化满足 $S_{2r}\equiv(-p)^{r-1}Q'_A(1)\pmod{p^{2r-1}}$。[R1292](results/R1292-the-two-toric-packets-and-one-algebraic-logarithm-on-all-native-quaternion-spheres.md)

首位可用 [R1306](results/R1306-the-oriented-two-neighbor-cauchy-formula-for-the-original-cubic-first-digit.md) 的实际两邻 Cauchy 核 $J(s)=(s+1)/(s-1)$、$J(1)=0$ 读取。两条边的顺序、原 tame 角色、$\Gamma$ 等价类及各 $1/N(a_y)$ 均进入系数。固定曲线 $A$ 上的单留数给同一全深一阶值的另一个表达。[R1298](results/R1298-the-original-cubic-derivative-as-one-residue-on-a-fixed-elliptic-curve.md)

**待证命题。** 对无穷个不同的上述 $p$，存在可随 $p$ 变化的 $r$ 使原有向球和通过全深判据。首位非零是充分条件；首位为零的素数仍可由较深球和判断。当前欠缺的是对这个固定旧向量的横向非消失。


## G. 同一原曲线的双型整数迹与真实晶体留数（R1316–R1339）

本节推进 E 节的同一固定 $E=E_{-648}$（三同源于 $E_{24}$），同时覆盖充分大的普通与惰素；没有改成另一权值或另一椭圆曲线的类。令 $\epsilon=(-3/p)$、$m=p-\epsilon$。在 [R1333](results/R1333-a-fixed-sextic-integer-trace-for-both-types-of-prime-in-the-original-heegner-test.md) 的固定六次数域、固定整数微分递推中，$a_n$ 是一个完全不含 $p$ 的整数序列，且
$$
 m!h_{B,m}=\frac{\beta\,a_m}{864\cdot72^{m-1}},
 \qquad \beta^6=1944.
$$
所有六个物理分支及其相对符号已经保留。若本曲线的整个通常主部无限，则
$$
 p^{\,2+\mathbf 1_{\epsilon=-1}}\mid a_{p-\epsilon}.
$$
因此一个直接的充分命题是：任意有限素数集合外，存在好素数 $p$ 使这条整除失败。可以只使用其中一种分裂型。单素数 $71$ 的完整校准和全局非零的多项式均不证明这个命题。

还可使用原有的全深 $F_p'(0)$ 检验，不必强求第一位失败。[R1335](results/R1335-the-moving-upper-band-and-all-fixed-offset-limits-of-the-six-heegner-moments.md) 已计算全部移动高指标带及其可求和的第一阶极限；[R1338](results/R1338-the-negative-finite-parts-and-both-prime-power-heegner-readings.md) 已给三个真正正负权读数及最终非零的原参考。它们读取同一 $F_p$，没有增加独立的未知一阶导数。全部参考非零仍不决定原分子的消失阶。

### 全部两位现在只有一个真实源 Frobenius 输入

在固定源族 $\mathcal E_t:y^2=x^3+tx+1$、$\Delta=27+4t^3$ 上，用真实相对晶体 Frobenius
$$
 (\Phi\sigma^*\omega,\Phi\sigma^*\eta)
 =(\omega,\eta)F,\quad \sigma(t)=t^p,\quad
 N=F_{21}/p,\quad D_\Phi=F_{22}.
$$
两者整，$\det F=p$，$D_\Phi\bmod p$ 是实际 Hasse 多项式。[R1339](results/R1339-the-complete-heegner-residue-from-one-relative-crystalline-frobenius-matrix.md) 确定原物理单位 $g_p$，使
$$
 Q=-6N/(g_pD_\Phi)=\tau^\epsilon+O(t^p)
$$
是特征零等式，并证明
$$
 m h_{B,m}
 =\operatorname{Res}_P Q^{\,1-\epsilon p}f(t)\,dt,\qquad
 f(t)\,dt=dL_B,\quad f\in t^2\mathcal O[[t]].
$$
特别，原模平方读数保留完整 $Q$ 的有理部分及
$1-\epsilon p\log(t^{-\epsilon}Q)$。相对 Frobenius 的模平方代表有 $O(p)$ 的极阶和次数；清除分母后，[R1336](results/R1336-the-complete-two-digit-heegner-residue-at-one-fixed-two-torsion-target.md) 将全式送到一个固定覆盖及两个固定次数多项式的指定最高系数。

尚需证明的是这个指定原留数无穷次不被 $p^2$ 整除，或由其全深版本证明无穷个 $F_p'(0)\ne0$。固定晶体的特征根非零、有限维性、非零的整体模形式、任意另一点或另一系数均未给出所需结论。

## H. 高斯四分支与实际单位类（R1331、R1334、R1337）

固定 $E=C_{34}:y^2=x^3-34^2x$、$B=C_3$ 和 $A:y^2=x^3-102x$。[R1331](results/R1331-four-ordinary-cm-branches-and-a-nonsplit-gaussian-rankin-lattice.md) 给出 $E$ 的两个独立点、$B$ 的解析秩零和 $A$ 的解析秩一；后者的实际导子与纯整数区间证书均完整。对完全分裂于 $\mathbf Q(i,\sqrt[4]{34/3})$ 的素数，四条实际普通 CM 分支、共同 BF 底类和非分裂 Rankin 格已比较。

[R1334](results/R1334-the-gaussian-twisted-diagonal-unit-and-its-original-rankin-obstruction.md) 的完整权 $(2,2)$ 类给固定非零单位 $b$，是 $101+10\sqrt{102}$ 的非零代数倍；它在两条修改格上的指定连接像非零。[R1337](results/R1337-the-same-gaussian-rankin-unit-in-the-split-elliptic-unit-tower-and-its-two-exceptional-derivatives.md) 进一步给真正全塔、有限角色的两条 Katz 首导，以及三个全局二阶椭圆单位类组成三维原单位空间的一组基。全部比较都在原类上完成。

这仍留下具体的扭曲问题：有限角色 $\chi_{102}$ 的非零底层或二阶类，必须通过真实全塔与原投影，送到 $\bar\psi_E$ 分支的第一个允许派生类，并控制该类在无穷多个研究素数处非零。该分支的底类因秩至少二已经为零；把有限角色的底类、两个权值的系数或另一个 tame 惯性分量直接等同，均不能作此证明。


## I. 同一高斯秩二曲线的原圆分首导出类（R1343、R1344、R1347）

固定 $E=C_{34}$、$B=C_3$、$A:y^2=x^3-102x$，令 $D=\mathbf Q(i,\sqrt[4]{34/3})$。对充分大且在 $D$ 中完全分裂的 $p$，在权一交点保留独立的圆分变量 $t$。两条 CM 分支上真正的 Beilinson–Flach 类在有理圆分 Iwasawa 上同调中满足
$$
 Z_+^B=Z_-^E=0,\qquad
 Z_+^E=k_+U L_B z_E,\qquad Z_-^B=k_-U L_E z_B.
$$
这里 $z_C$ 是 $C$ 的原 Kato 类，$L_C$ 是普通圆分 $p$ 进 $L$ 函数，$k_\pm$ 非零，$U$ 保留平滑、坏素 Euler 与普通化因子并在 $t=0$ 可逆。令 $s=\dim H^1_f(\mathbf Q,V_pE)$。有理 CM 主猜想和全局对偶给 $\operatorname{ord}_t z_E\ge s-1$ 及 $\operatorname{ord}_t L_E\ge s$。由于 $s\ge2$，四支的全局底类均为零。其首导出由一个指定的全局类
$$
 d_p=(Z_+^E/t)|_{t=0}\in
 \mathbf Q_p\langle(-2,48),(-16,120)\rangle
$$
控制。另两普通分支的首导出，在同一 Ohta 基上分别是 $i d_p$、$-i d_p$。因此若对无穷多个上述 $p$ 有 $d_p\ne0$，则固定 $E$ 的整个通常 $\Sha[p^\infty]$ 在这些素数处有限。[两次权二单位特化](results/R1343-the-two-teichmueller-unit-specializations-on-the-original-gaussian-rankin-families.md)；[整 Ohta 模块](results/R1344-the-integral-ohta-module-and-its-two-weight-one-fibers.md)；[圆分上同调恒等式](results/R1347-the-cyclotomic-beilinson-flach-classes-at-the-gaussian-weight-one-crossing.md)。

至此在秩二权处已识别原类及其足够阶数。尚需控制的是 $d_p$ 在无穷个不同 $p$ 处的非零。两个权二 Teichmüller 单位和有限 Artin 特征中的三条独立全局单位均已有非零证明，它们在相应权的非零尚未限制此权一首导出。立方曲线方面，新固定秩零、一、二包有完整的两个五进环面投影；第一壳的 Frobenius 迹则把原 $F_p$ 的消失阶识别为其完整原函数可继续积分的次数。两项都保留指定原系数的跨素数问题。[固定立方包](results/R1345-a-rank-zero-one-two-cubic-cycle-and-both-complete-five-adic-toric-projectors.md)；[积分阶](results/R1346-the-first-shell-frobenius-trace-and-the-exact-primitive-order-of-the-original-heegner-quotient.md)。

## J. 原高斯反圆分导数、两个单素位方向与通常有限性（R1348–R1351）

固定 $E:y^2=x^3-34^2x$、$K=\mathbf Q(i)$ 及 $D=K(\sqrt[4]{34/3})$。对每个充分大且在 $D$ 中完全分裂的有理素数 $p$，取原权一交点的正 CM 分支，让权变量及圆分变量独立。在其秩二全局分量 $Z^m_{+,p}$ 上，$\partial_a$ 是两变量对应的反圆分切向，$\partial_P,\partial_{\bar P}$ 是 $K$ 的两个单素位方向。已证明
$$
\#\Sha(E/\mathbf Q)[p^\infty]<\infty
\ \Longleftrightarrow\ \partial_a Z^m_{+,p}\ne0
\ \Longleftrightarrow\
  (\partial_P Z^m_{+,p},\partial_{\bar P} Z^m_{+,p})\ne(0,0).
$$
二下降给 $E(\mathbf Q)$ 的秩恰为二。两变量原类在完整全局上同调中等于一个中心可逆因子乘真正椭圆单位类，后者由全局复形的带符号极大子式向量表示。若 Selmer 维数大于二，所有一阶导数都消失；维数恰二时，两个独立点的反圆分混合高度给非零的原反圆分导数。这补上了仅有圆分充分条件时缺少的逆向。现在须证明上述**同一个反圆分导数在无穷多个不同 $p$ 处非零**，或在其他固定秩至少二曲线或有限族上建立同样的无穷性。[两个单素位 Bockstein](results/R1348-the-two-one-prime-bocksteins-and-the-strict-gaussian-height-line.md)、[两变量原类及充要条件](results/R1350-the-two-variable-beilinson-flach-class-and-the-first-anticyclotomic-derivative-at-the-gaussian-crossing.md)。

第二个诱导域 $\mathbf Q(\sqrt{-102})$ 上的反圆分 Bockstein 已缩至一条奇异 Kato 列与一个局部有限类的对数；其非零及超过两个有理点的 Selmer 方向仍需控制。固定立方曲线 $y^2=x^3-648$ 与 $y^2=x^3-200$ 已有同一个判别式五四元数球上的原四阶比值，完整二阶或三阶矩提供有限族途径。R1352 已正式登记；完整的五处、二处旧测试与两个 CM 域给同一原系数，第七项已经非零，目标投影下的原二阶、三阶矩仍待证。[第二诱导域](results/R1351-the-singular-kato-column-and-its-finite-local-point-in-the-second-gaussian-cm-field.md)、[两条秩二曲线](results/R1349-two-rank-two-curves-in-one-fourth-order-toric-quotient-of-a-fixed-rank-zero-newform.md)、[R1352 完整证明](results/R1352-both-cm-fields-in-the-actual-old-test-for-the-fourth-order-toric-quotient.md)。

## K. 高斯有限射线单位的两个局部指数

仍取原固定曲线 $E=C_{34}$，以及在 $D=\mathbf Q(i,\sqrt[4]{34/3})$ 完全分裂的充分大素数 $p=P\bar P$。令 $U_{E,p}$ 为其原 CM 椭圆单位在有限权 $(1,0)$ 的 Teichmüller 特征分量。记 $d_{\rm et}(p),d_{\rm ram}(p)$ 分别为 $\bar P,P$ 处在各自整 Kummer 格中的深度。对每个这样的 $p$，两个局部对数均非零。若整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 无限，则必须同时满足
$$
                 d_{\rm et}(p)\ge3,\qquad d_{\rm ram}(p)\ge4 .
$$
在 $\bar P$ 处，对数除以 $p$ 后计深度；在 $P$ 处，Teichmüller 特征的对数整格由 $\rho$ 生成，其中 $\rho^{p-1}=-\psi_E(P)$。这两个归一反映的是不同的局部群。无穷多个不同 $p$ 违反其中任一不等式，就可在这条固定曲线上达到目标。[原两单位的固定 Brauer 目标](results/R1354-a-fixed-real-quadratic-brauer-target-for-the-two-gaussian-elliptic-unit-families.md)。

R1358 与 R1360 的完整源稿把 $d_{\rm et}$ 的前三位化为同一椭圆曲线上固定旧挠点的留数，导数阶仍随 $p$ 变化。R1361 证明 $d_{\rm ram}=v_p(H_P(0))$，其中 $H_P$ 是 Coates–Liang–Sujatha 的原单素位整幂级数；其通常 Selmer 中心是参数 $p$。这给出了与经典临界值的精度比较，也解释了分歧端的一位额外整除。三项均已正式登记。目前没有证明指数在无穷素数上越过上述阈值。[R1358 三项公式](notes/2026-12-08-the-three-integral-ordinary-norm-terms-in-the-gaussian-finite-weight-unit.md)、[R1360 旧点留数](notes/2026-12-08-a-third-kind-kernel-eliminates-the-gaussian-etale-orbit-to-every-finite-precision.md)、[R1361 分歧端完整比较](notes/2026-12-08-the-ramified-coordinate-of-the-gaussian-finite-unit-and-the-one-prime-value-at-zero.md)。

对 $y^2=x^3-648,-200$ 这一固定族，原交叉旧向量为零，二阶测试只剩一项混合矩，三阶仍给至少一条曲线的充分条件。需证明同一旧投影下的完整矩在无穷个研究素数处非零。第二高斯诱导域的原环面函数已证非零；当通常 Selmer 维数为二，其原类在该反圆分变量下为正偶阶，这一方向的一阶导数已经消失。[R1352 两个 CM 域](results/R1352-both-cm-fields-in-the-actual-old-test-for-the-fourth-order-toric-quotient.md)、[R1355 混合二阶矩](results/R1355-the-crossed-old-vector-and-the-mixed-second-moment-of-the-two-rank-two-curves.md)、[R1356 偶阶与严格直线](results/R1356-the-parity-and-leading-strict-line-of-the-second-field-beilinson-flach-classes.md)。

R1357、R1359 两份源稿已由根代理通读，正在独立复核。两次 Cartier 运算把原混合读数送回同一新形式的标量。在两个权一延拓上，三个较低位置为零，原矩只在两个扩张变量同时出现的位置。固定七处两类项分别给 $-5m/7$ 与 $5m/7$，其和抵消。两个扩张分别不能提升，尚不足以断定原标量 $m$ 非零。[R1357 两次 Cartier](notes/2026-12-08-both-cartier-operations-recover-the-original-newform-and-its-supersingular-scalar.md)、[R1359 两个权一延拓](notes/2026-12-08-the-two-weight-one-supersingular-extensions-and-the-complete-mixed-hecke-split.md)。

## K. 固定秩二曲线的一列临界值（R1362–R1372）

取 $D:y^2=x^3-648$，$R_0:y^2=x^3+5625$，以及充分大的素数 $p\equiv11,17\pmod {24}$。令 $H_C(n)$ 为 R1371 在固定 CM 周期与完整旧特征下定义的双 Eisenstein–Kronecker 对角系数，含 $(n!)^2$。固定辅助素数 7 已给出两条特征零中心值在所有充分大 $n\equiv0\pmod6$ 非零。研究素数自身还满足下列精确等式，其中 $\widetilde a_p^*$ 是首环面矩的完整整代表：
\[
 v_p H_{R_0}(p+1)=0,\qquad
 v_p H_D(p+1)=2+2v_p(\widetilde a_p^*).
\]
因此 $v_p H_D(p+1)=2$ 就给 $D$ 的整个通常 $\Sha[p^\infty]$ 有限。若这个通常主部无限，必有 $p^4\mid H_D(p+1)$。因 $v_p((p+1)!)=1$，问题已缩为能否对无穷多个这样的 $p$ 证明固定对角序列 $H_D(p+1)/((p+1)!)^2$ 为 $p$-单位。固定辅助素数上的非零只保证这些估值有限。[完整旧谱核](results/R1369-the-compact-quaternion-kernel-and-the-nonzero-full-old-period-for-the-high-cm-representative.md)、[两条整环面周期及首商](results/R1370-the-integral-quaternionic-test-vectors-and-the-two-original-toric-periods.md)、[双槽约化](results/R1371-the-supersingular-two-slot-reduction-of-the-actual-high-central-hecke-values.md)、[原矩的精确估值](results/R1372-the-exact-valuation-of-one-rank-two-central-value-in-the-original-first-toric-moment.md)。

## 同一个固定 CM 高中心值在两种素数处的条件（R1373–R1378）

取 $D:y^2=x^3-648$、$R_0:y^2=x^3+5625$，以及带 Néron 周期、导子和阶乘的原归一值 $H_C(m)$。对充分大的好素数 $p$ 置 $\epsilon_p=(\frac{-3}{p})$、$d=p-\epsilon_p$，令 $s_p$ 为 $D/\mathbf Q$ 的通常 $p^\infty$-Selmer 余秩。分裂时取普通 Katz 级数，惰性时取在同一反圆分特征上计算的两个 Rubin 级数之比。原分支的零点阶 $h_p\ge s_p$。对每个正整数 $k$，
$$
 v_p(H_D(dk)/H_{R_0}(dk))\ \ge\ h_p(1+v_p(k)).
$$
$k=p^r$ 且 $r$ 充分大时，左端等于 $h_p(r+1)+b_p$，其中 $b_p$ 为原首个非零系数比的估值。分裂素数的参考值为单位；惰性素数在此塔上的参考估值恰为 $2(p^r-1)/(p-1)$。第一层两型参考值均为单位。若通常 $\Sha[p^\infty]$ 无限，偶性和两个独立有理点给 $s_p\ge4$。因此在无穷多个不同素数上证明 $v_pH_D(d)<4$ 即可完成本题。[惰性比较](results/R1374-the-signed-quotient-at-every-algebraic-weight-on-the-fixed-rank-two-eisenstein-family.md)；[分裂比较](results/R1375-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md)；[惰性参考塔](results/R1377-the-absolute-supersingular-reference-period-and-all-the-leading-diagonal-digits.md)。

两个分解类型在权 $m=12$ 交会，严格证书给 $H_D(12)=348136901387680204800$，在 $11$ 和 $13$ 处的估值都等于二。两处的小素数适用条件、参考值和局部因子已逐项验证，故同一固定 $D$ 的整个通常 $\Sha[11^\infty]$ 与 $\Sha[13^\infty]$ 都有限。相邻权 $dk+3$ 的单位首项来自固定非零 $H_D(3)=2^5 3^9$，其 Teichmüller 特征与上述原分支相差三。在原分支上，越过阈值的素数集合是否无限仍待证明。[两个素数的证书与证明](results/R1376-an-exact-weight-twenty-six-central-value-and-the-usual-thirteen-primary-group.md)；[相邻特征的精确计算](results/R1378-the-exact-cubic-contact-and-the-adjacent-original-central-weight-at-all-good-types.md)。

## 两条曲线的低权读数与指定素位（R1379–R1384）

固定 $D:y^2=x^3-648$ 与 $D':y^2=x^3-200$ 都在 $p=11,13$ 得到整个通常主部有限。两行在权 $12$ 的数值已作独立整数校验。对 $D'$，$H_{D'}(12)=1687651847481600000$ 在两素数处的估值也均为二。[立方包的两组证书](results/R1380-two-fixed-jet-determinants-of-the-cubic-packet-and-every-positive-even-diagonal.md)。

在充分大的惰素处，原权二中央值可取导子 $fp$ 的单一原始 Hecke 特征，保留原周期、Gauss 因子及全部旧标记。若 $D$ 的通常主部无限，R1379 的指定归一值在原素位的估值至少为 $4+1/(p+1)$。R1382 给负主单位角色的整座塔及参考估值。对每个固定 $r$，除 $O_r((1+\log\log X)^2)$ 个 $p\le X$ 的惰素外，两条原权二值均非零且比值的代数次数大于 $r$；两行的 Galois 转移保留非零性，同时可移动素位。[对侧周期图](results/R1379-the-opposite-period-chart-and-the-tame-central-values-of-the-original-supersingular-branch.md)、[负主单位特化](results/R1382-the-negative-principal-unit-specializations-and-the-fixed-tame-reference-towers.md)、[单值非消失](results/R1383-density-one-nonvanishing-of-the-individual-tame-weight-two-companion-at-the-study-prime.md)、[共同旧层上的次数估计](results/R1384-the-unbounded-algebraic-degree-of-the-two-primitive-weight-two-values-at-the-inert-prime.md)。

令 $m=(p-1)/2$，$p^*=(-1)^m p$。在两种分解类型上均有 $v_pH_{R_0^{(p^*)}}(m)=1$，而通常主部无限蕴含 $v_pH_{D^{(p^*)}}(m)\ge5$。分裂处原普通低权式保留全部 $p-1$ 条同源核及各核的 Teichmüller 权。在特定分裂子族上，二次值的比又由同一自守表示、相同 $p$ 测试下的两个完整旧环面周期给出。尚须在无穷多个不同 $p$ 证明原估值小于五，或由另一条已证充分条件排除无限主部。[原加权同源迹与二次值](results/R1381-the-weighted-ordinary-isogeny-trace-and-one-quadratic-central-value-at-both-types-of-prime.md)。

## 普通周期的整首导数与五、七处的数值结论（R1385–R1388）

在 R1388 指定的正密度全分裂素数类，取 $m=(p-1)/2$，$X_n=(1+p)^n-1$。完整旧环面周期比在 $n=mp^r$ 的全部特化来自同一个 $R_p(X)\in\mathcal O[[X]]$。有理四元数正规化子在两个局部 $p$ 测试及无穷位上给出的相位相消，权二普通参考是单位。R1386 在真实整格上以固定好 Hecke 算子与 $U_p^2-1$ 提取秩一普通分量，给出 $R_p'(0)\bmod p$ 的有限公式；其中 $p$ 邻点的数量仍随 $p$ 增长。[相位与参考](results/R1385-the-normalizer-phase-of-the-two-original-split-toric-periods-and-the-ordinary-reference.md)、[原整格提取](results/R1386-an-integral-ordinary-family-for-the-two-original-split-toric-periods.md)。

沿上述全部权取值后，得到 $\operatorname{ord}_0A_{D,p}=2\operatorname{ord}_0R_p$。通常 Selmer 余秩至多为左端，而 $D$ 有两个独立有理点。因此原导数只要非零就给整个通常 $\Sha(D/\mathbf Q)[p^\infty]$ 有限。尚待在无穷多个不同的研究素数处证明这个非零性质；惰素处带 Gauss 因子的权二原值具有密度一的特征零非消失，仍未提供其指定素位估值上界。[阶数及首项估值](results/R1388-the-order-of-the-split-usual-selmer-test-as-twice-one-weight-derivative-order.md)。

精确的小素数结果已覆盖 $D$ 的 $5,7,11,13$ 和 $D'$ 的 $7,11,13$。其中 $5,7$ 的局部条件、归一与完整 Euler 因子均在 R1387 核清；固定 $7$ 的闭圆盘零点界还控制不同权的三行组合。[完整证明](results/R1387-a-four-zero-bound-for-the-full-cubic-packet-and-the-usual-primary-groups-at-five-and-seven.md)。

## 固定权二的完整逐层检验（R1389–R1390）

在 R1388 的同一正密度分裂素数集与同一系数素位，取 $g=1+p$。完整普通 Katz 商满足
\[
 \frac{A_{D,p}((1+X)^b-1)}{A_{R_0,p}((1+X)^b-1)}
 = C_p(1+X)^a R_p(X)^2 ,
 \qquad b\in\mathbf Z_p^\times,\quad C_p\in\mathcal O^\times ,
\]
其中 $R_0:y^2=x^3+5625$ 为固定秩零参考，$a=2\log_p\langle4/5\rangle/\log_p g$。该整等式保留两条原 Gauss 和与导子比，并确定所有有限阶特化及零点重数。[完整证明](results/R1389-the-entire-ordinary-katz-quotient-as-the-square-of-the-original-quaternionic-period.md)。

取判别式五的固定权二形式，$G_{\xi,n}(l)$ 为在深度 $n+1$ 的分裂树上，按全旧角色与全部驯单位加权的值。原始整数和
\[
 S_n=\sum_{l=0}^{p^n-1}lG_{\xi,n}(l)
\]
直接用球向量计算。普通稳定化的父层项为 $(p/\alpha)S_{n-1}$，故 $R'_p(0)\ne0$ 当且仅当某个 $S_n\not\equiv0\pmod{p^n}$。首个未整除的层数恰为 $1+v_p(R'_p(0))$。存在这样一层便给出整个通常 $\Sha(D/\mathbf Q)[p^\infty]$ 有限；需要证明对无穷多个不同的 $p$ 各存在一层，允许层数随 $p$ 改变。[完整证明](results/R1390-the-fixed-weight-two-split-gross-point-traces-and-the-full-ordinary-first-derivative.md)。

## 两张固定权二表与三个范数壳（R1391–1393）

在指定的正密度分裂素数类，设 $D:y^2=x^3-648$、$D':y^2=x^3-200$。R1391 已将 $D$ 的原首导数写成一个具体权二过收敛模形式的普通投影；R1393 给出其首位的三个有限四元数范数壳及全值的逐层收敛式。首位为零时，R1390 的原始 Gross 点整除检验仍能检测任意有限正估值。R1392 以另一张固定权二表消去共同的 Katz 因子，即使 $D$ 的首导数为零，仍能单独检验 $D'$。无穷多个不同素数中至少一张目标表违反相应整除条件的证明仍缺。

R1392 的单曲线检验允许第一条曲线有更高阶零点。在同一原始分裂坐标下，用两张固定权二 Gross 点表计算 $N_{P,n,k}$ 和 $N_{J,n,k}$。若某些 $n,k\ge1$ 使
\[
 v_p N_{P,n,k}<\min\{n+k,\ 2k+v_p N_{J,n,k}\},
\]
则整个通常 $\Sha(D'/\mathbf Q)[p^\infty]$ 有限。这条不等式与整商在平凡字符处为单零点等价。原 $P$ 表二阶二项矩在某层不被 $p^n$ 整除，则对两曲线都有效；三阶矩在某层不被 $p^n$ 整除，则至少一条曲线有效。若后者发生在无穷多个 $p$，固定二元集合中必有一条满足主目标。

R1393 的有限首位读数为 $L_4-2L_2+L_0$，其中 $L_j$ 使用完整旧权、固定有理 Hecke 选择子、$\bar b$ 在所指嵌入是单位及 $\log_p\langle\bar b\rangle/\log_p(1+p)$。其全值由 $\alpha^{-k}(L_{k+4}-2L_{k+2}+L_k)$ 的极限恢复。模 $p$ 经过双 Cartier 消去全部超奇异留数；高精度只给每个固定 $p$ 的误差估值下界 $k-C_p$。因此有限的首位计算没有推出各素数的首位或全值非零。 [R1391](results/R1391-the-original-split-toric-derivative-on-one-weight-two-overconvergent-modular-form.md)、[R1392](results/R1392-two-fixed-gross-point-tables-and-an-integral-quotient-for-the-second-rank-two-curve.md)、[R1393](results/R1393-three-finite-quaternion-norm-shells-for-the-first-digit-and-the-full-split-derivative.md)。

## 固定有理序列与分裂处的全深度计算（R1394–R1396）

固定秩二曲线 $D:y^2=x^3-648$ 现在有同一条与素数无关的有理序列 $b_n$。令 $M=\mathbf Q(\sqrt{-2})$、$V_n=(1+\sqrt{-2}\,b_n)/(1-\sqrt{-2}\,b_n)$ 和 $d=p-(\frac{-3}{p})$。对充分大好素数 $p$，若整个通常 $\Sha(D/\mathbf Q)[p^\infty]$ 无限，则每个定义了参考周期的 $n=2dk$、$k\ge1$ 都满足 $V_n\equiv1\bmod p^{2(1+v_p k)}$，并且在 $M$ 的每个 $p$ 上素位成立。所缺的是证明无穷多个不同 $p$ 各有某个 $k$ 使同余失败。

在已指定的分裂素数类上，R1395 把同一首导数定位在固定曲线的正则微分直线上。全深度的有理输入数为 $O_N(p^r)$，同一有限极点组的二类积分系数在取极限时全部消失，仍须控制余下的代数数极限。R1396 把首位的独立输入数降到 $O_N(p)$，保留了固定中心的最高阶系数和所有超奇异像。两条单曲线的已证小素数仍分别是 $D$ 的 5、7、11、13 与 $D':y^2=x^3-200$ 的 7、11、13。 [R1394](results/R1394-a-rational-square-root-on-the-indefinite-shimura-curve-of-discriminant-fifteen.md)、[R1395 及同号补篇](results/R1395-the-fixed-hodge-class-of-the-split-heegner-derivative-and-its-integral-recovery-at-every-depth.md)、[R1396](results/R1396-one-fixed-cm-center-and-a-linear-number-of-input-coefficients-for-the-physical-split-first-digit.md)。

## 两条固定截面的原平方根矩与固定扭点（R1397、R1395 补篇）

R1397 把 $b_n$ 的两行改写为固定椭圆曲线 $y^2=x^3+1$ 上两个代数 theta 截面的同次导数。两个局部向量保留不同的原始二进字符。固定多项式算子给出每一权的两条数列；Cartier 公式同时给出分裂与惰性处的首层递推。惰性处第 $k(p+1)$ 项的首位为 $k!(c_p d)^k u_{i,0}$（$k<p$）。秩二行的 $u_{1,0}=0$，故无穷素数问题落在其后整除深度；高度上界 $h(b_n)\le\frac12\log(n!)+O(n)$ 仍容许目前所有必要同余成立。 [R1397](results/R1397-two-fixed-unary-theta-sections-and-an-algebraic-recurrence-for-the-rational-square-root.md)。

R1395 同号补篇还证明 $\deg(F\bmod p^r)\le\lfloor p^{r-1}/6\rfloor$。在指定的正密度分裂子族，首位由固定三次覆盖上一个固定扭点处的 $[z^{p^2-2}]$ 系数给出；式 (11)–(13) 消去运动的 Miller 函数，保留完整旧权和随 $p$ 变化的 Artin–Schreier 项。该系数在无穷多个素数处的非零性仍开。 [R1395 补篇](results/R1395-the-fixed-hodge-class-of-the-split-heegner-derivative-and-its-integral-recovery-at-every-depth.md)。

## 原中心值的有理平方与普通对数矩（R1397–R1399）

对 $D:y^2=x^3-648$，R1397 的同号补篇证明每个 $k\ge1$ 的原中心值都满足 $H_D(6k)=2r_k^2$，其中 $r_k$ 是非零有理数，且可统一取 $r_1=136080$。两条平方相同的实 Hermite 数列经 Mehler 公式给出同一二元范数 theta 级数；2 惰、3 分歧使指定范数的素理想轨道逐点恢复有限 Schwartz 函数。以六阶非零导数定标后，分子截面本身定义在 $\mathbf Q$ 上。 [R1397 完整证明与补篇](results/R1397-two-fixed-unary-theta-sections-and-an-algebraic-recurrence-for-the-rational-square-root.md)。

R1398 给出 $E:y^2=x^3+1$ 上一个显式 18 度截面，同时把秩二行写成其在指定四阶扭点 $U$ 的六倍角协变导数。R1399 在指定的普通分裂素数上，把原分子导数的非零性精确化为有界测度在 $\mathbf Z_p^\times$ 上的对数矩非零。各原加性剩余类的标准化质量在对面 CM 射线类域中满足迹关系，其绝对高度对 $p$ 和层数均有一致上界。所缺的是在无穷多个不同素数处证明这个对数矩非零，或在两类素数通用的同余中证明原有理数的赋值足够小。简单零给出的是一次协变导数，通常主部所需的角度是六的倍数。 [R1398](results/R1398-one-explicit-sigma-quotient-at-the-origin-and-at-primitive-four-torsion.md)、[R1399](results/R1399-the-two-ordinary-theta-measures-and-the-bounded-height-cells-in-the-opposite-cm-ray.md)。

## R1400 的对面扭点取值与原对数矩

在 $K=\mathbf Q(\sqrt{-3})$ 中取 $\pi,\bar\pi\equiv1\bmod 576$ 的原普通分裂素数。对两个已定标截面，深度 $k$、标签 $c$ 的质量乘 $\bar\pi^k$，恰等于同一截面在对面射线的指定扭点 $Q_{k,c}$ 的值。对 $c=0$，分子质量在每一层都精确为零。对 $c\ne0$，至 $X$ 只须排除 $O(\sqrt X)$ 个素数，即可使所有层、两个原位上的各个质量同时为单位。原问题需要无穷多个不同素数满足 $\int_{\mathbf Z_p^\times}\log_p\langle x\rangle\,d\mu_{1,p}(x)\ne0$。个别质量的单位性仍容许这项加权和发生抵消。 [R1400 完整证明](results/R1400-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md)。

对本原纯野特征 $\chi$，两个截面之比满足 $R_\pi(\chi)=R_{\bar\pi}(\chi^{-1})$，并属于 $K(\chi)^+$。该等式交换两个完成。要从中对同一物理位的首导数施加奇偶限制，仍须证明固定该位的另一条反演公式。

## R1401 的首数位与六个 CM 核

令 $D:y^2=x^3-648$。R1401 在 $y^2=x^3+1$ 的同一 72 度标架上给出两条原截面的整多项式 $P_0,P_1$，并算出分裂与惰性处第一个可能非零的数位。在 $p=6l-1\equiv11\bmod12$ 的原惰性素数上，若式 (7) 的第二个系数模 $p$ 非零，则 $D$ 的整个通常 $\Sha[p^\infty]$ 有限。仍需证明无穷多个不同素数通过这个检验，或使原普通对数矩非零。

同号补篇把分子截面的全部 72 个零点按重数写成六个固定 CM 核。令 $r=P_1/P_0$，则 $\rho=r^{24}/c_5$ 满足精确范数关系。在原 Fourier 标签中，子单元乘积的父点为 $[2\pi]Q_{k,c}$，而分子质量的加权和取父点 $[2]Q_{k,c}$。现有单个椭圆单位的范数公式仍未给出原测度的加权对数矩。 [R1401 正文与同号补篇](results/R1401-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md)、[有限代数恒等式的执行凭据](notes/2026-12-08-actions-certificate-for-the-two-complete-old-theta-polynomials.md)。
