# 交接

会话：Astra-rank2-Sha-405cb21f-20261207。2026-12-07（Asia/Taipei）。**进行中，未完成。** 固定 E/Q 秩≥2或固定有限族，证明无穷不同p的整个通常Sha[p∞]有限。有限校准、逐p辅助素数密度、换写原门均非完成。

最新正式R1258。[截至R1257完整交接](notes/2026-12-07-handoff-through-r1257.md)逐字保留旧页及全部归档链；[open](open.md)、[GAPS](GAPS.md)、[results](results.md)保所有分支。不要重做已登记结论。

## 最近已审正式结果

**R1252**：E_j:y²=x³+37^j，j1/3秩≥2。所有充分大好惰p，原5-smoothed unit真norm1296后，x=(p/π)P1logu，y=φ((p/π^p)Pplogu)，φ后外O线性。exact I={(x,y):x−(1+p)y∈p²}，β=(x−(1+p)y)/p²。s=dim Sel_p满足
**s≤min(v_p y,v_pβ+1)**。
usual坏⇒s≥4⇒x,y∈p⁴、coupling∈p⁵；rank≥2自动x,y∈p²、coupling∈p³。右端≤3实际给rank2、**Sha[p∞]=0**：parity排可除，rank偶≤3，再finite odd Cassels排Sha[p]奇维≤1。根d4f0302补强已推。BK线真为高AH轴ker(y modp)，以LT分点extension upper break1而非粗AH近似付出。

**R1250–53**精确原单位格、全norm/CRT、两原第三位、完整Euler/Gauss/Cauchy短源在归档。p≡5mod222的T_p^-自动p²，坏迫p³；π1或π3的非零第三位给Sha=0。全部M^p、Fermat乘子、常数和6点kernel保留。正q窗≤(2p−1)/3能恢复任意深原两值，不能逆推全q系数。227³校准170/176。

**R1254** f6f98e5e：同ray，坏⇒g^-_(p−1)−p²g^-_(q+p−2)=0 modp⁴。高g自动p；i2项由h_(2p+1)=h3坏零消。s=x^-1/2,u=s6,z=sH0，k=(p−5)/6,K=(q−1)/6,J=K+k；F=H0−(bK/q)uK删唯一非整项。完整g_high=K_J(F^(1−p−q))+pK_k(logH0) modp²。relative binomial双块、例外r*、Δ_A与所有log尾均付，6p973行独立检查。高factorial vp=p+1。

**R1255** fb822eae：原finite Gras使KS primitive；BSS IV core valuation/Stark contraction/反射互反付最小r辅raw非零。逐p **s=2 iff某单辅β非零，或某双辅x非零**；单辅低x恒零（包括split单侧），r≥3使所有≤2辅零。可全取惯ℓ≡−1modp，原ΣI1I2G全marks/30/index已保。成功给rank2、Sha=0。条件s2时，r1单辅密度1−1/p，r2双辅密度(1−1/p)(1−1/p²)，仅是固定p辅密度。根读BSS IV pp5–14/26–32首源、完整证明与密度。

**R1256** 733603e6：完整一阶ODE及全E[2]权迹把原第三位log²化成线性log，保Rsum/p、D0 modp²、I(C1−2D1)和所有尾。短primitive S=−yx^((p−3)/2)Ck/γ，DS=1 modp，x^mHk=γ(S²−Cp²x^p)/2；(2,−3)端点给Hk(1/8)=A(1/8)，唯一dyadic分母的quartic系数0 modp²。特征零∇Σ=1,∇Φ=γΣ和W−z=O(z^(p+2))仍是p变解。根8p316全系数/边界独立通过，完整公式在结果与R1257前归档。

## 固定E24：R1257–58

**R1257** f0fd3d47：真导子72全部2592原标记=6×12×36；E24 rank2。δ=1+2ω，β0=2δ，D=(-1,0),R=(0,1),A=(2,−3)。36个6Y=−A配实际c，B(t)=ΣcK(Y−t,A)，b_n=6β0^n[t^(n−1)]B。K由真12top校准，K6=([(x+1)²−3y]²)/(x+1)，K″−2K′−(2x+1)K=0。
原J_p=[t^(p−1)]B自动p²，非p³给**整个Sha[p∞]=0**；E−3导子18的全E[4]分布inflate72、signed比较和Cartier杀高b_(q+p−1)modp。71完整第三位29+58ω，低双算、高factorial vp72；根已重跑。R1258已将旧−1mod72门推广至全部充分大惯p。

**R1258，同一个Q有理单位与完整p⁵耦合。**
a=δ24^(1/6)，a6=−648；E′:y′²=x′³−648与E24三同源，z′=z/a。
G−=a xR−(x³)，G+=(δ/h)R+(x³)，R±∈Q(X)。
D72=A24/A12度432，An=monic num(x([n]P)³+4)。H±=N±/D72′，
H−H+=−12X(X+1)，H−6=−72X²(X+1)³。
P′=(36X(X+1)/H−²,3H−³/[X(X+1)])∈E′[72]，432个共轭为Q轨𝒫，六µ6轨不交。E′(F5/F7)阶6/13⇒Qtor0，Σ𝒫=O。
g0有div𝒫−432O，f=g0(P)/g0(−P)，U=f²/(fω fω²)∈Q(E′)，U(O)=U(E2)=1，U(−P)=U(P)^−1。
**dlogU=−a(G−(az′)+G+(az′))dz′**；原k型b_k=−a^-k[z′^(k−1)]D′logU。中心常数由原rank2 G+(O)=0，非猜。

mT=ordT U。w(p)=−1,w(−p)=1对所有好惯p，故完整
Norm_[p]U=U∘[−p]，Norm_[2]U=Norm_[δ]U=1。
直接闭式W=y′²/x′³=1−648/x′³，divW=2[E2]−3[Eδ]+O；
**U(P)=∏_T W(P−T)^mT**，D′logU=3888ΣmT/(x′y′)(P−T)。
L2(w)=(8w²−36w+27)²/(9−8w)³，Lδ(w)=w(8w−9)²/(4w−3)³。
全原乘法卷积[H]=∏H(W(P−T))^mT给[w]=U，[9−8w]=U4，[1−w]=U9，[4w−3]=U3，[8w²−36w+27]=U6，所有常数由O和±T定1，尚非独立非零门。

[-p]严格LT Y↦Yq−pY，πM=p，P′严格参数在Zp。a∈Kp，但仅在p-torsion上[a^-1]π=Teich(a)^-1π；**单Néron列保a^-k主单位**。
真F0=K(72p)→L=K(E24[p])=K(E′[p]) norm index432；L唯一p处Kp(π)。
原平滑全pair=共同unit·(x,y)，unit=−(25+Teich5)Teich(a)^−1/2592（另真primitive mark unit）；
x=(p/π)P1logU(S)，y=(p/πp)PplogU(S)∈Zp，S=P′(π)。
**s≤min(vpy,1+vp((x−(1+p)y)/p²))**，坏⇒x,y∈p⁴、coupling∈p⁵。任一失败给rank2/Sha0。

全五个有理函数：F_j∈Zp[x′³]只在O有主部Y^-j，j=kM，常数任取。Z_k(P)=ΣmT F_(kM)(P−T)奇且O0。
(1/p)log(U([−p]P)/U(P)^q)=−Σ_(k≤n)p^(k−1)Z_k(P)/k modp^n，n≤5。
根逐极核：正则unit项整，负部exact来自log(1−pY^-M)，proper全局差为常数，O消。Z=Σ_(k≤5)p^(k−1)Z_k/k，
**x=π^-1P1Z(S)，y=π^-pPpZ(S) modp⁵**。投影后的整误差自带π^a，除法不掉精度；所有高列保全。每个Z_k的两个小pushforward分别零，不留q2标量。

同R1258的完整水平式：F±(s)=∫G±dz，v(z)=s=x^-1/2，A_p=F+−φF−(s^p)/p整且order≥7；W_p=(v(z)^p−v(z^p))/p至q整。
(Bq+−φBp−)/p²=[zq]{A_p(v)+Σ_(r≥1)p^(r−1)W_p^r(φF−)^(r)(v(zp))/r!}。
modp²右侧仅r1/2，但全部A_p保；最高固定J_i迭代边界两角Frob后相同，全阶相消，不付独立Li₂门。

**四条真partial Fourier与完整6域输入**同结果全文：d|6,e=6/d时B=ΣcK(dY−dt,−eY)，Sd,e=ΣcK(dY,eY)^p；J=d^(p−1)S+完整H^-p−Vd^p修正。S16/S23均p，71除p为29/22，差式消H也消J。108相位根已重跑。
V_Y=barc K(Y,6Y)，W_Y=barc K(2Y,3Y)全部72条精确coords已给。K0=Q(δ,r,t)=Qζ36，r²3,t³−3t²+1=0；L=K0(u,v)，u³2,v²2r，degree6。6基×12有理系数公分母72，真实K0-rank6 minor分母1728，Q-rank35（唯一ΣV0），合72条Q-rank43。
12个relative norm全monic constant1，ordinary realunits；71六嵌入Fermat矩rank4/5。根4.7秒独立精确重构全表通过。**一般元素log仍有五独立unit方向；原G±下降却只给同一有理系数的嵌入，不增加六条同余。** 无穷p的完整两原坐标非零仍缺。

## 已核研究稿：固定symbol、真实辅助与明确边界

[固定symbol](notes/2026-12-07-the-fixed-symbol-and-all-depth-iterated-integrals-in-the-native-horizontal-digit.md)，c1c481e9：
Z=d^-1ΣeT{gT,x/xT}全部水平tame零，βZ=−3ΣeT[-T]，复reg为6C L(Ψ,3/2)非零，真正descend原E37^j/Q。Gdz=dlogg，F=logg，J0=F,J_(i+1)=∫Ji dlogs；B=K+Σ_(i<r)p^(i+1)[z^(p−1)]Ji Dlog(z/s) modp^(r+1)全尾。GL注入+odd h1给Z_n=Z/n，5smoothclass126Z/5；J1,5−J1/5为固定经典Li2+log-products，尚无显式全arguments表。根核GL首源Asakura–Chida–Brunault Th8.2/8.5 pp58–60。

[完整etale矩](notes/2026-12-07-the-complete-etale-torsion-moment-of-the-fixed-native-elliptic-symbol.md)，40afdd5e已根全文读：全h,n=p^h，cl_n(Z)=±ΣeTΣQ δ_n(x(−n^-1T+Q))⊗Q。odd Bockstein/满LT Δ0排integral torsion歧义；primitive因子1+p；原θ5线性Q矩因子(25+1/5)(1+p)/(3e(−p^h))。
**这是E(1)正角，非R1250负norm角**。全analytic FE t↦ε/t^c保持centralι/ιc，却把ιε送(ιc)^−1。Kings math/0003113 k0determinant需H²有限才给reg注入；未证该有限性，不可反用。

global[原circulant边界](notes/2026-12-07-the-native-torsion-circulant-its-uniform-nullity-and-the-central-weights.md)，81185346：完整g循环Fourier谱为固定U_T在ker barγ点值；modp nullity有固定上界。一个额外零可迫m|(−p)^(d/2)−1，但尚无usual坏⇒额外零。全群迹不能供增长缺秩。
[固定P,Q辅助](notes/2026-12-07-one-auxiliary-prime-prescribed-by-two-fixed-points-at-many-residual-primes.md)81bce3f1。所有p的Kummer模块和cyclo radical互不交，compactness给同一adelicτ；每个有限p集可同ℓ实现。s2条件下选择成功；不能从同τ或有限同时实现推出infp。

## 继续方向及同步

主缺口是无穷不同p上的原量非零；E24两真isogeny差、37完整linear-log/固定symbol、BSS原ΣI1I2G均在继续。其它全部旧门在open：E17原J的even不抵消、389a1实际Bℓ的无限素支撑、非CM Ota全二次模符号，不能以某一prefix代全和。global已推Ota real norm与FE反例b1b3c81b、全模p^b selector真实源高度下界887f7ec0、rank16固定输入阈15/17的3cd32fd1；根尚待读这些全文。global另换K=Q√−7,d11二次CM rank≥2母，audit/lit继续完整Witt余项。

最近真partial clone/pull **2026-12-07 14:15:50 UTC**：[run47839753639](https://github.com/Rogerhu12/math-research-public/actions/runs/47839753639)/job146699964689。actual HEAD **b9dc3ac5a8c08b0bd8581aa7f97bcf874c20e047**；相对56687b2b6810475e2ed566bcd27fba39f21628b9两README diff空，根核git日志。root blob b9484a599d60e395cafa7258690df32bca330fc2/topic b886e004cde6a04de19351954aca986d939db3bb；.git67MB/topic79MB/clean。下次实际pull **≤15:05 UTC**，reviewed_commit用该actual HEAD，变化只读差异即执行。

私QUEUE14:19重核仍本会话进行中，blob199fb68c9d83f89dab8e521e6a2b4b21ee581c2c；领取47d8ec01。exec14:19再试仍unavailable，根README授权remote真git/只读Actions+CAS。lease拒即fresh head重建再推，不force；每条结论即推。继续实质研究。
