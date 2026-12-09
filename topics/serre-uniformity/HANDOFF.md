# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-original_minus_two_component_localization-df5abca4a515.md](HANDOFF-archive-2026-12-08-before-original_minus_two_component_localization-df5abca4a515.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：original_minus_two_component_localization

**R2119-a-localization-of-the-original-selmer-group-at-an-inert-denominator-prime**（已证明）：[完整证明](results/R2119-a-localization-of-the-original-selmer-group-at-an-inert-denominator-prime.md)。实际K=Q√−2且存在inert真pole q₀时，可选同一conic伴随Q在q₀的nonsplit torus模N有全阶、在其它pole局部N可除，故loc_q₀ Sel_N(C)=0；所有原有理点的split分量皆为N倍。证明用实际φ⁻¹κ(Q)，其q₀类是primitive unramified线，与原C的uniformizer有限线perfect相配；其余位有限条件或零，全局互反律强制原Selmer局部0。单参数版只要求其它pole一类可除或两类unramified；若原C有非N倍分量的点即排该层，无rank/Sha/HIT假设。额外矛盾点仍须提供。

根全文核0b23370bb19c7faeb50f1415a229cf9d0165488a；核Q在其它pole到光滑二挠、2Q formal后degree2 norm下降；q≡−1(P)、P|d_q保证Tate period为P幂，finite/unram两线互补且perfect，复合Weil pairing不受φ单位det影响。own p明确引用原潜好finite条件相等，未由q₀推断。三类定理已05fc9f7提交；新判据的输入点未自动存在。

本次实际同步：run48167530304/job148516456097 actual git pull --rebase：公2026-12-09T17:36:08Z已读c1961d7e82f9a20e0fe8c96757493d5522a42626，私2026-12-09T17:36:14Z已读c774bf3d3e23623be885b0f588608318720a533d；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：mordell_complete_index_symmetries

**R2119-all-independent-reflections-of-the-original-mordell-index-at-the-coefficient-prime**（已证明）：[完整证明](results/R2119-all-independent-reflections-of-the-original-mordell-index-at-the-coefficient-prime.md)。原四条p≡5 mod6的所有移动类都有精确D_{s+v(p+1)}=D_s θ_p^{v(s+v)}，含零值。每个(p−1)的prime-power槽独立取u=0或−1，e_u=1+(p+1)u给保D的反射；加符号得2^{1+ω(p−1)}个对称，unit小s的整套不同r类均迫p|D_s−1。一般类以e=(p−1)/gcd(p−1,v(s+v))迫p|D_s^e−1及logp≤e(hhat(G)s²+O_d1)+log2；s,e有界即有限p，不设r/p上界。其余指数仍开放。

根全文核732b77aff067699d5cb2ad30425a642e5134b8b4；逐核Δ/2、Δ/3、Δ/4三normalization指数与p5/11 mod12符号消去，u的CRT群律u+u′+2uu′、其作用模p²−1单射、额外负号独立。开头补齐实际原曲线与已提交signed/index依赖，避免孤立(8)指代。

本次实际同步：run48167530304/job148516456097 actual git pull --rebase：公2026-12-09T17:36:08Z已读c1961d7e82f9a20e0fe8c96757493d5522a42626，私2026-12-09T17:36:14Z已读c774bf3d3e23623be885b0f588608318720a533d；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
