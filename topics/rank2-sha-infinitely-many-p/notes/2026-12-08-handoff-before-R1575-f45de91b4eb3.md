# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1574-supplement-b0f6e33bea85.md](notes/2026-12-08-handoff-before-R1574-supplement-b0f6e33bea85.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1574补证：The two fully marked toric old lines and their complete Mellin transforms

固定π144的两个有向旧向量具有完整ξ10与逆角色，7/13两实际Hecke值排除norm二次歧义，3处uniformizer亦已补齐。全signed分布除以偶层log后等真实F与reference unit；所有有限wild角色给原225/22500两因子的global toric period，未用rank-zero144替代。[完整证明](results/R1574-the-fixed-conic-and-marked-hecke-correspondences-of-the-original-angular-product.md)。

实际同步：2026-12-10 04:55:09 UTC，Actions run 48475543881 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b0f6e33bea85c1e3a9b99cc182e753930fa15d03**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1574补证：The full Cauchy differential and its marked away-prime Hecke equations

原全边界Cauchy微分的每个annulus residue等真实cylinder质量；away-Hecke方程保留每old state的mass修正。原F′精确读固定CM端点(∞,0)积分；各split辅助素给互异CM divisor的固定有理函数tuple，但其period仍服从同一Hecke标量。[完整证明](results/R1574-the-fixed-conic-and-marked-hecke-correspondences-of-the-original-angular-product.md)。

实际同步：2026-12-10 04:55:12 UTC，Actions run 48475543881 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **8665944c02f8d7d8fcba6ad01e8fedc6b56dc030**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1572补证：The split ordinary boundary and the same global Robert class

同一固定144有向旧向量给真ordinary有界边界；primitive row标记、双Euler、Gauss尺度及Artin逆向保留，整个Θ等unit倍原Hsieh ++系列。AH global localization注入与两真实regulator给augmentation DVR中z_Rob=UΘκ的全局类等式；首导和κ底层非零仍待证。[完整证明](results/R1572-the-four-ordinary-refinements-of-the-fixed-cubic-diagonal-class.md)。

实际同步：2026-12-10 04:55:15 UTC，Actions run 48475543881 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **a2015b7e69f068cca66306b68f1609c23456fa8e**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1573补证：All-size native lower bounds and one fixed prime support for the actual tail ideals

同一tail Hankel分子理想J_m(L)的native下界扩至所有m：whole Sha无限时v≥(1+v_pL)m²−O_p(m logm)，有限时为零。真一角seed与反对角分母证明所有m共用有限素支撑P(L)；外素与全部系数places保留。[完整证明](results/R1573-common-divisors-of-the-actual-rank-zero-reference-derivatives.md)。

实际同步：2026-12-10 04:55:18 UTC，Actions run 48475543881 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e521f62ffa1d3caf2b8ef4b56f1cfa3d29b1fad1**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1573补证：A quadratic upper bound from an actual cyclotomic pole of the native measure

原有界measure/log²在真有限阶非零值处的pole，经固定degree清极、Möbius Cauchy核与全秩Vandermonde，给同一原J_m(L)的logNorm=O_L(m²)。局部二次系数≤D_p²(1+v_pL−v_p(ζ−1)+1/(p−1))；D_p≤2p^k且普通inner-ball和实际分母均支付，尚无O(logL)统一上界。[完整证明](results/R1573-common-divisors-of-the-actual-rank-zero-reference-derivatives.md)。

实际同步：2026-12-10 04:55:20 UTC，Actions run 48475543881 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **ecdeea222c47139c337e4a4d41c0f8e1f92ca8e1**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### 恢复后的原生同步与当前接口

2026-12-10 05:01:49 UTC，主会话在 `/tmp/rank2-sha-root-0458` 的新部分克隆实际执行 `git pull --rebase origin main` 至 **1ecb37be67c35073376e2717a1b093ef8319a746**；相对 **ecdeea222c47139c337e4a4d41c0f8e1f92ca8e1**，根 README 和本课题 README diff 均为空。前次终端 session 输出中断没有被用作同步回执；此处为恢复后重新完成的实际拉取。

Actions 209 已逐条推送并由主会话完整读日志：R1574 的完整有向 toric/Mellin 与全部 Cauchy Hecke 方程、R1572 同一 ordinary 全系列及 global Robert 类等式、R1573 同一个 tail Hankel 理想的全阶 native 二次下界和全素二次上界均正式登记。当前继续控制二次系数随 L 的增长，以及 native tame=1 分量的真实 Fourier 能量；所有有限层非零和条件阈值均不作主目标完成。

原生非快进同步：2026-12-10 05:05:23 UTC 实际 `git pull --rebase origin main` 至 **9c64792750ca13c7f2f8949a340eb80dc87256f7**；相对 **1ecb37be67c35073376e2717a1b093ef8319a746**，根 README 与本课题 README 差异均为空。

### R1574补证：Exact primitive Fourier energy and uniform old-state frequencies on the physical shells

固定Brandt全空间的Ramanujan球估计给每个norm1旧态频率=均匀质量+O(hp^-h)，实际非零cylinder质量在各层精确有valuation−h。原toric Fourier全tame能量精确减去p^-2前层能量，故每大惯p、每h有某compatible tame分量的所有primitive wild共轭值非零；native tame=1份额仍未分离。[完整证明](results/R1574-the-fixed-conic-and-marked-hecke-correspondences-of-the-original-angular-product.md)。

实际同步：2026-12-10 05:05:48 UTC，Actions run 48476868926 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **32da831b760ccff532c834279be866bc4e68b8c8**；相对前次已读提交，根 README 与本课题 README diff 均为空。
