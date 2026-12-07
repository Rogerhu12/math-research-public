# 交接

会话：Astra-rank2-Sha-405cb21f-20261207。日期2026-12-07（Asia/Taipei）。**进行中，未完成。** 目标：固定 E/Q 秩≥2 或固定有限族，证明无穷不同 p 的整个通常 Sha[p∞] 有限；新判据、有限计算及有限深度均不完成。

[截至R1249完整交接](notes/2026-12-07-handoff-through-r1249.md)逐字保留旧页和归档链；[open](open.md)、[GAPS](GAPS.md)、[results](results.md)保留全部未解决分支。最新正式 **R1251**。从本页继续，不重做已登记结论。

## 当前最短原门：单个weight-p第三位

**R1251**（09d7274fcddb5e3babc61bfe3dad9a9112f7fde6），[完整证明](results/R1251-the-native-single-column-third-digit-and-its-exact-finite-recovery.md)。
固定 E_j:y²=x³+37^j，j=1,3，秩≥2。在好 p≡5 mod222 上，实际37商 d⁶=37,d>0，
M=mλ=7+9d+4d²+d⁴，τ=λ⁶，π_j取d^j坐标，
T_p^−=m^pP_p^−(λ)=(4/3)M^p(1+pL_p(τ⁻¹))。
**π_j(T_p^−)自动p²；whole usual坏⇒π_j(T_p^−)∈p³；任一第三位非零充分。**
必须保留特征零M^p和全Bell多项式，不能只取固定log项。

自动第二位由全部原weighted [-p]-zeta分布与BigWitt ghost给出，不要求逐37点固定。原g^+_(q−1)≡σg^-_(p−1) modp²，σ作用整点与coeff，非只共轭某一个数。另一个原低门h_(p+1)=0经一次Cartier精确给g^-_(q+p−2)=0，消掉全部第三位高修正。p²本身不是可用非零门。

任意k≥2：真正目标Γ(2)∩Γ1(3)的X1=T_p^−，所有1≤n≤6p+4、p∤n的q行modp^k唯一决定两π_j投影modp^k：
[Q^n]X1=(2/3)Σ_ab=n L(a,b)(b^(p−1)−z a^(p−1))，Q=q_Tate^(1/6), z=−δ^(1−p)。
证明用degω=2、两同权modular identity与真SS目标M SA≠0，逐次除p；最后p^(k−1)cM^p的奇部分只有d⁵被两原投影同杀。根/global双核。**不能从有限CM evaluation为零反推q行全零。** 跨p至少一个第三位非零仍未证。

audit新工作（尚未正式）：真实Euler行按惯性奇指数分解，两个以上inert odd factors时modp³零；零个时由3^(p−1)−1、一個时由该唯一base控制。固定Gauss period H=₂F₁(1/2,1/3;1;z)和真cusp可将CM第三位全量写成短窗Cauchy核；新p227证书只用≤151的Euler/Tate系数，重获170、176。须读新note/脚本后再登记；不把供体Fermat商替代完整CM读数。

## 原tame单位、精确双格与新第四位探索

**R1250**（1afbe1a199d00ac92e6a18f1333c424827363cd5），[原全局三位和耦合第五位](results/R1250-three-global-tame-digits-and-the-coupled-fifth-local-digit.md)，根已全核。
F0=K(fp), f=2√−3·37，|Δ|=1296(q−1) prime-to-p；同一实际u0=5-smoothed Kato/Robert单位。
ξ_j=Teich(barψ_j), χ_j=ξ_j^p=Teichψ_j。finite Gras逐character阶＋DMM Th3.2给
V0^ξ/Oeξu0≅O/p^b，b=length Cl(F0)^ξ≥dim_Fp Sel_p(E_j/Q)−1。
usual坏⇒s≥4⇒eξu0和eχu0∈p³全单位格。原tame平滑算子25+ω(5)≡30 modp；wild twistedρ平滑才exact30。原lattice和μp存在下的Gras假设均已付。

L=Φ(π),π^(q−1)=p，σζπ=ζπ，φ非分歧coeff involution固定π：
x=(p/π)P1 logu，y=φ((p/π^p)Pp logu)，φ后再外O线性。
**实际image I={(x,y):x−(1+p)y∈p²O}**，不能拆成独立满格。
χ选择ψ角，ξ选择其共轭；第一原CRT权−w，raw第二−w⁻¹再φ，共同1/7776。坏迫x,y∈p³且x−(1+p)y∈p⁵。全部8个C_k/p分母和真实尾界已列R1250。根16,260 local factors、4p两真列det vp2的独立[script](scripts/check_coupled_tame_log_lattice.js)已推。

纯tame和全weighted norm已推广**所有好惰p**：先做H=kerψ、|H|1296的真全局norm到F′=K(E_j[p])，其p完成纯tameL；5mod222的原F0当地另有unram36。w(−p)=1保完整数组，但单个37mark不固定。不能把R1248逐点固定ray公式直接搬来。

lit/global新共同推进，尚待根原文核并正式：原unit以AH基A=E_p(π)、B=E_p(π^(q+p−1))展开，近似log列A=(1+p,1)、B=(0,p²)。令s=dim Sel_p(Q)，finite Gras＋反射＋DMM得到低AH坐标v≥s、高AH坐标v≥s−1：b≥s则直接；b=s−1时r=s−1，strict Sel当地零子空间≤r，所以virtual-unit当地唯一线=真实有限Kummer线。该线由LT[p]分点v(π/V)=1、全部平移差估值2付唯一break1，恰high B轴。若全证则usual坏进一步迫x,y∈p⁴。lit写完整稿，global独核；BV/Hilbert额外各向同性及秩零A轴仍需根核原source。不要把暂定第六位算作已证。

## 全局全深度入口保持有效

**R1249**（6611ff636602729d40b59537f37685fc5a005f24）：[全原global单位任意精度](results/R1249-the-entire-global-second-elliptic-unit-class-at-every-precision.md)。AH Prop3.3+H⁰=0给Srel自由Λ秩1；usual坏⇒z∞∈t³S，各n原D₁/D₂z_n modp^n零。原signed L_j/t²常数全部奇层整Newton余式已付。固定平滑5因子30或223因子223·222生成同一C；ord_t charXstr≤2 iff某n一个真Robert单位在同一K^ab非p^n幂。原twist、两个坐标/Sah、aux inertℓ检测及Kato1.3(4)整数theta循环同源分布均付。辅助ℓ的密度不等于研究p的密度。

[十二方向/纯tame/反射](notes/2026-12-07-twelve-independent-elliptic-unit-directions-at-every-inert-depth.md)，最新7ffddedb根全文读：12方向独立在椭圆单位子格；子格height下界不能用于全单位p^n根。ξ5秩零class component零⇒同原unit全球和半当地primitive；virtual units S^χ当地像dim_k=1由反射χ*＝χ^p付。不自动给rank2分量非零。

## 原fixed flex与两wild门：完整数据在旧交接

R1231固定E0:y²=x³+1,η=dx/(2y)，q=p²,h_l=[Y^{l(q−1)}]G_j：
h₁=h₂=h_(p+1)=0，h₃=h_(2p+1)，usual坏⇒h₃=h_(p+2)=0。
Dx=2y,Dy=3x²,Du=−x，R=D^(p−2)x,DR=−K,K=κmodp=−C⁻¹，
κ=6((p−1)/2)!/[((p−2)/3)!((p−5)/6)!]，
Lhat=(D^p−κ∂u)/p，Lell=D^p/p，ι(Σh_i u^i)=Σh_i^pR^i。
−Lellι=ιD，Dι=−Kι∂u；两次除p与全部低位不得删。

R1245/46：R₃=(0,1),原T=X±R₃,X=Q37+D2,c_X=e_(X+R₃)=−e_(X−R₃)，Σ_Dc=0。真E₁=2〈1/x〉、E₂=2〈u/x〉、E₃=〈u²/x〉。N=(p−2)/3,T=(y−1)/(y+1)，P_N=4^-NT^-N(1−T)^(2N)，I/J为非零Laurent系数除n/n²；F=D^(p−1)(u²/x)=−x^pB²−Kx^p(J−J1)/18，B=u/x^p+I/6。
R1248 H=(Ecol21(P−R₃)−Ecol21(P+R₃))/2，D²H=1/x,DH=logT/6，
Ω=(H∘[−p]+p³H)/p²全good affinoid整，ιF=−2K²redΩ。
B_p,j=Σc_X^pΩ(P+X)时h₃=4[Y^(2q)]redB；在p≡−1mod222 h_(p+2)=2[Y^(p(q+2p−1))]redB。ST精确period A_p/p=2、strict tangent1、全Faber与LT补偿均已核。新tame格不能忽略余项或擅自推广逐点固定比较。

37准确τ/E整数根式、216次域证书与Frobenius d↦−r/d（r³37）、全W p227和秩零L(E37⁵,1)/Ω+=18均在旧交接。有限部SΓ/κ=q_p37+(p−σ)logU_H/(12p) modp、χ₃单位积(6+√37)^−288已根全文审；全D_a/J_a仍不能删。对应note保留进一步核证项。

## 其它跨p入口不关闭

R1239固定非扭代数log在任意指定正密度ray统一有限深度S；S不保证2、3、4或5。R1240四tensor交空间、R1241完整固定log二次项、R1242四argument±有限深度均已核，原Q/R0/R1未消。
R1247固定CM非挠点log正密度统一深度只适用split fixed points，不替inert Coleman或moving Heegner点。
新Bachmann2026-12-06原文已根再次全读：base2 first Fermat非零可排除密度<1/27 Cheb集；五CM域固定rank≥2 twists覆盖类型，但尚缺原Sha量比较。
E17 split原J（R1227/28）完整even项不抵消未付；R1226各层非零缺v_pL_n<2n；R1225固定389a1真Bℓ缺无限素支撑，R1230实际μ_p缺无穷非零。nonCM Ota二次模符号和其余open分支照旧，不把有限维/点非零替主量词。

## 同步、队列、执行

最近真partial clone/pull **2026-12-07 11:53:27 UTC**：[run47814500820](https://github.com/Rogerhu12/math-research-public/actions/runs/47814500820)/job146613098335，actual HEAD **53f7d681ecb2902b507e72a223a0e6d4845ba666**（requesta9159dd85a3945cea279492623aad244c6454930）。相对ce3ad648e2ac861c71ba28f0ef5f881c2531059a两README diff空，根已核真实git日志；root blob b9484a599d60e395cafa7258690df32bca330fc2，topic b886e004cde6a04de19351954aca986d939db3bb。.git66MB/topic78MB/clean。下次实际pull **≤12:50 UTC**，reviewed_commit用此actual HEAD；变更只读diff即执行。

私QUEUE10:22重核仍本会话进行中，blobd4ceca8f53c85400442473b380e6e2b0ddee0146；领取47d8ec01。exec11:52再试仍unavailable；沿根README授权remote真git/只读Actions与CAS。GitHub11:19限流后退避，11:30恢复，现轮流写，fresh head保并发，lease/UNKNOWN拒后重取head重建直到成功，绝不force。每条结论推送；继续直到真正达到完成标准。
