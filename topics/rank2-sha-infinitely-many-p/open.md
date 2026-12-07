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
当前下一真实输入：nilpotent normal disk中的relative Faber逐jet，以及p+1倍大阶Ramanujan原行的精确次位。A节全prime f_low非p⁴/p⁵无穷次仍是最短充分命题。

R1265全cyclic/Igusa/Drinfeld原式见正式全文及归档：cyclic leading raw角非native；Selmer迫两normal residue classes而未杀m_2/m_3；Igusa Cartier高unit仍在r0类；非normalizer Drinfeld unit不等原CM evaluation。所有全标记、1p cyclic cofactor和canonical双零轴已确定，不重复以函数独立或某邻居非零替代原点。

## C. 固定E24：全单位、独立第一槽与全global余量

R1257–58：E24:y²=x³+24与E′:y²=x³−648为同一rank2三同源类；全部72/2592原marks、432 Q轨与同一个Q有理U保留。所有大惯p原单列自动p²，非p³即可整个Sha[p∞]=0。U(O)=U(E2)=1,U(−P)=U^-1，Norm[p]U=U∘[−p]，Norm[2]=Norm[δ]=1。
全五Faber Z=Σ_(k≤5)p^(k−1)Σ_Tm_TF_(kM)(P−T)/k、x=π^-1P1Z(S)、y=π^-pPpZ(S) modp⁵；完整尾项/π精度/同一norm与BK高轴已付。全部72固定Q-rank35/合43/实unitsrank5及短源根算证都在旧open。

已根全文与三脚本核：541e871 primitive18母B*、h=8W−17+9/W给𝒯B*=U^-3、𝒯h=U^-2；全部432 positive translations和常数。4edb038 rank1纤[1−h]=U5U_R，R来自E108(6,18)，Streng CM ideal primitive divisor给e1/ep U_R(S)非p²；全118次gcd、81/27多项式及minor证根复算。
1ed141：同T Steinberg ΣmT{z,g}=−3{2,U}，z=2W/3,g=(1−2z)/(1−z)；constant2角在p位全消。真正独立第一槽的平移算子3+Στ_(εa)为unit，保完整第二槽U。

501f816 **同72和单p-place**稿已根全文/脚本审：
两独立变量有∏T(1−(W(X−T)−r)/(W(Y)−r))^mT =U(X)^3∏εU(X−εY)。
在Am×E72上算子3+Στ_(εa,εQ)的tame augmentation=|1+u+v|²。唯一零order3块由Norm[2]U=1杀，故原support上可逆（除固定有限p）。经leading-unit specialization精确回{U_R(P_m),U(S1)}；两项在L_m=K(E[p^m])、只有一个p-place。
**DlogU_R0≠0**：71时原432 sum=5+10ω，全2592直接derivative=72sum；根重跑全部旧marks/no pole一致。
ep U_R的第一filtration在外Frob component非零；Norm(1+cπ_m+...)≡1+c^qπ_(m−1)保非零。若原e1U(S1)=p^(k−1)v且v是BK deep line非零，则高层µp^k Hilbert(ep U_R(P_m),e1U(S1))≠1。这确实读原深位，未证明该位存在。

**R1263新完整固定域求和**（5a0f545已根全文审）：F=K(72)固定度432、A_j=R+ε^jT0(j=0…5)。对N=p^m，完整原local symbol的离散指数为
±(6/M)Σ_j ε^-j Σ_(ℓ∤6p,Ann(Ajbar)=(N)) ν_(ℓ,Aj) Σ_(γ∈Fq×) Teich(γ)^-1 log_(ξℓAj)( U([γp^(m−1)]Ajbar)^((Nℓ−1)/p^k) ) modp^k。
ξℓA=e_N(Abar,ωAbar)^(N/p^k)，也由fixed A上的相邻CM除法函数 **C_N=ω² Ψ_(N−barω)/Ψ_(N−ω)** 完全代数求得。Ann条件使E[N]全在同一residue field，因此无需增添根或损失k位。432 modified Galois轨和六旋转严格给常数6/M。原U无good vertical，2,3第二槽全p可除；每个ν及原幂剩余留在和内。
**剩余充分命题**：m≥3,k=3时，这个完整和在无穷不同p非零。则原global e1U非p³，R1252/58给s≤3、整个Sha[p∞]=0。不能只证一个primitive divisor或一个非零项；m=3高度界是O(p⁶/logp)，没有ν<p³。
另一正在核的实际T-dependent W-扰动回U^4，不得先替换成任意加性参数。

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
