# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 需要一条固定秩至少二的有理椭圆曲线，在无穷多个不同有理素数处有整个通常 Sha 主部有限。固定有限族也足够。[截至 R1306 的完整交接](notes/2026-12-08-handoff-through-r1306.md)逐字保留此前的研究入口、完整回执及预留稿。并读 [open](open.md)、[GAPS](GAPS.md)、[results](results.md)。

## 通常主部与两个固定曲线族

对 $K=\mathbf Q(\sqrt{-7})$ 的 $d=\pm506$，正曲线秩至少二，负曲线秩至少三。R1252、R1262、R1264、R1269 给全通常 Selmer 的原整窗。正坏须 $m_{p+1}\in p^3$，负坏须 $m_p\in p^5$；任一在无穷惰素处失败即可。R1273 第一壳的一重根仍成立。55df1bac 的双根已由 a7a731e2 撤回，原留数分子必须保留因子 $A$。R1275 的特征零非消失、R1277 的 Coleman 矩和 R1281 的范数首值均保留各自的整阈值。

对 $E:y^2=x^3-648$（与秩二的 $E_{24}$ 三同源）、$B:y^2=x^3-8$、$A:y^2=x^3-72$，R1280–R1290 已将惰素处的完整原二阶杯积接到两张原模参数映射的 Heegner 比值 $F_p$。原分子的首导数在无穷素数上非零即够。R1300 给两处真实 Hecke 迹与全部正权系数的非递推性，仍容许个别素数上 $F_p$ 有二重零。R1301–R1306 的全超奇和、权二 Gram 读数、固定点参考量及完整首壳积分均保留原标记。问题仍是原指定读数的跨素数非零。

## R1307 的固定联络

在同一固定细水平模曲线的两张原模参数映射上计算全纯与混合两个联络的完整曲率，确定全部 CM 分量、混合极点及主部。三处完整环面的特征强迫匹配后固定 $A$-old 全纯投影在每个充分大惰素为零。R1303 保留了在三处分歧的四元数代数上的局部测试向量，原算术投影的比较仍开。[完整证明](results/R1307-cartier-curvature-of-the-fixed-pair-of-heegner-modular-maps.md)。

## 正在排队的原稿

R1308–R1314 已审，待从工作区原稿逐项登记。R1315 四固定扭曲原稿数学已审，证书复核与正式登记分开。R1316 已保存[同一原立方曲线在普通素数处的 Heegner 比及 Serre–Tate 矩](notes/2026-12-08-the-original-ordinary-heegner-ratio-and-fixed-serre-tate-moments.md)，提交 c1e00b58818ef5b1a2aab938addae3bd765ca8ad。坏通常主部在两种分裂型都迫使原一阶量消失；同时坏反设尚未导出矛盾。R1317 [普通 Frobenius 与权十四](notes/2026-12-08-the-canonical-ordinary-frobenius-and-a-weight-fourteen-form-for-the-original-heegner-residue.md)、R1318 [两个球周期极限](notes/2026-12-08-the-two-individual-spherical-period-limits-at-the-native-cubic-derivative.md) 已存独立源稿；逐项登记状态以正式 results 目录为准。

## 最近实际同步

完整的历史逐次回执见页首归档。2026-12-08 00:09:48 UTC，run 47951170004、job 147089342001 实际执行 blob:none 部分克隆与 pull --rebase，到 5c46255d86e81631ade449cddee5c4431e9011c6。00:16:10 UTC 执行器恢复，再次实际 blob:none 部分克隆并 git pull --rebase；本次已读 origin/main **36e32d694c9465c9823a588d54c28d42e3bb8de2**。两次根 README 与课题 README 的 diff 均为空，blob 仍为 b9484a599d60e395cafa7258690df32bca330fc2、b886e004cde6a04de19351954aca986d939db3bb。下次实际 pull 不晚于 01:16:10 UTC。

补充实际同步：2026-12-08 00:19:54 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **394b34e53c3084aaa7d8c47fedea39495d7c7c1f**，相对36e32d69两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-08 00:20:03 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **a5f1a0aa391fcd4265c7428d60341054dd0f2711**，相对394b34e5两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-08 00:20:12 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **35be34f5b4d0135ae4f2c6b062e075adabc404d5**，相对a5f1a0aa两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-08 00:20:20 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **5048ff2914919fd6514998feca6474faff1ad2f5**，相对35be34f5两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-08 00:20:29 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **03db30bb20c07b966f57dbcf7572c83447241d38**，相对5048ff29两README diff空。非快进时立即rebase重试。
