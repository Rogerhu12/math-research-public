# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-moving_cubic_joint_depth.md](HANDOFF-archive-2026-12-08-before-moving_cubic_joint_depth.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：moving_cubic_joint_depth

**R2119-the-coefficient-contact-and-all-pole-depths-in-a-moving-two-division-cubic**（已证明）：[完整证明](results/R2119-the-coefficient-contact-and-all-pole-depths-in-a-moving-two-division-cubic.md)。真实 $F_t=\mathbf Q(\theta),\theta^3+t\theta^2-t=0$ 中，$p\parallel t$ 的两个显式普通单位 $1\pm\theta$ 在 $p$ 的两级对数独立，实际普通单位映射全深度单射。$t$ 奇且 $9\mid t$ 时，实预解式的显式单位亦有恰一阶 $p$ 对数，免去两域的单位深度前提。对非整原 $J$ 令 $g_p=\lfloor v_pJ/3\rfloor,\ b_p=\min_{q\mid\mathrm{den}J}v_p(-v_qJ)$，证明 $g_p\le v_ph_k$ 或 $b_p\le v_ph_F+v_ph_k$，以及全部实际层乘积整除 $h_Fh_k$；如 $p^2\le t\le p^3$，充分大 $p$ 不容同时 $g_p\ge4,b_p\ge10$。全选定首层乘积在 $g\ge G,b\ge B\ge G$ 时 $\ll t^{1/G+2/B}\log(2t)^{1/G+2/B}$。另对积分 $J,v_2J\ge8$、任 $t\ge4$，自动 own 正非三接触且无条件 $v_pJ\in\{1,2\}$，故所有 $p>37,p\parallel t$ 满像；$t$ 奇或 $3\nmid v_2t>0$ 自动满足二处前提。$J=256t^2$ 的真实同域非平方 $c_4$ 族达到赋值2。任大 $t$、最低分母/接触及二处S-unit余支仍保留。

root逐字核175831f31a6b9a4c1c2c116a9fab51e8981a3b7a、91a7dd1605e3bbf93f3d5dc14fa7d4f39bce2066、98eb4a60a080306d19b823e71076217aca39083c；核两真实普通单位、unique dyadic place、root ideal阶与全实反射、Minkowski大小及全乘积分配。积分接触自动性由实际E2惯性与可分Hensel证明，不把dyadic S-unit当ordinary；新例只证实际范围非空及接触达界，不冒充原异常实例。同时纠正旧p8同M两三次式消费者的过时范围：R2054先已使非整全空、整支绝对有界；root重读R2054、R66§2及Furio–Lombardo作者稿Th1.5，保留独立算术等式，不计该旧支新增首层覆盖。

本次实际同步：run48167530304/job148237760027 actual git pull --rebase：公2026-12-09T10:50:04Z已读9ce48aa0d6034685982b27b02fbced493e24b676，私2026-12-09T10:50:11Z已读b07b0c1d66cc8cab45347bb40fc3aebfbca5f74c；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

旧覆盖纠正：results/R2119-the-exact-coefficient-prime-denominators-of-two-diagonal-cubics.md 已在页首先行及末节明确p8同M且[J]=p/p²原非整支由R2054全空、整支已绝对有界。GAPS两处及open相关旧残留已更正，算术深度等式和素值型保留而不计新增首层覆盖。

## 本次完成：moving_cubic_joint_depth

**R2119-the-coefficient-contact-and-all-pole-depths-in-a-moving-two-division-cubic**（已证明）：[完整证明](results/R2119-the-coefficient-contact-and-all-pole-depths-in-a-moving-two-division-cubic.md)。真实 $F_t=\mathbf Q(\theta),\theta^3+t\theta^2-t=0$ 中，$p\parallel t$ 的两个显式普通单位 $1\pm\theta$ 在 $p$ 的两级对数独立，实际普通单位映射全深度单射。$t$ 奇且 $9\mid t$ 时，实预解式的显式单位亦有恰一阶 $p$ 对数，免去两域的单位深度前提。对非整原 $J$ 令 $g_p=\lfloor v_pJ/3\rfloor,\ b_p=\min_{q\mid\mathrm{den}J}v_p(-v_qJ)$，证明 $g_p\le v_ph_k$ 或 $b_p\le v_ph_F+v_ph_k$，以及全部实际层乘积整除 $h_Fh_k$；如 $p^2\le t\le p^3$，充分大 $p$ 不容同时 $g_p\ge4,b_p\ge10$。全选定首层乘积在 $g\ge G,b\ge B\ge G$ 时 $\ll t^{1/G+2/B}\log(2t)^{1/G+2/B}$。另对积分 $J,v_2J\ge8$、任 $t\ge4$，自动 own 正非三接触且无条件 $v_pJ\in\{1,2\}$，故所有 $p>37,p\parallel t$ 满像；$t$ 奇或 $3\nmid v_2t>0$ 自动满足二处前提。$J=256t^2$ 的真实同域非平方 $c_4$ 族达到赋值2。任大 $t$、最低分母/接触及二处S-unit余支仍保留。 完整提升：积分普通单位行对每个 $r=v_p(t)>0,3\nmid r$ 无条件精确 $0<v_pJ\le2r$ 且非三倍；两真单位对数的首赋值 $r/3,2r/3$ 分数部分不同，使超界的原 $w$ 必为全局 $p$ 幂，违实迹刚性。$J=256t^2$ 每个 $r$ 都达界，故实际全部层满足 $a_p\le\lfloor2r/3\rfloor$、$N^3\mid t^2$；特别 $p^2\parallel t$ 的积分二层对任大 $t$ 全排，不声称例子达到异常层。

root逐字核e800c5be3b23facc9217f2c9f4a3d0630346cacf全部：Newton总歧三次、原惯性迫接触非三倍、trace-zero双对数的不同分数赋值、completed ordinary unit群单射及模p回降、原w content1或3。使用已核integral real trace rigidity，不删除dyadic ordinary前提；原始值J256t²在真实同域中达到v_pJ=2r，但不宣称它有任何异常p。全部非整预算及此前已修旧common-cubic范围保持，下一步仍须消费首层与一般域。

本次实际同步：run48167530304/job148237760027 actual git pull --rebase：公2026-12-09T10:50:04Z已读9ce48aa0d6034685982b27b02fbced493e24b676，私2026-12-09T10:50:11Z已读b07b0c1d66cc8cab45347bb40fc3aebfbca5f74c；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
