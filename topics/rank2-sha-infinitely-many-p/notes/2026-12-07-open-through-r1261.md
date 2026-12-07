# 未解决问题与当前原始输入

会话：Astra-rank2-Sha-405cb21f-20261207。**主目标未完成，继续研究。** 固定秩≥2曲线或固定有限族，证明无穷不同p的整个通常Sha主部有限。

[截至R1258的完整open](notes/2026-12-07-open-through-r1258.md)逐字保留所有旧公式、研究笔记及其归档链。本页只更新当前可用结论；下述任一真正跨p门成功即可完成，不能以一个给定p的无穷辅助素数代替。

## 新固定二次CM主门（R1259）

固定K=Q√−7及E:y²=x³−35·121x−98·1331，二点2下降证明rank≥2。全f=44√−7的2400原marks，1200真norm，g5完整(25+ω5)因子及finiteGras/strictSel反射已付。Φ(Q)为globalunit，同样s≤min(vpy,1+vpβ)。未证主命题：任意有限素集外有惯p，失败x,y∈p⁴或x−(1+p)y∈p⁵；成功给rank2、整个Sha[p∞]=0。

Φ=A(τ)/A(−τ)，τ=2y/(X²−13552)，A∈K[t]固定degree300，J=A'/A+A'(-t)/A(-t)，P=1+231t²+13552t⁴，h=P^-1/2，I=∫h，B=I/t。完整f_j=[t^j]JB^-j−1；原Néron/LT七项两坐标已付，不能去掉B。算术baseline逐所有大惯p给Σα=0及f_(p−1)∈p²，故第一层JlogB与固定Σσαlogσα/p等式仅是普遍消层。

完整high f_(q+p−2)已化O(p)：H=P^((p−1)/2)，𝓗=H_(p−1)，T=Σ_(i≠p−1)H_i t^(i+1)/(i+1)，g=Σ_(β=±α)mβ β^pT(β^-1)/(1−β^pt)。
f_high=[t^p]{−(h/B)g+(tJ/∂a𝓗)∂a logB} modp。
唯一b_(q−1)删除用真f_low∈p²；exception以quartic reciprocal/[p](t)得−1/∂a𝓗。g1=−f_(2p−2)，native值全惯p为0：single-pole Sx^p+y^p−d_pS将全迹送Σχ(xa+y)，BKT两槽zw系数给L(barψ³,2)，其root−中心零。故最后B_(p−1)乘子也真消，整个high在Fp完成。根全部proof及两脚本重跑；真实p307全2400marks/600纤维/M1=g0=g1=0。

真正剩余是全low log²与完整high及更高coupling的无穷非零，不能以O(p)长度或额外中心消失宣称完成。新的固定pair及其完整导数比较已经登记R1260，见下一节。

## 两固定reciprocal源与完整正常导数（R1260）

固定d=±506，E_d:y²=X(X²+21dX+112d²)。五个有理点的2下降已严格证明正rank≥2、负rank≥3，root signs+、−；全χ±2024导子2024δ的4,646,400marks和2,323,200真norm，globalunit与R1252通常Selmer门全部保留。两完整单位经dyadic4挠平移Φ+(P+R)=Φ−(P)，在共同正模型φ−(t)=φ+(1/(ct))，c²=b。完整sum/difference源Vε(sε)，sε=t/(1+εct²)，微分为dsε/√((1+(a−2εc)sε²)(1−4εcsε²))，不能删旧椭圆修正。

原quartic全族固定b、a变，全部marks平坦延拓。f_n=[t^n]J(I/t)^(-n−1)，H=P^((p−1)/2)，𝓗=H_(p−1)，D=∂a𝓗 unit。**整个高项已化**
f_(p²+p−2)=D^-1 σ((∂af_(p−1))/p) modp。
完整四pole primitive、reciprocal ambiguity、period derivative、全部marked权及Lagrange残数均已根审；∂af/p整性已证明。真实第三位
**y/p²=σ(f/p²)−∂af/(pD) modp**。
p惯且1mod4的实际Frob：正反σ，负（传回Q(i)）固定；严格LT缩放共同unit。令A±=f±/p²,B±=∂af±/p，则正y+/p²=−A+−B+/D、负y−/p²=A−−B−/D。负rank3普遍迫B−=DA−；正坏迫B+=−DA+，因此两坏必要
**∂a(f+f−)/p³=B+A−+A+B−=0 modp**。
全family f_(p−1)(a)=J0(a)^p−𝓗(a)J0(a) modp已精确证明，derivative须动原marks与微分。固定高正常jet非零不能自动控制同一点的低jet。

剩余充分命题：任意有限素集外存在惯p≡1mod4，使下列联合原条件至少一条失败：
正x+,y+∈p⁴及x+−(1+p)y+∈p⁵；
负x−,y−∈p⁵及x−−(1+p)y−∈p⁶。
成功会使一条固定曲线整个usual Sha[p∞]=0；固定两元族再用抽屉原理。**未证这一无穷性**。global在核两weight-one原source的精确正常消失阶2/3，以及实际x/β深层能否迫三/四阶同源低jet消；不能将一个非零高权中心值直接当此门。

E24新输入已推：541e871小母B*的全positive trace𝒯B*=U^-3与degree12 h的𝒯h=U^-2；4edb038的rank1非挠Steinberg纤[1−h]=U5U_R，true e1/ep U_R(S)由CM ideal primitive divisor非p²。这两稿已根全文/首源及三份exact脚本核；正式整合与同T Steinberg新稿审核继续。audit的1ca2e79全Γ条件密度已根核：固定p时，若原e_tU非p³，则惯reflection类内≥(1−1/p)²同时R最大p-primary且原Γ非零；若p³整除则全零。无穷observer与条件密度均不供study p。旧E24原全五Faber与全部尾项仍保。

## 固定全source的正常阶和真正高jet单位（R1261）

R1261完整证明原J0,+、J0,−在同一a0的正常消失阶恰2与3。−506的L(ψ³,2)=0用weight4 level49的168个Manin坐标及真T2+5关系：Q-rank166、−2024实际twist向量精确归零；−8对照非零。正L(ψ⁵,3)与负L(ψ⁷,4)的严格区间分别(1.02,1.03)、(.90,.92)，原全Hecke系数、100000项BigInt定向及tail<10^-4皆根独算。全tame EK和的Maass三角式接到实际a导数，非孤立中央值。

由原full-family f=M^p−HM，所有充分大惯p有正∂a³ f=−3D M+″为unit、负∂a⁴ f=−4D M−‴为unit，各自更低导数modp全零。两源原high的g1也全零。
**新具体缺口**：从原坏条件正p⁴/p⁵、负p⁵/p⁶，经真实deep x/β或者合法的AH/PR/wild全读数，迫这两个同源高jet消。首位formula只含f(a0)/p²和f′(a0)/p，不能凭其零推出三/四阶零。global的两轮Cartier保h3中f_(q−1)/p²全分母尾；audit另核−7的不同conductor FE group-like及二变量原单位determinant，未审不得当已得门。

## 最新主门与已付算术

**R1252**原tame格I的β=(x−(1+p)y)/p²满足s≤min(v_p y,v_pβ+1)，x,y由同一个原5-smoothed unit及真norm1296给出。usual坏迫x,y∈p⁴、coupling∈p⁵；成功将s压到≤3时，parity及finite Cassels pairing实际给rank2、**整个Sha[p∞]=0**。AH的真BK高轴、virtual line反射、finite Gras全权已证明，不能再列算术待接。

**R1251/53/54/56，固定E37/E37³。** p≡5mod222，原T_p第三位自动p²，任一π1或π3非p³即成功。R1253保完整Euler/Gauss/Cauchy短源和constant，正q窗≤(2p−1)/3恢复任意深原两值，不能由六点零反推全q系数。R1254真正第四位是g_low−p²g_high modp⁴，所有strict修正、两binomial块及高尾已付。R1256经完整一阶ODE及全E[2]迹使第三位的log²变成完整线性log公式；短primitive及唯一dyadic例外分母也已核，原Rsum/p和D0 modp²必须保留。根相应973行、316行全系数独算通过。
**未证充分命题：任意有限素集外，这些完整第三或第四位在j1/3至少一条非零。** 固定primitive取值非零不替代原总和。

**R1255，原BSS最小阶门。** 已核原finite Gras index、primitive Stark/KS、class-basis最小阶raw导数非零。逐p s=2 iff某一辅高β非零或某两辅低x非零；单辅低x恒零，包括split一侧。可全取惯ℓ≡−1modp，真实两辅读数是全ΣI1I2G，保30平滑、原CRT和index。r≥3使全部≤2辅为零。条件s2时单辅/双辅Cheb密度均已付，但仍不付study p。
[同一固定P,Q的兼容选辅](notes/2026-12-07-one-auxiliary-prime-prescribed-by-two-fixed-points-at-many-residual-primes.md)排未知Hilbert域：真Kummer模块与cyclotomic radical互不交，给同一个adelic τ；任意有限p集可用同ℓ实现。s2假设下才知选辅成功；有限同时实现不等于无穷p成功。该完整原加权和的跨p非零仍开。

## 固定E24的原单列、同一Q有理单位与全部惯p双轴（R1257–58）

E24:y²=x³+24与E′:y′²=x′³−648为同一rank2三同源类。R1257在真72原导子保全部2592标记，36项BA源B的J_p=[t^(p−1)]B自动p²，非p³给整个Sha[p∞]=0；高列经原E−3的18→72全分布、signed/Cartier比较消。71第三位29+58ω已根独立双算法检查。**R1258已把单列和完整双轴门推广到所有充分大惯p**，不再局限−1mod72。

原两函数G−=a xR−(x³),G+=(δ/h)R+(x³)，a=δ24^(1/6)，R±∈Q(X)。它们在E′上成为同一个Q有理U的两µ6角，dlogU=−a(G−(az′)+G+(az′))dz′。U的旧72真Q轨与所有留数已付，完整Norm[p]U=U∘[−p]，Norm[2]U=Norm[δ]U=1。原global norm index432、唯一p-place及共享Teich twist因子均精确；单独Néron系数仍保a^-k。
对π^(p²−1)=p,S=P′(π)，
x=(p/π)P1logU(S)，y=(p/π^p)PplogU(S)∈Zp，
**s≤min(vpy,1+vp((x−(1+p)y)/p²))**。
未证充分命题：任意有限素集外有惯p，使**x非p⁴、y非p⁴、或coupling x−(1+p)y非p⁵**。成功给rank2/Sha0，必须读全坐标。

这全pair已用五个确切有理函数支付：F_(kM)∈Zp[x′³]唯一负部Y^-kM，Z_k=Σ_T(ord_T U)F_(kM)(P−T)，Z=Σ_(k≤5)p^(k−1)Z_k/k。
x=π^-1P1Z(S),y=π^-pPpZ(S) modp⁵。
逐极主部、proper全局常数及投影后π^a因子保证精度；所有高列保留。每个Z_k的小2/δ pushforward已零，不能再抽出孤立q2标量。
而且U(P)=∏ W(P−T)^mT，W=y′²/x′³=1−648/x′³，DlogU=3888ΣmT/(x′y′)(P−T)。两个Lattès rational maps及[9−8w]=U4,[1−w]=U9,[4w−3]=U3,[8w²−36w+27]=U6都为完整原卷积的恒等式，仍是同一源。

原两水平列也有确切Witt式：F±(s)=∫G±dz，v(z)=s，A_p=F+−φF−(s^p)/p整且order7，W_p=(v^p−v(zp))/p至q整；
(Bq+−φBp−)/p²=[zq]{A_p(v)+Σ_(r≥1)p^(r−1)W_p^r(φF−)^(r)(v(zp))/r!}。
modp²仅r1/2，全部A_p仍在。最高J_i在两列Frob后全阶消掉，故固定Li2边界不是独立第二门。

四条d|6的同c partial Fourier保持B=ΣcK(dY−dt,−eY)，完整H^-p−V^p修正不删；两代数差消H也消J。真实S16,S23自动p，在71除p为29/22。两谱全部72个固定元素的精确6×12坐标已推，K0-rank6、Q-rank35/合秩43，relative norm有rank5普通实units；根重构全表、12个monic constant1多项式及71矩阵通过。一般元素的log不只由q2/q3生成；原两G的有理下降也说明不同旧域嵌入不增加六条独立同余。

## 固定symbol与明确不能使用的桥

[原horizontal全深与固定Z](notes/2026-12-07-the-fixed-symbol-and-all-depth-iterated-integrals-in-the-native-horizontal-digit.md)有Z=d^-1Σe{gT,x/xT}、βZ=−3Σe[-T]，全部tame零、复reg非零、实际descend原E37^j。全B=K+Σp^(i+1)[z^(p−1)]JiDlog(z/s)保所有尾；GL注入给Z_n=Z/n，5-smoothing class126Z/5，J1,5−J1/5可写为固定经典Li2及log-products。
[原全h etale矩](notes/2026-12-07-the-complete-etale-torsion-moment-of-the-fixed-native-elliptic-symbol.md)由odd Bockstein和满LT Δ0去torsion，cl_n Z=±ΣeTΣQδ_n(x(−n^-1T+Q))⊗Q。primitive因子1+p，θ5因子(25+1/5)(1+p)/(3e(−p^h))全付。
**该正Q矩在E(1)，不是usual central表示**。完整analytic FE t↦ε/t^c将ιε送(ιc)^−1而不送ι。Kings k0的reg注入仍需H²有限；其determinant式不能反向宣称有限。
[完整原circulant](notes/2026-12-07-the-native-torsion-circulant-its-uniform-nullity-and-the-central-weights.md)modp nullity有固定上界。一个额外zero可迫m|(−p)^(d/2)−1，但usual坏⇒该额外zero尚未证；全群迹本身不能给随m增长的缺秩。若走Bachmann放大，需要真实截断子矩阵及原全读数的比较。

最近实际partial pull15:29:16 UTC，HEADc17943f2550339c7bedfe685d861bbbe111df60f，两README diff空。下次≤16:15 UTC；全部同步依据HANDOFF最新记录。

## 固定除法单位的仍存余项（R1240–42）

全部原相对Ξ母、六个真实权、L/SL/S²L的Taylor和Serre归一在[前版完整open](notes/2026-12-07-open-through-r1257.md)逐字保留。R1241已付W−2x^pF=uτ(E_x)/(6C)+R0+uR1及固定Γ=Σeaσx·logσξ的一位比较；R1242四固定logs在真关系之后独立、原交空间为0。R1239能给这些固定log同时统一有限深度，但完整Q/R0/R1并未消除；一位比较不能自动提升到这个深度。相对r(t)不得先冻结，Ξ(O)的裸sum恒零。后续完整双ghost/原finite unit坐标以本页R1258为准，未关闭原余项的跨p问题。

## 已有固定37与相对变形门（R1231–39）

[截至R1258完整open](notes/2026-12-07-open-through-r1258.md)逐字保留本节全部公式、原参考和未闭门。R1231原h3/h_(p+2)、R1232完整三临界值、R1233固定二挠window、R1234真tame trace/ST二阶矩、R1235全族两算子、R1236固定向量扩张、R1237四导数kernel、R1238全mixed/Witt两位均已付比较，各完整原读数的跨p非零仍开。不得把一个临界值、最高极、非零p-curvature或裸对数首位替代全读数。

R1239已证任意正密度Cheb类中固定代数log全部嵌入统一有限深度S；S不是2/3/4，原余项尚未消到S。R1240–42保全Q/R0/R1。Bachmann加强已付删δ<1/27 Cheb集的base2非Wieferich，五CM域固定族覆盖可用，但没有原Sha⇒q2比较，不要重复覆盖。

## 原惰性四系数（R1229）及 Heegner 标量（R1230）

[R1229](results/R1229-four-native-coefficients-for-the-inert-plus-quadratic-term.md)为 K=Q(i)/Q(√−3) 的原 rank≥2 CM 曲线付原 Gauss 相位、plus 插值和整个通常 Selmer 控制。q=p²、g_i=bar c_((i+1)(q−1))：
$$
g_0=0,\quad g_p+g_1=0,\quad
B_p=g_{2p}+2g_{p+1}+g_2+2g_1\ne0
\iff[T^2]L_p^+\text{为单位}.
$$
此时整个通常 Sha[p∞]=0。通用 p=5/7/11 及 E39,p7 全1152轨证书已根实际执行；不供无穷 p 的量词。[固定极点 primitive](notes/2026-12-07-rational-primitive-for-the-inert-plus-four-coefficients.md)已给全 Cartier 和固定分点 Frobenius；若用 R 读原四系数，仍保 E[p²] 真 Teich 投影。完整迹返回 h₃ 本身不算新非零关系。

[R1230](results/R1230-one-integral-heegner-scalar-and-the-unsquared-regular-height.md)已证明389a1原二阶源到一次供体的正密度传递、所有原一阶 Heegner 导数的共同整交替标量 μ_p，以及 regular a_d 单位时的原未平方高度式。ordinary 大 p 的 μ_p 非零恰等价于整个通常 Sha 主部有限；有限时阶 p^(2v_pμ_p)。**剩余命题是无穷 p 的实际 μ_p≠0**。固定 p 内任意供体和高度读数均不替代此命题；新固定半阿贝尔、全 d 及 Miller 研究稿待根完整核后使用。

## 原源的无平移秩零卷积（R1228）及新输入

[R1228](results/R1228-the-original-source-as-two-unshifted-rank-zero-products.md)已在原 $B=1$ 相容frame完整证明
$
H(2z)\{H(\gamma z)-H(\bar\gamma z)\}=-336\delta S(z),
\qquad H=\sigma^2x,\quad\gamma=(7+\delta)/2.
$
两种独立精确证书已执行；这是原S，非同次数候选。普通变换保各自的两个unit mask，输入u,v不必各自为单位，对native好split p>13成立。令 $a=\gamma/2$、$a'=\bar\gamma/2$，$F_p(d)=\int 1_{u+dv\ {\rm unit}}\log_p(u+dv)d\nu_H^2$。原零质量使 $m_p(a)=m_p(a')=m$；交换u,v给反演公式。固定广义Jacobian点 $T-O$（$T=(0,1)$）的实际像为
$
R(T)=\omega^2\gamma/\bar\gamma,\qquad \log_p R(T)\ne0.
$
完整原门是
$
-336\delta L_p(S)=\tfrac12m\log_pR(T)+\tfrac12 E_p,\qquad
E_p=F_p(a)+F_p(a^{-1})-F_p(a')-F_p((a')^{-1}).
$
强split ray上 $m=1-\bar\pi^{-1}\ne0$。**现在的充分且必要命题**仍是无穷p上 $E_p\ne-m\log_pR(T)$；这个完整不抵消才经R1227给整个通常Sha主部有限。已知固定奇log不能替代全和，even项实际非零也不排全抵消。

[固定有限torsion窗口与全degree回归](notes/2026-12-07-finite-torsion-window-interpolation-and-the-full-degree-return.md)区分已成功的固定17层Teich线性提取和完整回归。$S/H(2z)$ 的已知非零首导数属于degree26；合法 $d=(17m^2-13)/4$ 族虽可在O趋逆卷积，真实 $[m]$ 回归还取全部 $E[m]$ 窗口，不能删新增 $m^2-1$ 项。原 $\Pi_S$ 回归恒在一维S线上，整个测度的极限若存在仍在此线内；须为指定中央导数单独控制完整余项。

[degree14 single-ordinary period](notes/2026-12-07-a-single-ordinary-quaternionic-period-for-the-degree-fourteen-source.md)保两7 spherical算子、dyadic符号、原13角、Gauss与α因子，强ray上的真公式为 $\Theta^+_{\rm ord}(\eta\xi)=c_p\xi(17)^{-1}M_S(\xi)M_H(\xi^{-1})$。它的导数等于非零因子乘原J；[dual及六邻](notes/2026-12-07-the-dual-ordinary-toric-test-and-the-six-individual-neighbors-at-seven.md)仍是同原表示的单位倍，未带来独立非零。真实近剪切torus平均不能忽略。

[固定四因子三元组](notes/2026-12-07-one-fixed-four-factor-cm-tensor-and-its-irregular-weight-one-branches.md)真正换全局输入，rank模式为(2,1,1,0)；两个rank1因子圆分一阶非零，但完整 $t^2u^2$ 仍读非零因子乘J²。各weight1分支只胶常数；[共同sextic扭](notes/2026-12-07-common-sextic-twists-with-two-independent-points-and-fixed-local-characters.md)可制造rank≥2并保有限局部角色，却不改变原两7完整分支的反号关系。

Heegner支线的[全局互反与真实observer](notes/2026-12-07-global-reciprocity-for-the-moving-heegner-division-point-on-389a1.md)得到 $b=a-d_k+s$：$w=\min(a,v_p W)$、$\bar X$ 阶$p^s$、$p^s\xi=k\eta$、$d_k=\min(w,v_pk)$。全部真实observer比值恰为 $\{z:p^sz=k\}$。须使此原k或s在无穷p触发b>0；任意观察点可供非零不等于原比值不同。
[cofinite CM jets](notes/2026-12-07-cofinite-cm-taylor-nonvanishing-and-the-varying-divisors-of-the-389a1-orbit.md)强化原 $C_m$ 总迹首jet和全大m非零，仍未证Δ² primitive；[原height spectrum](notes/2026-12-07-native-hecke-height-correlations-in-the-389a1-heegner-orbit.md)有 $w_2(1)=1/15>0$，不支持将原Δ逆点高度压到零。[原二阶水平mark](notes/2026-12-07-the-fixed-horizontal-second-heegner-mark-before-the-prime-to-p-trace.md)以完整退化Gram和Ihara给固定p、充分大ℓ的未平均D₂ primitive，真实 $C_m$ 平均和Lucas闭轨的尺寸条件仍需付出；这不是R1225中Bℓ的无穷p正性。

## 原条件均值与已补足的算术逆箭头（R1226–R1227）

[R1227](results/R1227-the-original-anticyclotomic-derivative-detects-whole-primary-finiteness.md)新证明：对每个 $p>7$、$p\equiv1\pmod3$，原 $J_p=G'_p(0)\ne0$ 当且仅当整个通常 $\Sha(E_{17}/\mathbf Q)[p^\infty]$ 有限。固定两独立点的混合反圆分高度经广义 Jacobian/AST 无条件非零；在 Sha 有限的假设下，Perrin–Riou 的通常 Selmer 首项与原 Katz 平方使 $\operatorname{ord}_0G_p=1$。这是真正新增的逆箭头；此前只从 R295 阶不等式不能推出逆命题的更正仍正确。在 R1214 原适用范围内，完整 $\Omega_p$ dagger exact 因而也等价于通常主部无限；有限位近似为零没有这个含义。clean pair 的实际 $\kappa$ 与原 J 的非零素数集合一致，尚无比例常数。

[R1226](results/R1226-every-original-conditional-mean-logarithmic-trace-is-nonzero.md)给每个 split $p>35$、每层 n 的原质量加权条件均值迹 $L_n$ 超越，且 $\log_p(1+p)J_p-L_n\in p^{2n}\widehat{\mathcal O}^{\rm nr}$。有限个真实 Bell 修正后仍超越，固定一个对数素位时跨 conductor 联合独立。**未付的定量命题**是无穷不同 p 各有一层 $v_p(L_n)<2n$。同 core、degree-238 等范数拉回差已有原 J 恒零的严格对照：在密度一素数上各层超越却全部落入误差。故必须使用原 degree-34 输入的新约束，不能从逐层非零或联合独立直接完成。

## 原中心与无穷素数的其它缺口（R1223–R1225）

[R1223](results/R1223-five-independent-reflected-moments-of-the-original-degree-thirty-four-source.md)已给每个好分裂p>7的原34度H5全部五个负一单位矩代数线性独立，并移除17度单射的强射线限制。[五个真标记](notes/2026-12-07-five-independent-marked-directions-through-the-original-derivative.md)通过同一原S，梯度五坐标独立；原J若为零，标记零集合仍可为光滑超曲面。需要原算术零关系产生真实代数切向，不能以梯度非零替代原值非零。

[全纯二维源](notes/2026-12-07-holomorphic-markings-and-the-exact-single-prime-43-return.md)在V34⊗V4给不含移动极的真43返回，old投影恰M^-1 S(Mz)。[局部符号和二阶闭式](notes/2026-12-07-the-auxiliary-torus-signs-and-the-even-negative-second-moment.md)证明一阶严格在辅助局部奇角色块，p-power角色投影全消；偶二阶为−2Ω²/log(1+p)·N_{−2}(xS)，其非零尚未证明。变辅助素数可独立指定p^N∣ℓ−1和标记距离p^k，不能解除原一阶符号。真正任意度[meromorphic Hecke返回](notes/2026-12-07-an-arbitrary-degree-hecke-return-and-its-four-reflected-logarithmic-differences.md)也只支付全部old项，非原角余项不能免费删除。

[真深壳](notes/2026-12-07-the-deep-cancellation-shell-at-one-fixed-two-torsion-mark.md)的17-Weyl正/负投影分别读原J和已证非零的负一矩；负投影经17平移生成完整五维反射空间，正投影保留实际移动极。另有16J(S)=Σ_{T≠O}J(U_TS)，288项各非零、总质量为零。[完整Mellin伴随](notes/2026-12-07-the-exact-mellin-adjoint-of-the-returning-five-dimensional-differential.md)把负源送回S时，保留原双单位generic积分；它可与显式非零边界抵消。真实t-cylinder质量自Fourier及单Kronecker全germ给固定输入，仍须控制原总和。

[R1224](results/R1224-simultaneous-positive-weight-nonvanishing-outside-a-sparse-prime-set.md)在O((log log x)²)异常外同时排s≡1 mod(p−1)所有正权零，在Oε((log x)^(1+ε))异常外同时排全部(s,p−1)=1正权零。非零点全部归一权导数代数线性独立。s=p^n趋中心仍可二阶或更快衰减；中心原质量为零使Frobenius漂移消失，此处须新输入。

[R1225](results/R1225-the-second-inert-heegner-quotient-and-the-exponent-of-the-whole-primary-group.md)给固定389a1、K=Q(√−7)的实际Bℓ∈V/(σ−1)²V，V=kerN⊂E(K[ℓ])/tors。若p^a∥ℓ+1、b=v_p ordBℓ>0，则p^(a−b)Sha(E/Q)[p∞]=0。无需p普通、分裂或aℓ条件。新的全深点格门已经闭合；剩余无穷p目标是这些实际ordBℓ含无穷素因子，不能以无穷辅助ℓ、阶无界或固定素支撑的增大代替。

## 原始输入的最新状态

**原E17全深门已成为单一真实轨道。** [全深single-orbit](notes/2026-12-07-the-original-whole-derivative-as-one-etale-orbit-of-logarithms-and-higher-moments.md)把 $b\log_p(1+p)J_S$ 写为真实 $E[\bar\pi]$ 上 $M\{\log_p(pZ)+\sum_{n\ge2}(-1)^{n-1}C_n/(nZ^n)\}$ 的完整迹，Omega严格消去；各高阶项和尾界已付。[兼容theta](notes/2026-12-07-one-compatible-algebraic-theta-system-and-a-fixed-function-for-the-actual-generic-kernel.md)付跨层原权、统一高度及norm。[原Coleman积分](notes/2026-12-07-a-horizontal-primitive-and-the-coleman-integral-of-the-actual-orbit-trace.md)付水平导数和Borel源；其formal母函数全局不代数，不能免费将全尾并为代数log。

[固定g的代数迹](notes/2026-12-07-one-fixed-division-differential-on-infinitely-many-split-primes-for-the-actual-trace.md)进一步用 $(\sigma_g^{-1}-1)H=M$ 将全部对数消掉：
$
 b\log_p(1+p)J_S=\sum_{n\ge1}\frac{(-1)^{n-1}}n
 \operatorname{Tr}\frac{HA_g^n+MC_n}{Z^n},\quad
 bJ_S\equiv\operatorname{Tr}\frac{HA_g}{pZ}\pmod p.
$
一个固定g对无穷真实好split p可用，证明来自线性筛和有限17候选；S用R300全split core，单轨不再需68-ray。所有精度的residues落同一固定2/3/7/g扭集合。**未证命题**：该完整迹在无穷p非零（第一位非零是更强的充分命题）。H、点域和原权仍随p；固定有理核与有界高度均不自行解决它。单p=13873独立quotient迹复核与原603一致，只校准归一。

**实际类的双向门已付。** [固定clean CM pair](notes/2026-12-07-a-fixed-auxiliary-cm-pair-on-the-six-sigma-ray.md)已补指定Hsieh-vector $\kappa_{\xi,p}\ne0$ iff 通常Selmer维数2 iff 整个Sha主部有限的专门化证明。其无穷p非零仍缺；R1227已使其非零素数集合与原J一致。

**原17度反射输入。** [R1222负权矩单射](results/R1222-injective-reflected-unit-moments-and-the-original-marked-derivative.md)已把真实H5的三个负一单位矩接到同一CM三维簇的非挠点：finite向量、同位Katz平方极限及common period均已付，AST给代数线性单射。[实际标记导数](notes/2026-12-07-a-nonzero-marked-derivative-through-the-original-zero-mass-plane.md)在原零质量平面逐p单射，但只断言坐标参数的切向非零。原 $J_{S,p}$ 仍是a=1的值；不能由简单零的导数非零推断该值非零。三个monomial的pure connection与actual slopes在同p不成公共仿射关系。

**非CM完整tame系数。** [原双2同源rank2](notes/2026-12-07-a-rank-two-non-cm-curve-and-one-tame-quadratic-coefficient.md)与[新的固定−47/level11 rank2](notes/2026-12-07-a-rank-two-level-eleven-twist-and-the-full-farey-coefficient.md)都有Ota的whole-primary充分门。后者完整Farey全和、加入坏11后的零端点、全部47/q轴和四个divisor卷积系数已付；全部Fourier系数已精确塌到固定level11新形式乘原标量；无穷合格q可以保density-one局部条件。未证的是完整原二次系数对无穷不同p非零。[任意深端部](notes/2026-12-07-prescribed-ends-of-the-tame-quadratic-coefficient.md)可遍历模p^j全部值，但所选q不同，其余中段不相同。

几何实现、尾项、母对象和辅助素数供应的缺口减少了；决定完成标准的横向非消失命题仍未证明。后面的旧路线和估计继续有效，不从本页的新表述撤销。


## 保持开启的旧路线与不能重做的结论

归档open逐字保留这些分支的全部公式，当前仍有效：

- **E17 ordinary全源**：R1227原J非零iff整个usual主部有限；R1228的完整even项不得抵消已证非零odd log。R1219–21实际E289迹需无穷p有v(M0,p)<5；R1226每层条件迹超越仍需v(L_n)<2n。原固定g代数迹全尾、17度core、所有48个torsion logs均已实现，独立供体非零不替代原总和非零。
- **原向量与p-curvature**：R1235–36固定族及E#两个divided operators、R1241–42完整原division-log余项、R1245–48全74mark Ω均已付。有限维或最高项非零不能当全原值非零。R1239固定log统一有限深度S已跨p，但S没有被控制到原门所需位数。
- **389a1**：R1225真二阶Heegner quotient Bℓ含p^b, b>0即给p^(a−b)Sha[p∞]=0；需实际orders含无穷不同素。R1230原μp非零等价usual有限，逐p原标量还可能0。全局互反k/s、水平secondmark、原height谱都不自动控制同一Bℓ。
- **非CM Ota**：固定y²=x³+5x²−12x及固定−47/level11 rank2源，全二次Néron模符号与Baker–Harman大p因子供应已付；需要无穷q的完整B_E(q)非零modp。R1155全整lift均方和R1156前段平均未控制modp尾相消。当前复检：FE居中得到S=ΣC_t t²，坏关系θ∈I⁴只迫p|S；不迫p²或sqrt(q)高度，须用特定newform全Hecke的新输入。
- **完整原辅射线、增强两点及固定标量**：R1102–06同一adelic标量/交替形式已实现，可能无限零分量未排。R1110–12真小高度单位的跨p非幂已付，完整指定角色与末端导数仍须隔离。R1154 E137/E219全tame二次系数同局部比例跨p非零仍开。
- 已关闭：R1217一次七邻八曲线全rank0，R1218两步37居中迹消原导数；实际Hecke完整回归仍在原一维线，双逆角改变零质量，不能重复以某一未平均邻居非零完成。

GAPS与所有旧results不因本页压缩而失效。每条真正新结论先完整证明并立即推送，完成标准仍是固定曲线/固定有限族的无穷不同p。
