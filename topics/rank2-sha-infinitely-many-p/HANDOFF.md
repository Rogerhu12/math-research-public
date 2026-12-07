# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成，持续研究。** 必须固定一条秩≥2曲线或固定有限族，证明无穷不同研究素数的整个通常 Sha 主部有限。不得以可除商、辅助素数密度、有限校准或中间报告收尾。

最新正式 **R1265**。[截至R1264交接](notes/2026-12-07-handoff-through-r1264.md)和[完整open归档](notes/2026-12-07-open-through-r1264.md)逐字保留旧页及所有归档链；[open](open.md)、[GAPS](GAPS.md)、[results](results.md)继续有效，不重做已登记结论。

## 原算术门与固定曲线

R1252：完整5-smoothed原unit，x=(p/π)P1logu，y=φ((p/π^p)Pplogu)，β=(x−(1+p)y)/p²；φ先local后外O线性，π^(p²−1)=p。**s≤min(v_p y,1+v_p β)**，s为整个Sel_p维数。strict Sel→Cl、finite Gras、virtual反射BK单高轴、LT break1均付。
正rank≥2/root+坏usual⇒s≥4；s≤3⇒rank2且整个Sha[p∞]=0。负rank≥3/root−坏⇒s≥5；s≤4⇒rank3且整个Sha[p∞]=0。

R1260固定K=Q√−7，E_d:y²=X(X²+21dX+112d²)，d=±506。正classes14,46与T0的7独立；负46,11,1771与7独立；五点根exact核。全χ±=χ7(v)χ±2024(Nv)，f2024δ，4,646,400 marks、2,323,200 norm，dyadic8/−8及5因子均付。共同正模型经(−X,iy)，R满足2R=T0；**Φ+(P+R)=Φ−(P)，φ−(t)=φ+(1/(ct))，c²=b**，全微分不删。

P=1+at²+bt⁴，h=P^-1/2，I=∫h，J=∂tlogΦ，**f_n=[t^n]J(I/t)^−n−1**。b固定而a及全部旧torsion按étale平坦变化。H=P^((p−1)/2)，𝓗=[t^(p−1)]H，D=∂a𝓗 unit，Δ=a²−4b。
R1260完整normal式 **f_(p²+p−2)=D^-1 σ(∂a f_(p−1)/p) modp**。四pole、reciprocal ambiguity、2c_p=ΔD、normalization与全部period项已付；根448真torsion比较PASS。
R1261原mass J0正常阶恰 **2（正）/3（负）**。负ψ³中心由weight4 level49 Manin168坐标/rank166证零；正ψ⁵∈(1.02,1.03)、负ψ⁷∈(.90,.92)，100000项BigInt定向AFE/tail<10^-4根复算。全family f_low=J0^p−𝓗J0 modp，所以正∂a³f_low=−3D J0″ unit，负∂a⁴f_low=−4D J0‴ unit；更低jet零。高normal jet不能自动当原native系数。

## R1262–64：整个Selmer的两个整窗口及所有素数

Λ=O[[Γ≅Zp²]]。JLK **Theorem5.1**（非split-only5.5）、Lemma6.1、完整primitive norm和5-smoothing；global perfect complex Λ^(n+1)→Λ^n，z=signed maximal minors×unit。derived residual kernel保留H² Tor；local H0/H2残余零给free rank2及整Kummer lifts。SV Cor8.7保(1+1/p)。

q=p²,M=q−1，第一野层z=y^M，R=O[(Fq,+)]，m_T=Rz自由、z(z−p)^M=p、Trz=Mp。
Θ(u)z=M^-1Σ_tg_u([t]y)−g_u0，Θ mod(p,I)=g_u0。原A=ΘΦ先∈(p,I)^s；exact augΘ=(1+2p−p³)/M²·g0，而原g0=0，pI⊂I^p ⇒ **A∈I_R^s integrally**。全mixed moments Σa_dd^(i+pj)=0(i+j<s)，h_l=[Y^(lM)]g=0(l≤min(s,p))。h4+或h5−非零即whole Sha0。

全部l≥1：**v_p(p^(l−1)f_lM)≥max{s,(r−1)(1+v_p l)}**，r为通常p∞ Selmer corank。缩放L(Z)=ℓ(πZ)/π整、modp=Z−Zq，逆Ubar=ΣZq^n；行modp=binom(ql−1,l−1)g0，杀原finite，附det给s。
全部l≥0：**v_p(p^l f_(p−1+lM))≥s**。真外系数共轭ι保持physical unit/Y/marks，T′=barρ^-1(1)，eωp；整行modp=binom(ql+p−1,l)c_(p−1)，Euler Cartier c_(p−1)(u′)=σ(g_(ιu′)0)。σ只作用已求值residue；原±(25+5^(m+1))/2≡±15 unit。根/audit均独核。
普遍f_low,+p²、f_low,−p³，f_high,+p、f_high,−p²，所以两源∂af_low∈p²。坏usual使正第二窗p⁴,p³,p²,p，负p⁵,p⁴,p³,p²,p；第一窗同递减。

R1264全部大split素：在𝔭取 **étale T=barρ**，finite Kummer=0，locz∈(p,X)^s∩X^r。drop另一轴的真实primitive norm是Φ(Y)/Φ([b^-1]Y)，b=ψbar𝔭，Euler1−b^-(m+1)。有理2扭给a_p偶，Hasse排b≡1（p≥7），故m∈(p−1)Z时unit。**v_p f_(p−1)≥s对所有充分大p/每个系数位成立**；还得v(m!f_m)≥max{s,r(1+vpm)}，v(p^(l−1)f_l(p−1))≥max{s,r(1+vpl)}。
固定无p级数 **F_R=Σ_(j<R)(−1)^j(θ+1)^j[J(log(I/t))^j]/j!**，θ=t∂t，给f_(p−1)≡[t^(p−1)]F_R modp^R。J偶且J0=0，所需B最大阶p−3避免p分母。最短充分目标：无穷p原F4+系数非p⁴或F5−非p⁵。**尚未证。**
原ST Fourier矩𝓜(g;s′) ord e_p≥r且有限；正m∈MZ值=(1−(−p)^(m+1)/q)Ω_p^-m m!f_m非零。v(p^(p^k−1)f_(p^kM))最终=k e_p+c_p；常数依p，未给统一上界。

## R1265：完整cyclic、normal与semistable几何

根全文审18ea1b及8aa09d86四notes，主源Buzzard3.3(v,vi)、Gross5.2、Edixhoven–Parent2.2已亲读。
全部cyclic C_n：e_n=(p+1)p^(n−1)，d_n=1+…+p^(n−1)，S(C_n)=c_n m(U_n)，vU_n=1/e_n，vc_n=d_n/e_n，**vS=(d_n+r0)/e_n**；首raw角奇n为1+(r0+1)(p−1)、偶n为1−r0(p−1)，始终非native1,p。D^{j(p−1)}同角。
全Selmer迫真实eigenframe mass：m_j(p+1)=0(1≤j<min(s,p))、m_p+j(p+1)=0(0≤j<min(s−1,p)) modp。n2/n3全trace与different已付；用α_i≡1 modoldN、α_i≡t modp^(n+i)的真CM isogeny固定每个旧mark，非假设formal[t]全族椭圆自同构。
Igusa原F=f/a，η=KS(a²)，a^(p−1)=Ha：
(F+Fp)η=−Σk^-1 dlogΦ^(p)(kP)，**C(Fη)=Fpη，C²=1**。
Hasse U下Σ([U^pn]Jm)^(1/p)Un=Jm^p，所以[U^(p²r0)]Jm=J0^p m_r0^(p²) unit；eigenframe J∈k[[U^(p+1)]]，未进入native残余类。
两真symbol Uχ=M^-1Σχ(v)^-1⊗Φ(αv)在ordinary component ℓ(v)=Tr(bv)上dlog=χbar(b)(F+Fp)η。两component乘子矩阵det=bp−b。cyclic norm回投系数 **Jχ,ℓ=(p−1)χ(b)^-1Σ_Trx=1χ(x)**，trace-one Teich sum≡p modp²，恰损1p。
Drinfeld d=(r0+1)(p−1)+1，C=[Y^(d−1)]g unit，z_v=Av+Bvp、A^(p+1)−B^(p+1)=const≠0：
(logV_c)/π^d=(V_c−1)/π^d≡(C/d)(c A^(r0p)B^(p−r0)+cp A^(p−r0)B^(r0p)) modπ。
原finite product控制全尾与n=p分母；universal u∈π^(q−p)。AB≠0某scalar非pth power（d<M且p∤d），但canonical CM在AB=0，改basis不保原CM idempotent。不能用全函数独立代原点非零。

## 当前继续的真实计算

c4a759 full complementary scalar根全文/脚本核：quartic CM阶−28，A_C=9d/4，κ=5/(14d)，sD=κ。c1ddcecf完整second square根全文审，m*=p−1+2M读[z^(2p)](W/h)(t(z))；首窗h3读[z^(3p−1)]同式，W=h²W2+2hg0W1+g0²σJ。**两个poly ends A±+B±t²保留**，reciprocal B±=−cp[t^(p−1)]J∓T²、A±=−c^-p[t^(3p−1)]J∓T²。
canonical charp全graph identity对任意k≤p−1是∂^(p−1−k)(wJ)/(p−1−k)!，在目标degree完整返回原coef，无独立unit。
global/audit正在证真正Tsuji universal整GM rows、固定mixed motive的AH有限核，以及完整char0 PF把proper square缩成两固定branch标量。主源已根读，**正式稿尚待全文根审登记**，当前不得以新候选∂af_low∈p^s等代入已证结论。

## E24另一路仍在推进

R1263原E24↔E′−648同rank2；全72/2592marks、432Q轨、Q有理U保留；原单列自动p²，非p³⇒wholeSha0。完整母h=8W−17+9/W与primitive18 B*给𝒯h=U^-2、𝒯B*=U^-3。rank1R来自E108(6,18)，[1−h]=U5UR。
同T Steinberg回−3{2,U}，constant2原角全消；独立双marks算子3+Στ_(εa,εQ)的唯一order3零块被Norm2杀，原support可逆。精确回{UR(P_m),U(S1)}且只有一个p-place；原432/2592完整mod71导数=72(5+10ω)非零，根脚本PASS。
全six fixed EDS A_j=R+ε^jT0，F=K72度432，N=p^m，全nonp指数
±6/M Σ_j ε^-j Σ_Ann(Ajbar)=(N) ν_(ℓ,Aj) Σ_γ Teichγ^-1 log_ξ( U([γp^(m−1)]Ajbar)^((Nℓ−1)/p^k)) modp^k。
ξ=e_N(Abar,ωAbar)^(N/p^k)，亦用C_N=ω²Ψ_(N−barω)/Ψ_(N−ω)。432全轨、orientation Normγ、2/3全p可除均付。m≥3,k3全和无穷非零尚未证。
lit新1230efda四notes（half-orbit Jacobi/K3 norm fibres/mixed底层units/单Q division ratio严格降层）已推，**待根全文审**；未登记成结论。389a1、E17、nonCM Ota、BSS双辅和全部旧门保留在open归档。

## 同步与执行

最近真partial clone/pull **2026-12-07 16:41:43 UTC**，run47869578623/job146805079396，request5bdff322ce9027839d8247b3c0323738d78d280a，actual HEAD **5121bc3f0f31226b5e63c98c7decdc39dcc16665**。相对已读38a57f50b9931f5a35ec8921009eabb583826a34，两README diff空；根blob b9484a599d60e395cafa7258690df32bca330fc2/topic b886e004cde6a04de19351954aca986d939db3bb；.git67MB/topic79MB/clean。下次实际pull **≤17:25 UTC**，reviewed_commit用actual HEAD，变更只读diff立即执行。

私QUEUE17:01复核仍“进行中（Astra-rank2-Sha-405cb21f-20261207 / 2026-12-07）”，原领取47d8ec01。native exec最近16:49:24重试unavailable；根README授权只读Actions真git+CAS，所有写串行/每结论即推/CAS拒freshhead重建不force。令牌不存文件/提交。持续研究。
