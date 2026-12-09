# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-rank_one_comparison.md](HANDOFF-archive-2026-12-08-before-rank_one_comparison.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：rank_one_comparison

**R2119-a-rank-one-comparison-with-the-original-level-six-point-on-the-same-mordell-curve**（已证明）：[完整证明](results/R2119-a-rank-one-comparison-with-the-original-level-six-point-on-the-same-mordell-curve.md)。实际K=Q√−3、width6参数s且[J]₃=[s²]时，原level6点R与所有真实CM投影落在同一Mordell曲线C。rank C(Q)≤1即得h(J)≤L(p)/2+Cp²；同一O_M整数u控制全部pole，有限损失O(logH)经完整高度回收，充分大p有denJ²|Norm(T)^p。对K=k₂=M、p8(9)、[J]=p/p²，无额外MW假设：旧3-Selmer上界与真实非挠R迫rank1。其实际有理整数指数|n|≤(1/2+o)p；denJ=b^(6N)，每个pole的同一Norm重数≥12N/p，b>1时N<p(p−1)/24。own cubic还排所有二层并令p唯一最大。孤立首层仍未全排。

完整推导同一u的下降、全部pole与一处复嵌入；参数化degree、Laurent系数矩阵及Hadamard给exp(Cp)真实统一常数，未假设Manin常数1或Sha有限。JMS Th4.1–4.2和CNS引言原文亲核，修正PDF页码与模型记号。原rank0结论不重计；本条新付非挠原点的rank≤1比较及p8实际支。

本次实际同步：run48167530304/job148128921043 actual git pull --rebase：公2026-12-09T07:36:03Z已读7b08731b6f7480abc74981487c3e9de65ecd56ea，私2026-12-09T07:36:11Z已读25bf9e230cc958de618d6c3ff22772de38db36ad；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：invariant_kummer

**R2119-the-original-invariant-point-its-division-index-and-ordinary-class-groups-at-both-contacts**（已证明）：[完整证明](results/R2119-the-original-invariant-point-its-division-index-and-ordinary-class-groups-at-both-contacts.md)。取原不变量点R=(c₄,c₆)于B:y²=x³−1728Δ，任实际K、任rank。own cubic或δ3/9接触深度k_p≥h_p时，同一R在Q_p可被p^k除、在全部原pole可任意p除。若其全球p除指数为t_p，实际CM域L=M(B[p^l])的普通类群杀去p及全部pole类后，等变满射B[p^max(0,l−t_p)]；同时H+C≥p^(2t_p)(logp−C)。已知¼-height的任一真分支迫t_p=0，故首层即需p²类数及指定完整模，所有l≤k_p无损。任多接触素共享R，缺类群商强乘积平方高度成本。p8秩一支的域仅依p,j,l；未证明这些类群商普遍消失。

完整核算原不变量缩放、三次/二次局地torsion平移的精确formal depth、A₀≅Z_p及所有pole的prime-to-p trace。CM惰/裂两型Sah与G_Q不可约、各层Nakayama及goodization保证普通Artin商，无ray/ordinary混淆。高度用固定B_*的x或y分数赋值；联合下界保留同一个R。

本次实际同步：run48167530304/job148128921043 actual git pull --rebase：公2026-12-09T07:36:03Z已读7b08731b6f7480abc74981487c3e9de65ecd56ea，私2026-12-09T07:36:11Z已读25bf9e230cc958de618d6c3ff22772de38db36ad；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：pencil_scope

**2026-12-09-the-cubic-residue-pencil-and-its-empty-original-exclusion-range**（已证明）：[完整证明](notes/2026-12-09-the-cubic-residue-pencil-and-its-empty-original-exclusion-range.md)。路线范围核定，不新增原p排除：在p1(9)的三条指定Mordell曲线上，局部三次剩余矩阵为A+jB，三个Selmer维数总和≤Σ(3n−2rankB)。原无理2线强真实Cardano类非零，R15又使S全为pole，故该类同时落入三Selmer；W+时上式右侧已恒≥6，只用负pole阶而不需p深度。所提single-split、imaginary h₃=0范围更被原E[2]/T的未分歧C₃与Scholz预先排空。此前all-inert W+也已被原非挠discriminant点排空。保留精确矩阵，撤回把空条件计为新首层消费者的解释。

完整核算三eigenspace线性代数、Cardano非零及true pole局地cube，只使用已登记R15/Lemos输入。Várilly-Alvarado Lem4.1/Prop4.3主源逐条核对，未借用其有条件density定理；ordinary C₃支在2/3/p逐项审定。

本次实际同步：run48167530304/job148128921043 actual git pull --rebase：公2026-12-09T07:36:03Z已读7b08731b6f7480abc74981487c3e9de65ecd56ea，私2026-12-09T07:36:11Z已读25bf9e230cc958de618d6c3ff22772de38db36ad；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：invariant_kummer_scope

**R2119-the-original-invariant-point-its-division-index-and-ordinary-class-groups-at-both-contacts**（已证明）：[完整证明](results/R2119-the-original-invariant-point-its-division-index-and-ordinary-class-groups-at-both-contacts.md)。取原不变量点R=(c₄,c₆)于B:y²=x³−1728Δ，任实际K、任rank。own cubic或δ3/9接触深度k_p≥h_p时，同一R在Q_p可被p^k除、在全部原pole可任意p除。若其全球p除指数为t_p，实际CM域L=M(B[p^l])的普通类群杀去p及全部pole类后，等变满射B[p^max(0,l−t_p)]；同时H+C≥p^(2t_p)(logp−C)。已知¼-height的任一真分支迫t_p=0，故首层即需p²类数及指定完整模，所有l≤k_p无损。任多接触素共享R，缺类群商强乘积平方高度成本。p8秩一支的域仅依p,j,l；未证明这些类群商普遍消失。 范围去重：R2060已付整J本原性与两深盘首层局部除法；旧ordinary塔以pole q作torsion素。此处新在正接触p、非整J、小CM底域、任K含split-CM quartic与全部l。

主读R2060正式c4a9837a72f20dfc6a7ab3855e4321078bb60715及content正式092161d02d6562807233f5aa6f31a6e8bee60a16全文；按已有实际量词补充引用。整J本原性、Sah/Nakayama机制和p8整首层不另计新排除；原数学断言不变。

本次实际同步：run48167530304/job148128921043 actual git pull --rebase：公2026-12-09T07:36:03Z已读7b08731b6f7480abc74981487c3e9de65ecd56ea，私2026-12-09T07:36:11Z已读25bf9e230cc958de618d6c3ff22772de38db36ad；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
