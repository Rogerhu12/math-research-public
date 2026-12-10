# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-10-before-one_four_cycle_probe_for_all_nontrivial_cubic_classes_supported_on_two_and_three-31d5478345bb.md](HANDOFF-archive-2026-12-10-before-one_four_cycle_probe_for_all_nontrivial_cubic_classes_supported_on_two_and_three-31d5478345bb.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生终端可用时优先git；中断时按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：one_four_cycle_probe_for_all_nontrivial_cubic_classes_supported_on_two_and_three

**R2119-one-four-cycle-test-for-each-nontrivial-rational-cubic-class-supported-on-two-and-three**（已证明）：[完整证明](results/R2119-one-four-cycle-test-for-each-nontrivial-rational-cubic-class-supported-on-two-and-three.md)。把移动正奇 v_q(j−1728) 的两探针输入推广到〈2,3〉内全部8个非立方类：2/4 用71、3/9 用239、6/36与12/18 用47。逐域证明 h_F=1、正单位及3域的2处额外类在指定探针均为平方；真实标记 π_q 的乘积符号为负且所有 q 为探针平方即使真实 E[3] Frobenius 为四圈，排除该原曲线每个 p>37，任 K、任分母。窄射线+逐新素Hilbert互反给任意奇数个任大活动素，并同时实现每行两立方类的精确 V；原分母和移位平方类无界。存在性末段的浅极样本不声称满足指定 p 的全部深极条件，表外类及不满足符号判据的原点仍未付。

根全文独立核对四域理想/单位/剩余符号：6域三个7素均主；12域2/3/5生成元的整性由理想估价证明；3域2处 degree-two β 类已纳入并在239杀掉。实际 resolvent、所有 q≥5 估价、每个可能 K 惰性、r=p 例外、圆锥逐步互反及精确 V 均逐式核过。全部是纸笔证明，无新数学运行；原两探针结果只作已登记引理，不重计。

本次实际同步：原生 actual git pull --rebase：公2026-12-10T05:04:03.655068+00:00已读dd7f676fc1f277e553669071295339e12cb86b3e，私2026-12-10T05:02:15.155952+00:00已读2af8d38bcad2264e0e9fc00d25d2f0470a67dff7；根/题/私根README blob核对无变；私QUEUE本会话进行中已核。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：density_zero_of_exceptional_moving_supports_in_each_fixed_noncubic_class

**R2119-density-of-moving-odd-shifted-prime-supports-in-every-fixed-noncubic-class**（已证明）：[完整证明](results/R2119-density-of-moving-odd-shifted-prime-supports-in-every-fixed-noncubic-class.md)。固定任意非立方类 a、S⊃{q:q|6a}及任意 n≥1，所有大小 n、max≤X 的移位正奇支撑 V 中，能容纳任一原非CM E、任一异常 p>37 的支撑比例趋零；每个好支撑同时覆盖其上全部原曲线/分母/K/p。用真实度一素标记、窄理想类及有限 S′平方类 H，射线商上的生成元单位作用先整体吸收，再对每个 β/I 联合探针得上密度≤|H|2^n(3/4)^m；先X极限后m极限，有限小p窗由gonality+Faltings支付。每个固定a有正密度 singleton 支撑真实承载无穷原 j，避免空计数。固定a/n及孤立剩余支撑仍未逐点解决，不是全局完成。

根全文核验：完全分裂素的全部三种实际标记均计数，度一素理想总量~Li(X)；在窄类条件下用 G_m/U⁺，仅对 β 存在事件作单位不变后提升至独立符号，未假装生成元独立。每对 β/I 的四分之一检测概率及空I的二分之一、有限H与2^n联合界、固定窗Faltings顺序逐式检查。singleton精确支持用非退化迹圆锥和单处互反，旧四圈计算仅作为已证引理。无新数学运行。

本次实际同步：原生 actual git pull --rebase：公2026-12-10T05:04:03.655068+00:00已读dd7f676fc1f277e553669071295339e12cb86b3e，私2026-12-10T05:02:15.155952+00:00已读2af8d38bcad2264e0e9fc00d25d2f0470a67dff7；根/题/私根README blob核对无变；私QUEUE本会话进行中已核。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：a_single_field_probe_and_an_absolute_trace_criterion_in_every_noncubic_class

**R2119-a-four-cycle-test-and-an-absolute-37-criterion-in-every-noncubic-class**（已证明）：[完整证明](results/R2119-a-four-cycle-test-and-an-absolute-37-criterion-in-every-noncubic-class.md)。任意非立方 a 的 F=Q(∛a)，把所有正范数平方且在2/3外估价偶的有限平方类 H 同时加入实根，再用复共轭 Chebotarev 选一个 r(F)≡23 mod24 杀掉 H。所有实际标记主理想、q/r均正及∏π_q符号负的原点统一有 p≤max(37,2√r)，与V的数目/大小、原分母/K无关；小p仅有限例外支撑。每条已实现 W 圆锥都有同一 r 的迹1余盘，真实点在该盘全 p>37 满像；窄射线+互反给任奇数个任大活动素、两对偶立方类真S4实例。固定r0=23还给所有23∤a的指定W整圆锥绝对37判据。余盘中的新点不替代未满足判据的任意原点，未计全局完成。

根全文核对：H含类群2扭并有正实代表；全域复共轭实际兼容cyclotomic与全部平方根；q|a总歧的偶估价不漏；trace1的两局部平方符号同时为负故每条已实现圆锥可弱逼近。Waterhouse1969 Th4.1(1)已开读，任意类群的射线主素与Hilbert单处互反逐项支付；不以点密度或近似替换原点量词。

本次实际同步：原生 actual git pull --rebase：公2026-12-10T05:40:30.233849+00:00已读bfd47ddb8b1a61a5590c33d746224d6407c895e9，私2026-12-10T05:02:15.155952+00:00已读2af8d38bcad2264e0e9fc00d25d2f0470a67dff7；根/题/私根README blob核对无变；私QUEUE本会话进行中已核。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

原生实际 git pull --rebase 已于 2026-12-10T05:41:51.121565+00:00 完成；已读 origin/main=6ad2322ecd5ddb3a23501eb5b89fc72b519b1f28，根与本课题 README blob 核对无变。
