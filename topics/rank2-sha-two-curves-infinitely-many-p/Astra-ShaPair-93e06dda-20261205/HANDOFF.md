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

均为中间进展；完整证明、精确范围与提交见[results](results.md)，历史回执见log和#84。

- R1–R7的原全深见证、等价量词、分数矩及真实密度；R8–R13的实际范数与外部Kummer反例；R14–R22的原germ、全纤维Cartier独立、指定mark及完整modp⁴恢复，均见results，不重做。
- R23 cd4ccd0d：原Θ角相关和order-p能量上界；R24 3dfe7453：原中心复大小/次数及usual无限迫原ordinary Mellin零阶≥4。
- R25 5ea0f80a：完整原首位K_p=(y/x)P_p(x²)，次数3(p−1)/4；R26 583c47af：固定Π全部整Q-local tests的原period理想恰(H_Q)。两者未给指定原非零。

- [R27](results/R27-original-ordinary-digit-from-a-fixed-unit-and-connected-haar.md)：固定单位、真connected Haar恢复完整原首位与预定√d·Q(i) lift；只保modπ。2b7a91ce已改进其height，本会不重做。

- [R28](results/R28-two-fixed-kernels-for-the-full-original-ordinary-fourth-digit.md)：两固定简单极核无损保原modπ⁴；3N₁+N₂/4非零精确等价原c_p估值<4。共同B校准与α单分母均付；O(p⁴)不足排整除。7fc40e2c32c3b7c262827522e3985ff0ec7d6403。

- [R29](results/R29-full-multiplicative-operators-of-the-two-fixed-connected-kernels.md)：两完整原乘法算子可逆，第二全ℓᵗ逆≤2，第一ℓ²逆polylog；真u₂内迹L¹≍p^(3/2)。仍保同一个指定四位耦合。378ac950615ca368eff6e60ce12a3f7515a191d3。

- [R30](results/R30-every-fixed-depth-of-the-original-ordinary-quadratic-coefficient.md)：固定H、p>H+2，用H−2个固定dyadic简单极核、真原Dʲf与共同B校准，完整提取原a₂ modπ^H。usual无限迫a₂=0；非零即原主部有限，但无限非零仍缺。固定整倍α清分母后O_H(p^H)，H增长时无一致常数。08c5eb0487450c960b5c9e8c0b0220f705af7e1d。

当前工作：R31–R33见下。R34固定σ清极已完成，R35全多项式显式jet已完成；R36对logβ的线性jet强界已主审待提交；正在付真Padé共同分母和净预算。另继续原两positive轴moving项的dyadic分离。

- [R31](results/R31-old-character-triangles-for-the-original-signed-cyclotomic-cubic.md)：真旧平移projector的Chow三项，含两个projective Mellin核和低层shell，除100精确回原signed cubic。三旧平滑的canonical中心只有同一类的一维倍数。38463529f7217a32e173875c4f8279ce692fa52b。

- [R32](results/R32-small-common-dilations-for-integral-original-divided-germs.md)：每块选一个β≡1modN、β≤(logX)^C（C>18），在正比例ordinary研究p生成Zp*；另可同β获Σ(logp)/p≫logX的跨块权。原完整f的中心反差分germ在这些p整：r=2无条件，r=4须usual无限。β随X变，未得净高度矛盾。46fab499cfa58a69cb87482e519ea0d18d93b64f。

- [R33](results/R33-algebraic-independence-of-the-two-original-difference-towers.md)：每个b≡1modN，两原行全部2r个中心反差分层在所有有限椭圆覆盖函数域之并上代数独立。原极深lift的无限留数先排一阶coboundary，再以trace/偏导归纳。r4比无条件r2多四个独立整坐标；未给原无限非零。bc8bc9360d568cf3723bc2744c6190ab383694a4。

- [R34](results/R34-fixed-integral-sigma-clearing-and-effective-original-linear-jets.md)：同一固定σ section在所有大ordinary p为native整unit，清除全部原Y的极；S_DY复order≤2，type对β一致。八函数的u=1/x线性jet首次非零≤C_D(L+1)β¹⁶。坐标、分母和高度仍须另付。

- [R35](results/R35-explicit-polynomial-jets-on-the-original-elliptic-cover.md)：所有多项式Y度D的原jet有显式消首递推；加z或z²仍独立，最终P¹×E切向长度给A+2H+4AH（z²为A+H+4AH）。全证不依赖隐藏β常数，未付minor分母。

## 协调与不重做

三子代理按根规矩astra/ultra，global只做来源、完成量词与协调。#85R18真H_Q满足原W₂₁₉理想=(H_Q²)，不能套旧Θ。该会R19固定29984维行、R20动域、R22完整finite-log、R24原Sczech类独立及R25其自身四元对角非D-finite，均未给原四位非零。#86R39真双Katz determinant非零而双usual无限迫v≥9；R41的Hasse平方/有理系数三元对角、R42两位U_p平方均保原量，未给跨p上界。R41的源不是已证有理函数diagonal，指定O值也不等整曲率。母题四采样/原Hankel的预算仍未严格为正。

2b7a91ce 4e42a819改进R27首位短lift，不与R28重叠。#17R31 007f8b5c已有真实cross-orbit圆分分解，同刚化中心差零；原两positive轴的canonical差仍待真正比较。固定有限p表、固定有限p的多深度窗口、全局独立及换marked/tame行均非目标。接续提示保持每小时，认领看最新本会文件与#84。

## 实际同步、规则与恢复

最近两库actual pull：公开921271032283fa0a81fffabfacfdb65fb02378e8、私有ee77d6e5bba3e6a25cfebff3e45edbc02ee7d489。公根blob b9484a599d60e395cafa7258690df32bca330fc2、题面4efd0d91f756df1546b584bfcb5a0b57dd2a821b、私根f91824ac60d4bc6180e9920d249caacfde83f714。至少每小时原生pull，逐次比规则blob，有变读diff并立即遵守；API读取不冒充pull。非快进立即rebase再push，绝不force。

执行端12:00再次离线；R35按根8/17小文本API保全。反复断连、满盘及/tmp缓存丢失时仅重建本会可再生clone，来源/他会目录未改。11:56私库以tree:0后续fetch恢复actual pull ee77d6e5bba3e6a25cfebff3e45edbc02ee7d489，根未变。cone sparse-index用于避免724k条索引。R27/R29在原生不可用时按根8/17用小文本API，R28/R30原生发布。API读取不记actual pull。11:44评论限流退避后恢复，#84回执7431298492已补发R29–R31，R32回执7431352053，R33回执7431401266、R34回执7431433856。详细失败、每个actual pull及提交SHA均在log；凭据只命令行临时环境。
