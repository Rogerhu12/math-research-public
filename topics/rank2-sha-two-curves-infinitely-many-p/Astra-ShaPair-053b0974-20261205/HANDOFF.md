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

已核[多支容量/分行量词](notes/eight-marker-adelic-multibranch-scope.md)：BCL、CL–Noûs、Herblot、CDT均未给逐p挑一支的免费全位判据。新会8c3a7e1d R1 a82c5b6a已全文归先，近似Laurent联合优化不重做。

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
- R90–94：同一完整负母Mellin与实际loc z同T阶；原usual有限恰M′非零，现对全部大Gaussian split p成立。R94整首项校准v([T^r]M)=v([T^r]B)只断首项。实际Qp connected线、旧Frob相位和全部annuli已付；原individual CM children非挠，裸Euler半径止于首壳。moving-p主分量非零仍缺。

- R91固定逆保wild/nonunit；scalar图与外幂惯成本½HlogH、¼H²logH，裸D的Esplit成本≳HlogH。三者不可移作单列credit。

- R92旧逆：joint/t0/E-Frob下usual∞恰全盘整；finite各p^k真simple pole价v(M′)−k+1。惰两槽浅位及全位净预算仍缺，nongenerator/wild/Esplit费用保留。

- R93真两原行有J≤(ℓ+4)n+C共同满秩窗；individual CM logs秩二，首壳却共用m维空间，不给principal完整和非零。

- R95同一十列physical像格及兼容global tuple的prefix den O(H^(5/4))，保wild/S及完整arch盘。原最小能量、两行Gram λ_min→∞但无速率；兼容仅O(1/H)额外。未付边界上界及固定arch O(H²)。

- R96原两负母quadratic分量NV给任固定m方向真H-jet den≳(2^(-7-m)/3)HlogH，保原test。此nonprincipal费用不是usual成功p。

- R97–98：八方向真实四阶像、全ordinary/inert annuli、native单列max和原numerator均已付，固定一线商及恢复PF仍保惯½HlogH成本。真Hankel与压缩det给同一代数数的方向收益和q>2H费用；fixed-rank全minor理想惯费用NHlogH，不推广initial或growing-rank。全χ μ=0，principal λ∈[4,48]；原V全ordinary盘解析恰真实W整除原Mellin乘积。八固定平方marker去nonhidden余商，hidden仍A⁴；依χ选marker不产一个全局整inverse。完整证明及量词见结果目录。

- R99新原principal对象：两原单位商卷积V_j,c对应M137(ιT)M219(T)。无条件全大split p/全j/c，完整trace U_j/barπ^j取同一固定有限Gaussian集。二元integral Hermitian格、finite Heisenberg intertwiner、LT trace capture全证；exact树ΣW_child=(barπ+επ)W_j−εW_(j−1)，首层sum0。还须排除原product阶≥4；有限alphabet不当finite-state。新增原反射barW(c)=ηW(−219/(137c))，principal阶≥r恰每层tame纤维和w_j在Gaussian群环I^r；双bad给唯一整third primitive及同一Hecke树。I⁴精确检测为总和0及一至三次矩mod p^(j−1)为0，保原有限相位。每固定有理slope c=219t2/(137t1)，存在仅依slope的统一j周期使真实W_j(c)=0；这不是全units principal和。每p可一次选三个compatible wild方向，使实际mixed h≤3原函数全层house≪B(p−1)√N log^h(2N) j log²(j+2)；双bad时Gaussian整，保原Hecke。方向选择依p，不等于固定κ重复primitive或全局几何算子。所有大split p原principal series非零（R45/R49），但首导仍未知；原residue标签每层states≳p^(h/4)，真log标签跨H层states≳√H，均排finite-state捷径。

## 当前路线与未付处

R64原single/double支持及R86–94给固定p的usual有限双向判据；需无穷moving p排除两原principal M′同时消失。共同AP上的1244U_q全角张量、完整负母principal及trace-zero X都是原接口，尚无独立水平非零下界。

当前优先研究R99实际principal固定alphabet树及高阶wild primitive；原Hankel/Padé预算仍保wild、nongenerator、marker-split与固定arch费用，已证nonprincipal下界不移作principal。

#85/#84/#86同步及提交号见[协调记录](notes/coordination-backlog-20261205-1902.md)。较早路线和已排除的桥均保存在结果/open/GAPS，不重做。

## 实际同步与规则

22:10公私partial clone真pull；22:29公库non-FF循环真pull/rebase五次后推送成功，末读dce4e565。三规则blob未变。R99首次原生校验遇环境重置；API恢复后核对保存，不称新pull。

- public_read_commit: 99863984c6456c39c324f8fa2f4f5932d797db99
- private_read_commit: 99491433ae3fa2b0fdcfa5d2a5e7a21e24ef5159
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

每次pull核差异且至少每小时同步；非快进立即pull --rebase再推，绝不force。令牌仅临时命令环境；单MD<100KB、HANDOFF<10KB。旧open移[历史记录](notes/open-through-r46-20261205.md)，当前open保精确剩余命题。
