# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-power_density.md](HANDOFF-archive-2026-12-08-before-power_density.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：power_density

**R2119-power-sized-rotation-indices-and-a-density-zero-set-of-actual-eisenstein-coefficients**（已证明）：[完整证明](results/R2119-power-sized-rotation-indices-and-a-density-zero-set-of-actual-eisenstein-coefficients.md)。真实Eisenstein系数轨允许power-sized kernel：每δ<1/4及η>0，a≤18p^δ、C≤p^{1−2δ−η}时，在每[P,2P)外仅一套O(P^{4δ+ε})有效exceptional p，两sign同时分别rank0/multiplicity1；例外集独立全部E、导子、CM向。用短向量projective阶h的整数Norm(α^h−barα^h)与min(1,A/h)加权总预算，把旧union的6δ改4δ；保全部dyadic层与真实rational-multiple取消。固定k真primary projector后，BT控制p+1小素幂部分；先P→∞后k→∞，推出存在任原E及正号family且C≤p^{1−ε0}的系数p并集自然相对密度零，无ω/height门。两faithful向皆通过时，密度一的p上每个真输入U′>p^{2−ε0}；ω(U′)≤1的全族系数p密度零，允许任大单contact及bad自身p。这是实际输入的统一密度约束，未证明有限，更未排单个孤立大p。

主线全文亲核：Σh h min(1,A/h)≤O(AH_R)，按所有短α求和给P^{4δ+3ξ}，阈P^{-ξ}后exception P^{4δ+4ξ}；actual quotient d=h/gcd(h,a)，长/短两段与O(logP)个annuli均支付。归一化正/负main与a2^ω√(C/p)实际导子门严格；所有E共用同一个exceptional set。BT使用Montgomery–Vaughan1973刊本Th2(1.10)，根已打开作者PDF和页121；ℓ^j>√P尾O(P^{1/2+1/k}logP)，选大bases再加2,3只用k+2个差。固定k先取极限再k→∞，不要求HP阈有效或统一随k增长。孤立大p及普通类数仍保留。

本次实际同步：run48167530304/job147959770960 actual git pull --rebase：公2026-12-09T01:13:48Z已读18f730efabb0045651c15a42a876d933c57ea34d，私2026-12-09T01:13:54Z已读a9942fccdaa7901aa58c8e0047becdee2144343d；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
