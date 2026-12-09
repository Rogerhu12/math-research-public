# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-cartan_intersection.md](HANDOFF-archive-2026-12-08-before-cartan_intersection.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：cartan_intersection

**R2119-only-a-common-cubic-rotation-quotient-can-split-another-large-cartan-star**（已证明）：[完整证明](results/R2119-only-a-common-cubic-rotation-quotient-can-split-another-large-cartan-star.md)。同一原E的两个不同异常p,ℓ>37，其真实射影域交集仅Q、虚二次或S3；前两者不拆ℓ邻居，S3时恰3个等长轨、Kp=Kℓ、两素2mod3且两端e∈{3,6}。自身惯性index b∈{1,3}，局部循环塔证明b3只许3∥r+1；共同S3给bp1⇔3∥ℓ+1及对称式，排两边同时9整除。共同实二次/V4用两端quartic惯性反交换矩阵迫两Legendre符号皆+，与二次互反矛盾，未假阶4元必在指定Cartan。另5的G9/S4在任何DpM仍传递：若分轨必共享S3，其二次域Q√5实而Dp的S3子域Kp虚。小辅助7、一般添M后的大素交域、S3三轨的标记相位及独立性仍待消费。

root全文亲核；亲读Furiò–Lombardo v2 Th3.1完整局部证明并核Zywina Lem8.2。提取的[T(E[r]):T]=(r²−1)/e与唯一驯循环e层论证仅需局部index3，未转移全球index3假设。两端e4时外侧u²=−I、detu1，Frob A反交换给a^(ℓ−1)=−1，ℓ3mod4迫Norm(a)平方，再二次互反排实共同域；虚quad三个index2 subgroup及S3纯旋转核的实际轨数逐项支付。5 G9的det square是S4 sign，A4六线稳定子阶2，未混满GL。大素p,ℓ>37条件保留，小7没有偷并入。

本次实际同步：run48167530304/job147959770960 actual git pull --rebase：公2026-12-09T01:13:48Z已读18f730efabb0045651c15a42a876d933c57ea34d，私2026-12-09T01:13:54Z已读a9942fccdaa7901aa58c8e0047becdee2144343d；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：strict_four_support

**R2119-a-strict-fourth-power-positive-support-bound-or-the-same-eisenstein-companion-at-twice-the-original-level**（已证明）：[完整证明](results/R2119-a-strict-fourth-power-positive-support-bound-or-the-same-eisenstein-companion-at-twice-the-original-level.md)。对同一原曲线 E/Q、[Δ]=[−3]、M=Q(√−3)，令 U 为 q≥5 处 v_q(j)>0 且 3∤v_q(j) 的平方自由支撑。若一条实际 j=0 曲线 A 在所有已达到的 M-Cartan 因子组成的整个 N 上满足 E[N]≅A[N]，则绝对有效 c₀,c>0 给 E[2N]≅同一 A[2N] 或 U≥c₀N^{4+c}；p|U 时 U/p≥c₀p^{(4+c)h−1}。两条真实2-division立方角色的乘商导子 U₊U₋=U，包括原 p 处由 R294 精确惯性支付；正 Rankin 系数与短 Eisenstein 理想和产生 q≤(20+U)^θ、θ<1/2 的真实 detector，潜在好或 Tate 两种约化均给 N²≤16q。同A分支的立方类恰为 [c₆±72s]（Δ=−3s²）。不要求根号、极点、ω(p+1) 或积分性限制；任意增长 U 和同A[2N] 的 G2 分支仍未排除。

根逐项复核全文、R2086 完整理想和估计、旧 strict4 §3 的有效常数及 R294.4–6；global 与 auxiliary 独立全文核验。先固定 λ 再取 e，确保 θ<1/2；平均 A₀ 未当作 Euler 产品；Cauchy 逐素幂保留 ζ(2s) 因子；同一 A 和整个实际 N 条件不放宽。此为原问题的新必要条件，完成标准未达到。

本次实际同步：run48167530304/job147959770960 actual git pull --rebase：公2026-12-09T01:13:48Z已读18f730efabb0045651c15a42a876d933c57ea34d，私2026-12-09T01:13:54Z已读a9942fccdaa7901aa58c8e0047becdee2144343d；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
