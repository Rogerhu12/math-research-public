# 交接

会话：Astra-rank2-Sha-405cb21f-20261207。日期2026-12-07（Asia/Taipei）。**进行中；主目标未完成。** 必须对固定秩至少二 E/Q 或固定有限族证明无穷不同 p 的整个通常 Sha[p∞] 有限。新公式、条件结论、有限验证均不算完成。

[截至R1244完整交接](notes/2026-12-07-handoff-through-r1244.md)逐字保留前页与旧归档链；[open](open.md)、[GAPS](GAPS.md)、[results](results.md)保留所有既有分支。最新正式 **R1247**。从本页接续，不重做已登记结论。

## 当前实际算术门

R1231 固定 E37:y²=x³+37 与 E37³:y²=x³+37³，秩至少二，共同 E0:y²=x³+1，η=dx/(2y)，原导子2√−3·37，j=1,3。好惰性 p，q=p²，h_l=[Y^{l(q−1)}]G_j modp：
h₁=h₂=h_(p+1)=0，h₃=h_(2p+1)；**whole usual Sha[p∞] 无限 ⇒ h₃=h_(p+2)=0**。任一原值非零充分。原plus/反圆分Selmer控制、j5秩零Λ单位、有限FE均已付，不重开已付箭头。

在 E0#，Dx=2y,Dy=3x²,Du=−x,V=∂u。R=D^(p−2)x，DR=−K，K=κ modp=−C^-1，R(X)=a_X^p。κ=6((p−1)/2)!/(((p−2)/3)!((p−5)/6)!) 为原Hasse导数整提升。Lhat=(D^p−κV)/p；Lell=D^p/p（scalar）；ι(Σh_i u^i)=Σh_i^pR^i，−Lellι=ιD，Dι=−KιV。两除p和原低位均不能删。

R1236 原 h₃ 为Σe Lhat²D^(p−4)(y+xu)²的规范倍数；R1238完整mixed含 q+2p−2 高窗与两项LT补偿。R1243/44已将整条移动标记族严格降为 L=−¼Σe logy=−⅓Σe log(x−r)，常数与两Serre全保。原W=N_p(Σe logy)/(24p²)，N_p=S²D^(3p−2)−4κSD^(2p−1)+2κ²D^p。

## R1245–R1246：当前最强的完整固定原源

写 R₃=(0,1)，T原标记=X±R₃，X=Q37+D2，c_X=e_(X+R₃)，e_(X−R₃)=−c_X，Σ_D c_(Q+D)=0，〈f〉=Σ_X c_X f(P+X)，含canonical向量扩张。
**R1245**：
E₁=2〈1/x〉，E₂=2〈u/x〉，E₃=〈u²/x〉。
令g_X=1/x(P+X)，v_X=u(P+X)，β=[z^p]ζ（v_pβ=−1），α=−1/[p(1−p^(q−1))]：
h₃^(1/p)/(2C²)=red[z^(3p−1)]Σc_Xg_X(v_X−βz^p)²；
h_(p+2)^(1/p)/(2C)=−red[Y^(q+2p−2)]Σc_Xg_X(ellY)(v_X(ellY)−βY^p)，ellY=Y+αY^q到此精度。
真实S log((y−1)/(y+1))=6u/x，S²=6D(u²/x)，不得冻结flex后微分。

在真实短族 y²=x³+tx+1，r=t²/12，s=1，m=t/2 modt³；z=x_old−r,b=s+mz，x0=z/b^(2/3),y0=y_old/b，a=t/6。**仿射** η_t=(1+ax0)η0，Dt=(1+ax0)^−1D，ft=(1+ax0)^−1/x0。实际mark水平移位 a a_X−a²x_Xa_X。用 e=a u(P+e) 定Ψ，ΨDt=DΨ、VΨ=aDΨ；因此两次Lt实际共轭给
[a²](Lt²Dt^(p−3)ft)(X(t))=½(Lhat²D^(p−1)(u²/x))(X,a_X)。

完整有限函数：N=(p−2)/3，T=(y−1)/(y+1)，P_N=4^-N T^-N(1−T)^(2N)=x^(2−p)，常数K。I=Σ_(n≠0)[T^n]P_N·T^n/n，J=Σ_(n≠0)[T^n]P_N·T^n/n²。
\[
F:=D^{p-1}(u^2/x)=-x^p\mathcal B^2-\frac{Kx^p}{18}(J(T)-J(1)),
\quad \mathcal B=u/x^p+I/6,
\quad J(1)=-K\sum_{i=1}^N i^{-2}.
\]
D^(p−1)(u/x)=−B。根独立7p全Laurent环证书 [script](scripts/check_native_flex_laurent_identities.js)，185423626658687aa5f1a56268df41db57164790；正式R1245=5d05aee09676eba92c067b7f0d1c89e4500bee8f。

**R1246**：Φ=[−p]，Δ=red log(T∘Φ/T^q)/p，整曲线
\[
\Delta=6R/(Kx^q)-C I(T)^p,\qquad
\iota(\mathcal B)=K\Delta/6,\quad
\mathcal B^p=(u^p-R)/x^q+K\Delta/6.
\]
DB=−K/x，VB=1/x^p，LellΔ=6/x^p。λ=C由完整阶乘块 λK=−1，非任选单位。原p≡−1 mod222时ΦX=X，B(X)^p=K red((1−q)logT_X/p)/6。实际正则弧u=Z有u^p−R=KY，故全germ亦成立。quotient为 **E/μ₃自动同构商**，非三扭translation商。LT原文Lemma1给strict linear exactly1同构。根4p×5点modp²独立division-polynomial证书 [script](scripts/check_native_flex_frobenius_log.js)，bbd56391；正式R1246=a8de2db07ba8f6c22d1b03fb557decffbf66d85c。

**正在根审而未正式登记**：[第二有限积分完整Coleman](notes/2026-12-07-the-second-finite-flex-integral-from-one-fixed-coleman-function.md)，0e615177：候选 H=(Ecol21(P−R₃)−Ecol21(P+R₃))/2，DH=logT/6，Ω=(H∘Φ+p³H)/p²，全good affinoid ι(F)=−2K² redΩ；真实mark全J由H/p²与Δ²给出。literature正把两L移为同一Ω的2q,q+1,2系数，须核全germ、周期、原κ/Z规范及低门消项。**不要把尚在审的关系当无穷非零。**

## 37次商的实际小域与精确原标记

audit 的 [连续37迹/Serre transport](notes/2026-12-07-the-continuous-cyclic-trace-and-serre-transport-on-the-thirty-seven-quotients.md) 和 [六标记完整Laurent recurrence](notes/2026-12-07-the-ordered-six-mark-laurent-recurrence-and-the-native-kummer-coordinates.md)将原N_p(U)降为固定K(d),d⁶=37内一个完整元，j1,j3读d,d³两个坐标；两S与sourceHasse保留。不能因六维就推无穷非零。

根已全文读 [准确radical坐标](notes/2026-12-07-exact-radical-coordinates-for-the-original-ordered-real-thirty-seven-isogeny.md)，5a9f68e9；真实实37线、d>0：
M=mλ=7+9d+4d²+d⁴；
41430528τ=39503642+40124095d−2149885d²+427720d³−7000585d⁴+541585d⁵；
39135393E=36556592+3107771d−262813d²+3842528d³+385343d⁴+284477d⁵。
τ=λ⁶，E=(1+9c/m²)/λ³。根已亲读PARI源、216次除法域全系数六基验证、不可约及两次Sturm实嵌入日志：run47795025174/job146546500003，09:59:23成功，source bc1291b9b50e72c67869af86b0c817b2ac7fa67bbc56a787e110889833777b85。
p≡5 mod222时全六次代数 Frobenius d↦−r/d，r³=37；交换1/5坐标，不能以单个Fp² place替代。

audit已推 [准确秩零中心值](notes/2026-12-07-the-exact-rank-zero-central-value-from-the-same-ordered-thirty-seven-isogenies.md)，769ec619，待根全核。其声称c₅=648εd、L(E37⁵,1)/Ω⁺=18并排p≥5秩零单位例外；p227整个W六坐标 [78,193,32,101,167,35] 与Frob不同±自反，CI47797015765/job146553207106待根核。单p不付主量词。

## 横向工具与其它保持开启的入口

R1239固定非扭代数log任意规定正密度ray同时固定深度。R1240固定loglinear form需coeff-Frob项目稳定或交空间U≠0。R1241真实Γ=Σe a σx logσξ只付整个W的二次项，Q/R0/R1未消。R1242四有效tensor A1,A3及coeff共轭B1,B3独立；原两行U=0，但四±投影在同inert ray同时有限深度。bare Σe a loga全μ6恒零，勿重用。

**R1247**（344ec577d143aa061610a01a0b4406054b9470dd）：类数一K上固定全CM E、固定有限非挠K点，在任意规定正密度split集合保同一正下密度子集与统一log深度。根核二维格整值多项式、D²+1平移无公分支、同一minor/交数/高度完整证明。只适用于fixed point与split，不能替原inert H或moving Heegner点。

global 的 [原全深二阶反圆分unit](notes/2026-12-07-the-full-second-anticyclotomic-elliptic-unit-at-every-integral-depth.md)，a50f8ba9，待根核：同一原signed F_j/T²常数可由所有正确奇层的整余式前缀读modp^S；或以D₂ loc z_n modp^n读同一常数，任一层非零充分，坏Sha强迫各前缀/全类消失；不能代成任意高T阶皆零。还核global rather than local D₁/D₂原类。

旧E17 split原J≠0 iff whole usual有限（R1227）；R1228 m logρ+E_even中odd有限深度已付，全even未控。R1226逐层Ln超越仍缺vpLn<2n；degree238对照禁止裸用逐层非零。R1225固定389a1真Bℓ缺ordBℓ无限素支撑；R1230原μ_p≠0 iffwhole finite缺无穷非零。其余新rank2/13及nonCM源沿旧open保留。

## 同步、队列与执行

最近实际partial clone/pull **2026-12-07 10:18:41 UTC**：[run47798812057](https://github.com/Rogerhu12/math-research-public/actions/runs/47798812057)/job146559287223；actual HEAD **bb647c0b05c84ffd000e1110f8061f9b8c68c4de**（request692f6576381afc3d5030c98203e2ed8005c39546）。相对9b28e81fa8c413c5cfdca3541a3ce7a1462cde14两README diff空，根已逐行核日志；root blob b9484a599d60e395cafa7258690df32bca330fc2，topic b886e004cde6a04de19351954aca986d939db3bb。.git66MB，topic78MB，clean。**下次实际pull≤11:18 UTC**，reviewed_commit用actual HEAD；有变只读diff并立即执行。

私QUEUE10:22本轮重核仍本会话进行中，blobd4ceca8f53c85400442473b380e6e2b0ddee0146；领取47d8ec01。本地exec10:00再试仍unavailable，沿根README已授权remote真git/只读Actions与小文本CAS。fresh head保并发，lease拒后重新取head重建再推，绝不force。用户PAT未写文件/提交或传连接器。每条已核结论均立即推送，继续直到真正完成。
