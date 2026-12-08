# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 需要一条固定秩至少二的有理椭圆曲线，在无穷多个不同有理素数处有整个通常 Sha 主部有限。固定有限族也足够。[截至 R1310 的完整交接](notes/2026-12-08-handoff-through-r1310.md)逐字保留此前的研究入口、完整回执及预留稿。并读 [open](open.md)、[GAPS](GAPS.md)、[results](results.md)。

## 通常主部与两个固定曲线族

对 $K=\mathbf Q(\sqrt{-7})$ 的 $d=\pm506$，正曲线秩至少二，负曲线秩至少三。R1252、R1262、R1264、R1269 给全通常 Selmer 的原整窗。正坏须 $m_{p+1}\in p^3$，负坏须 $m_p\in p^5$；任一在无穷惰素处失败即可。R1273 第一壳的一重根仍成立。55df1bac 的双根已由 a7a731e2 撤回，原留数分子必须保留因子 $A$。R1275 的特征零非消失、R1277 的 Coleman 矩和 R1281 的范数首值均保留各自的整阈值。

对 $E:y^2=x^3-648$（与秩二的 $E_{24}$ 三同源）、$B:y^2=x^3-8$、$A:y^2=x^3-72$，R1280–R1290 已将惰素处的完整原二阶杯积接到两张原模参数映射的 Heegner 比值 $F_p$。原分子的首导数在无穷素数上非零即够。R1300 给两处真实 Hecke 迹与全部正权系数的非递推性，仍容许个别素数上 $F_p$ 有二重零。R1301–R1306 的全超奇和、权二 Gram 读数、固定点参考量及完整首壳积分均保留原标记。问题仍是原指定读数的跨素数非零。

## R1307 的固定联络

在同一固定细水平模曲线的两张原模参数映射上计算全纯与混合两个联络的完整曲率，确定全部 CM 分量、混合极点及主部。三处完整环面的特征强迫匹配后固定 $A$-old 全纯投影在每个充分大惰素为零。R1303 保留了在三处分歧的四元数代数上的局部测试向量，原算术投影的比较仍开。[完整证明](results/R1307-cartier-curvature-of-the-fixed-pair-of-heegner-modular-maps.md)。

## R1308 的原首壳积分

原标记模参数映射的完整首壳积分分为代数对数边界与仍待定的正则迹。在每个二壳点，微分后的迹有非零留数；原导数是积分常数，其跨素数非零仍开。 各支切向由同一个 Gross–Hopkins 水平周期归一；对数分支的改变量在原零迹中抵消。[完整证明](results/R1308-the-algebraic-hecke-boundary-of-the-complete-first-shell-integral.md)。

## R1309 完整原立方导数的双步收缩变换

完整未平方的有向球面对数转化为一元解析算子。每次双步施行在端点差上额外给一个研究素数因子，逐层校正因而带确定精度收敛到原导数。第一位与有向双邻式相同，极限在无穷素数处非零仍待证。[完整证明](results/R1309-a-contracting-two-step-transfer-for-the-entire-native-cubic-derivative.md)。

## R1310 两个原测试与一个多项式 Wronskian

固定旧群两端的符号与两处真实零点把有向 Cauchy 首位化为有序 Wronskian。完整分母因子和原扭曲相位均保留，原值跨素数非零仍开。[完整证明](results/R1310-the-old-unit-sign-and-one-polynomial-wronskian-for-the-native-cauchy-value.md)。

## R1311 一个细化的四元数权切向读取完整原 CM 周期

在相应精细化根的整个谱簇上构造原权切向及完整周期。两个固定有限投影、右侧对合和原归一保留，首阶周期是否在无穷素数上非零仍开。[完整证明](results/R1311-one-refined-quaternionic-weight-tangent-for-the-full-native-cm-period.md)。

## 正在排队的原稿

R1312–R1314 已审，待从工作区原稿逐项登记。R1315 四固定扭曲原稿数学已审，证书复核与正式登记分开。R1316 已保存[同一原立方曲线在普通素数处的 Heegner 比及 Serre–Tate 矩](notes/2026-12-08-the-original-ordinary-heegner-ratio-and-fixed-serre-tate-moments.md)，提交 c1e00b58818ef5b1a2aab938addae3bd765ca8ad。坏通常主部在两种分裂型都迫使原一阶量消失；同时坏反设尚未导出矛盾。R1317 [普通 Frobenius 与权十四](notes/2026-12-08-the-canonical-ordinary-frobenius-and-a-weight-fourteen-form-for-the-original-heegner-residue.md)、R1318 [两个球周期极限](notes/2026-12-08-the-two-individual-spherical-period-limits-at-the-native-cubic-derivative.md) 已存独立源稿；R1319 原包所有旧测试的整族比较及 R1320 水平三同源分支、权十四整向量的非消失已互审，后者仍须读取指定原 CM 留数。逐项登记状态以正式 results 目录为准。

## 最近实际同步

完整逐次回执见页首归档。2026-12-08 00:20:29 UTC 实际 git pull --rebase --autostash 完成，本次已读 origin/main **03db30bb20c07b966f57dbcf7572c83447241d38**；根 README 和课题 README 相对 5048ff29 的 diff 均为空，blob 为 b9484a599d60e395cafa7258690df32bca330fc2、b886e004cde6a04de19351954aca986d939db3bb。下次实际 pull 不晚于 01:20:29 UTC。

补充实际同步：2026-12-08 00:22:55 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **53ec6030a3897697712c21d2c0bafe41506a66a5**，相对03db30bb两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-08 00:29:21 UTC 执行器恢复后重新blob:none部分克隆并完成实际git pull --rebase；本次已读 origin/main **2594379cf39bbdfadeea3e5d5b97803662333bb5**，两README相对已读固定blob b9484a59/b886e004差异均空。待推全文均另备份workspace；该次真实同步将在下一结论一并提交。

补充实际同步：2026-12-08 00:30:45 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **75c2da8354620ab949266f5c2605c9ff1cdc0b40**，相对2594379c两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-08 00:30:53 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **c109eebbdd52e688041201ef2d1a18c521714cdf**，相对75c2da83两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-08 00:37:05 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **5b9f37a55620c49cde3a0ab86b4f347064a20745**，相对c109eebb两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-08 00:37:16 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **15b3532e7b14d81f9286a108280ce51929108337**，相对5b9f37a5两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-08 00:39:07 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **a036ea9e84feb381d801f5ab669bd698294ef245**，相对15b3532e两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-08 00:39:17 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **015166bfe684f88593c0884729c4103634c81e71**，相对a036ea9e两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-08 00:39:29 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **fae484640ab617e42b4cd9d1a7b3a025418c7b42**，相对015166bf两README diff空。非快进时立即rebase重试。
