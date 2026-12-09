# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-fixed_c4_shifted_primes-6843b6637f99.md](HANDOFF-archive-2026-12-08-before-fixed_c4_shifted_primes-6843b6637f99.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：fixed_c4_shifted_primes

**R2119-prime-divisors-of-rational-shifts-away-from-all-coefficient-primes-at-fixed-c4-squareclass**（已证明）：[完整证明](results/R2119-prime-divisors-of-rational-shifts-away-from-all-coefficient-primes-at-fixed-c4-squareclass.md)。固定原 c4 平方类 F（允许有理分裂）、任非整原 J=A/D 及真全层 N，任固定有理位移 Z_c 的几乎全部高度质量，在删全体 q|N 后仍落 q>√N·exp(b log N/loglog(3N))；甚至可再删至多 exp(bΦN) 个 ≤N exp(bΦN) 的素数。用全极点唯一变高度因子、所有饱和独立子集的余域群 O(q)、Yu2013 允许零指数的多辅助因子估计，保留真实位移指数。各固定位移大素支撑互异；不限原分母。旧固定二分域位移窗和普通极点类未有此结论；任大 F 与大/多位移素支撑仍未排。

root 全文审理 signed divisor、有限2/3块、分裂域、饱和 norm-one 余群、整个n依赖与求和；亲读 Yu Acta211 pp319–324 (1.5),(1.6),(1.9),(1.20)–(1.24),(1.28),(1.30)，(1.24) 没有 logΩ/H 额外因子，auxiliary 同全文 PASS，global 审定非极点结合常数与删自身系数。原文与旧固定二分域结果对照去重；无原p扫描。一般孤立大p仍开放。

本次实际同步：run48167530304/job148272855794 actual git pull --rebase：公2026-12-09T11:49:21Z已读cadfaab7374fd1afecfbf51b6b980e41b8ca8ad8，私2026-12-09T11:55:06Z已读cd331b6497f993277ed1483045fcc0c361bb06ef；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：varying_quadratic_primitive_shifts

**R2119-three-primitive-shifted-numerators-and-a-class-budget-over-varying-quadratic-fields**（已证明）：[完整证明](results/R2119-three-primitive-shifted-numerators-and-a-class-budget-over-varying-quadratic-fields.md)。允许原 c4 二次域 F、判别式、分母支撑全部变化：若实际 u=g^n∈F、n|真N，则三个非branch位移 432/864/1296 各有 exact order hn 的本原素质量 ≥H(φ(n)/n−C e^{-bΦn})，且 q>n exp(bΦn)、q≡±1(mod hn)，三组互异；n=N 时全避原系数素数。固定目标二次域提供所有低高度辅助因子，常数绝对。无根条件时任非branch固定位移也保准整窗，仅损 (h_F max(1,R_F))³。虚F的μ与最高根N/μ及旧branch本原族原已R2100；这里新增非branch三移位、全质量、无判别式阈和显式变域预算。仍容许三处同时有任意大素支撑，未绝对排原p。

root 全文复核全部代数/局部/高度和Möbius求和；q|n在二次ramified局部的LTE给≤1，真primitive仅两进展，辅助基取固定F_c使主估计无disc(F)阈值；auxiliary全文独审通过，global复核新增量词。亲读 Stewart2013 Th1 及 Yu2013 (1.24)，对照R2100 §§1,4,5与R2114去重。12:23 API限流、12:28重试仍受限，12:38恢复；原生终端12:28仍不可用，完整待推内容已保留，实际公私pull及规则/QUEUE核验成功后补交。无新原p扫描。

本次实际同步：run48167530304/job148302482790 actual git pull --rebase：公2026-12-09T12:38:45Z已读669fcd2b28b405da5cdca3fab22b450346700c74，私2026-12-09T12:38:51Z已读04a3e5482ebaf28f3deb9a5207ba8340fbe73ebb；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：coherent_cm_contacts

**R2119-a-common-list-for-all-cm-contacts-with-different-actual-local-characters**（已证明）：[完整证明](results/R2119-a-common-list-for-all-cm-contacts-with-different-actual-local-characters.md)。真局地χK≠χk（包括两种方向、全部惯性）强原匹配γ=u+vτ的2u=s。所有地点/同一CM endomorphism order多靶共享完整norm fibre的半清单，非逐处另选orbit；单真层L的总∑v_q(J−j)logq/w_j≤((1+1/p)√(2m)/9+η)H。含任大q、任估值、2/3和own q；后者总损≤2logL。不同K_p的全N仍只有一次取逆商、精确NV_N/2图，先除V_NH得相同常数。已付新首层字符排除、−43/−67靶、even和old odd quartic共预算；K=k全空且未绝对排一般原p。

Root read complete proof in four chunks and independently checked the full prime-power/CRT extension against mother §§1,2,4,6; bilateral local-character condition fixes 2u−s; common good-coordinate changes preserve actual torsion matching even q=2,3, and own q|N contraction costs total 2logN; one orientation quotient gives N V_N/2, not 2^{-ω}; normalize by V_NH before choosing jet limits. 源文ca44029e全19383字及母文原公式均读完；固定q bad-coordinate成本、逐q只计最深靶的有限重叠、single p≤42/41、mixed CRT无同一σ假设均核清。single-prime旧文不曾允许任意q的orbit混加；这里由实际双向local character给同一清单。无新原p数值扫描；一般同CM域K=k仍为空测试，未缩该G2核心。

本次实际同步：run48167530304/job148302482790 actual git pull --rebase：公2026-12-09T12:38:45Z已读669fcd2b28b405da5cdca3fab22b450346700c74，私2026-12-09T12:38:51Z已读04a3e5482ebaf28f3deb9a5207ba8340fbe73ebb；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：three_neighboring_classes

**R2119-three-neighboring-ordinary-class-groups-recover-the-compatible-denominator-exponent**（已证明）：[完整证明](results/R2119-three-neighboring-ordinary-class-groups-recover-the-compatible-denominator-exponent.md)。结构性已证明，不计新原曲线覆盖：原非整J的四邻虚二次域，任连续三枚指定ordinary signed pole ideal类阶的lcm=真N；更强，等于仅由分母共同指数及q≡±1(mod p)定义的最大T。三根迹同分母，经Darmon–Merel x^p+y^p=2z^p与二阶差分压到B=q；三不同虚域degree8、μ_p短关系和product formula排尽p>37。原R2100分别处理四类，这里给同时整阶；但该恒等式已由数值Tate推出，不能再排任何已过那两项测试的具体J,p，也不缩G1。

root 逐字读10789字并先独立核完整三段；普通μ|N/p对应真pth根、共同精确B、符号和mod2因子2、二差unit、B=q、三负平方类独立、8位各vals和W非1、p41严格界逐项通过。亲读作者PDF Darmon–Merel Main Theorem(1)，不是未证generalized Fermat。登记位置移至open结构区、GAPS路线边界；不把已过Tate的输入重复计为新排除，无新原p扫描。

本次实际同步：run48167530304/job148302482790 actual git pull --rebase：公2026-12-09T12:38:45Z已读669fcd2b28b405da5cdca3fab22b450346700c74，私2026-12-09T12:38:51Z已读04a3e5482ebaf28f3deb9a5207ba8340fbe73ebb；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
