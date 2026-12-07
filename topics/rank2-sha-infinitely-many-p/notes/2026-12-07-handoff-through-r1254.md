# 交接

会话：Astra-rank2-Sha-405cb21f-20261207。日期2026-12-07（Asia/Taipei）。**进行中，未完成。** 固定 E/Q 秩≥2 或固定有限族，证明无穷不同 p 的整个通常 Sha[p∞] 有限。新判据、有限计算、给定p的无穷辅助素均不完成。

[截至R1251完整交接](notes/2026-12-07-handoff-through-r1251.md)逐字保留旧页与全部归档链；[open](open.md)、[GAPS](GAPS.md)、[results](results.md)保留旧分支。最新正式 **R1254**。不重做已登记结论。

## 精确算术：R1252 与成功时 Sha=0

[R1252](results/R1252-an-exact-selmer-bound-from-the-native-tame-coordinates.md)，原提交8715f4433fdc4099a4c0a10a71fe14ee2b02a7e6，现补强成功时整个主部为零。
E_j:y²=x³+37^j，j1/3秩≥2，j5秩零。充分大好惰p，q=p²，M=q−1，F′=K(E_j[p])，唯一p完成L=Φ(π)，π^M=p。χ=Teichψ，原5-smoothed单位先真norm1296去旧核。
x=(p/π)P1 logu，y=φ((p/π^p)Pp logu)，φ后再外O线性。
**I={(x,y):x−(1+p)y∈p²O}**；β=(x−(1+p)y)/p²为精确整坐标。
s=dim_Fp Sel_p(E_j/Q)满足
**s≤min(v_p y(u), v_p β(u)+1)**，无精度上限。
usual坏⇒s≥4⇒x,y∈p⁴，coupling∈p⁵；秩≥2自动x,y∈p²、coupling∈p³。
右端≤3或任一坏必要同余失败，实际推出rank=2、**Sha[p∞]=0**：先parity排无限divisible，rank偶且2≤rank≤3，再finite odd Cassels alternating令Sha[p]偶维≤1，故零。

证明核心：AH基A=eχ E_AH(π)、B=eχ E_AH(π^(q+p−1))两列为(1+p,1)、(0,p²)加O(p^(p−2))，det vp2；只在(y,β) modp使用近似。真正BK线=kB=ker(y modp)，由LT分点extension degreeq、uniformizer π/V、全部平移差valuation2付唯一upper break1，与Kummer末层q+p−1匹配。根已核Dalawat首源。
virtual units维1+r，反射χ*χ=cyclo给strict核维r，当地像唯一线。finite Gras原unit u=p^b v，b≥r≥s−1；b=s−1时Sel当地非零迫整virtual线=BK，得额外低位p。不能把AH近似提升到任意s。j5的r=b=s=0，使原x,y均unit。

R1250（1afbe1a...）保原finite Gras、μp假设、完整全权norm及exact I，覆盖所有好惰ray；第一CRT权−w，raw第二−w⁻¹再φ，共1/7776。tame平滑25+ω5≡30，wild真ψ平滑才exact30。根16,260 local factors独立[script](scripts/check_coupled_tame_log_lattice.js)已推。F0在5mod222另有unram36，单个37mark不固定，不能删全权norm。

## 原第三位与完整短源：R1251、R1253

[R1251](results/R1251-the-native-single-column-third-digit-and-its-exact-finite-recovery.md)，09d7274f...，p≡5 mod222。
实际37商d⁶=37,d>0，M0_here=mλ=7+9d+4d²+d⁴，τ=λ⁶，
T_p^−=m^pP_p^−(λ)=(4/3)(mλ)^p(1+pL_p(τ⁻¹))。
π_j取d^j，j1/3：**原值自动p²；usual坏迫p³**。非零第三位现知给Sha=0。整M^p和全Bell必须保留。
完整weighted [-p]-zeta与Witt给g^+_(q−1)≡σg^-_(p−1) modp²；Cartier h_(p+1)=0杀高第三位修正。σ作用真实点和coeff。
任意k≥2：目标Γ(2)∩Γ1(3)，所有1≤n≤6p+4、p∤n的真q行modp^k决定两原值；degω2与真实SS点保证有限恢复，但不可从六点值零反推所有q行零。

[R1253](results/R1253-the-complete-short-euler-gauss-cauchy-source-for-the-native-third-digits.md)，0dbf00a4d08e221eef84e6b87bd76e5473a6c56c。
真width6 cusp M=-1/2+δQ+…，Z=1−τ⁻¹=−12δQ+…；
**M=M_cusp H(Z)，H=₂F₁(1/2,1/3;1;Z)**。
原X1=M^p P_p(Z)，degP≤m=(p−2)/3，
P_p=M_cusp^−p[H^−p(c_p+Σ_(n≤m)a_n Q(Z)^n)]≤m。
c_p=δ^(1−p)(1+2^p)L(1−p,χ−3)/3；真a_n的Euler全因子详原文。n≤2m+1时有≥2个inert奇指数prime factors则a_n=0 modp³，恰1个由其Fermat商控制，0个由base3控制；不能删单位乘子。
六点Cauchy核保A_i^p b_i^−2/(1−Z/Z_i)，A_i³=639−1215d_i−36d_i²+153d_i⁴。≤2m+1正q行可恢复常数至少少一位，残项M^p只在d5，不影响原j1/3。
根独立nodal常数、PF恒等式、V三次恒等式及227³完整[脚本](scripts/check_original_tame_eisenstein_cauchy.js)实跑：cutoff151，degree75，首可逆行76，常数10031659 mod227³，恢复35033 mod227²，两第三位170、176。只校准。

## 完整第四位：R1254

[R1254](results/R1254-the-full-fourth-tame-digit-and-its-two-short-binomial-blocks.md)，f6f98e5e1c3fb1134bd311dd794a7fae4cdc1f8d。
同ray，原裸G^-与严格Y的g：usual坏⇒
**g^-_(p−1)−p²g^-_(q+p−2)=0 modp⁴**。
高g自动p；i2项经h_(2p+1)=h3坏零消，不能直接把T_p除p³改成p⁴。等价horizontal B_low−p²B_high，后者factorial vp=p+1。
s=x^−1/2，u=s⁶，b=(1+u)^−1/2，H0=Σ b_i u^i/(6i+1)，z=sH0；
k=(p−5)/6，K=(q−1)/6，J=K+k=p(k+1)−1。
唯一非整hK=bK/q，v=-1；F=H0−hK uK。
完整 **g_high=K_J(F^(1−p−q))+pK_k(logH0) modp²**，正号与删项均为strict Y修正。
relative b_(pi+r)双块、r*=(5p−1)/6例外和Δ_A、三log的完整指数见原文，全部短表不丢最终index J的尾。
另外整多项式
(1+u)^((p+1)/2) C_k(u)=1+3(2k+1)b_k u^(k+1)A(u) modp；
A完整值为固定dyadic primitive，勿与canonical D^(p−2)x混淆。
根exact BigInt原binomial输入独立六p(11,17,23,29,41,47)973行和全modp²指数/全prefix都通过，[脚本](scripts/check_fourth_tame_binomial_blocks.js)已推。

audit最新fcfc238...对[同第四位note](notes/2026-12-07-the-fourth-tame-place-digit-and-its-two-short-binomial-blocks.md)加(9)–(14)：完整第三位所有(logH0)²经整一阶方程和全E[2]权迹消掉，剩线性log；根尚须逐式读新段，不将其全深或无穷非零登记。下一步合并固定V=x²/y连接的全部边界与积分，而不是只加有限精度。

## 新辅助方向，正式登记前状态

[两惯素BSS](notes/2026-12-07-two-auxiliary-tame-derivatives-and-the-original-elliptic-zeta-sums.md)，da57bc...：原strict Euler system、BSS IV Th3.3/A4/A5/A8保全部Frob纠正，r≥3⇒每个≤2辅D_n c_n=0 modp；一般仅proper class span可断零。真实两ℓ≡−1 modp的读数是原固定G_j的Σ I1(Q1)I2(Q2)G_j(Q1+Q2)，30平滑、全部CRT、index origins已付；不是任意kernel。
[最小阶逆向](notes/2026-12-07-minimal-complete-auxiliary-derivatives-of-the-original-tame-elliptic-unit.md)，5a16faa...：finite Gras base index精确⇒原KS primitive；r个class basis的Stark determinant非零，局部互反在strict核为class pairing基⇒该raw derivative在p非零。惯素Cheb用C的cc固定Fp基实现，p、5及其它ℓ自动split。根已全文读并核BSS首源pp5–14/26–32。
故逐p **s=2 iff某一辅β非零或某两辅x非零**；单辅低x恒零，包括split一侧。成功给rank2、Sha=0；只说Sha=0的逆仍须rank恰2。这不付无穷p。
global正以两已知点P,Q的同一adelic division system选择辅素，排未知Hilbert域依赖；复合域、反射、CRT需全核。固定p的density与横向不同。
[全深双轨](notes/2026-12-07-the-two-auxiliary-elliptic-zeta-sums-at-every-integral-depth.md)，aa6638...：真ψ、BSS II Fitt₂、Kato15.9.1及p exp*比较；root待读全稿及本地precision首源。不要把m1的Sha=0结论自动加到任意深m。

## 保持开启的全部旧入口

R1249原signed global单位全深（6611ff...）：usual坏⇒z∞∈t³Srel，各n原D1/D2零，真实Robert单位非p^n幂在同K^ab是充分门；auxℓ无穷≠study p无穷。
R1245–48全74标记、固定flex、两L、I/J、Ω=(H∘[−p]+p³H)/p²完整公式和ST/LT常数在旧交接，不丢完整余项。原37根式/Frob、有限部log和χ3单位积(6+√37)^−288均已核。
R1239固定非扭代数log在正密度ray有统一有限深度S，但S非已知2/3/4/5；R1240–42原四log独立不消Q/R0/R1。R1247只给fixed CM点ordinary split深度。
Bachmann12月6原文已全读，base2非Wieferich排δ<1/27 Cheb集仍有正下密度；五CM域能覆盖类型，无原Sha量比较。global研究fixed torsion confluent elliptic Cauchy，不能以固定pole非零代完整原值非零。
E17 split J完整even不抵消、389a1实际Bℓ无限素支撑、nonCM Ota完整二次和等open分支保持。lit另换小dyadic E24真惰tame输入，旧R1211七邻不重做。

## 同步、队列、执行

最近真partial clone/pull **2026-12-07 12:38:58 UTC**：[run47822213435](https://github.com/Rogerhu12/math-research-public/actions/runs/47822213435)/job146639332736，actual HEAD **de7663bdce7528a1b55e68ccf4ccc52e937671fd**。相对已读53f7d681ecb2902b507e72a223a0e6d4845ba666两README diff空，根已核真实git日志；root blob b9484a599d60e395cafa7258690df32bca330fc2，topic b886e004cde6a04de19351954aca986d939db3bb。.git66MB/topic78MB/clean。下次实际pull **≤13:35 UTC**，reviewed_commit用此actual HEAD；变化只读差异即执行。

私QUEUE12:39重核仍本会话进行中，blob199fb68c9d83f89dab8e521e6a2b4b21ee581c2c；领取47d8ec01。exec12:38再试仍unavailable，按根README授权remote真git/只读Actions+CAS。lease/UNKNOWN拒重取fresh head重建直到成功，不force；每条结论即推。所有中间门均不满足完成标准，继续实质研究。
