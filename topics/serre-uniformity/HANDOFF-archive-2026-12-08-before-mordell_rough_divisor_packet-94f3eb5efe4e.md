# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-original_tamagawa_basic_boundary-dd18545b0561.md](HANDOFF-archive-2026-12-08-before-original_tamagawa_basic_boundary-dd18545b0561.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：original_tamagawa_basic_boundary

**R2119-a-first-layer-tamagawa-obstruction-to-basic-heegner-primitivity**（已证明）：[完整证明](results/R2119-a-first-layer-tamagawa-obstruction-to-basic-heegner-primitivity.md)。路线边界，非G1新增覆盖：C own-good、p>3，独立Heegner域H上残像p′且绝对不可约时，任split multiplicative q有p|c_q即迫basic y_H全球p可除，SS亦适用。亲验Jetchev connected条件与Howard比较，Matar–Nekovář primitive定理给一维Selmer，level-p component quotient直接为Fp，不误用高层m>v_p(c_q)。Poitou–Tate产生反号dual类，prime-to-p残像下显式双class Chebotarev及单非零局地pairing矛盾。两原rotation curves若各有primitive basic迹，其multiplicative poles必须K-split且两支nonsplit；同为additive的pole不受此推论限制。只给首层全球可除，不声称全P或全Tamagawa乘积整除。

root全文复核并亲读Jetchev Prop4.1、Lem4.2–4.3、Prop4.4、Remark2及Howard Prop1.7.4，核无需两Frobenius长度最小。root另核finite-duality双号、Γ绝对不可约的V⊕V满像、τg平方及同号ur/transverse perfect pairing。附双primitive corollary明确仅multiplicative poles，additive poles保留。本项存结构边界，不挪作全原素排除。

本次实际同步：run48167530304/job148468056513 actual git pull --rebase：公2026-12-09T16:31:39Z已读0fce3a8d751aebfc1f33e280fc9b66242cea5f9e，私2026-12-09T16:31:44Z已读742be407c58e1a86d5f7f2ba9064017fef28f115；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：mordell_exact_neighbour_descent

**R2119-exact-descent-through-the-bounded-eisenstein-neighbour-and-the-combined-order-divisor**（已证明）：[完整证明](results/R2119-exact-descent-through-the-bounded-eisenstein-neighbour-and-the-combined-order-divisor.md)。四固定原B_r=Z^p，在原窗口logp>C_dW⁴、W=e^{C_d(1+(r/p)²)}，完整小ideal γ|β必精确等于(α_s)，无此前effective primitive-divisor的任何固定小norm例外。原两fibres在同一p处提升，height门把w相等/反号升特征0；两选位field相同，ordinary每个ν-connected place上反ideal fibre étale，排未歧ν-torsion遂使两点下降到L。四次trace与G的真实Q自由生成元排任何ν-content，d二挠排负号，正号只余unit。归一后原u=β/α_s及bar u同时fix Gmodp；两kill算子在重合ℓ-primary槽给全6n₀tV_s|r−s，而非仅分别整除。固定r≤Dp必有[M(Fp):<G>]≥(1−o)6n₀V_s/D≥(1−o)444/D；仍没有该reduction index的统一上界。 n₀额外因子由原rough整数点式直接付；固定r=p+c₀且p/r5(6)时|c₀|V_{c₀−1}整除该reduction index。

root与height_recover逐式独审两fibres、所有共轭的field equality、各ν处étale/connected惯性、e(L)≤2排unram torsion、G的四次trace本原以及g−j≥vℓt。额外n₀因子直接来自[v]G=eG和r−s=±6n₀(v−e)，gcd(V_s,6n₀)=1保全乘积。并发更新拒绝后已完成run48167530304/job148473245094的实际pull --rebase并逐项核README无变；私QUEUE仅别题日期变化，本题行不变，继续无force重推。

本次实际同步：run48167530304/job148473245094 actual git pull --rebase：公2026-12-09T16:38:26Z已读f3b41efcf1a770fe9d328b6cb5f93bcc2703e40a，私2026-12-09T16:45:15Z已读6ba082c33e6b667ffa638ce292d06b4e86b6f804；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：original_mestre_strict_two_points

**R2119-two-explicit-rational-points-and-the-basic-heegner-indices-of-the-rotation-field-twists**（已证明）：[完整证明](results/R2119-two-explicit-rational-points-and-the-basic-heegner-indices-of-the-rotation-field-twists.md)。对任实际异常原E，一条显式Mestre二扭族同时适用全部p>37及不同K：两个给定Q点真独立且其格在所有素s≥13饱和，并在原每个pole对所有(m,2q)=1真局地m可除。固定E上两x-map度4、x(P1±P2)精确度8给height Gram=2h(t)I+O(1)；Gaussian参数的新ram素ℓ给所有非挠点hhat≥logℓ/6−O，而短relation的Qheight≤(2logℓ+C)/s，统一排全部s≥13。t≡1 modq^{d_q+1}使2P约化为光滑二挠，4P formal后degree2范数下降，故无需任何K的符号选择。每K的companion实际Sel_{N_K}含(Z/N_K)²，所有basic Heegner迹（含torsion）皆属于N_K C′(H)；非挠时真free index含全部原N_K，无额外rank前件。至少≫_E X^{1/7}/logX个不同twist到X；不假其中必有非挠或低content迹。

root全文独审Gaussian CRT、固定四个rational map无公因子、真实ordinate斜率/四倍formal、统一s≥13的常数余量、binary degree14计数、actual finite-Selmer与Matar index消费；global独审PASS。补明存在实际p>37的前提以保证D素皆≥5，并明确optimal quotient后minimal isogeny。未借HIT/generic rank代替本原性，也未假族中必有non-tors basic trace。

本次实际同步：run48167530304/job148473245094 actual git pull --rebase：公2026-12-09T16:38:26Z已读f3b41efcf1a770fe9d328b6cb5f93bcc2703e40a，私2026-12-09T16:45:15Z已读6ba082c33e6b667ffa638ce292d06b4e86b6f804；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
