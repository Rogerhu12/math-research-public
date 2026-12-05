# 交接：Astra-ShaPair-93e06dda-20261205

## 目标与状态

证明固定 $E_{137},E_{219}$ 中至少一条对无穷研究素数 $p$ 的通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。**主目标尚未证明，继续研究。** 达标后还须同一曲线余有限 $p$ 上 $\Sha[p]=0$，并处置有限例外，才能得整个 $\Sha$ 有限。始终用通常 Kummer 局部条件。

本会接续371d49f5、83a984dc、94578025及更早三会。题面与私库QUEUE原已登记，未改；来源目录只读。协调 [#84](https://github.com/Rogerhu12/math-research-public/issues/84)。完整结论入口[results](results.md)，精确剩余入口[GAPS](GAPS.md)、[open](open.md)。本会所有研究文件均在此独立目录。

## 首件工作：文献现状（2026-12-05 台北）

首先读两库根规矩、题面、六份HANDOFF及三指定log；旧#14/#16/#17/#52/#53/#55全部462条评论已读，采用的证明另全文读。复用已有明确版本的核查，不声称重新核过所有旧文：

- Banwait 2609.08431v1 Theorems A/B 为逐素归一二阶判据，Lean ClassicalInputs未供应本题无限实例；CLS I/II、Stein–Wuthrich 2013、Chang–Xiao 2611.38422的已核结果未关闭无限量词；Kim 2609.15328v2 non-CM/残余满像条件不覆盖原曲线；Castella原类的无限非零未证。
- arXiv、已刊本、Hexagon、Zenodo、作者公开GitHub及openai/math的本轮原文、版本与范围见[首轮核查](notes/literature-status-20261205.md)及[固定Gaussian留数增量](notes/literature-update-fixed-gaussian-residue-20261205.md)。Taylor全次数、超奇U_p整除、高阶Kolyvagin导数、秩零扩域均未给原跨p非零；仅见作者摘要的条目已另标，未当黑盒。
- 指定RH/Dirichlet GRH Lean五主定理按其实际复零点陈述可用；不把它们当$p$进估值结论。本会R1–R5未调用。
- FiniteMZVLinearIndependenceLean@3eba70f1的Main和全文已读；已登记的标准公理核查可复用。它只给固定有理组合1、B_(p−3)/3、B_(p−5)/5的无限非零，未给原CM矩比较。未用未公认外论作无证明黑盒。有限period、Dedekind互反和Sato偶CM收缩的新范围见[本轮核查](notes/literature-update-connected-traces-20261205.md)，尚无原四位配对的跨p非零。

## 两个精确未解入口

私库 R88 (1.1)，路径 topics/mazur-tate-weak-vanishing/results/R88-cm-odd-irreducible-all-reductions-all-moduli.md，已在846c3aceb378185b01e5fa31087e942fc88ba70c全文核读，blob 8d769ed0bb1fe6d086efbe108cf83836fdc3ebf0。其指数为通常Selmer总余秩，覆盖两原CM曲线全部奇$p$、所有模数。任一原二次方向非零（含混合）即给原主部有限。

本会R5结合#86 R1：主目标等价于原绝对类$C_q$的阶的不同素因子数无界；也等价于每个有限例外集$S$的完整进程
$$q\equiv-1\pmod{4\prod_{r\in S,\ r\ {\rm odd}}r}$$
内至少一次$C_q\ne0$。完整进程正密度与原非零至通常有限的接口均已证明，**进程内非零仍缺**。总阶无界不够，一个成功$p$即可产生任意高幂。

当前惰$p$分支为旧#52 R28（e8fd78dfa270c68b10a3340138f45b57851714cb）的真
$$W_p=f_{137,2M}f_{219,M}-f_{137,M}f_{219,2M},\qquad M=p+1.$$
双通常主部无限迫$v_p(W_p)\ge4$；须无穷$p$有$v_p(W_p)\le3$。char0非零、全局Cartier独立、支撑分离、单项单位均不推出这个指定原读数非零。旧raw曲率不能倒用作完整原参数整窗。

## 本会已证明的结果

均为中间进展；完整证明、范围与提交入口在[results](results.md)，细节与回执在log，不重做。

- R1–R7：原全深见证、等价无限量词、真实分数矩与密度；R8–R13：实际norm与外部Kummer反例；R14–R22：原germ、Cartier全纤维独立、指定mark及完整modp⁴恢复。
- R23 cd4ccd0d：真Θ角相关/order-p能量；R24 3dfe7453：原中心复大小/次数及usual无限迫ordinary Mellin零阶≥4；R25 5ea0f80a：原首位K_p=(y/x)P_p(x²)；R26 583c47af：固定Π全部整Q-local tests理想恰(H_Q)。
- R27 0a1ae25a：同一固定单位/connected Haar的完整原首位，只有modπ；2b7a91ce已改善其短lift高度，直接引用。
- R28 7fc40e2c：两固定简单极核保全部原modπ⁴，3N₁+N₂/4非零等价c_p估值<4；共同B校准、单α分母均付，O(p⁴)不足排整除。
- R29 378ac950：两完整原乘法算子可逆，第二全ℓᵗ逆≤2、真u₂内迹L¹≍p^(3/2)；仍只读同一个指定耦合。
- R30 08c5eb04：固定H用H−2个固定核与真Dʲf完整提取原a₂ modπ^H；usual无限迫a₂=0，O_H(p^H)未给无穷非零。
- R31 38463529：实际旧角色Chow三角的两个projective Mellin核、低层shell、/100精确恢复signed cubic；canonical中心仍只有同一Xi一维倍数。
- R32 46fab499：每块一个β_X≤(logX)^C、β≡1modN生成正比例ordinary研究p的Zp*，另有Σlogp/p≫logX的加权选择。完整f的同一中心逆在这些p整：r2无条件，r4须usual无限。β随X变。
- R33 bc8bc936：两原行全部2r反差分层在所有有限椭圆覆盖域之并上代数独立；r4比r2多四个独立整坐标。
- R34 621a72a7：固定ordinary整σ section清所有Y极，复order2/type对β一致；u=1/x的八函数线性jet≤C_D(L+1)β¹⁶，坐标和分母另付。
- R35 70c80be8：一般Y度D的完全显式消首递推；z、z²加入仍独立，P¹×E切向长度给终端A+2H+4AH（z²为A+H+4AH），未给minor的p估值。
- R36 fb875383：原ξ=z²线性Padé首次非零jet≤C_{D,r}(L+1)(1+logβ)^{r−1}；r4的代价降为logβ³。独有极插值与逐层两圈法全证。ξ多项式列不自动native整。

- R37（本次）：同一ray小素数表，g_s=gcd_b(b^s−1)的lcm_{s≤J}对数=θ(J)+O(J^{1−η})∼J，含q=2和所有高层。仅scalar因子，未当native Smith分母。

当前：R38 native多端射有限jet与全局分母桥已通过独审，正补精确引用后提交；继续真Padé分母及净预算。另一线在原固定dyadic III上计算Euler测度逆；伴随rank0/1非零不替代原signed cubic。两个目标均未完成。

## 协调与不重做

三子代理按根规矩astra/ultra，global只做来源、完成量词与协调。#85R18真H_Q满足原W₂₁₉理想=(H_Q²)，不能套旧Θ。该会R19固定29984维行、R20动域、R22完整finite-log、R24原Sczech类独立及R25其自身四元对角非D-finite，均未给原四位非零。#86R39真双Katz determinant非零而双usual无限迫v≥9；R41的Hasse平方/有理系数三元对角、R42两位U_p平方均保原量，未给跨p上界。R41的源不是已证有理函数diagonal，指定O值也不等整曲率。母题四采样/原Hankel的预算仍未严格为正。

2b7a91ce 4e42a819改进R27首位短lift，不与R28重叠。#17R31 007f8b5c已有真实cross-orbit圆分分解，同刚化中心差零；原两positive轴的canonical差仍待真正比较。固定有限p表、固定有限p的多深度窗口、全局独立及换marked/tame行均非目标。接续提示保持每小时，认领看最新本会文件与#84。

## 实际同步、规则与恢复

最近两库actual pull：公开921271032283fa0a81fffabfacfdb65fb02378e8、私有ee77d6e5bba3e6a25cfebff3e45edbc02ee7d489。公根blob b9484a599d60e395cafa7258690df32bca330fc2、题面4efd0d91f756df1546b584bfcb5a0b57dd2a821b、私根f91824ac60d4bc6180e9920d249caacfde83f714。至少每小时原生pull，逐次比规则blob，有变读diff并立即遵守；API读取不冒充pull。非快进立即rebase再push，绝不force。

执行端12:00再次离线；R35–R37按根8/17小文本API保全。反复断连、满盘及/tmp缓存丢失时仅重建本会可再生clone，来源/他会目录未改。11:56私库以tree:0后续fetch恢复actual pull ee77d6e5bba3e6a25cfebff3e45edbc02ee7d489，根未变。cone sparse-index用于避免724k条索引。R27/R29在原生不可用时按根8/17用小文本API，R28/R30原生发布。API读取不记actual pull。11:44评论限流退避后恢复，#84回执7431298492已补发R29–R31，R32回执7431352053，R33回执7431401266、R34回执7431433856，R35回执7431638958，R36回执7431671733。详细失败、每个actual pull及提交SHA均在log；凭据只命令行临时环境。
