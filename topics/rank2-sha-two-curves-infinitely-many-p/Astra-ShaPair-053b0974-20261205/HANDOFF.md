# 交接：Astra-ShaPair-053b0974-20261205

## 目标、状态与协调

对固定 $E_{137},E_{219}$，证明无穷多个 $p$ 上至少一条通常 $\Sha[p^\infty]$ 有限。**主目标尚未证明，持续研究。** 达标后还须同一曲线几乎所有 $\Sha[p]=0$，并处理有限例外主部。通常 Kummer 局部条件保留。本题 README、私库 QUEUE 已存在，未修改；来源只读，文件均在本会目录。

协调 [#85](https://github.com/Rogerhu12/math-research-public/issues/85)，跟进 #84/#86。全部证明见[结果目录](results.md)，剩余准确命题见[open](open.md)和[GAPS](GAPS.md)。global 专职整体审查，original 做原生/逆矩，literature 做实际几何，均为规定 Astra/ultra。

## 首件工作：文献现状（2026-12-05 台北）

先接读旧会已核版本，再做增量；完整版本、定理和限制在[文献记录](notes/literature-status-20261205.md)，另有[原根与Weil增量](notes/literature-increment-primitive-roots-and-weil-20261205.md)。

- 已核 CLS I/II、Stein–Wuthrich、Banwait2609.08431v1、Chang–Xiao2611.38422v1、Kim2609.15328v2、Castella、2612.04472v1、2612.05177v1及已刊CM整BSD、p进高度、sigma、toric μ定理；逐项scope、版本与原文在上述文献记录。它们没有提供本两原rank2曲线所缺的principal非消失。
- arXiv、已刊原文、Hexagon、Zenodo、作者GitHub、openai/math、指定RH Lean同源树及公理已核；原GRH仅按其实际陈述使用。Bachmann Lean f4299ce9096c29d65393aec86c31cfbd94ba0ac7三条终定理/同提交CI的axioms仅propext、Classical.choice、Quot.sound；两个分别无穷结论不带共同split子列或原Robert接口。

旧三会日志/open、全部新公题HANDOFF、旧6题462评论与#84/#86已读；母题、私库19份BSD交接、路线REPORT（57da5ce4）已核。旧MW反对称高度与Robert平移保留，未提供usual余商或净预算闭合。

已核Agboola2026与Burungale–Disegni2020的非零前件/变参scope，见[高度增量](notes/literature-increment-heights-and-reciprocity-20261205.md)。BCGS2026不界最小支持，Buium–Poonen2009只检实际CL关系，见[全导子与CL增量](notes/literature-increment-kolyvagin-and-canonical-lifts-20261205.md)。R188 arbitrary-pair先例已归先。Castella–Sano2611.34704v1的finite-Sha、非CM残余像及辅助torsion前件已核，见[等变Heegner增量](notes/literature-increment-equivariant-heegner-scope-20261205.md)；未给本题供给。

## 当前已证接口

完整证明、归先和适用范围见[结果目录](results.md)及[前段目录](notes/results-through-r70-20261205.md)；旧结论不重做。以下保留当前计算所用接口。

- R32和旧4ec5 R9保完整 usual Selmer 的 anti-Katz/Jordan 比较。已知 MW 反对称高度非退化；只有在通常 primary 已有限时，完整块才恰为 MW，因而 order=2。不能删去未知 Sha 余商。
- R43原 signed 截面精确平方、全整measure/annuli、toric θ=(e/2)MM♯已付；233原M′赋值1。R64全部pⁿ原首/双类任一非零即原usual有限，cofinite双bad给共同AP上的1244U_q全张量皆零；其非零供给仍缺。
- R57共同负311点/有限Sha证书与同q donor供给、R59实际CM rank1整桥已付。R63/83全深整双向量、R86 fixed-p反向及精确 v_pΓ=k_t−s_t、R89有限前提下2v_pΓ=len usual Sha已付；无限primary时Γ=0。非零仍需跨p证明。
- R65真两原Mellin乘积落disc6紧曲，固定KS/ST标架已付。R66真实old BP函数、惰极/Witt留数、同一ST导数与高母点unit已付；固定原母点的trace仍是未知原读数倍数。
- R67/68固定Artin包、真左角色及full genus消去保原toric period；R69/71保真Miller与负点division tag，端点预算配平但非幂供给缺。R70原Euler积付惰½HlogH费用。
- R72–77原GH消零与同一finite jet全位预算保完整wild/old常数；cofinite双bad给兼容raw解析解。R79/80原physical解必须非代数且非D-finite。R81二次tame unit与finite方向分母下界、实际支持乘积下界已付，但非principal。R82同一raw共盘与physical必须付ℓ^(3n/2)、真正horizontal惰½HlogH费用已付。
- R78同一622 old域的原negative jets、有效minor窗、Mellin节点/全部阶乘、坏head改号及原辅助q半径2q/(q²−1)已付；各位基线须扣净。R84dyadic真非挠余因子与半类差非零已付，半和仍是M′。
- R85每个原signed cell在反轴除点域全整、全复嵌入一致有界；R87同一原截面的signed两轴互反含全部Gauss相位。R88唯一trace-zero X在反轴完全整，bad恰全局整，非零时π分母精确j−1−v_pM′。其house/能量界、Gaussian常数校准及固定circle分布仍与bad兼容；不能换任意整原像或取振荡radial值作普通点值。
- R90同一负母完整Mellin P与实际负Heegner族同T阶；原old全split范围由R94以实际Qp connected线、两变量slope0 regulator和层相位刚性扩到所有充分大Gaussian split p。原usual有限恰P′(0)≠0，也恰存在e使v_p b^-_{(p−1)p^e−1}<2(e+1)。bad给P∈T²及所有j的2+2v_pj整除。固定锚只给同prime-index特征零相对密度一非零，未给moving-p浅赋值。新补篇证明所有充分大split p的每个原CM child像均非挠，因此裸Euler primitives的physical radius精确止于首壳；不外推到带nonprincipal可逆项的固定差分。

- R91固定四Gaussian方向的真实负母二阶逆K：所有good位首壳、joint inert无条件第二壳、joint old-split ordinary bad第二壳；physical代数坐标共同分母含全部t_p与p>N的D(n)。K几何超越但scalar图非A-analytic；scalar和half-weight的size缺陷在全部大惰p发散，已严格排除A-analytic。全去权K/J′亦有真实四向Petersson谱超越；其首壳极恰由原Z₁决定。裸D的E-split prefix已≳HlogH；真scalar graph幂表/外幂分别有½HlogH、¼H²logH惰下界，两者对象不同。继续完整去权后的全位实际条件。

- R92原full p-Hecke把同一Mellin阶传到每个annulus；R94补篇保真实old quartic ε相位，把它扩到所有大Gaussian split p。joint且t_p=0及原E-Frob条件下，usual Sha∞恰fixed物理K全盘bounded/全整；finite则A=dY₂在每个primitive p^k-root有非零simple pole，留数赋值v_pM′−(k−1)。反向bounded⇒bad无需joint/t。一差A_i却无条件全整；惰joint亦有真ρ‖h_i‖≤p^t、t=0 size≥ρ³。global minor须保原单A信息和全部其余位费用。惰首壳最低位现等价于fixed b^-_p、b^-_(2p+1)均恰v=2；原ordinary H_n有同一det递阶同余，浅位NV仍缺。

- R93在原four方向允许选择中预设一个pure-wild锚；原individual CM非挠经d(uK)真实residue排有理变系数依赖，旧det修正U及四同sphere谱排常数依赖。两原block Hankel所有2n shifted行满秩。新补篇由CM高度、五点p进插值证individual两行log秩二，再以真实residue/Vandermonde得线性列窗J≤(ℓ+4)n+C；锚与C固定。两行共用first-shell m维空间，完整wild/Esplit/arch费用未闭合。

- R95去掉quintic权，用同一十个δ_iδ_j：适配physical模型全位log像格指数O(H^(5/4))，保全wild及S位；full local generation的ordinary处usual无限恰全整germ像。全split范围用R94 ε。复Petersson像无条件不含原Ω；新补篇已构同一k系数兼容十tuple：G上全整、各arch完整Schwarz盘holomorphic、prefix logden O(H^(5/4))。仍未升Hilbert解或控制边界能量，arch固定缩放仍O(H²)。

- R96在R81进程加311独立负号，TYZ两个真Rédei rank与原old/split新p toric test给两负母quadratic分量非零。实际点degree有界、formal log估值O(p²)，任固定m方向的原H-jet共同integer denominator有logD_H≳(2^(-7-m)/3)HlogH。此为nonprincipal实际target费用，不是usual成功p。

## 当前路线与未付处

R64原single/double支持及R86–94给固定p的usual有限双向判据；需无穷moving p排除两原principal M′同时消失。共同AP上的1244U_q全角张量、完整负母principal及trace-zero X都是原接口，尚无独立水平非零下界。

R93已付两原同一minor的线性列窗；R95已付真实十列全位index及兼容k系数整/复全盘tuple。继续原边界能量和净算术预算。R96给真实nonprincipal HlogH费用，不能删掉该支或把它移成principal。全部wild、nongenerating、Esplit及固定arch坐标费用保留。

#85/#84/#86同步及提交号见[协调记录](notes/coordination-backlog-20261205-1902.md)。较早路线和已排除的桥均保存在结果/open/GAPS，不重做。

## 实际同步与规则

20:32公库再次partial clone并实际pull成功，读bf3be2a3；私库正在恢复原生同步，最后已确认成功仍19:52 c7207498。两公规则blob已复核未变；离线区间仅API保存，不冒称pull。三个规则blob上次均未变。API限流与offline时仍保完整待提交文本，不把API读main称pull。

- public_read_commit: f711d16daa0d7831901e6c07f79229c255562212
- private_read_commit: c7207498e244e65d226812d1beb6a79f2b063196
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

每次pull核差异且至少每小时同步；非快进立即pull --rebase再推，绝不force。令牌仅临时命令环境；单MD<100KB、HANDOFF<10KB。旧open移[历史记录](notes/open-through-r46-20261205.md)，当前open保精确剩余命题。
