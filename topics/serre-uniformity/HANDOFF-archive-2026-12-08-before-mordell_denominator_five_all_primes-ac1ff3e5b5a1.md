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

## 本次完成：mordell_short_intervals_and_four_progression

**R2119-short-intervals-and-four-equally-spaced-original-mordell-indices**（已证明）：[完整证明](results/R2119-short-intervals-and-four-equally-spaced-original-mordell-indices.md)。四条原序列在任actual p（含ordinary）上，必要条件D_m=1的指标于任长H区间至多O(H min(H,t)^{-1/4})，常数绝对、t为G真约化阶；三shift的Miller函数度≤span及积分模型给triple-fiber界，再以k≈H^{1/4}计数。若四个同p原指标构成步长6|h的等差列，则logp≪_d h²，固定h只余可算有限p表，与中心及r/p无关。三D=1迫中心x=(A_h−1)/B_h²；四项使此等于hG的半点x，char0不等由二次共轭和原dup gcd仅含3⁶d⁴严格证出。仍不排单一孤立大r,p。

根全文核6ad0e9f20ea6d1d5a709620e43af4cc83a4a9ded，亲读R1553原blob43158190728f047ecf3ef94ecbb35ad682dd4f2c §1 bad scale/depth，逐核6|h式4无缺常数。积分模型去vertical后nonconstant divisor保持、候选点避零极；dup gcd的2、3、d赋值、A<0及严格大小矛盾均手核。非有理2-torsion半点用共轭，有限p表用真实非零norm，不依未核integral-point表。

本次实际同步：run48167530304/job148516456097 actual git pull --rebase：公2026-12-09T17:36:08Z已读c1961d7e82f9a20e0fe8c96757493d5522a42626，私2026-12-09T17:36:14Z已读c774bf3d3e23623be885b0f588608318720a533d；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：mordell_rational_index_fibre_exclusions

**R2119-rational-index-classes-excluded-by-the-original-mordell-multiplication-fibres**（已证明）：[完整证明](results/R2119-rational-index-classes-excluded-by-the-original-mordell-multiplication-fibres.md)。原四条真正单指标的新排除：任(j,6dv)=1、(v,6)=1，若[jr]G=±[v]G且D_jr=D_v modp，则logp≤C_d j²(j²+v²)，无B_v>1前件。覆盖jr在全部period/reflection的±v轨，含v=1原整点盲区及任大r/p。各好ℓ的pure central−I使Sah消H¹，原Q生成元的Kummer在全j-torsion场仍满，j²除点为一个轨；degree j²−1的f_j不能全等D_v，真实非零norm及有效height给界。j5,v1四固定resultant已精确复核；d19剩余四素因子全在Q√−19分裂，因此这些原同余类对每个p>37都排除。

根全文核08a4a2f21d4b7d842ba9a2f949f3d480312025b2：逐核local Cartan inertia/pure sign、inflation–restriction、全复合j saturation、幂次/号和式3、finite étale lift、不零norm与uniform j²(j²+v²) height。根独立29阶BigInt Bareiss重算四resultant且每步整数整除，d19因子完整trialprime和Legendre符号PASS；仅固定原系数除点fiber证书，无原p扫描。其余r类及绝对p界仍未闭合。

本次实际同步：run48167530304/job148523064303 actual git pull --rebase：公2026-12-09T17:45:15Z已读2c6144ae9fc2327bf9a1d05be2053a25b54414b5，私2026-12-09T17:45:22Z已读43da7a236616d001e07fe25c394952883c8cffb5；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
