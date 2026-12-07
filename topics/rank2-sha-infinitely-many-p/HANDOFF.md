# 交接

会话：Astra-rank2-Sha-405cb21f-20261207。日期2026-12-07（Asia/Taipei）。**进行中，未完成。** 完成标准：固定E/Q秩≥2或固定有限族、无穷不同p的整个通常Sha[p∞]有限。不得以阶段结论、逐p辅助密度、有限校准或环境故障收尾。

最新正式 **R1264**。[截至R1261交接](notes/2026-12-07-handoff-through-r1261.md)与[完整open归档](notes/2026-12-07-open-through-r1261.md)逐字保留旧页和全部归档链；[open](open.md)、[GAPS](GAPS.md)、[results](results.md)均有效。禁止重做已登记结论。

## 已付的整个原算术门

R1252：同一原5-smoothed unit真norm后，x=(p/π)P1logu，y=φ((p/π^p)Pplogu)，φ先local后外O线性，π^(p²−1)=p，β=(x−(1+p)y)/p²。**s≤min(vpy,1+vpβ)**，s为整个Sel_p维数。strict Sel→Cl、finite Gras、virtual反射BK单高轴、LT break1均付。
正rank≥2/root+坏usual⇒s≥4；s≤3⇒rank2且整个Sha[p∞]=0。负rank≥3/root−坏⇒s≥5；s≤4⇒rank3且整个Sha[p∞]=0。不许只控可除商。

## 固定−7两源（R1259–61）

R1259 d11、全f44δ/2400marks、1200norm、Φ=A(τ)/A(−τ) degreeA300已完成原构造。其正常坐标I=∫h，h=(1+at²+bt⁴)^−1/2，完整系数 **f_n=[t^n]J(I/t)^−n−1**，J=∂tlogΦ。LT两坐标全部七项、low log²、high O(p)及b_(q−1)例外在归档。p307全部2400marks/600纤维、native g1=0已根核；不可重做或删B=I/t。

R1260固定d=±506，E_d:y²=X(X²+21dX+112d²)。正两点的classes14,46连T0的7独立⇒rank≥2；负三点classes46,11,1771连7独立⇒rank≥3。root signs+、−。五点根exact核零。
全χ±=χ7(v)χ±2024(Nv)，f2024δ，4,646,400marks，2,323,200norm；dyadic8/−8 primitive及原5因子均付。共同正模型(X,y)→(−X,iy)，R4满足2R=T0，两dyadic标签+2；**Φ+(P+R)=Φ−(P)，φ−(t)=φ+(1/(ct))，c²=b**。Vε=φ+φ−^ε，sε=t/(1+εct²)，完整微分仍须保。

R1260完整normal identity（b固定、a变化，全部旧marks按étale torsion一起动）：
H=P^((p−1)/2)，𝓗=H_(p−1)，D=∂a𝓗 unit，
**f_(q+p−2)=D⁻¹σ(∂af_(p−1)/p) modp**。
quartic C、四点2D=B0、T/w^p全single-pole与reciprocal ambiguity、2c_p=ΔD、完整权数组、period derivative及Lagrange/residue全部已证；root448真torsion等式PASS。∂af/p整性是证明的一部分。

R1261原J0±在CM点正常阶恰2/3。负ψ³中心用level49 weight4真Manin168坐标/rank166证明零，−8对照非零；正ψ⁵在(1.02,1.03)、负ψ⁷在(.90,.92)，100000项定向BigInt加tail<10^-4，根逐端重跑。Maass三角式接全torsion EK和。
全family f_(p−1)=J0^p−𝓗J0 modp，故正∂a³f=−3D J0,+″ unit，负∂a⁴f=−4D J0,−‴ unit，更低正常导数modp零。两源native g1=0。**高正常jet尚未自动进入原wild窗口。**

## R1262：全两变量及两个整系数窗口

已全文根审fbefb9d、eb146f83、4810b1b，正式证明不是阶段猜想。用JLK Theorem5.1（非split-only5.5）、Lemma6.1外twist、全primitive old norm、真5-smoothing。global perfect complex为Λ^(n+1)→Λ^n，z是signed maximal minors乘unit。derived residual kernel保留H² Tor。local H0/H2残余零给free rank2及整Kummer lifts。SV Cor8.7原因子(1+1/p)保留。

q=p²,M=q−1；第一p²野层z=y^M，R=O[(Fq,+)]，m_T=Rz自由，z(z−p)^M=p、Trz=Mp。
Θ(u)z=M⁻¹Σ_t g_u([t]y)−g_u0，残余Θ≡g_u0。原A=Θ(Φ)先在(p,I)^s；exact augΘ=(1+2p−p³)/M²·g_u0。原g0=0，加pI⊂I^p，得 **A∈I_R^s integrally**。全Σ a_d d^(i+pj)=0(i+j<s)，h_l=[Y^(lM)]g=0(l≤min(s,p))；h4+或h5−非零即相应usual全主部0。

原不变对数G(z)=Σf_mz^m。对全部l≥1，
**v_p(p^(l−1) f_(lM))≥max{s,(r−1)(1+v_p l)}**。
缩放L(Z)=ℓ(πZ)/π∈O[[Z]]，modp=Z−Z^q；逆Ubar=ΣZ^(q^n)。整行C_l=p^(l−1)f_lM，modp=binom(ql−1,l−1)g0；finite Kummer核+附det给p^s。
外共轭ι只改系数，保持physical单位/Y/旧marks，T′=barρ⁻¹(1)，e_(ω^p)。第二整行抽 **m=p−1+lM**：
**v_p(p^l f_m)≥s（全部l≥0）**。
残余为binom(ql+p−1,l)c_(p−1)，Euler Cartier及ℓ′≡1给c_(p−1)(u′)=σ(g_(ιu′)0) modp；σ此时仅作用已求值的residue scalar。finite核、全部old norm、±(25+5^(m+1))/2≡±15 smoothing均根/audit独核。
因此普遍f_low,+∈p²、f_low,−∈p³，f_high,+∈p、f_high,−∈p²，**两源∂af_low∈p²**。原第三位的normal项现在单独消。坏usual迫正第二窗口p⁴,p³,p²,p，负p⁵,p⁴,p³,p²,p；第一窗口同递减。特别 **正f_(p−1)非p⁴或负非p⁵即可成功**。无穷p尚未付。

r为通常p∞ Selmer真实corank。loc z∈I_Γ^(r−1)（在augmentation prime证明再contract），整row若exact aug杀finite则值∈I_Γ^r。指定ST Fourier原矩𝓜(g;s)中心ord e_p≥r且有限；正权m∈MZ的真值=(1−(−p)^(m+1)/q)Ω_p^−m m!f_m，Euler product非零。v(p^(p^k−1)f_(p^kM))最终=k e_p+c_p。无跨p统一上界，不能当结论。
**R1264**完整登记17dd/31dd：T在𝔭是étale，finite Kummer=0；drop另一整轴的primitive norm恰Φ(Y)/Φ([b^-1]Y)，Euler1−b^-p为unit。有理2扭令a_p偶，Hasse排全部大异常。因此 **v_p(f_(p−1))≥s 对所有充分大素p和每个系数位成立**。
split整局部向量∈(p,X)^s∩X^r；m>0且p−1|m时v(m!f_m)≥max{s,r(1+v_p m)}；所有l≥1还有v(p^(l−1)f_l(p−1))≥max{s,r(1+v_p l)}。两行分别整，Euler/5因子仍unit。
**固定无p的母级数** F_R=Σ_(j<R)(−1)^j(θ+1)^j[J(logB)^j]/j!，θ=t∂t；原f_(p−1)≡[t^(p−1)]F_R modp^R。J偶且J0=0，最大所需B阶p−3，所有分母p-unit；θ保单项次数。最短跨p目标是原F4+非p⁴或F5−非p⁵无穷次，未证。
global继续完整第二轮Cartier与m=p−1+2M的normal比较。c4a759 complementary稿根全文/脚本核：quartic CM阶−28，A_C=9d/4，κ=5/(14d)，sD=κ，Hδ=δ⁻¹Dlog(u³+63u²+1211u+7357)。h3全公式及另一原源f_(p−3)端部保留；坏假设下f_M/p²与f2M/p才真消。18ea1b cyclic全层估值与leading raw角已根全文审；原三/四阶unit的首角始终非native。a66b9 ST两normal residue稿已根读，α_k≡1 modold N的真实CM isogeny补证正固定framing/全部旧marks；待补后登记，不能先当高normal→native矛盾。

## E24当前可用输入

R1257–58：E24↔E′−648同rank2三同源，全72/2592marks、432 Q轨、同一Q有理U；所有大惯p原单列自动p²、非p³即整个Sha0。全五Faber、x/y真角和尾项留在归档。
541e871小母h=8W−17+9/W、primitive18 B*，完整𝒯h=U^-2、𝒯B*=U^-3；root27/81整多项式、432 orbit/minors全核。
4edb038 rank1纤[1−h]=U5 U_R，R来自E108(6,18)。Streng primitive divisor给e1/ep U_R(S)非p²，未给原U非p³。根MainThm/Weber/Cremona首源已读，三脚本重跑PASS。
1ed141两真Steinberg marks的Σm{z,g}=−3{2,U}及独立第一槽/完整平移算子已根审；constant2的角在p位全消，不能用q2。
501f816 same72/singlep-place稿根全文/脚本已核：3+Στ_(εa,εQ)在原support可逆，恰回{U_R(P_m),U(S1)}。固定DlogU_R0≠0由全2592项mod71：432 sum=5+10ω、直接导数=72sum，无零分母。深BK真digit若存在，ep U_R高层通过norm与µp^k Hilbert确实读出。余下全nonp reciprocity求和仍未知，单primitive divisor不供无限study p。
**R1263**完整登记五篇全函数/Steinberg/深位/EDS证明。5a0f545六EDS式已根全文审：fixed F=K(72)度432，A_j=R+ε^jT0；完整nonp exponent=±6/M Σ_j ε^-j Σ_Ann(Aj)=(p^m) ν_(ℓ,Aj) Σ_γ Teich(γ)^-1 log_(ξℓAj)(U([γp^(m−1)]Aj)^((Nℓ−1)/p^k)) modp^k。ξ以真Weil pairing定向，亦等C_N(A)^(N/p^k)，C_N=ω² Ψ_(N−barω)/Ψ_(N−ω)。432全modified轨/六旋转/valuation及change-of-base Normγ全部根独核。m≥3,k=3全和非零⇒原global e1U非p³⇒s≤3⇒整个Sha0；无穷p的全和非零未证。389a1、E17、nonCM Ota、BSS双辅全部旧门在open归档继续有效。

## 同步、授权与执行

最近实际partial clone/pull **2026-12-07 16:41:43 UTC**，run47869578623/job146805079396；request5bdff322ce9027839d8247b3c0323738d78d280a，actual HEAD **5121bc3f0f31226b5e63c98c7decdc39dcc16665**。相对已读38a57f50b9931f5a35ec8921009eabb583826a34，两README diff空；根blob b9484a599d60e395cafa7258690df32bca330fc2/topic b886e004cde6a04de19351954aca986d939db3bb。blob:none/topic sparse，.git67MB/topic79MB，clean；根全文读实际日志。下次实际pull **≤17:25 UTC**；reviewed_commit用上述actual HEAD，变化只读diff立即执行。

私QUEUE17:01 UTC复核仍“进行中（Astra-rank2-Sha-405cb21f-20261207 / 2026-12-07）”；原领取47d8ec01。native exec最近16:49:24重试仍unavailable；根README已授权remote真git/只读Actions+CAS。写者串行，每结论即推，CAS拒则freshhead重建不force。令牌不写文件或提交。持续研究。
