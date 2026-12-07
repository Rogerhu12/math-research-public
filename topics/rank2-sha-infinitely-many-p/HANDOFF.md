# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成，持续研究。** 必须固定一条秩≥2曲线或固定有限族，证明无穷不同研究素数的整个通常 Sha 主部有限。不得以可除商、辅助素数密度、有限校准或中间报告收尾。

最新正式 **R1266**。[截至R1265交接](notes/2026-12-07-handoff-through-r1265.md)和[完整open归档](notes/2026-12-07-open-through-r1265.md)逐字保留旧页及所有归档链；[open](open.md)、[GAPS](GAPS.md)、[results](results.md)继续有效，不重做已登记结论。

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
原ST Fourier矩的全插值及最终估值已在R1262证明；e_p≥r且有限，但常数依p，无跨p上界。

## R1265：原cyclic及semistable函数

完整证明见R1265/归档，根亲读18ea与8aa及Buzzard/Gross/Edixhoven–Parent。全cyclic S(C_n)=c_nm(U_n)、v=(d_n+r0)/e_n；首raw角非native1,p。CRT真CM isogeny固定全部old marks，Selmer迫m_j(p+1)=0(j<s)、m_p+j(p+1)=0(j<s−1)，j<p，不杀m_r0。
原Igusa (F+Fp)η=−Σk^-1 dlogΦ^(p)(kP)，C(Fη)=Fpη；高unit仍在r0类。两native符号在ordinary成χbar(b)(F+Fp)η，cyclic回投恰损1p。Drinfeld首pair=C/d·(A^(r0p)B^(p−r0),A^(p−r0)B^(r0p))；非normalizer非pth power，但canonical CM在AB=0，GL2不保原idempotent。

## R1266：真GM行、逐normal系数和完整二次补偿

根全文审c1dd/27e0c8a8/c51f8b0e，Tsuji PD split/全Coleman lift、CEGM3.3–3.5、JN1.2.3主源亲读。原Φ全marked spreading就是Tsuji唯一norm lift：真实universal isogeny的同divisor、±kernel配对及O1去base常数。CRT prime-to-p isogeny给精确权ρ^(m+1+j)barρ^-j，绝非任取横导数。
**m=l(p−1),1≤l<p: v(m! GM^j f_m)≥s，j=l−1,l**。任意local unit整，modp为H^(l−1)(Hg0−g0p)的两normal读；外σ位置保留，两行杀真finite，附全JLK determinant。所以原flat-b **∂af_(p−1)∈p^s**。
固定V_h=ρ^(h+1)barρ^-h之CEGM低AH指数N=(h+1)p−h、N′=(p−h)p+h，双tame及unram−p→p尺度已付；ghost杀BK(V_h)。
v(f_((h+1)(p−1)))≥dim Hf¹(K,V_h)。Tsuji centralL零使augdet奇异直接给rank≥1；JN parity于7的ramified CM induction(supercuspidal)给负cubicrank≥2。因此**f_(2p−2),+∈p，−∈p²**，非analytic=algebraic假设。

真整p-typical帧保原CM strictY：
L=Y+(U/p)Yp+O(Yq)，U0=0、U modp=Hasse、weightt^(1−p)。relativeCartier逐剪切付pk分母。KS k(U)∈O[[U^(p+1)]]×、connectionβ∈U^p FracO[[U^(p+1)]]，j<p时GM^j=unit·j![Uj]。
J_i=[Yi]∂YlogΦ_U，全l<p得 **v([Ul]J_l(p−1)), v([U^(l−1)]J_l(p−1))≥s−l+1**，由真正triangular系数(-1)^(l−k)binom(lp−k,l−k)p^(k−1)逐级消。固定V_t还有v([Uh]J_(t+1+h)(p−1))≥s_t−h（l<p），s_t为其自己残余BK维。contactunits给正V2/负V3各s_t=0，不能移到原E。

c1dd两窗口同读W/h，poly A+B t²全保。完整char0 PF：
4(Δ∂a²+2a∂a+1/4)(dt/w)=d[t(1−bt⁴)/w³]；
κ=5/(14d)，κ′=201/(98d²)，KS_h′/h=2a/Δ。
全部moving-mark quadratic U的三nonbranch项整体可写两GM行与low f；除2p后亦消于s≥3。四branch L_r=½Σm_i(vi−r′)²/(ui−r)，2L_r=A0+B0r²，branch完整primitive=−h(A0+B0t²)。于是两native tests仅为Coeff h((D²A−A0)+(D²B−B0)t²)。

**这个两端系统已完全自动，勿再追矩阵rank/单端非零。**
S=F_p单极，DS=k=ΔD/2，S(T)=a_T^p在每个tame点由全ζ加法证。
F_(p−2)=(S³−3Sx^p−2yp)/(3k²)，全residue（原每t两sheet均计）给D²f_(p−3)=−4Σm(a³−3ax−2y)^p/(3Δ²)。
逐fiberζ加法与branch插值给 **D²f_(p−3)=A0−Z，Z=Σm vi²/ui**，故D²A=A0；reciprocal A0+C^-1B0#=Z再给D²B=B0。旧“两原f_(p−3)同余”本身也是恒等。
固定任d0,b0有 **k^b0 f_(d0p−b0−1)=−b0!ΣmH_(d0,b0)(T,aT)^p modp**；H由fixed Kronecker和保持U=A−ζ_c(Z)的导数形成。δ真CM identity付S的每个bounded Frobenius系数，非数值拟合。仅modp负offset，不控更高p位。
立方W3的两个ends也已fixedFrob；Z的每个[z^(ip)],i≥2 fixed均p整，单z^p需减。任j proper moments的全PF递推已证。audit正在登记全j Jacobi packet与真实heat转换，待根全文审，不预认完成；即使所有原低窗表达齐全，仍须无穷p controlled leading combination。

## E24另一路仍在推进

R1263原E24↔E′−648同rank2；全72/2592marks、432Q轨、Q有理U保留；原单列自动p²，非p³⇒wholeSha0。完整母h=8W−17+9/W与primitive18 B*给𝒯h=U^-2、𝒯B*=U^-3。rank1R来自E108(6,18)，[1−h]=U5UR。
同T Steinberg回−3{2,U}，constant2原角全消；独立双marks算子3+Στ_(εa,εQ)的唯一order3零块被Norm2杀，原support可逆。精确回{UR(P_m),U(S1)}且只有一个p-place；原432/2592完整mod71导数=72(5+10ω)非零，根脚本PASS。
R1263全six fixed EDS、F=K72度432及A_j=R+ε^jT0的完整nonp和见正式全文/归档。Weil配对ξ亦由C_N=ω²Ψ_(N−barω)/Ψ_(N−ω)定向，432全轨、multiplicity、Normγ和2/3全p可除均保。m≥3,k3全和无穷非零尚未证。
lit1230efda四notes已根全文读，mixed72脚本连原依赖实际重跑PASS(1.085s)；half-orbit仅乘原unit，单Q ratio严格降observed order而保p^k。新的固定六阶torsion Miller全配对正在审，待另正式登记。389a1、E17、nonCM Ota、BSS双辅和全部旧门保留在open归档。

## 同步与执行

最近真partial clone/pull **2026-12-07 17:29:07 UTC**，run47879277721/job146839305655，request3c9c5141cd6d65b5eb162d7ba735c8d5b19d98c8，actual HEAD **7bd30f703872fdb4f7b39a8186b464daf7610614**。相对已读5121bc3f0f31226b5e63c98c7decdc39dcc16665，两README diff空；根blob b9484a599d60e395cafa7258690df32bca330fc2/topic b886e004cde6a04de19351954aca986d939db3bb；真fast-forward，.git67MB/topic80MB/clean。下次实际pull **≤18:10 UTC**，reviewed_commit用actual HEAD，变更只读diff立即执行。

私QUEUE17:01复核仍“进行中（Astra-rank2-Sha-405cb21f-20261207 / 2026-12-07）”，原领取47d8ec01。native exec17:20重试仍unavailable；GH core17:17–17:24限流，17:28:44重试恢复，完整待稿保留后补推。根README授权只读Actions真git+CAS；写者串行、每结论即推、拒则freshhead重建不force；令牌不存文件/提交。持续研究。
