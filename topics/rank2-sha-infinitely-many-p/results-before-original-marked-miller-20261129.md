# 结论索引

### 连续几何比较的范围更正及离散障碍（2026-11-27 21:55 UTC）

[完整审计](notes/2026-11-27-original-psi4-common-factor-digit-and-continuity-audit.md)证明：$A=p^2-1,B=p-1$ 与任意固定非零 $K,\zeta$ 下，$g(u)=K\zeta^u((Au)!/(Bu)!)^2/(Au-1)$ 不可能将两个非零连续函数在全部正整数相接；$u_0+p^m$ 的精确估值差为 $(v_p(\zeta)+2p)p^m-2$。原未除幂 Hermite 的 $n!(n+2)!$ 独立保留。实际纯固定幂toric比较仍须核定，不由此宣称书定理反例。

Kriz7.20尚缺本题两个截面的共同连通延拓或真实flat/depletion交织，7.21另需运输评价点与定义域，§9.3负端点primitive还需同一微分/Frobenius归一。故此前旧full54、新六线、新psi4的连续几何cross、H−2/AJ及共同几何F单位登记**均改为明确条件陈述**；本更正优先于下方历史条目。全来源/正整数权、完整图/Artin/p²和直接proper-fp、纯Newton全尾、独立R1049残余及既有signed范围不自动撤回。三个原文件已同步页首更正；下一固定正权精确证书及真实算子比较继续。

所有条目均为已证明的中间结论，主目标尚未完成。编号缺席不表示已完成。

按根规则15，可重算输出只由[脚本、参数、run和hash](notes/2026-11-15-recomputable-output-provenance.md)追溯；不保存可重算日志或结果数据。

## 完整历史与证明分卷

- [本次整理前完整索引](notes/2026-11-28-results-index-before-norm-one-measure.md)：逐字保留截至R1070的全部原条目、更正、原证据及更早归档链。

- [截至R950的完整旧索引](notes/2026-11-26-results-index-through-r950.md)。
- [本次整理前完整索引](notes/2026-11-27-results-index-before-original-inert-residue.md)：保R951至R1049§10的全部条目、更正、真实运行回执与归档入口；因文件接近100KB而移出，本次未删除任何结论。
- [R901–R950](notes/PROOF-INDEX-R901-R950.md)、[R951–R1000](notes/PROOF-INDEX-R951-R1000.md)、[R1001–R1050](notes/PROOF-INDEX-R1001-R1050.md)、[R1051–R1100](notes/PROOF-INDEX-R1051-R1100.md)。
- [当前实际门](open.md)和[交接](HANDOFF.md)保同一原来源、全部未付条件与接续分工。

## 当前新增结论

### R1067 §32：实际 Frobenius 行、全局 Cartier 核与完整两位差

[同编号完整续证](results/R1067-original-first-wild-rubin-native-euler-continuation.md)（F1）–（F16）从物理族整晶体给W=M⁻¹CM(t^p)及两归一底行，支付原EN/Ed全部p−2窗与首列除p精度；固定权三截面的两Serre类和真实微分迹准确返回原L_p/L_d，完整h与输出额外p保留。原参数E16的Cartier(ds/H²)=ds^(p)及指定Q_p付全局首层；在同一所缩étale图S=W22、G=W21/p及δ_R=(R^p−φ*R)/p为真实有限精度代数核，F13保p²微分误差，F15/F16保两/三位全部mixed并给准确trace。未把晶体非退化或固定类非零认成原共同分子非零。

### R1070：原同电荷 wild 正则迹、全开盘整逆与准确边界返回

[R1070](results/R1070-original-norm-one-wild-trace-and-integral-difference-inverse.md)在原E17、同一m=34/72、完整T_g/B_m和原j_m上取真实等范数η=A/Ā，Miller/原Legendre相位给Uη(ξ)^m=e_p(−mNormv)。实际p项平均消首边界极并保j_m；全部非平凡角色的正则补项保留。Volkenborn极限满足(Tη−1)Y∞=dlogη·W B_m；完整整位移Φη−W∈pWO+W^(p)O使M=(Tη−1)/W在每个闭r<1为整等距可逆，Y∞=dlogη M⁻¹B_m∈pO[[W]]。原j是同一解的原点值，首层全部值和全jet准确返B_m，所有Q^ℓ整除同等；完整p项CM迹的整像恰QO[[W]]，归一商亦整可逆。头两位只回原R710行，未从j=0推全Q整除；继续同源全角色测度及原period比较。

### R1071：原306维图的单右端、完整坐标核与流式全部返回

[R1071](results/R1071-original-single-rhs-adaptive-integral-graph-and-streamed-return.md)在同一原N,D/Apéry基证明D·W=qN的单右端确定提升，以及Y={h:hW∈qA}的逐真实坐标完整Hermite。每次失败由完整原残量及同一剩余域LU指出真不整坐标，至多306列严格终止；所有源行返回后才得完整配对图及两理想。原HNF各列次数Σσ控制完整Laurent窗，全部多项式部分返X后原残量准确deg<degM_D，可用完整低次幂零环核回，外门仍重验全部X。可选反向同算法给两真HNF及全多项式双包含，逐行生成X/T并保持原编码而不常驻稠密矩阵。射影极度2256给两图/两方向的分母及权分子同时≤2256、单右端提升总度>4512足够；不作速度保证。当前v16、原F_y与所有后门不变，尚无本新方法数值PASS。

### R1067 §§33–34：原共同分子的单迹一阶与不可漏的第三位尾

[同编号续证](results/R1067-original-first-wild-rubin-native-euler-continuation.md)（G1）–（G10）在固定分歧二盖直接构造相容Frobenius，有限多项式根窗保同一冻结f；两canonical分子准确为同一微分迹的一阶系数kγa_pE_N−pb_pE_d，完整relative系数与除p²费用保留。实际周期B/t的两惰性剩余类同源超几何给短多项式和全p²尾：Ed两位可删除该尾，EN三位准确贡献−3p²I_p/2，故原共同第二位须加−3a_p I_p/γ。尾中每项单位不代表经原f卷积后非零，前缀亦未删；继续完整固定尾的跨p几何来源。

### R1070 §§11–14：同一原中央的整测度、全奇导子与实际Hall归一

[R1070](results/R1070-original-norm-one-wild-trace-and-integral-difference-inverse.md)以真实D=Tη−1构造Cη(Σc_nX^n)=Σc_nD^n1，在每个闭r<1整等距可逆、保常数且交织X/D，得到L=Cη⁻¹Z、L(0)=j/(dlogη)、Cη(XL)=WB。全部primitive p^i点的轨道谱一重穷尽primitive p^(2i−1)根，原循环向量1使每个归一分母真非零，全谱插值保完整U权与B。原Q_i与cyclotomic两整商线性等距，逐全部层vL=vZ=vB，µ/λ也准确保留。首层再以R696/703/716原绝对相位及R1067物理ϑ⁶、√d接到同一Hall、Katz质量和首wild Rubin赋值；X读χ⁻¹而原twist读χ²，不偷换变量。更高导子的原Rubin period仍逐项支付中，尚未据此宣布主目标或新的λ上界。

### R1067 §§35–36：原第三位全尾的固定受迫周期与完整边界

R1067(H1–H7)把同一原p²全尾精确写为两固定3F2受迫周期，并将I_p还原到固定四盖上的同一fJb^(−5/2)乘子及x^(p−1)系数。实际GM forcing为两个有理一形式E±；两cusp的nilpotent留数及完整Hodge过滤各特征维数证明其完整上同调恰为边界一维、无parabolic分量。任意有限覆盖非零留数排除代数原函数；未删除实际f、未把整乘积断言D-finite、未从固定类非零推出原高槽非零。 [完整同编号证明](results/R1067-original-first-wild-rubin-native-euler-continuation.md)。

### R1067 §§37–38：原低热卷积与两节点的定向 Frobenius

同R1067(J1–J6)将原I_p全尾准确换成K_f=A^(1/2)f的低热行与固定受迫二阶原函数的完整卷积，所有所需分母在≤(p+1)/4窗为p单位。两实际cusp的最小三次模型经节点归一给b⁴=−18的奇函数边界，两个dlog各贡献一个p，完整分支和系数Frobenius给真实p²算子。仅在已证纯边界空间辨认该算子，不跳到原f卷积、j′或指定原函数值的本征关系。 [同编号后续全文](results/R1067-original-first-wild-fixed-geometric-tail.md)。

### R1070 §§15–17：全部原偶导子周期与准确 Rubin λ

原范数17的完整CM gauge在两真实模型间交织同电荷谱；参考谱为整单位。全部primitive p^i点按2p^(2i)标签和完整Klein准周期给原深层Hermite/Klein向量，d·p^(i−1)个正交项经Yang完整归一正好产生p^(−i)，两模型原周期及signed局部估值取比后准确消去。故每个原允许角色vA_p(tν)=2v((λ−1)L(λ−1))，变量并未相认；用所有层及原µ=0得到µ(B34)=0与λ_p=2(1+ord_W B̄34)。没有仅由估值声称全函数相伴；无穷p所需几何阶数上界仍待证明。 [同编号全文](results/R1070-original-norm-one-wild-trace-and-integral-difference-inverse.md)。

### R1070 §§18–20：原中央与Hall的同一整权函数及准确间隙

真实原点jet/全部挠点Hermite泛函在Tη下分别本征η^k、λη^k，Cη循环性给非零参考和。原J谱满足J(η^(du)−1)=17^(−1)(17/a^d)^u J_p(u)/J0,p(u)，原完整首Hall权亦为同一J的λ附近germ，全部Klein、T_g、aϑ和步长因子保留；没有复活已否的普通阶乘cross延拓。结合R707原高度，非零首Hall迫λ_p=2(p−1)v(T_H)≤(3/2+o(1))(p−1)；首Hall零则λ_p≥2p，原中央坏时≥2p+2。充分大p首Hall零恰等价λ_p≥2(p−1)，仍未选择其中分支。 [同编号全文](results/R1070-original-norm-one-wild-trace-and-integral-difference-inverse.md)。

### R1070 §§21–23：全部绝对常数与原 Rubin 整函数的平方

原Klein准周期和完整Miller核证明每层真实单位剩余阶整除8；同模8且norm趋17的实际CM元因此精确给D_a=s1/s17^17，全部谱坐标常数消去。复共轭及ā/a=ζη^s给J_ā=(1+X)^(−s)J_a。BKO Prop3.1的同一原椭圆单位类、实际Betti/CM周期及deRham自然性支付原A_p有限值，含ϑ^(−1)和完整primitive Euler；真实Artin整变量τ(T)=(1+T)^(−1/b)−1后，以整有界性及全奇层无限特化得(A_p)=(J_a∘τ)^2于O[[T]]。所有非算术权零点亦偶重；原中央及首Hall是否消失仍未由此决定。 [同编号全文](results/R1070-original-norm-one-wild-trace-and-integral-difference-inverse.md)。

### R1067 §§39–40：同一全球 Frobenius 差与实际整段共振

固定曲面两个I12边界的常系数rigid/log比较，加真实光滑proper相对H¹及自然Frobenius，给同一E−的F[E−]=p²υ[E(e)]；g特征排除零处自由常数，准确返回T=W P5(xp)−p²υPe。完整Ip从T2/p²已整低窗回到原全f。7p首分母的阶乘与CM常数准确消去，整个A共振段至<11p+4均可除p²；下一首双分母单位再次相消先给p，不据此宣称全图p²整或canonical非零。全球比较仅多删固定有限坏素数，逐系数段仍对原全部好p成立。 [同编号全文](results/R1067-original-first-wild-fixed-geometric-tail.md)。

### R1071 实现：完整单右端坐标图的独立软件 PASS

原32源固定请求在公开run46137528591/job140956064113、source4bb9fbcebbb160796da11f08c5d2b7eef4741b44完成。root和代理独立逐完整终日志核8个完整图比较、两厚例必要细化、2次已造ideal后多项式部分篡改及2次真实预算拒绝、真二次底素/模块转置，实际7.582517183秒。完整log31915B、fixture296B、public4645B及各SHA和全部来源保于运行注；不存可重算输出。软件输入PASS，不代306生产或通常全Sha。 [完整运行来源](notes/2026-11-28-original-adaptive-scalar-graph-software.md)。

### R1067 §§41–42：全图两位整性与唯一完整极部多项式

同一原E−的实际两开Frobenius提升与晶体Taylor积分各支付两位p；从固定level3通用log晶体拉回下降、原格比较和proper log复形一次无扭，将有理Frob身份提升为全V上的T/p²整截面。其第二分量模p在所有branch极≤2p、两个cusp零≥1，严格给M_p=x^(16−e)L_eΠ/(1−w)^p、degΠ≤p−1，任一branch整个主部唯一恢复Π。原Ip返回保全f、Hasse低窗与两/三位前缀；适用范围明确再删固定有限模型坏素数，不将端点或长窗代原canonical非零。 [同编号全文](results/R1067-original-first-wild-fixed-geometric-tail.md)。

### R1067 §43：单个 j=1728 主部的原初值与共同第二位

以真实j1728纤维的i作用、det W=p及原Hasse/DH给所需除后首列的准确初值；完整低p水平递推与真h奇偶付e11额外Y^p项。原换提升的两项Qc及Qc²分别以384、8·9216常数恢复整个Π，任一分歧标签都返回同一全局多项式。M6将全Π送回冻结f完整卷积的Ip，M7保EN0三位/Ed0两位并回两canonical的k=1/2及原符号。Π(1)只读端点，未将其q_c条件偷换为原共同分子非零。 [同编号全文](results/R1067-original-first-wild-fixed-geometric-tail.md)。

### R1067 §§44–45：原A两位与S三位的完整分歧重建

原Gφ=W21/p在所有有限模p^r下降Y直线且两cusp处消失，任一分歧严格主部唯一恢复；两位Taylor只需真实单位第二列的低p窗，其未知CM提升λ在Gφ/Gφ(P0)精确消去。原第二列S与8p²x^pM的换提升差一致，全球cusp极界及g/h特征迫剩余为−u t L_eP_m，给全V三位等式。N5因此把EN三位、Ed两位都写回冻结f与完整分歧主部，N6仍保两canonical原单位/符号，跨p非零未证。 [同编号全文](results/R1067-original-first-wild-fixed-geometric-tail.md)。

### R1071 §9：真实A0正端与公共零方案

同次v16原A0共权12及两完整306 Popov的det度3670，给D∞在整纤维零长2、标量content1。原四∞点及原椭圆方程迫每个可能极为有理单极；R899原π1 germ确定e=1点真单极，因此U恰1、P∞∈{1,2}，有限公共零长1415或1416、全球1416。逐实际LRU代码的整数j单键及细化对角单调，所有驻留窗口系数≤1251846<2000000；不含整X/临时引用/Dixon/RSS，也未宣称图已生成。 [同编号全文](results/R1071-original-single-rhs-adaptive-integral-graph-and-streamed-return.md)。

### R1072 §1：原完整反圆分平均的显式无根区间

对每个固定ε>0及充分大的原惰性p，令D=φ(p+1)/2，所有i≥(1/2+ε)D的确切阶p^(2i−1)原扭曲均非零，因而原A与B34在这些整层无旋分零。证明保持同一X=(51/π)p^(2i)的完整primitive差；非六次单位方向以相对范数给短向量下界，六个真短线逐一支付，primitive首线及其余格线给一致误差。实际平均趋18π/(17√3)>0，再用未分歧基上同层Galois传播。未由深层非零推中央simple。 [完整证明](results/R1072-original-toric-conductor-cutoff-and-quadratic-moments.md)。

### R1072 §§2–4：原小整数行、准确λ阈值及真实二次矩

原全tame整数行在每层均偶且|A_i,u|≤2(p+1)/3，旋分整基与小代表给非零原P_i严格v_p<1。BHKO Th3.12的真实双线性平方、完整旧项消去及Th4.14–15原period给v(P_i)=v(A_p)+S_i/D_i，故P_i非零恰λ_p<D_i−S_i，零层构成初始段。§1遂给无条件有限λ界；首层插值度恰p−1−λ，λ=2恰原Σu²A_1,u modp非零，原通常Sha桥适用。Weil弧界另给真√p节省；未把µ0或固定行界当中央非零。 [同编号全文](results/R1072-original-toric-conductor-cutoff-and-quadratic-moments.md)。

### R1072 §5：完整原相位的正下界与对数截点

原primitive方向的完整坏位相位在分裂素理想自由群上确为角色；短同步子群不需饱和，以真实tame像注入控制其秩。不同素坐标Poisson测度推前及卷积给同一原相位的严格正下界，保全H_2i与H_(2i−1)两组不同子群和全部长方向误差。统一非零截点缩至i≥100 logp/loglogp，遂log(1+λ_p)≪(logp)²/loglogp。没有排除首层二次矩或中央重零。 [同编号全文](results/R1072-original-toric-conductor-cutoff-and-quadratic-moments.md)。

### R1067 §§46–48：原全部同源Fourier行与径向三位

在固定无穷ray p≡−1 mod(68·6²)，原两unary theta的全p+1同源Fourier向量满足真实Paley本征式；signed Singer精确配对两tame模式。原目标标记、∞同源负号、双格Γ68下降与g(P)=1的Reed–Solomon唯一符号支付所有相对平方根。整形式群旋转及同一水平晶体将全变形jets接回物理EN/Ed；P14在g1∈p时给EN=−u0 c Ed−u0 c²c2d/3 modp³，P15返两canonical。保完整径向二阶及原相位；尚不判该行跨p非零。 [同编号全文](results/R1067-original-first-wild-fixed-geometric-tail.md)。

### R1067 §49：原参考确定径向常数与第四物理权

原degree-two参考在同一整旋转框架精确给κ=−(pcσ)²、c/p=−1/κ及γa_pu0 c/p=−b_p；三位原共同分子无未识别单位。将c2d完整换回第四物理权E2d，得到Q6两canonical的准确Ed/p、E2d组合。其条件与原Gaussian两位相同，不重复计作独立强迫；全变形P9继续保留。 [同编号全文](results/R1067-original-first-wild-fixed-geometric-tail.md)。

### R1072 §6：原全导子的固定绝对截点

将真实有限分裂Euler多项式乘入原Mellin平均，逐primitive方向完整消去小分裂因子；截断p^512、短窗p^4、粗素阈(logp)^8共同支付径向误差与全部长尾。同向primitive理想乘积的真实tame注入给粗短方向的绝对小界，从而对充分大惰性p及每个i≥1000，原确切导子p^(2i)全部L值非零，原λ_p<p^1999。未调用µ/λ来证明非零，未从深层无根推出中央非零。 [完整证明](results/R1072-original-toric-conductor-cutoff-and-quadratic-moments.md)。

### R1067 §50：同一原关系的互补二次射线

原平方theta的Γ68下降及全部目标标记使M=68已足够，同一全Paley/径向/参考公式适用于无穷子列p≡137 mod204。此时物理j=0仍超奇异，辅助Q(√−17)分裂；∞原同源取正号，σ=1与G²=p完整代入，Q6两canonical不变。分裂性只决定可用原展开，不自动给中央非零。 [完整同编号证明](results/R1067-original-first-wild-fixed-geometric-tail.md)。

### R1072 §§7–9：原中央非零的有限层整数证书

BHKO真实signed归一与R1070精确Artin比给Θ17²=C*Θ1²·A·A∘ι，原rank-zero参考Θ1整单位；全BT整数递推准确构造Θ17。完整二次矩M_i=Σu²A_i,u满足(−1)^i p^(1−i)M_i≡2[T²]Θ17 modp^i，故原J′非零恰某有限i有p^(2i−1)不整除M_i。原整平方进一步给中央赋值2r、首次检出恰i=2r+1；允许首层未检出，不要求全Brandt行消失。仍须证明无穷不同p检出。 [完整证明](results/R1072-original-toric-conductor-cutoff-and-quadratic-moments.md)。

### R1067 §51：全部变形阶的真实首剩余范围

Moore行列式恒定及全根幂和准确解出原Paley两径向块的全部Z阶共同首剩余：次数≤h时R3是同构，h<r≤d−2时核恰(1−x)^(h+1)倍数。原j1坏、j2/p²单位对应的真实R4二次剩余与所有变形阶相容，故在该首剩余阶继续增加jets不能造矛盾；未宣称任意剩余可提升为原特征零模函数。下一位完整pC及原全局来源仍保留。 [同编号全文](results/R1067-original-first-wild-fixed-geometric-tail.md)。

### R1071 §10：原两图的权13整基及21阶厚纤维

真实G_m=H0(mP∞−P)、g559/degP∞306/degP2256给G13维1164并生成整个原图；带权领先矩阵付反图全部s饱和，306行权≤13且总和3120。一个D可逆的原厚纤维只需底总度21，零极完整次数比较即准确恢复G13；保3420未知量、3006约束和原全坐标回代，不以约化点替厚度。低权投影的完整多链Hermite及原两ideal/全X outer均保，实际返回306行还可用RR维数独立认证。尚无本方法实际软件或306生产PASS。 [同编号全文](results/R1071-original-single-rhs-adaptive-integral-graph-and-streamed-return.md)。

### R1071 §11：完整多链返回接口与逐行驻留界

亲读原完整列Popov、全厚商乘t、δ=0尾、素域admission及真实坐标回代，给各原域的多链全关系和HNF双包含。原任一负源canonical行的全部X至多691866个原域系数；反向独立用零除子。不可变内表示与post-ideal实际两理想各自解出整条X，逐多项式比较并重验全N/D，不以摘要或低次残量代全等式。仅静态接口与证明，未新增软件/生产PASS。 [同编号全文](results/R1071-original-single-rhs-adaptive-integral-graph-and-streamed-return.md)。

### R1072 §10：原中央首矩的完整调和theta来源

R736真实模p²像线与(28)的符号给原二次矩的整格点多项式，四维全调和投影在整个Q=p²壳保模p³。得到固定层级3·102²、权4p−2的真实尖点形式f_harm，m2=(34/δ)²[q]T_p²f_harm/(36p²) modp；全部2/3/17、12·3重数和非primitive点均保。需要读p f_harm模p⁴，单纯模p约化不付该矩非零。 [完整证明](results/R1072-original-toric-conductor-cutoff-and-quadratic-moments.md)。

### R1072 §§11–12：固定权六首影与完整权二Hecke线

原完整调和theta的p倍模p约化准确为−θ^(p−3)F6，固定权六F6保全部坏位且不预设非零。更强地p^-2T_p²f_harm在p整，全q展开模p落原E17权二新形式线，标量为36(δ/34)²m2；复合范数全部右ideals、非cyclic局部格、BT深二祖先与原X^-消失均保。本征线不强迫标量非零，仍须无穷p原矩检出。 [同编号全文](results/R1072-original-toric-conductor-cutoff-and-quadratic-moments.md)。

### R1072 §13：所有中央有限矩的原权二oldform配对

任意s=2i的原模p^s完整矩阵像线、wild原整数代表u²给真实权二theta，特征零全部q展开准确等于36M_i f_E17(p^s z)。完整右ideal、primitive深s祖先及原X^-父点支付所有系数；同层Petersson配对商就是原整数M_i，故p^(2i−1)不整除的有限证书被原权二配对精确实现。未以复配对非零或固定本征线替代p进中央检出。 [同编号全文](results/R1072-original-toric-conductor-cutoff-and-quadratic-moments.md)。

### R1073 §§1–2：固定E65/E8125原类配对及有限中央证书

固定E65与E8125=5³E65的原Hecke角色差是(Na/5)，实际390导子及5/双13 uniformizer值全部保留。同一原E1单位类精确给A_b(tν)=L_bν/L_1ν，两个真实范数支P±=(A65±A8125)/2。完整奇层Lagrange整余式D_i,±≡[T²]P± modp^i，因此两固定曲线至少一条原中央非零恰某有限证书vp(D)<i；若无穷p检出，固定二元族可用鸽巢。未证明该无穷检出。 [完整证明](results/R1073-original-fixed-quadratic-curve-pair-and-central-certificates.md)。

### R1073 §3：原CM实下降与单一范数支无抵消

原Kronecker完整余类和、CM Galois标量和参考5/双13原Euler给w_b=θ_bL_bν/L_1ν的准确实旋分下降；θ_bA_b的系数共轭等于原倒数T作用。质量/一次项已为零，故u_b=θ_bA_b,2在Z_p。于(5/p)=−1的惰性素数，两个原范数支的中央估值均恰等于min(vA65,2,vA8125,2)，排除配对抵消；单一加号有限证书足以检测该固定二元族。Yang实非负仍不代中央p进非零。 [同编号全文](results/R1073-original-fixed-quadratic-curve-pair-and-central-certificates.md)。

### R1067 §52：九条实际标记同源与三个原中央分支

原R290/R292/R302全部2与17处相位给九条有标记17次同源的精确Jacobi分解，目标端环皆为O17。实际µ3分成三个不同中心，八列Fourier子式与第九竖线独立，原S1不变迫全部系数的准确置换。每支仍为完整物理degree34代数截面并付同一Tate尾，原Jp=3(J[H∞]+J[H13]+J[H1])；中央坏只迫三导数相加零，不将单支换成新Rubin或Selmer来源。 [同编号全文](results/R1067-original-first-wild-fixed-geometric-tail.md)。

### R1073 §4：同一二阶的有理数及固定实二次域证书

在原倒数不变参数S=T²/(1+T)中，θ_b sym(A_b)=S H_b且H_b∈Zp[[S]]。全部真实奇层实节点给有理Lagrange数R_bi≡θ_bA_b,2 modp^i，合并后位于同一固定Q(√5)；范数vp<2i正好检出固定二元族。首层完整实迹又给非负有理V_b,p≡−(p−1)θ_bA_b,2/2 modp。复正性和固定数域均未控制其p整除；原参考L分母仍完整保留。 [同编号全文](results/R1073-original-fixed-quadratic-curve-pair-and-central-certificates.md)。

### R1067 §53：三个真实目标周期与两个完整单位读者

真实Vélu微分和sigma加法式给九分支的目标二次指数及全部八个17挠点贡献；原参考theta零会迫目标j=0，故九个原质量均非零。三个目标c_D=17c+e_D、e_D整，原读者J[H]=r_D^u I在全Tate盘准确成立；由三质量和零，中央J′/3=B1(logV1)′+B2(logV2)′。两个单位保完整目标自带导数，所有整数权取真实物理系数比，未把其极限当单个全局代数数的p对数。 [同编号全文](results/R1067-original-first-wild-fixed-geometric-tail.md)。

### R1071 §12：完整短厚图与多链的小软件实际 PASS

source6b17ab13cc4d1d38b4854403e5abf9ab471e7bd3/run46145004405/job140978975713的两小checker及独立host实际PASS；43源/同container/资源与完整输出均由root和代理独立核验，8多链+14双图、全部拒绝及真二次π²通过。首轮环境失败保留，不代306生产；v17仍运行。 [完整来源](notes/2026-11-28-original-short-global-graph-software.md)。

### R1067 §54：三实际目标的固定S3域及原中央反射迹

原九核是十七范数平方半集，其内在Heisenberg偶线及S1有理性使G_Q√17准确置换三个物理Zi，质量比Bi/Bj非有理。辅助13三循环与复共轭给实际S3域及唯一二次子域FK；两原射线的p处Frobenius反射把原J′准确化成V3的Qp²迹。迹零仅给反不变线，有限全局代数对数身份未付；原目标导数全保。 [同编号全文](results/R1067-original-first-wild-fixed-geometric-tail.md)。

### R1067 §55：实际Gaussian对数和在全部充分大惰性素数非零

原三目标格的最短向量严格区分c_i，再用质量比无理及Fuchs–Pham的p进对数线性无关，证明真Gwt=ΣBi logri非零且超越。原中央完整等式为J′/3=Gwt+ΣI_i′，故尚须排除目标导数总和的精确超越抵消；有限整数权对数的非零不提供极限下界。 [同编号全文](results/R1067-original-first-wild-fixed-geometric-tail.md)。

### R1073 §5：原参考全层清分母与正整数中央证书

同一原signed参考的绝对平方U为整单位，消去全变层L分母；固定七乘法及全部原torsion来源给统一固定分母D。完整奇层实Lagrange权加真高迹倍数后严格为正，所得普通整数I_bi≡−DU(0)u_bmodp^i；(5/p)=−1时Ni=5I65²−I8125²的vp<2i准确检测固定二元族。Ni最终非零，但已付普通界Cp^(20i)尚未压过p^(2i)整除，未据正性完成主目标。 [同编号全文](results/R1073-original-fixed-quadratic-curve-pair-and-central-certificates.md)。

### R1071 §13：原A0真实素域分式与每一步完整附块度帽

原A0被逐常数Frobenius固定，原N=N0+αN1、D=D0+αD1的同号非零分量满足NiD=NDi；两图按原权12交叉回核后可在F29求同一个G13，再全原域/原N,D/完整外门验证。真实好不可约π度≤3，厚总度21/22；原D的3670度及其纤维单位不转嫁。有限图U1还严格限制每个Popov旧行、商乘行及更新附块次数≤18，不仅最终行；不作RSS或执行PASS主张。 [同编号全文](results/R1071-original-single-rhs-adaptive-integral-graph-and-streamed-return.md)。

### R1071 §14：原U17点和准确确定两直接有限图的正负长度

原特征零U17整映射恒等式与全部18尖点标号，结合原A0的两度8处D∞单位和16点F29轨道，迫厚尖点像−T、全部中间像T。三原Artin映射保相同有理三挠值，唯一薄点真单极。因此两直接有限图负长度2255、正长度2256、U1；原A0有限公共零1415、无穷公共零1。没有在正特征由微分零推出常值，反图仍另付。 [同编号全文](results/R1071-original-single-rhs-adaptive-integral-graph-and-streamed-return.md)。

### R1073 §6：三个固定有理函数的全Katz与有限群环原身份

固定原G_k由七乘法及完整6/390角色平移给出，所有真层L值为同一G的完整点轨道；全p核迹给ψG=−G/p、g=pG+G∘[p]及原整Katz测度。保归一(−p)^−s、平凡项(1+p^−1)、反号层及真实参考，全部有限群环严格满足D_b,s=65A_bD_1,s。原中央坏遂迫每层同一来源T四次整除；未从ψ0或全层身份宣称中央非零。 [同编号全文](results/R1073-original-fixed-quadratic-curve-pair-and-central-certificates.md)。

### R1071 §12：短厚纤维完整两图的生产接续

R1071§12接续：85源v18把同一软件PASS的六模块接回两原端点/四完整图，全部后理想原X与既有下游均保；实际Sage线程与凭据边界由host验证。既有heavy group取消关闭，等待v17；尚无实际生产返回。 [完整生产来源](notes/2026-11-28-original-short-global-graph-production-v18.md)。

### R1071 §15：原A4商和反图三倍极的完整回接

三条原映射逐特征零等变下降到X0(289)，两个物理端点在Z=X0(1156)均为度564。Y→Z忘3度4非Galois；u=(t⁴+18t²−27)/(8t³)及各完整纤维给反图负2253/正2256/U3、配对20次帽。原商整基尚未执行。 [同编号全文](results/R1071-original-single-rhs-adaptive-integral-graph-and-streamed-return.md)。

### R1071 §16：全部原九点的四次商与厚拉回

实际F17和两个端点同降V4商，当前四交度39840→9960且九点均为商点[4]推回，5/7 Tate的4为单位。原xout的c因子全消，非约化拉回Norm须保multiplicity；旧T/v/辅助分割不逐项下降，18×9仍逐块付。 [同编号全文](results/R1071-original-single-rhs-adaptive-integral-graph-and-streamed-return.md)。

### R1067 §56：原Kummer三扭曲的真实Fourier分量

真实六次域K(17^(1/6))给三投影9Zi=S1+ω^i aH3+ω^−i bH5，保实际两个秩零来源的全部系数与period。a/b=17^(1/6)/(3+√17)>0，原theta估计定两项同号，未由普通权非零推出原中央。 [同编号全文](results/R1067-original-three-target-units-and-integral-isotropic-source.md)。

### R1067 §57：两个原秩零单位与任意精度有限对数读者

实际U=(A3/A5)/(A3/A5)(0)有唯一归一平方根R；三目标导数保真实Y′和J′两个分量。BKO Th3.16与完整全层Lagrange给R′的任意p精度有限全局elliptic-unit对数读者，未将其极限冒称有限全局对数。 [同编号全文](results/R1067-original-three-target-units-and-integral-isotropic-source.md)。

### R1073 §7：全盘原Volkenborn差的整可除性

三固定G_k真实有理下降；开形式盘Volkenborn差精确为log_E·h，h整且ψh=−h。原全权读者保N M_(N−1)h和准确period损失，不能把首阶精度冒称中央二阶精度。 [同编号全文](results/R1073-original-fixed-quadratic-curve-pair-and-central-certificates.md)。

### R1073 §8：原权一来源的整Morava恒等式

固定全水平权一来源、全部p^s循环商和原微分给PΔ f_b=65A_b(Tη−1)PΔ f1。作用来自p-divisible群，非全局椭圆自同构；完整准典点无限与有界WPT证明整盘身份，原反号层保留。 [同编号全文](results/R1073-original-fixed-quadratic-curve-pair-and-central-certificates.md)。

### R1073 §9：固定dR系数的任意精度原中央读者

固定族Ev及水平e0/e1给c_b(n)=65A_b(ρ^n−1)c1(n)，保原微分和形式中心。所有所需同余类有无限非零参考，真t_n²商到任意p精度；两中央坏迫逐权四阶整除。 [同编号全文](results/R1073-original-fixed-quadratic-curve-pair-and-central-certificates.md)。

### R1073 §10：每层唯一指定权的原参考准确估值

全PF递推及整个原半径系数界给vp c1((p+1)p^a)=−p^a；原中央比精确modp^(a+1)。两坏需vp c_b≥4(a+1)−p^a，首层为p³，不把参考非零代目标非零。 [同编号全文](results/R1073-original-fixed-quadratic-curve-pair-and-central-certificates.md)。

### R1073 §11：三个真实Hasse lift的完整三位系数

固定三次族的真实A_r/B_r、三点整数插值给U/V完整modp³窗；目标常数零允许截至k−1，参考不能漏第k位。指定局部Cartier及固定特征零ℋ_b读同一原c_b(p+1)，不冒称参数无关modp³算子。 [同编号全文](results/R1073-original-fixed-quadratic-curve-pair-and-central-certificates.md)。

### R1073 §12：两个真实五同源类的原三位拆分

完整78父源与原5标签给c65=−3(c+−c−)、c8125=−3(c++c−)，两中央坏同时杀两个实际CM类三位读者。保μ3投影、原2/3/双13和准确负号，未给父源额外rank1身份。 [同编号全文](results/R1073-original-fixed-quadratic-curve-pair-and-central-certificates.md)。

### R1067 §58：三个实际投影的绝对系数及Pell范数

原R298/306/307的同一period与平方常数准确给b=−1/(168θ²)、a=−1/[168θ(3+√17)]；原首系数theta界定绝对负号，全部三质量积含固定4+√17，不是新权指数。 [同编号全文](results/R1067-original-three-target-units-and-integral-isotropic-source.md)。

### R1067 §59：真实中心比的新素因子与有限period判据

三原Eisenstein比在大权模任意固定S-unit保持秩2；完整高度/最短向量/Matveev与S3证明后，Fuchs–Pham排除其对数与有限全局单位及阿贝尔点period的关系。只有目标余项进入该有限空间时才得原中央非零。 [同编号全文](results/R1067-original-three-target-units-and-integral-isotropic-source.md)。

### R1067 §60：全部目标导数的一重完整过收敛积分

有限period障碍扩到S外循环群相对紧的一般交换代数群；同一三目标Newton/Borel转换给ΣI′=−∫₀¹D(−t)dt/t，两个端点正则。被积微分未证明代数，不能免费调用广义Jacobian对数。 [同编号全文](results/R1067-original-three-target-units-and-integral-isotropic-source.md)。

### R1067 §61：全三目标resolvent的准确复增长阶

原完整M的复整函数阶恰2/(p−1)，在复无穷本性但p进端点正则。证明保每个真实格和全部最大曲率项，磁平移全圆盘均值消去交叉项；不排除端点值另有period表示。 [同编号全文](results/R1067-original-three-target-units-and-integral-isotropic-source.md)。

### R1067 §62：真实双Jacobi分裂迹与完整纯轴整性

模68射线有联合无穷原惰性p；完整双变量Hecke保所有标记、非primitive和目标Gaussian。固定K=S1G(√−17 z)在原t盘t⁶Zp[[t]]整，来自全部整除法逼近；原J′仍保G的完整倒数。 [同编号全文](results/R1067-original-three-target-units-and-integral-isotropic-source.md)。

### R1067 §63：原纯轴的真全局单位值与范数关系

每个非零p幂挠点的同一K值都是全局S∪p-unit，实际估值6vp(tQ)。整数幂/Teich消除给严格代数性，原完整六组挠除子给全p²范数，不以未证极限单位性或单位非零代中央。 [同编号全文](results/R1067-original-three-target-units-and-integral-isotropic-source.md)。

### R1067 §64：原范数相容级数的固定有理标量3024

原二倍除子、三挠加法及完整S1因子给Mσ=432^(−1/12)、MG=3^(−1/2)、MSMG=1/3024。准确c_p=3024^(1−p²)，所以同一3024K在原LT塔严格范数相容，无须扩标量。 [同编号全文](results/R1067-original-three-target-units-and-integral-isotropic-source.md)。

### R1067 §65：17挠全局单位与三目标完整Heisenberg读者

实际17平移保Teich相位、共同3024及全部17p^r全局单位；原CRT证明S与九H在同一b⊗V17，完整289项回各目标。原三个C_i及参考逆因子照保；偶对数奇矩为零，不能替代原Rubin类。 [同编号全文](results/R1067-original-three-target-units-and-integral-isotropic-source.md)。

### R1071 §17：原下降G3两截面及四个物理理想

真实Z上G3维228、1483系数给整个核；全972乘积秩840认证两截面无公共厚零，物理t⁹/s³准确生成原四理想。原高A/B按Artin 0/2付2095界，保612paired rows及全部后理想回核。 [同编号全文](results/R1071-original-descended-pencils-and-complete-thick-pullbacks.md)。

### R1071 §18：三个正规化修正与全厚étale拉回

四次基变只在三处289对3重支非正规，真局部整基1,w,w²付各288缺陷，总864；截断前付289额外单位阶。原X为X′沿[2]的真étale四盖，保所有厚度和闭点次数，不套旧partition逐项四次方。 [同编号全文](results/R1071-original-descended-pencils-and-complete-thick-pullbacks.md)。

### R1071 §19：原F短图及真实厚交四生成元

原F极度324使G2维162、937系数，整个pencil秩774；高A/D真实Q=q²源已足。A与F的四个z_ij=x_i b_j²⁹−a_i n_j²⁹生成原完整交理想，Z总度9960，物理W244/1224paired rows，保原全N/D及outer。 [同编号全文](results/R1071-original-descended-pencils-and-complete-thick-pullbacks.md)。

### R1073 §13：原三级祖源与216条实际同源

两个固定390角色共用真三级祖源f3，全部216条循环130同源、七类parent取消与μ3的72类照保；f3在正确X(3)分量仅尖点零，24次幂恰为三级同源鉴别式比。 [同编号全文](results/R1073-original-fixed-quadratic-curve-pair-and-central-certificates.md)。

### R1073 §14：完整72单位独立性与原角色的单位权导数

全Poisson/Kronecker常数、imprimitive 2/5/13因子及平凡质量给72个单位模挠乘法独立；Fuchs–Pham给所有好p的代数系数对数独立，原两个单位幂和均单零。水平canonical二阶仍须同一来源比较。 [同编号全文](results/R1073-original-fixed-quadratic-curve-pair-and-central-certificates.md)。

### R1073 §15：首层完整端点的原水平二次积分

原PF经真实Tate坐标Y/(1+κY^d)给所有阶系数和完整B_j(k)；全尾估计付二阶极限，65 f1(0)(d logρ)² Ab2恰为保全部d端点的二次积分。两端正则只在完整平均后成立。 [同编号全文](results/R1073-original-fixed-quadratic-curve-pair-and-central-certificates.md)。

### R1073 §16：同一目标微分的一阶与完整二阶返回

同源cup度130给τ_C=u_C²/130，完整首导等于−2d f3 Σχ⁻¹u logu而非零，不能删；原Ab2二阶须保T2、d logτ T1及(logτ)²质量三项。 [同编号全文](results/R1073-original-fixed-quadratic-curve-pair-and-central-certificates.md)。

### R1067 §66：同一G81的全层单位、1008范数与原权归一

旧G81–85整性与carry不重登记。新增同一D=S1/G(√17z)的1008倍严格全层范数及Klein原值无Teich精确S,p-unit；原Hall保G因子，同C下的正参考付全部17权缩放。 [同编号全文](results/R1067-original-three-target-units-and-integral-isotropic-source.md)。

### R1071 §20：同一G3的标量pencil与全W8回原图

原(1,u)全域生成O(F)，H¹(F)=0给W3=W2+uW2；每端八个完整2449系数W8返回加原标量t³u即得W12。九文件独立软件源已固定，40pins及真实原owner均静核，尚无1156/306运行结果。 [同编号全文](results/R1071-original-descended-pencils-and-complete-thick-pullbacks.md)。

### R1071 §20：同一原G3独立软件实际PASS

R1071 §20独立G3小软件真PASS：固定source c5ac865e508ff7e4f6ead488e8ce8d54ac95787b、run46151076917/job140997639248，40实际源与五完整回执由根/代理独立核；真实level4格/两域四HNF/三重极/全部拒绝通过，1156及306原生产未执行。 [完整回执记录](notes/2026-11-28-original-descended-g3-pencil-software.md)。

### R1067 §67：原wild角色的真实全局Kummer对数非零

同一1008D在全部原导子p²角色χ及χ²上，完整六sigma因子给单位乘子4+χ(γ7)+χ(γ7)⁻¹；全有限Gauss及BFK复极限、Baker转移付真实对数非零，未移作原Hall单位值或中央导数。 [同编号全文](results/R1067-original-three-target-units-and-integral-isotropic-source.md)。

### R1067 §68：逐原p纤维的非零wild对数及全部参考权

原LT全局部作用使有理关系核平移稳定，Baker付固定代数系数的同一稳定核。原AH3全部参考/范数壳权的对数纤维和非零；完整加性Fourier降导子保六源及参考两项，单位值与对数仍分开。 [同编号全文](results/R1067-original-three-target-units-and-integral-isotropic-source.md)。

### R1067 §69：全原驯标记的空间对数微分与真正Hecke中央值

同一D在全部f=34δ驯剩余盘的真实归一极限给原dlog，准确全和等于单位u·6fp²/varpi·L(ψ17·η,1)。原六因子、全部驯/wild标记、周期及R716 Hall平方同留，尚未付该空间导数非零。 [同编号全文](results/R1067-original-three-target-units-and-integral-isotropic-source.md)。

### R1067 §70：原全除子Poincaré核的准确native中央平方

真实同源分布aΘ(aP;az,y/bar a)给同一全有理除子的Poincaré Cauchy核；原平凡wild对角全归一恰C* u(j)Jp(j)²，C*=6fκ0(1−ω)θ⁻¹³，二阶等于2C*u(0)Jp′²。剩余是该真实二阶非零。 [同编号全文](results/R1067-original-three-target-units-and-integral-isotropic-source.md)。

### R1067 §71：完整驯导子及原Rubin Δ型的非零Kummer

全f标记加实际τ⁻¹Δ型，在平凡wild M=p和原首wild M=p²均有无条件非零Kummer对数；完整原始ρ及Gauss/CRT c_M=τ(f)/ε(M)全付。有限Δ型未冒充整个T⁻¹或Coates–Wiles空间导数。 [同编号全文](results/R1067-original-three-target-units-and-integral-isotropic-source.md)。

### R1073 §17：真实外端首层全Hecke迹

源先按原Fr预标，保每支P(v)后得原权一整邻域迹；完整μd平均/Lagrange使一、二次原函数外端全部正dj系数为零。零次项正是所求原二阶，尚未由此杀或检出。 [同编号全文](results/R1073-original-first-shell-traces-and-modular-unit-geometry.md)。

### R1073 §18：相反Weil分量及原奇层逐商为零

原H0(ω)的两个真实特征占尽二维，故对共轭有限角色的另一Weil分量f3全零；原两f_b和每个G_C未经重标的奇p层逐商为零。参考不同角色不赋同结论，K2预标后全迹仍有效。 [同编号全文](results/R1073-original-first-shell-traces-and-modular-unit-geometry.md)。

### R1073 §19：整个三级同源胚芽与原首层乘法范数

真实δ同源给w↦−w及完整24次幂鉴别式比，(3S−I)在各阶可逆；所有p商Δ乘积为p¹²Δ^(p+1)，对四实际Δ比消常数后付全部首层u_C范数，72真log由同圈完整迹恢复。 [同编号全文](results/R1073-original-first-shell-traces-and-modular-unit-geometry.md)。

### R1073 §20：固定Fermat混积微分及真端点差非挠

原Hesse标记/三级Δ比给λ³+μ³=1，唯一β∈μ8及绝对2592N/(δβ)将每个真实混积积分等于E16点log。原130点及每个首端点差皆非挠；各点非零未代原指定角色的完整二阶。 [同编号全文](results/R1073-original-first-shell-traces-and-modular-unit-geometry.md)。

### R1067 §72：同一原单位的整双变量LT Robert比较

原平移列在完整整Kummer模恰为−H/(12J)乘实际c=103平滑Robert列，H及J均整可逆；p⁻ʲ驯基点付真实逐层范数，eτ杀对数的全部p幂根核。整个T⁻¹及反圆特化后准确返回AL4乘子，中央高阶零仍未排除。 [同编号全文](results/R1067-original-three-target-units-and-integral-isotropic-source.md)。

### R1073 §21：两个原χ权的真实首层椭圆端项非零

原δ/Frobenius微分给真实h_C(v_D)=−B/F_{δI}；在完整72(p+1)环类上，倒数三级值唯一范数3尖点指数主项使所有Fourier系数非零。真实Artin稳定关系核及Fuchs–Pham付两个原加权端项非零；两条完整正则积分余项及移动dh_C保持，未代canonical中央。 [同编号全文](results/R1073-original-first-shell-traces-and-modular-unit-geometry.md)。

### R1067 §73：实际整列的全双变量有限角色及域正规基

原完整d_j以ε(−p)=1下降至Φ_j，任意圆分/反圆分有限角色均由真实primitive Gauss与整范数相容给非零；其完整G_j轨道构成Φ_j的τ型域正规基。未给整数环行列式单位，也未将所有有限角色非零移作中央Tate谱特化。 [同编号全文](results/R1067-original-three-target-units-and-integral-isotropic-source.md)。

### R1073 §22：真实全九标记付绝对相位与两原权反演

母δ商的实际三级标记经全9同Weil分量确定β_C=1；原Fermat反演准确为(−λ/μ,1/μ)，全部差点log反号。原两角色给H±=(1±μ)h/2及真实额外±h·dμ，固定商3Z²=4X³−1保同一变动水平周期，未产生额外canonical坏行。 [同编号全文](results/R1073-original-first-shell-traces-and-modular-unit-geometry.md)。

### R1067 §74：完整原Robert类准确回同一signed中央系数

同一完整Tate/反圆投影精确为r^ac=72f(c²−c)Fθ*ξ17及d^ac=6fH^ac A_p ξ1；所有有限CW读者的符号、绝对因子、实际Betti/Tate及primitive Euler同留。原中央坏等价d^ac∈T³V*且自动升T⁴，有限层域正规基未排除此整除。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1067 §75：原中央二阶的逐整精度有限Kummer幂充要测试

j=k+1层实际Y_k=Σa⁻¹ binom(−s(a),2)[a]d_j在完整有限Kummer群为零，当且仅当pᵏ整除原[T²]A_p。原0/1项、完整Tate和真实Δ不变下降全付；非平凡Δ型使H0/H2消失、非平坦Shapiro系数仍精确且res单射。仍须对无穷p真正检出非幂。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1067 §76：真实循环同源邻点上的首Kummer幂测试

原完整AQ3在模p的二次群环矩准确为g₋(g₋−1)^(p−3)Norm₊；Δ杀F→Φ₂限制的全部可能核。Norm₊的输入是实际E1/C上的原驯点加真实p挠点W+FpV，所有Δ共轭保全p+1方向，未换曲线当主目标。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1067 §77：原邻点Kummer输入的真实八个分次

同一严格LT参数及Norm素元t使Δ作用精确a^p；实际different塔给下断点b=p²−1和Z每次升≥b。真实p次幂单位过滤及两个外部嵌入仅留八分次，保逐层提升和Z^(p−3)作用，未把八槽独立当坏条件。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1067 §78：原秩零单位定标的三个真实邻点微分系数

参考原E1的同规范Robert列付Z^(p−3)y=17a₂r₁⁰；真实different把r₁⁰的首非零dlog定位d₀=(p−1)p²。原a₂模p准确由同一邻点dlog的m=p,p+b,p+2b三项读出，末项乘子−λ^(p−3)/2非零而前两项未删。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1071 §21：原四标量图直接完整返回及v19实际生产部署

复用R1050真T/v恒等式，在原306全坐标/真实unit和原MN/MD上直接付互素Bézout图及双HNF；完整原投影body、内外两独立全X和所有后续原门保留。合并已付G3模块成95pin v19独立workflow，尚未取得本实现或1156/306生产PASS。 [同编号全文](results/R1071-original-descended-pencils-and-complete-thick-pullbacks.md)。

### R1067 §79：原中央消去低二格，单个实际邻点微分系数读原二阶

已证明：原驯中央L值消失使真实Robert列可由U₂表示，真实Norm仍落U₂并由Cartier消L₀；原一次Kummer矩为零及可逆分次乘子再消L₁。原a₂模p准确为−λ^(p−3)/(34ρ)倍同一邻点dlog的唯一L₂，不预断该系数非零。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1073 §23：原固定曲线对的首圈负一权与四位完整椭圆Gauss和

已证明：真实Fr预标、B₀水平作用与原参考首圈估值给Ab(ρ⁻¹−1)的同一比值；固定物理F7函数保全390/两13/5，完整p²−1个非零点筛出唯一模类。原中央坏必使同一Taylor模类前四p进位和为0 mod p⁴；尚未证无穷p违背。 [同编号全文](results/R1073-original-first-shell-traces-and-modular-unit-geometry.md)。

### R1067 §80：规范分歧常数与原Coleman全微分的实际方向迹

已证明：同一严格LT参数给λ=h−h^p与ρ=72f₁(c²−c)(1−ω)/6。原邻点唯一L₂拉回正为原Robert全微分真实p方向迹的x^(3p(p²−1))系数；不同层微分、导数与截断界均由真实different支付。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1067 §81：四个原标记Robert系数准确给出中央模p方向迹

已证明：原LT加法的首非线性项与群律付σ_i/x到Y^(2p+1)；原中央与Cartier给B₀=B₁=0，低迹再给B_(p+1)=B₂。全3pb迹准确为−B_(2p+1)+2B_(p+2)−B₃−2B₂，不将任一槽非零当全和非零。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1067 §82：原中央余数的固定导子Frobenius全点和

已证明：真实未平滑第三类微分保完整17导子，CRT升至p²保全原LT窗口；全局留数定理把a₂准确化为固定E1特殊纤维上的完整加权同源逆像和，W以Frob³/Frob写出。其在E上的度仍随p，跨p非零尚缺。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1067 §83：完整三维Hecke函数空间及原中央泛函

已证明：Riemann–Roch主部与实际同源函数迹给完整三维特征空间，原17泛函杀头两基，第三基准确读a₂。全主部转置付U₀=−G^p、DU₁=x^q、D²U₂=2y^q及唯一A/B/C退根；未把空间非零当目标。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1073 §24：同一原首圈的全部负权与真实扭点导数

已证明：同一p+1原核的真实移动jets给Ab(ρ^(−n−1)−1)；Lagrange准确付n=p^a−1参考赋值，仅两个驯权读a₂任意p进精度。首导数保全部tame与wild移动，H=−ζ−x²/y及完整ψ_p斜率给实际代数归一。 [同编号全文](results/R1073-original-first-shell-traces-and-modular-unit-geometry.md)。

### R1067 §84：原全部驯点的固定代数zeta值与CM等变窗

已证明：原G的全局加法及CM除函数极部给G(T)=X(T)^p，逐点保原17而非只一个加权和；实际p根H的CM等变窗及两个低极阶函数由固定G/x/y准确表示。原B/C全驯贡献仍未付非零。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1067 §85：完整Cartier校正与实际第二次Frobenius退根

已证明：全局Gxω留数付c_p=−[s^(p−1)]x∈Fp×；LT微分模p²的Cartier及无限阶CM不变性把有限窗加强为DH=−x/c_p−s^(p−1)全盘等式。原A/B导数遂准确降到O(p)极阶，保κ_A及全原驯评价。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1073 §25：两条原Gauss行与全部扭点的真实代数导数

已证明：原首圈前i个jets经整插值读a₂模p^i；固定极的完整部分分式与原Gauss–Manin连接给全部x/y/e移动，两个真实Gauss行准确读中央两位。原参考单位、p⁴尾界及真七乘法合并均保，尚未证完整分子无穷p非零。 [同编号全文](results/R1073-original-first-shell-traces-and-modular-unit-geometry.md)。

### R1067 §86：原完整驯微分的三个第一次 Cartier 像

已证明：原三个Cartier像严格为固定标记核(BB1)，O点极及正则歧义由实际µ6权消除；(BB2)保留所有H混项，三条首许可系数准确给定，未推整体非零。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1067 §87：原五个固定代数矩严格非零及共同 Frobenius 子列

已证明：六单位主项与全六边形壳界严格证明M₁、M₂、Ψ₀/₁/₂非零；Chebotarev给同一无穷p子列上原A及B/C的准确补偿值(BC4)，三条第一Cartier首项在充分大原p非零。仍须排除完整第三分量抵消。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1067 §88：原四项的第二次 Cartier 与完整源的真实下降

已证明：κ_P为原对数微分，六个第二Cartier像逐点留数及O极严格确定；完整q-Frobenius须按t→−pt重标，得到原四槽(BD1)，只有一处需q+2p深窗，保所有H混项。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1067 §89：原唯一深窗的整 ζ 规范与自由 Witt 项准确相消

已证明：显式Z=uζ(ℓ)−ℓ(s^p)/p在n<pq全整，与H只差κs^p且κ∈Fp；必须同步替换每个Cartier乘子，四条原槽的κ项才准确相消，唯一深窗由(BE4)给出。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1067 §90：原全盘准周期及每一位的显式二项式公式

已证明：以单位阶乘块积连续性显式构造唯一μ∈Zp×、λ=0，给μ≡−b_(pn_r+σ₀)/b_n_r mod p^(2r+1)，完整证明全盘H=red(μ⁻¹ζ(ℓ)−ℓ(s^p)/p)，无未证外部输入。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1073 §26：原二次扭曲负权的有理节点与完整分母

已证明：原负权全Hecke公式及共同二次p角色给真实有理节点(AI5)，普通有限差分读原a₂任意固定精度；逐项构造整数及单位参考，实际高度O(i²p log(ip²))不足以推出无穷p非零。 [同编号全文](results/R1073-original-first-shell-traces-and-modular-unit-geometry.md)。

### R1073 §27：原中央两位的固定有理除点导数列

已证明：全部原Gauss两行化为固定扭点的两条有理导数列(AJ2)，严格LT四窗及完整尾界给(AJ5)模p⁴；两单位参考与原λ/r保真读a₂模p²，仍需联合无穷p非零。 [同编号全文](results/R1073-original-first-shell-traces-and-modular-unit-geometry.md)。

### R1073 §28：三条真实 jet 两次整消去，三格直接读原中央模 p

已证明：用已证全盘μ选共同h=−μℓ(s^p)/p，使原e_A+h全整；三条真实jet精确消两次wild项，(AK7)三格之和以(AK8)非零单位读a₂模p，全部标记与两位分母损失保留。 [同编号全文](results/R1073-original-first-shell-traces-and-modular-unit-geometry.md)。

### R1073 §29：两条固定曲线的原中央准确读同一个全局 U₂

已证明：canonical整准周期直接把三格全局化，有限双留数与真实形式群前两项给K_p=−U₂+(1+κ₀)L_q；完整驯和准确杀L_q，三条原曲线在共同6630水平保源比较，尚缺联合无穷p非零。 [同编号全文](results/R1073-original-first-shell-traces-and-modular-unit-geometry.md)。

### R1067 §91：原两条高格及无隐式反演的完整有限二项式母量

已证明：原κ_P的τ^(p+1)、τ^(2p)系数准确接固定标记和真实倒数点G(Q_P)；(BG7)–(BG9)给全原四项有限公式，共同μ剪切准确相消，实算可取μ′=−d_n而不需真μ第二位。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1067 §92：全部原倒数点非挠及统一七进对数首格

已证明：以5-Frobenius的≤50次方程和17惯性≥144共轭直接证明每个Q_P非挠；规范七进提升给真实单位首格−5v/(2λ⁵)，从而获得完整代数带权关系的必要检验，不代原中央。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1073 §30：三整差商与完整原 Hecke 基的准确配对

已证明：对目标和参考统一给(N₀^p,B^p,C^p)与U₀/U₁/U₂的完整带单位配对；原低两项准确对应杀前两基，参考首列非零，联合中央坏等价两真泛函同时杀整个三维空间。 [同编号全文](results/R1073-original-first-shell-traces-and-modular-unit-geometry.md)。

### R1067 §93：原全野层第二种积分及固定线联络曲率

已证明：原全野挠值等于全部剩余盘上的第二种积分；固定倒数点的模p值准确等于原G格，且它是同一固定线联络的p曲率；普通分裂位由真实Kπ给全部点，包括p主分量。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1067 §94：固定双商两格恒等式与补偿项无穷素数非零

已证明：固定属二双商给原两格在普通/惰性处的统一曲率公式；每个原倒数点的固定线联络借Bost可解结构群定理及已证非挠性，推出补偿项在无穷不同素数非零，但未限定分裂型或推出完整中央非零。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1073 §31：真实全驯倒数权的K独立性和非零张量

已证明：用原导子的完整六角格和严格主项界，证明各μ₆轨代表的X(P)²√x(P)在K上线性无关；结合两椭圆投影的非挠性及正确原角色方向，给真实全驯倒数张量和其一型p进对数非零，保留完整中央尚有其它项的边界。 [同编号全文](results/R1073-original-first-shell-traces-and-modular-unit-geometry.md)。

### R1067 §95：原完整四槽的一元有理余式公式

已证明：在原E₁上仅选一对真实标记，用有限奇喷流匹配和全局Cartier将完整BG9写成负二倍N rem D的顶次系数；保所有混项，显式分母次数≤6p²+12p+880，并区分一般分裂扩域与额外复共轭子列。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1067 §96：原完整倒数权的二型对数非代数性

已证明：在实际非平凡加性扩张中确定第二种积分为代数切线基的群对数；用一般p进解析子群定理证明共轭K平衡张量映射单射，给真实全驯倒数权二型母量非代数及其精确惰性首格，未将超越性充当模p非零。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1073 §32：普通完整degree390原矩的有理微分与连通挠点全迹

已证明：在同一普通来源上以V²的真实Miller式消尽sigma和形式对数尾，原ŝ_{p−1}模p²准确成为全局有理微分的O留数；付所有极及纯不可分约化迹整性，转为全部非零π挠点的一个未删项域迹。 [同编号全文](results/R1073-original-first-shell-traces-and-modular-unit-geometry.md)。

### R1067 §97：原普通完整除法式与所有权统一精度代数盖

已证明：真实非单位π除法多项式给原完整ŝ_{p−1}模p²及全零除子乘子；π^N代数盖以Hurwitz整环同时控制所有权至p^{5N}，得到原G′的任意精度充要有限检验，不把有限值非零外推为中央非零。 [同编号全文](results/R1067-original-signed-kummer-specialization-and-finite-power-tests.md)。

### R1073 §33：普通原首导数的全精度同一挠层留数

已证明：以真实V^r、完整原P及统一Hurwitz整性，将G′的每个p^k精度准确化为同一非零E[π]轨道留数迹模p^{2k}；整阶乘付清全截断，所有精度保持同一原曲线、极支撑与连通挠层。 [同编号全文](results/R1073-original-first-shell-traces-and-modular-unit-geometry.md)。

### R1067 §98：原Kummer类的无损反限制、Tate测试与真实全域障碍

已证明：以−1提升的交换子只除2，精确从原Y_k恢复基域二阶类；固定代数点与显式星点给完整O值Tate读者，星点保持原p^k精度。全局互反证明非零候选不能来自任意固定有限分歧全局一阶类，后续必须保留派生障碍。 [同编号全文](results/R1067-original-global-derived-classes-and-exact-tate-readers.md)。

### R1067 §99：真实全域一次类与原二阶中央的准确等价

已证明：原全域标准椭圆单位零次整消失并唯一整除U；借AH实际两条特征理想等式及真实非有限signed线，证明z₁非零当且仅当a₂非零。原局部二阶障碍准确为真实一次全域类与固定有理点一级Bockstein的紧支撑配对。 [同编号全文](results/R1067-original-global-derived-classes-and-exact-tate-readers.md)。

### R1073 §34：原全倒数权积联络的正上对数密度

已证明：原全部倒数点与真实代数权构成一个限制标量的固定积联络；补齐实际 M/K 基只加平凡坐标。复叶闭包维至少 d+1、阶至多2，Herblot 下密度界给惰性或 M 全分裂素数中非零全分量曲率的上对数密度至少1/[2d(d+1)]。仅指定 c-Frobenius 的指定分量直接读原 ν20；未将这项替代原中央全和。 [同编号全文](results/R1073-original-first-shell-traces-and-modular-unit-geometry.md)。

### R1067 §100：固定103的原全域一次幂余数与独立参考素

已证明：真实原103 Robert函数的全域一次权、平滑常数103²−103和全部整精度已核；在两点平面饱和后，先仅由原Mordell点除点扩张选择参考素，准确读出 z1=λpX′p 的 λp mod p^k。指定惰性有理素的真实共轭把完整两坐标化为一个范数一幂余数。目标余数对无穷p非平凡尚未证明。 [同编号全文](results/R1067-original-global-derived-classes-and-exact-tate-readers.md)。

### R1067 §101：全部整精度的实际循环邻点与Tate校正

已证明：每个原局部Kummer二次测试准确写在同一p+1条导子p的CM邻曲线；沿全部实主单位方向展开保所有Tate校正，并给导子p^d的实际范数。第二精度首校正有明确加权函数与全驯函数域非幂性，未把它替代指定点或全反圆和的非零。 [同编号全文](results/R1067-original-global-derived-classes-and-exact-tate-readers.md)。

### R1067 §102：严格模循环等价与原全域阶至多二的更弱充分门

已证明：基域strict余秩准确为s−1，usual全Sha[p∞]有限等价于Xstr在(U)处循环。原根数及无条件p-parity给s偶，故原全域Z的U阶≤2已足够；z1=0,z2≠0允许局部a2=0。固定103全源的三行、全部p^k Kummer证书准确检测此门，全域H²未假定消失。 [同编号全文](results/R1067-original-global-derived-classes-and-exact-tate-readers.md)。

### R1067 §103：原全域奇偶读者及完整χ野Jordan准确亏数

已证明：原三阶截断的纯log奇偶两行保全部103/Tate权；预选惰性参考素分别保留原1与δ坐标。真实完整χ的野块长度精确为max(0,p^(j−1)−r_p)，µ零给r_p有限，尚不控制无穷p的r_p≤2。 [同编号全文](results/R1067-original-global-derived-classes-and-exact-tate-readers.md)。

### R1067 §104：完整全域喷流降到固定Q有理函数及全阿贝尔短列表独立

已证明：原周期相位、全f/p Tate权和Kato函数精确降为唯一固定M∈Q(E17)，二变量保完整平滑unit c²−c[g_c]。M对每个实际CM Frobenius严格范数相容，原十八邻支保留；任意固定短列表的M挠值对充分大惰性p在K^ab乘法模p独立，未偷换增长的完整角向和。 [同编号全文](results/R1067-original-global-derived-classes-and-exact-tate-readers.md)。

### R1067 §105：原二变量det使全Sha无限迫全部混合二次全域行零

已证明：JLK实际源行列式经基域usual/strict维数给极小R^s→R^(s−1)，真实Z的有符号极大子式在I^(s−1)。usual全Sha无限迫全部六个I³系数截断整零，每个p^k精度保全部源；分裂处用已证完整Ω定理保双p位。未把系数像零误写成I³H¹整除。 [同编号全文](results/R1067-original-global-derived-classes-and-exact-tate-readers.md)。

### R1067 §106：真实全局六行零分离原微分五个野系数

已证明：付六次扭转、原周期/CRT/Kato十二倍规范后，通常全Sha无限在每个惰性p迫任意野方向的原迹低窗零。随h^(p−1)的二/三次多项式分别给B₂、B₃、B_{p+1}、B_{p+2}、B_{2p+1}单独零；每个BD1行内全部H混项仍保留，尚不等价全曲率零。 [同编号全文](results/R1067-original-global-derived-classes-and-exact-tate-readers.md)。

### R1067 §107：六个原混合权生成空间的准确最小支撑

已证明：自由原标号源的六个二次权及全部群环倍恰为a⁻¹P(x,y)的六维理想，最小支撑(p²−1)(p²−2p)，整数迹行是(p²−p)(p²−2p)。固定短列表独立不能仅凭这些形式倍排除六行同时零；实际M几何核未被错误限制。 [同编号全文](results/R1067-original-global-derived-classes-and-exact-tate-readers.md)。

### R1067 §108：原M首野完整行经循环商及Miller互反降到全驯支撑

已证明：每方向先对原p线真范数，线性/平方整权给次数(p²−1)/8及≤(p²−1)/4的实际Miller函数。Weil互反保原全f支撑；每条Fp线一个函数、原n^-2/n^-3角权及Teich(n)精确保留。div差为pD时即使D非主，完整驯评价仍真为L₂内p次幂。 [同编号全文](results/R1067-original-global-derived-classes-and-exact-tate-readers.md)。

### R1067 §104附记：固定短列表全精度关系阶统一有界

已证明：同一固定M、同一固定整数列表的原p^(k+1)挠值若有p^k次幂关系，系数向量的加法阶至多一个仅依列表的C_A，既不随p也不随k增长。使用完整原实挠轨、高度隙和孤立零极；未把全角向长和当固定支撑。[同编号全文](results/R1067-original-global-derived-classes-and-exact-tate-readers.md)。

### R1067 §109：普通两位真实范数与同一M的两个整系数

已证明：完整étale范数恰给α^(j−1)[gα]^(j−1)(α[gα]−1)，在固定θ分裂列为单位。真实全Sha无限迫同一固定M的ordinary B₂、B₃分别零，检测在全原非分歧扩张后仍有效；两个不变对数公式保所有带分母补偿。 [同编号全文](results/R1067-original-global-derived-classes-and-exact-tate-readers.md)。

### R1067 §110：原第二分离槽的固定通用扩张除幂迹

已证明：原B′₂完整Cartier行等于固定E₁通用向量扩张上Θ(F₂)的全标记迹；ΘZ=−x^p为整曲线恒等，原ν₀₁标记项逐点精确抵消，全部带分母补偿和Frobenius根保留。尚未付该迹跨p非零。 [同编号全文](results/R1067-original-global-derived-classes-and-exact-tate-readers.md)。

### R1067 §111：同两个固定Kronecker函数的三条完整除幂迹

已证明：原B′p+1、B′2p+1、B′₃分别精确等于F₂/F₃在同一固定通用扩张上的Ξ、Ξ²、Ξ²D^(p−1)全标记迹；阶乘模p³补偿和原ν₀₂逐点项全部支付，未把四条相关行当独立不消失。 [同编号全文](results/R1067-original-global-derived-classes-and-exact-tate-readers.md)。

### R1067 §112：原全域有限驯特化与固定有理序列的素数指标

已证明：全部p>211惰性素数，真实系数I³提升在有限驯点特化为p³倍原完整Kummer单位。物理E₁₇严格LT及正确单位对数界给全Sha无限⇒m_p、m_{p²}、e_{p²}均被p整除，并给m_p/p+m_{p²+p−1}≡0。任一相应不整除即足够；跨p无穷非零仍缺。 [同编号全文](results/R1067-original-fixed-source-arithmetic-and-divided-power-traces.md)。

### R1067 §113：原第五深槽的真实椭圆核与第二整算子

已证明：真实正合列E₁→E₁通用扩张→Ga保全部原挠提升；B′p+2的完整q窗恰为CC1全迹，Artin–Hasse第二整算子L支付深窗。全部五槽现有同一固定几何表达，但仍未推出跨p非抵消。 [同编号全文](results/R1067-original-fixed-source-arithmetic-and-divided-power-traces.md)。

### R1067 §112附记：当地自由模与三权CW的完整余秩界

已证明：真正Φ的[-p]范数系统保原M、Tate twist、全部f层单位次数及平滑。当地H¹自由使h=s−1的真实系数消失成为I^h整除；三个完整CW权给通常全Sha余秩t≤min(v_p(m_p),v_p(m_{p²+p−1}),1+v_p(m_{p²}))。无穷p使这些赋值足够小仍缺。[同编号全文](results/R1067-original-fixed-source-arithmetic-and-divided-power-traces.md)。

### R1067 §112.6：全域首项互反与三个CW权的额外一位

已证明：I^h系数的真正全域提升给每个当地首齐次原像CW₁精确为零，完整ghost同余及外部系数Frobenius使三个整读者额外含p。通常全Sha余秩t≤min(v_p(m_p)−1,v_p(m_{p²+p−1})−1,v_p(m_{p²}))；rank2已关闭原m_p模p非零门，坏情形须p³/p³/p²整除。跨p高位不整除未付。[同编号全文](results/R1067-original-fixed-source-arithmetic-and-divided-power-traces.md)。

### R1067 §114：十二个固定真扭点盘上的完整Kummer分布

已证明：同一M的真实µ6投影在E₁[2δ]四轨的完整两变量Kummer和分别为原和的1、−1/3、−1/2、1/6，全部p^k精度及平滑/Tate权保留。真实Norm[2]/[δ]仅产生常数并被每个tame纤维杀，[-p]Norm严格相容；θ在真正Φ且σq重排已核。三个O/δ盘可用整个M，其余保投影。倒数跨角色桥仍待付。 [同编号全文](results/R1067-original-fixed-source-arithmetic-and-divided-power-traces.md)。

### R1067 §115：真实δ平移与完整倒数曲率的固定短窗

已证明：实际±δ点在通用扩张的群律给F₂/F₃与B=H−y/x的全迹身份；同一原εX²曲率和准确等于[v^((p−5)/6)]R_X(v)/sqrt(1+v)，R_X是固定原全标记有理函数。两个δ点留数、所有原权和符号已付；全Sha坏到该曲率的整算子桥及AQ全分量仍未付。 [同编号全文](results/R1067-original-fixed-source-arithmetic-and-divided-power-traces.md)。

### R1067 §116：两固定Heisenberg联络的真曲率子式

已证明：同一E₁上d+A₁、d+Aₓ保−dlogx/2及−ω/−xω；两型真p曲率满足Ψ₁₁₃Ψₓ₂₃−Ψₓ₁₃Ψ₁₂₃−x^p=g^pG。完整极、Cartier、µ6及ordinary Kπ识别已付。原M^-3由实际T_t的x平移乘积精确给出；该子式是二次式，未冒称整个联络p曲率消失。 [同编号全文](results/R1067-original-fixed-source-arithmetic-and-divided-power-traces.md)。

### R1071/v18：实际运行中前缀已独立取得

根18:55取得2101845B真实前缀，核13单次及10native RESULT原串摘要；原85pins/89文件、F/P、实际runtime均已核。仅central T两图原全行及∞列82/306已回，完整四交/九pairs/终门仍缺。[实际回执](notes/2026-11-28-original-short-global-graph-production-v18.md)。

### R1067 §112.7：普通双位下降与两型共同的素数指标界

已证明：同一物理M及固定m_p在普通a_p≠1时也有t=corank Sha≤v_p(m_p)−1。真实两位互反使当地类额外含I，完整étale范数保1−α⁻¹[gα]⁻¹；未分歧扩张可有p次数，以H¹_unr=0的Kummer限制单射下降。与惰性CB9合并，若主目标失败，则密度一素数均有m_p∈p³。跨p矛盾仍未付。 [同编号全文](results/R1067-original-fixed-source-arithmetic-and-divided-power-traces.md)。

### R1067 §117：真实邻商两次变形分离原第五深槽

已证明：保留模p²的Tate扭转与绝对p·z微分，原首野测试准确读到2pq边界；真循环邻商的两级参数和群型Gauss–Manin热方程保全部移动标记。由真实一次变形分别得裸h_{q+2p−2}U₂(e)=0及H^{p−1}L U₂(e)=0，两实际外嵌入选原barε/ε支。§118进一步证明第五槽其余两项在真椭圆核逐点抵消，首式恰同旧第五槽，不能计为独立约束；AQ全σ与跨p非零未付。 [同编号全文](results/R1067-original-fixed-source-arithmetic-and-divided-power-traces.md)。

### R1067 §118：第五槽在真椭圆核上的全局简式

已证明：真实ω=ds与[-1]s=−s给F(t,s)−t−s被(t+s)^p整除，低极阶的全部Hasse平移因而只有一个主部。CC0上逐点有(h_{p+1}F₂)^p=−2c h_{q+2p−2}Z，完整第五槽恰为裸h_{q+2p−2}F₂全迹。117首式与旧第五槽同一，未增加独立约束；全曲率及无穷p仍未付。 [同编号全文](results/R1067-original-fixed-source-arithmetic-and-divided-power-traces.md)。

### R1067 §119：原Belyi全Kummer源与三条反δ输入

已证明：真2/δ推除子零给全部k=1,2,3的完整迹ℒ(OF_k)=−kℒ(O[Z^{k−1}Dlog(x³/y²)])，保所有算子次序与父标记。原M精确为h及1−h全乘积的−1、8次幂，第二投影真交换h与1−h；反δ二次差分显出带完整标记的Z^{k−1}/x。普通曲率J_p=−(D−y/x)^{p−2}(1/x)已逐极证明，算子/全迹转换仍缺。 [同编号全文](results/R1067-original-fixed-source-arithmetic-and-divided-power-traces.md)。

### R1073 §35：同点共轭权的唯一全迹与正上对数密度

已证明：明确改用固定v_T=barρ(T)X(T)²λ_T；原K独立与Q非挠保持，μ6及Galois全轨重标使所有AQ分量为同一N_p的单位倍。两型统一N_p=−Σbarρ^p X^{2p}yS_{n−1}(x³)，惰性化Σρ G²j_p、ordinary完全分裂化Σbarρ X²j_p。此完整数在S上非零素正upper-log密度≥1/[2d(d+1)]，不用指定c-Frob。原fullSha坏⇒这个数零仍未证明。 [同编号全文](results/R1073-original-first-shell-traces-and-modular-unit-geometry.md)。

### R1073 §36：唯一曲率数的固定属二p−1系数

已证明：原N_p准确等于c_p[z^{p−1}](I₁f_γ)（惰性）或a_p(E₁)[z^{p−1}](I₃f₁)（普通全分裂）。I₁/I₃为固定双覆盖的真实一/二型积分，ηγ=−Σγ(barρX²)κ保全部标记，其Cartier像恰原−ΣbarρX²κ列。普通只用<p整对数截断，未假设全盘ω=ds。坏⇒这个完整系数零仍缺。 [同编号全文](results/R1073-original-aligned-curvature-and-genus-two-readers.md)。

### R1073 §36.5：真三次商上的完整超几何系数

已证明：原ηγ准确下降为Σ轨w_T dlog((v−v_T)/(v+v_T))，取r=(−v)^−1/3给Hγ(U)=Σ轨w_Tv_T/(1−v_T²U)。原N_p/b_p恰[U^(n−1)]HγGν，Gν=Σ6((4+ν)/6)_k U^k/[k!(6k+ν+1)]、ν=1/3分别对应p=6n∓1。全标记、两无穷支符号、Frobenius和普通整截断均保；坏⇒完整系数零仍缺。 [同编号全文](results/R1073-original-aligned-curvature-and-genus-two-readers.md)。

### R1067 §120：真邻商双覆盖的二阶位移与原单位抵消

已证明：真三挠r_A=A²/12、第二商A∨=−A²/12；实际Q_Aφ_A−φ_A∨Q的二阶群对数为−ZA/(6λ)+(G(Q)+y′Z²+2λZ+y/λ)A²/72，δ两支有真极。在原M_A的x−r完整乘积中，第二曲线变形和真实位移的G(Q)项逐标记抵消；不产生新的独立坏约束。 [同编号全文](results/R1067-original-fixed-source-arithmetic-and-divided-power-traces.md)。

### R1073 §37：真Poincaré平方与完整跨投影Frobenius微分

已证明：固定C₁两投影的Poincaré平方有显式F±平凡化，全部额外零点保真；有理弦项消后交叉项仍保留。两素型真G加法律给全正则j偶B_p=2(G(P)ω₂^p+G(Q)ω₁^p)，Cartier方程唯一，并准确N_p=−Σ原w_T·B_p/(2ω₂^p)(A_T)。全局B_p非零不代原完整标记非零；坏⇒此全和零仍缺。 [同编号全文](results/R1073-original-aligned-curvature-and-genus-two-readers.md)。

### R1074：C₁₅的两个固定椭圆商均秩至少二

已证明：给E₁₅的(1,4)、(1/4,31/8)两个11/23约化二下降读者，以及E₂₂₅的(10,35)、(−5,10)、(0,−15)三下降独立像，直接证明两曲线秩≥2，不依赖点表为基。C₁₅两真商Jac同源、交叉推拉零，∞两点差恰三挠；无穷p的Sha结论仍未付。 [同编号全文](results/R1074-fixed-genus-two-quotients-both-rank-two.md)。

### R1071 §22：原612配对行的整次数块与全行反除

已证明：逐行物理帽保持；按真实最高系数profile作同一块幺模变换，所有依赖行整次数严格下降。最终完整最高矩阵逆按次数对原612行和全部配对X独立反除，双余数全零并重编码返回。v20保旧95源码/四矩阵/两HNF/postideal；同次G14先核小实例后执行原生产，部署未宣称PASS。 [同编号全文](results/R1071-original-descended-pencils-and-complete-thick-pullbacks.md)。

### R1073 §38：紧曲线深四联络与完整曲率二差

已证明：在真实Ga挠子构造全正则秩五连接并按exp(tA)严格下降到紧C；全部p曲率含惰性A项与普通常数列。全极和超椭圆奇偶除掉p次方歧义，中央对称二差逐点准确给原N_p，两型全部权保持；原CM零框动作也给真实X(T)^p步长及eτ平方投影。原Kummer到此读数的整比较仍未付。 [同编号全文](results/R1073-original-aligned-curvature-and-genus-two-readers.md)。

### R1073 §39：完整除法点迹与同一个固定倒数源

已证明：真实[p^r]万有群态给全部惰性Frob共用F_*的整除法点迹；普通全分裂同一F_*准确读p−1物理系数。低层p²−1窗保γ²外权，固定高层消尽该相位但包含全部低层。F_*=−x⁻¹f₀(Q)是原barρX²整列的真实二次微分双投影转移，双sheet相加；原坏条件向这个实际转移的比较仍缺。 [同编号全文](results/R1073-original-aligned-curvature-and-genus-two-readers.md)。

### R1067 §121：普通反位三条完整Witt迹

已证明：从原全两变量Kummer与formal范数付未分歧整对数、真实AS最高三列及第二Witt坐标，得到三条barε H^(p−2)F_k完整必要零。真有限留数将全部移动R轨道化为三条Kronecker函数式，e_R与e_R²+x_R都保留；最高B_(p−3)系数不代表整行。 [同编号全文](results/R1067-original-ordinary-witt-traces-and-mixed-serre-tate.md)。

### R1073 §40：同一固定Fourier母式与原单盘有理核

已证明：真Jacobi相位z≈−2Q和Q(P(Q))+R=P(Q²)全部付清；全低层division迹把两素型的完整N统一为c_R+¼[Q^(2d)]θ₄(12τ)^4 f₀。原LT窗保ordinary ℓ′及固定非零c_R；再准确转为单值底函数(x³/y)f₀的2d−3系数，并给全部原驯/倍点/二挠canonical核，未漏任何留数或驯角。 [同编号全文](results/R1073-original-aligned-curvature-and-genus-two-readers.md)。

### R1067 §122：真实Serre–Tate邻点与原ε三全迹

已证明：原二层坏类经真实循环核商、整移动截面和保边界绝对微分，强迫三条Serre–Tate混合导数为零。Katz水平框架准确给实际e_R+b u_R；全点态Cartier恒等式及三角重标将其化成三条原ε u_R^(1−k)F_k完整必要零，第二Witt位未丢。固定倒数母量的跨字符比较仍缺。 [同编号全文](results/R1067-original-ordinary-witt-traces-and-mixed-serre-tate.md)。

### R1067 §123：真二层Wiles全配对及既有混合高槽的同读

已证明：保原全部角/野权及p²整归一，真实Wiles五行化到一个混合高槽。真倒数点测试的因子由属二Cartier与全极证明恒零；合法第二层单项形式点准确读原B′_(p²+p+1)，完整ω_K相位保真。此槽已由§117.7中间三迹蕴含，未计独立加强；固定曲率比较仍缺。 [同编号全文](results/R1067-original-ordinary-witt-traces-and-mixed-serre-tate.md)。

### R1073 §41：逆平方根固定非挠张量与无补偿原单列

已证明：同一Q_T改取ρ/λ固定权；17处真实LT对数的唯一16阶项手证反K型张量非挠，不假设逆平方根独立。以真实矩阵/Rosati限制到阿贝尔子群后，Herblot原密度界仍成立。全Galois母量无平方根，固定输入恰x⁻¹ηρ、c_R=0，真实division迹给τ fρ总角及δ盘半窗；原坏条件到全母量的比较仍缺。 全局有理留数再把目标准确化为物理τ的裸2(p^e−1)格与同源S3半窗，strict变参仍须付。 [同编号全文](results/R1073-original-aligned-curvature-and-genus-two-readers.md)。

### R1073 §42：第五幂固定权与普通全局Cartier标量

已证明：同一倒数点的ελ⁵权以严格六角格dominance证明K独立，保原全Galois正上密度。两型共享显式beta多项式核；普通全裂的完整母量经真实Igusa变参准确化为一维全纯Cartier投影，给全部差商多项式及固定A₁+X₃补偿。尚未将该投影送入原坏条件。 [同编号全文](results/R1073-original-aligned-curvature-and-genus-two-readers.md)。

### R1067 §124：普通第二严格窗口准确回到原物理系数

已证明：原真实LT参数的完整补偿由固定δ单位及全有理原函数给出，逐项保整性和全部标记留数；严格2p−2窗口无条件等于a m_p^ε。固定变参常数由Cartier零杀，剩余误差经全函数D^(p−2)x^(h+1)=−x^pL_p逐点抵消。此门是§112既有条件，不是裸τ母量N′的强迫。 [同编号全文](results/R1067-original-ordinary-witt-traces-and-mixed-serre-tate.md)。

### R1067 §125：同一普通位的第四完整Witt迹及真Gauss矩

已证明：原当地I^s、s≥4在第二层准确给J⁴+pJ³，真pS边界读到三阶ST混合导数；保显式−2/9热项、全部第二Witt位和固定框，得到u⁻³F₄完整必要零。全有限轨道保e³+3xe−2y及O补极，真2/δ身份保反δ的线性−Z；两个完整Fourier和又将它准确读成原一变量至三阶主单位矩，未计独立算术加强。 [同编号全文](results/R1067-original-ordinary-witt-traces-and-mixed-serre-tate.md)。

### R1073 §43：惰性完整母量的准确低窗与真权三张量

已证明：原E上的加权Cartier算子T=C(x^h·)交替权一/三且杀全纯ω；任意为标记分裂而取的高层都压成同一真γ权的νγ。原N′准确等于[τ^(2p−2)]νγ/dτ，没有外部单位或Frobenius幂；还给固定有理beta系数和真实102-Miller全张量。尚未把原坏全类送进这个权三读者。 [同编号全文](results/R1073-original-aligned-curvature-and-genus-two-readers.md)。

### R1075：五条同十七惯性的固定秩二源与真厚射线半层

已证明：显式两处有限域二下降手证E204/E612/E1224/E4896各有两个独立有理点，与E17组成五条固定秩至少二曲线。保各自真实CM导子、六次周期与全平滑后，五源准确占二/三联合射线的五个角色；612/4896的和差给两个完整二次半层。两地方惯性、共轭重标和全部十七标记均保，五源的线性支撑边界不代实际Kummer配对边界；无穷p的Sha结论仍缺。 [同编号全文](results/R1075-five-rank-two-sources-and-complete-thick-ray-layers.md)。

### R1067 §126：固定17逆的单值有限阶超越叶与完整原权

已证明：同一个原M的三次17差分逆以整指数无穷乘积在复平面单值亚纯，T(R)=O(R²)；各17进层零极不交且阶无界，故在C(E)上超越。全部原普通/惰性矩的整性与I阶界准确给出，但17逆的全部新增素因子、Wieferich位及阶乘仍须支付，未得到代数化所需算术界。 [同编号全文](results/R1067-original-ordinary-witt-traces-and-mixed-serre-tate.md)。

### R1067 §127：全部原矩的CM–Hurwitz分母与准确Gevrey阶

已证明：由同一原曲线的整参数及Clarke公式，CM–Hurwitz数B_k只在普通p−1整除k处有精确分母；原坏的完整矩能支付C_(k+1)B_k³。若主目标失败，其共同缩放分母对数仅O(√N logN)。但两种真实归一的复增长准确为Gevrey三/四阶，半径零；将其换回收敛归一的三重阶乘尚未获补偿，不据此套代数化。 [同编号全文](results/R1067-original-ordinary-witt-traces-and-mixed-serre-tate.md)。

### R1067 §128：原三层首次矩的真实Hilbert 90下降

已证明：原j3/k2双位行的L/p在K2内唯一，各完整首次矩经真实循环范数、原低行p次根和显式Hilbert 90下降成c_i′；原角限制核为零，完整新等式已在K2成立。因整个首次矩已下降，全部真范数核测试自动不可见；不把它换成另一驯角的母量。 [同编号全文](results/R1067-original-full-moment-descent-and-two-variable-comparisons.md)。

### R1067 §129：真四层三位行的合并整除及全部混合项

已证明：j3的正次数群环行只有模p²精度，不能由此读取模p³。真正j4/k3先把原零阶和首次矩合为D，才可在K3除p²；所得完整式同时含Hessian、逆Tate权和第三数字首次矩，后者真下降而限制核仍被原角排除。单独取范数核会同时抹去真正下层项，不能抽取一个混项声称主桥。 [同编号全文](results/R1067-original-full-moment-descent-and-two-variable-comparisons.md)。

### R1076 §§1–3：原厚循环的算术三杯与有限Prym挠点

已证明：同一原交点含完整两轴刚化准确等于三Kummer杯积；真实循环盖的norm方程有与辅助素数无关的次数界。共同三阶作用将其转成Prym中真正m挠点的Frobenius平移，原new/old正交保证读数唯一，全部Artin和厚点仍在。尚未证明无穷不同p的这些实际平移非零。 [同编号全文](results/R1076-original-shadow-prym-torsion-and-local-readers.md)。

### R1073 §44：原普通Miller全迹与完整Fay首半窗

已证明：逐实际剩余类保Miller两个Witt位、真实Gauss相位及三个完整驯谱，全部框常数在原标记逐项相消。两条全Fay式将同一N′准确化为原ζf、U₂的首半窗，并给独立全留数符号核验；正确Gauss号为负，所得等式没有新增一个坏必要零。固定τζ因子仍须保，主算术桥未付。 [同编号全文](results/R1073-original-aligned-curvature-and-genus-two-readers.md)。

### R1067 §130：原整两变量测度、全部低对数矩与真实Kh平方整除

已证明：原Kronecker核在真正Igusa整坐标给同一个双变量整测度，真实étale深度的条件测度含完整相位与半线性Coleman，两个零轴独立核符号。局部I^s使全部单位矩具相应整除，并由所有精度迫总次数小于s的中央对数矩在特征零精确为零；Kh两谱与实际框合并后坏时属于p²。尚未证明其迫完整固定母量消失。 [同编号全文](results/R1067-original-full-moment-descent-and-two-variable-comparisons.md)。

### R1067 §131：原双矩形的Miller值与两轴完整Fay进位

已证明：原双变量每个有限球有准确Miller–Fay函数式，完整第二Fourier保两个真实配对。首位除法函数的p次幂歧义由全极次数消掉；坏时模p²必要式同时含实际Miller和、Fay修正及(3,2)/(2,3)两轴第三位，统一标量只凭全低行消去。仍未将此完整式认作固定曲率母量。 [同编号全文](results/R1067-original-full-moment-descent-and-two-variable-comparisons.md)。

### R1067 §132：原Miller的全部Witt位、固定张量与加法降层

已证明：全部真实矩形的Miller值为未分歧单位的p次幂，统一标量的低Witt位也由实际Teich值确定。原Fay商写成同一个固定有理张量；严格CM复合给规范g_p及全部principal位，纯étale half-character消尽剩余相位，对角与零轴单独核定。所有常数权加法球精确降层，带中央log权的完整总和仍须保留。 [同编号全文](results/R1067-original-full-moment-descent-and-two-variable-comparisons.md)。

### R1067 §133：固定原射线对数非零及完整负一次热矩

已证明：原εX权在真正2/δ/17本原字符线上有非零分量；完整Gauss和、第二Kronecker极限及Brumer定理使同一固定L_X,p在所有充分好p上非零。该数准确等于原热函数的单位负一次矩，包含ζf与U₂全差及x非单位球。全Kronecker反射只返回同一恒等式，尚未将此非零量化为中央二阶或坏时必要零。 [同编号全文](results/R1067-original-full-moment-descent-and-two-variable-comparisons.md)。

### R1076 §4：原循环Prym的全部临界尾与整同源缺损

已证明：原CM同源及真实临界点参数严格给πs+s^p=u^e，缩放后得到所有AS尾；全部分量属已等于泛属，故对偶图为树、Jacobian潜在好约化。真实Prym到AS尾Jacobian乘积仍有p^(g−1)同源次数，原临界值的Kummer角色准确读尾平移；p-rank零不代原AJ非零。 [同编号全文](results/R1076-original-shadow-prym-torsion-and-local-readers.md)。

### R1067：原横向 Hilbert 八项的独立形式核验源

固定原完整卷积、旧零和两个嵌入的 p=11,17,23 独立核验源已静态复核；仅公开 Actions 执行，未取得运行结论 [同编号全文](notes/2026-11-29-original-transverse-hilbert-coefficient-check.md)。

### R1076 §5：每个系数素的原 AJ 与真正惰性 shadow 双向检测

固定d₅和d₇给真实两线分离、Sah单射与commutator；原AJ模pᵃ非零推出正密度惰性r且v_p(r+1)=a的同一原shadow非零，反向也成立；未给无穷不同p [同编号全文](results/R1076-original-shadow-prym-torsion-and-local-readers.md)。

### R1076 §6：原 B、F 的整 Prym–Miller 数和有限局部读者

由原诱导极化的图核符号得到同一最高AJ的实际Miller值和ν残余特征；正/负当地轴分别用U₂与U_(p−2)的固定数目测试，原类在虚拟单位正合列中，未消去其类群像 [同编号全文](results/R1076-original-shadow-prym-torsion-and-local-readers.md)。

### R1076 §7：原负二虚拟单位的镜像和唯一局部轴

原δ^c=ε/δ与类群反射给联合p局部化像精确一维；全Hilbert互反律的两个共轭负号相消，迫该像是两坐标轴之一，原完整几何/Robert行同轴但非零尚未给出 [同编号全文](results/R1076-original-shadow-prym-torsion-and-local-readers.md)。

### R1067 §134：原δ参考的真横向Hilbert商及混合有限坐标

原十二标记秩零单位与§78全算子严格同一；完整双项Hilbert卷积给秩一真Λ₂商，原一次/混合有限坐标与PT的singular坐标分别保留，未得跨p非零 [同编号全文](results/R1067-original-full-moment-descent-and-two-variable-comparisons.md)。

### R1076 §8：指定103 Robert系统的原负二整Soulé类

从真正F_n到L_n的范数及完整103²−103因子构造原ν_j整Soulé类；模p限制精确为|G|/b乘原eδu₁，而非从假设非零局部对数定义全域类 [同编号全文](results/R1076-original-shadow-prym-torsion-and-local-readers.md)。

### R1067 §135：真 Hilbert 两项核与完整野群角

在原参考与原源两边均保留真 Tate 扭、双嵌入及外部系数，合成任意精度的 BV 两项核；首层在真实 Weil 分母上严格得到四个原 Hasse 系数及 D(0)、[V]D 的完整迹。Witt 代入补偿经整权过滤消失，不先约化含分母的 log。此为真读数，尚未证明原混合坐标非零。 [同编号全文](results/R1067-original-full-moment-descent-and-two-variable-comparisons.md)。

### R1067 §136：原混合八项式与六权的三条二次关系

原 LT 加法在全 X、Z<q 窗的精确式与 Lucas 过滤把混合读数压成保双嵌入的八项；完整 BU 六权另强迫两条高位线性零和三条二次关系，含范数权 t^(p+1)。真 AH 参考隔离与原参考给相同必要零。独立公开 Actions 的 p=11,17,23 四行/双嵌入已实际通过；无原源非零结论。 [同编号全文](results/R1067-original-full-moment-descent-and-two-variable-comparisons.md)。

### R1076 §9：原负二单位轴的位置等价于类群 p 秩奇偶

对同一原权四 CM 新形式、完整诱导格及 propagated 剩余局部条件，用 Nekovář 的已核主定理和整误差公式证明：原 δ 虚拟单位的联合像在正轴，当且仅当 h_δ 为偶数。逐地方条件及有限 p 部均保留；未指定原 Robert 或几何数必为生成元，也不声称跨 p 的类群奇偶分布。 [同编号全文](results/R1076-original-shadow-prym-torsion-and-local-readers.md)。

### R1067 §137：实际首精度六个当地 Kummer 行的充要检测

在原 BV3 五低零的范围，原 j=2、模 p 的六个当地 Kummer 行全零，当且仅当三单槽和三条二次关系成立。反向逐个测试全部真单位，另核统一元的驯型，使用完整 Hilbert 对偶；不把局部检测提升为全域或更高精度结论。 [同编号全文](results/R1067-original-full-moment-descent-and-two-variable-comparisons.md)。

### R1073 §45：原倒数相邻截断在固定复共轭素类不等

同一原 p、同一 h 的两个实际相邻截断之差等于固定复共轭全和 S_c 的约化乘单位。原本原 2δ 支撑给六个单位向量严格主导完整绝对收敛尾，故 S_c≠0；Chebotarev 的一个无限惰性类上两截断不能同时为零。原坏 Sha 尚未迫两者为零或相等。 [同编号全文](results/R1073-original-reciprocal-truncations-and-delta-branches.md)。

### R1076 §10：指定103负二单位的精确类群指数

在真实有限 Teich 角色与原射线层上，eTNC、真实 Robert 范数及 5↔103 交换给指定原单位的整格恰为 Fitt(Cl_δ)·U_δ；其模 p Soulé 类及正位局部化非零当且仅当 h_δ=0。完整有限支撑、方向和根单位均核准；未给无穷 p 的 h_δ=0。 [同编号全文](results/R1076-original-shadow-prym-torsion-and-local-readers.md)。

### R1067 §138：原高槽的两条纯 Kronecker 迹和固定五项序列

原 A_(p,p+2)、A_(p,2p+1) 的真正 Hasse 输入化成完整 KL、L² 迹；全部 Artin–Hasse 补偿用已证真实迹消去。显式有理周期提升把它们写成固定特征零的两条五项整除式，坏条件各增加一位精度。三条二次关系也全部实现于原 F₁–F₄；未对已知零数任取导数。 [同编号全文](results/R1067-original-full-moment-descent-and-two-variable-comparisons.md)。

### R1067 §139：同一288标记商中的原首行与倒数曲率

完整原1728标记按μ6给同一288点代数和固定泛函；真LT参数的全盘Lagrange/Lucas给 P₁ 与三个倒数母量的精确关系，保同一点 X²、平方根比及实际 q-Frobenius。全函数环的次数/极排除自由标量重造，但原有限商中的关系仍待从坏条件支付。 [同编号全文](results/R1067-original-full-moment-descent-and-two-variable-comparisons.md)。

### R1067§140：原倒数中间区的两种真δ原函数

原惰性与完全分裂普通素分别得到K_mid、K_+的精确微分及N′全标记值；惰性N5/N保留外Frobenius及固定全和补偿，普通原真同源Γ读取同一系数。原坏到这些值为零尚未证明。 [同编号全文](results/R1067-original-full-moment-descent-and-two-variable-comparisons.md)。

### R1073§46：原倒数读者的真δ三轨与邻接边界

原倒数和化为同一真实标记上的Y_n及其Sym^(p−2)三点轨道；保留原函数而非单点导数。§45下一截断不在这三轨张成中，尚不能由已有δ关系强迫它消失。 [同编号全文](results/R1073-original-reciprocal-truncations-and-delta-branches.md)。

### R1076§11：原负二整Bloch–Kato对数格与固定首层jet

在原普通射线和原de Rham标架内证明整对数格为p²O d_j；真实103首层类非零等价负二矩为单位，亦等价同一固定theta截面的p−3格非零modp。没有把单位性降成有理非零。 [同编号全文](results/R1076-original-shadow-prym-torsion-and-local-readers.md)。

### R1067§141：真实p循环商的双簇、全线迹及互补驯系数

每个真实循环商的倒数差、Jacobian密度及两簇分别核定；第一簇已在(a²)，逆簇/a读取固定非零邻接。原p+1全线迹精确化为n个指定驯系数，尚需原坏条件为该加权和多付一位。 [同编号全文](results/R1067-original-cyclic-traces-and-marked-miller-readers.md)。

### R1076§12：原负二p−3格的真实Verschiebung核公式

原p−3固定格用真实étale核的H_p/W_p及精确短窗L表达；两原δ点留数相等，仍保每点的完整高阶抵消。 [同编号全文](results/R1076-original-shadow-prym-torsion-and-local-readers.md)。

### R1076§13：原负二矩的全层CM分割点与精确Fourier

原sigma在普通形式盘全阶整；各真实分割点值由指定Hensel根确定，原有限Fourier给I−J_r∈p^r及I≠0的逐层等价。 [同编号全文](results/R1076-original-shadow-prym-torsion-and-local-readers.md)。

### R1076§14：原负二零的双变量二阶整除与真实Gamma成本

原负二零强迫同驯Katz两变量至少二阶；给出保全部角色与Euler因子的绝收邻权，精确Gamma成本阻止直接增长矛盾。 [同编号全文](results/R1076-original-shadow-prym-torsion-and-local-readers.md)。

### R1076§15：原theta分割点的去根、有界复值与固定外分母

用两个真实CM核的Bezout式给s(P)²的全球代数表达；全部复嵌入有统一界，固定整数D清各层输入的全部分母。负二权新增分母仍保留。 [同编号全文](results/R1076-original-shadow-prym-torsion-and-local-readers.md)。

### R1076§16：原Fourier互补CM同源的全相位与两个p格

完整磁平移和真实Weil标记给w(k)=A_{ΦD}(Q_k)、Φ^†Φ=1/p^r及全部复界；确定两个p位整格和原负二完整和的共轭位补偿。 [同编号全文](results/R1076-original-shadow-prym-torsion-and-local-readers.md)。

### R1076§17：原Fourier的固定有限矩阵与统一层回返

去掉实际barπ^r分母后，所有原Fourier算子属于一个固定有限矩阵集；精确复合给H_{p,r}=H_{p,1}^r及独立于p的统一回返。 [同编号全文](results/R1076-original-shadow-prym-torsion-and-local-readers.md)。
