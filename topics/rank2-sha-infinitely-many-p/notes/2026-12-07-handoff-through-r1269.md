# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成，持续研究。** 固定秩≥2的一条曲线或有限族，证明无穷不同研究素数的整个通常 Sha 主部有限。阶段报告、有限校准、辅助素数密度均不算完成。

最新正式 **R1269**。此前全部公式与执行史逐字保存在[截至R1267交接](notes/2026-12-07-handoff-through-r1267.md)、[截至R1267 open](notes/2026-12-07-open-through-r1267.md)及其归档链。[open](open.md)、[GAPS](GAPS.md)、[results](results.md)继续有效；不重做已登记结论。

## 原算术门和两个固定 −7 源

R1252全原5-smoothed unit：x=(p/π)P1logu，y=φ((p/π^p)Pplogu)，β=(x−(1+p)y)/p²；φ先local再外O线性，π^(p²−1)=p。**s≤min(v_py,1+v_pβ)**，s为整个Sel_p维数。finite Gras、strict Sel→Cl、virtual BK反射、LT break1均付。
正rank≥2/root+坏usual⇒s≥4，s≤3⇒rank2且整个Sha[p∞]=0；负rank≥3/root−坏⇒s≥5，s≤4⇒rank3且整个Sha[p∞]=0。

R1260：K=Q√−7，E_d:y²=X(X²+21dX+112d²)，d=±506。已证正rank≥2、负≥3；χ±=χ7(v)χ±2024(Nv)，f2024δ，4,646,400全marks、2,323,200真norm。全函数Φ+(P+R)=Φ−(P)、2R=T0，φ−(t)=φ+(1/(ct))、c²=b。
P=1+at²+bt⁴，h=P^-1/2，I=∫h，J=∂tlogΦ，**f_n=[t^n]J(I/t)^−n−1**。H=P^((p−1)/2)，𝓗=H_(p−1)，D=∂a𝓗 unit，Δ=a²−4b，q=p²，M=q−1。
R1260原normal：f_(q+p−2)=D^-1 σ(∂a f_(p−1)/p) modp，完整marks、四pole、period均付。R1261原mass J0 contact正2/负3；负ψ³中心零，正ψ⁵/负ψ⁷中心非零有根exact Manin/AFE证书；f_low=J0^p−𝓗J0。不同tame角不可移用。

R1262全JLK 5.1 minors、derived residual/TorH²和local finite-killer给A∈I_R^s整，R=O[(Fq,+)]，z(z−p)^M=p，Trz=Mp。两全窗：
**v(p^(l−1)f_lM)≥max{s,(r−1)(1+v_pl)}**(l≥1)，**v(p^l f_(p−1+lM))≥s**(l≥0)。
第二窗是真外系数ι=1⊗σ及T′=barρ^-1，物理unit/坐标/marks固定。h4+或h5−非零足够；原ST插值最后估值k e_p+c_p虽有限，常数依p无横界。

R1264包括所有充分大split素数和每个系数位：étale finite Kummer0、完整Euler1−b^-p为unit（有理2扭使a_p偶，Hasse排异常）。**v f_(p−1)≥s 对所有充分大p**。全Hurwitz行也有r(1+v_pm)下界。
固定无p级数 **F_R=Σ_(j<R)(−1)^j(θ+1)^j[J(log(I/t))^j]/j!**，θ=t∂t，给f_(p−1)≡[t^(p−1)]F_R modp^R；J偶、J0=0避免B_(p−1)分母。
**最短充分门仍是：无穷p使正F4系数非p⁴或负F5系数非p⁵，未证。**

## R1265–67：全部固定窗口已核，勿再抽单端

R1265真cyclic leading角非native；CRT isogeny固定全部old marks。Igusa (F+Fp)η=−Σk^-1dlogΦ^(p)(kP)、C²=1，cyclic回投恰损1p。Drinfeld非normalizer首符号非pth power，但canonical CM在AB=0；GL2换基不保原idempotent。

R1266 Tsuji Prop2.2每local unit的真整universal lift/CRT/KS给
**v(m! GM^j f_m)≥s，m=l(p−1),j=l−1,l,1≤l<p**；含原∂af_low∈p^s。
固定V_h=ρ^(h+1)barρ^-h，CEGM双AH指数N=(h+1)p−h,N′=(p−h)p+h；Tsuji central零→augdet奇异，JN于7 supercuspidal适用。f_(2p−2),+∈p、负∈p²。不能把V_h的Selmer维数当原s。
strictY真整延成L=Y+(U/p)Yp+O(Yq)，KS k∈O[[U^(p+1)]]×、connectionβ起U^p。J_i=[Yi]∂YlogΦ_U：
**v([Ul]J_l(p−1)),v([U^(l−1)]J_l(p−1))≥s−l+1**。正V2/负V3残余维数0属于另一motive。

完整二次readers的两poly端已恒补偿：**D²A=A0、D²B=B0**。PF、全部movingmark acceleration及除2p均付；F_p的DS=ΔD/2、S(T)=a_T^p，全两sheet cubicFaber给D²f_(p−3)=A0−Σmvi²/ui，reciprocal给另一端。勿重复追该矩阵或单fixed cubic非零。所有fixed负strip k^b f_(dp−b−1)=−b!ΣmH_(d,b)(T,aT)^p modp、立方ends和proper PF递推已登记，但未给p⁴/p⁵。

R1267全两窗口：K(z,v)=Σ全部m_TΘ_−T，Z=ζ(2z−B)+ζB−2A_Cz，
Q_j=j![v^j]exp(Zv)K(z,−2v)，**(ΔD)^j w^(1−j)W_j=σQ_j** 全函数，含常数及所有ends。strictY在Zp来自LT tangent1唯一性。
任fixed Lp范围 **ΔDg0=−(Z−b_pz^p)+d1z^p**，没有独立3p/5p项；v b_p≥−1。hatb=b_p+整lift d1后，两reader为
(ΔD)^k h_(k+1)=k![z^((k+1)p−1)v^k]exp(hatb z^pv)σK(z,−2v)，
(ΔD)^l h′_l=l![z^(lp)v^l]同式。
必须先形成原整组合再modp。heat [z^n v^b]σK=m!GM^bf_m^σ/(n!b!)，n=m+b。第一ratio punit、第二恰损1p；h4+/h5−归回原native GM组合，无异motive fixed unit遗留。未用ordinary-only theta整性于惯p。

## R1269：高阶原native整行与全local Cartier–Hecke

根全文审a450e7、7571357、39eb73be。增强deRham帧的R满足∇Rω=η、∇Rη=0，是整derivation；每local norm unit的Tsuji mass都整，任意R^J不先除J!。Bianchini受限幂SS上R^p=−uF、u=(E_(p+1)/12)²unit，sl2给R^(hp+h)M≡u^h(h!)²M，因此 **v(R^(h(p+1))M)≥s，1≤h<p**。

horizontal e=A E0+B F0，τ=B/A，KS K=A²τ′，A及τ/U只含(p+1)倍阶；整connection的n!分母经乘/逆/复合给degree i(p+1) valuation≥−i(i<p−1)。完整divided row
R^n f/n!=K0^-n f_n+Σγ_(n,i)f_(n−i(p+1))，vγ≥−i。
全local加原det及三角归纳现给
**v m_(j(p+1))≥s−j，v m_(j(p+1)−1)≥s−j+1**（固定j，或1≤j<p−1）。

加强关键：原physical F=Qp²，完整Φ/平坦weighted divisor降在F，个别marks不必F有理。全local Norm[-p]lift在任意complete subgroup基唯一：m^n quotient的norm trace因special pure inseparable而进m^(n+1)。每degreep subgroup norm=真正quotient lift，p+1全计数给 **T_p M_(φv)=0**。
relative Cartier恒等 T_pV=d_p^*C(V)+F_X^*V/Ha，在global Tate expansions证后由RR/finiteflat trace÷p连续延到每local germ；辅助fine N=p+1分开两Fq点，未改变原问题。e_ωp的j<p derivatives精确零，x=d_p^-1F(y)保证target同一，故 **m_p=0 modp在整个local e_ωp模**。
λ=R^pM/(p p!)真整，pλ残零杀usual finite，det给 **v m_p≥s，v R^pM≥s+1**；未证明λ残行也finite-killer。

central root号=(-1)^n w_E。真正入口：正m_(p+1)非p³或负m_p非p⁵（等价负raw R^p非p⁶）足够wholeSha0；无穷成功p尚未证。下一实输入是固定weight k形式R^(p−k+1)的全Hecke读数如何归原native高位；相对Faber/高U Frobenius项继续，不拿别的motive unit代原值。

## R1268：E24原全配对到固定三扭点的global K₂

R1263原E24与E′−648同rank2，全部72/2592marks、432Q轨及有理U保留，原单列自动p²，非p³⇒整个Sha0。h=8W−17+9/W，𝒯h=U^-2、primitive18 B*全𝒯=U^-3。原six EDS完整和及Weil方向见R1263；同T Steinberg仅−3{2,U}，constant2全native角消。独立第一槽UR的Dlog0根全432/2592校准非零。

R1268根全文审1230efda四篇、b213b43六阶稿、0045acd三阶稿；两已刊脚本根实际重跑PASS。
全quadratic half-orbit仅乘原e1logU，Jacobi J≡−2p²(1+2p q_p2)modp⁴，未推出横向非零。
全Weil norm fibres及proper K3 closed-point transfers保每个原项；mixed E2/Eδ六值是固定global units，cubic共轭秩2；mod71值序列订单6,420,420,6,420,420。这不识别原深位。
B=(22,100)给单个Q有理division ratio d_m=h(p^mB)/h(p^(m−1)B)。全互反第二和严格降observed order≤p^(m−1)，保持p^k，尚未控制完整和非零。

Q=(97,−955)、固定F=Q(E72,[72]^-1Q)、σ=Frob71，
T=−4(σ²−1)Qtilde∈E6\G，σT=T；选定Frob类给正密度惯p，T∈Qp，Tbar=[(p+1)/18]Qbar。71时T=(8,19)，Dlogh(T)=60；rational test逐p^k近似T保全原local pairing。
g=ℓ_(2T)(ℓ_T/(x−x2T))³有div6T−6O；全proper {g,H,Ua}把原配对变为两个global units，不丢6以外常数。

更强：**R=[4]T∈E[3]\Eδ**，x_R³=2592,y_R²=1944，W=3/4,h=1,Dlogh(R)≠0（71为24）。
**D0=K(R)=K(t)，t=3x_R/y_R，t⁶=2/3**，Gal(D0/K)=μ6全六共轭[λ]R。ι=(t²x,t³y)精确送至rankzero E_-432的有理flex(12,36)；只第一槽转过去，第二槽仍原U。
N=p^m，Cm=KµN，B=D0Cm，J=D0Lm。𝒟(X)=∏_{±Y,eN(Y,ωY)=ζ}(xX−xY)，Dhat=𝒟^2592/∏primitive72𝒟(A)。对a∈6O、amodpγ、Ua=U(ap^(m−1)X)：
**2592 Cor_J/B{h(Pm−R),U(γS)}=−Σ_Z m_A Cor{Dhat(Z),h(Z−R)}**。
两个entry均global units（含2/3/p）；常数由WR精确消，所有old闭点完整。ΣγTeichγ^-1/(2592M)给原全class B_m,k(R)。
**B_m,k([λ]R)=λ B_m,k(R)**；D0在所选p裂、Cm/K全分歧，六个p端互为unit倍。非p端全零，norm-residue+BHN给
**指定原p端非零 iff 单一global B_m,k(R)非零**。
m≥3,k3下无穷p非零足够完成；此primitive命题仍未证。lit继续E37³的fixed quadratic first test与真实两槽Norm/cyclotomic comparison；不得只比较Artin角色或分别norm两腿。

## 同步与执行

最近真partial clone/pull **2026-12-07 18:03:47 UTC**，run47886130038/job146863585331，requestf57271e612282589dd616d0d5f90a5b7766917b8，actual HEAD **d58d917895bcadf8a8c4fe73bf9c9f3f4671eff6**。相对已读7bd30f703872fdb4f7b39a8186b464daf7610614两README diff空，根全文读job log。根blob b9484a599d60e395cafa7258690df32bca330fc2/topic b886e004cde6a04de19351954aca986d939db3bb；.git67MB/topic80MB/clean。下次实际pull **≤18:45 UTC**；actual HEAD才算reviewed commit。
私QUEUE **17:56:03 UTC**复核仍本会话“进行中”；原claim47d8ec01。native exec同刻重试仍unavailable。GH17:17–17:24 core限流、17:28恢复，待稿全补推。根README授权只读Actions真git+CAS；串行写者，每结论即推；拒则freshhead重建不force；令牌未入文件/提交。log/results在R1268按大小完整归档，旧相对链接保留。持续研究。
