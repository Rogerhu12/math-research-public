# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1355-f63c2095f928.md](notes/2026-12-08-handoff-before-R1355-f63c2095f928.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

原固定 E24/E−648 与参考 E−8、E−72 的 Heegner 比，在普通与惰素处都已接到通常主部；未闭的是同一原一阶导数在无穷素数处非零。固定 K=Q(√−7) 的 ±506 曲线族仍保留原整阈值，不能用被抵消的首位代替。高斯固定曲线 C34 的原二维类及其首反循环判据已由 R1350 明确；同一原首导数在无穷素数处非零仍须证明。

本地终端离线时已证明的完整源稿以 GitHub 文本接口保存；本工作流只把指定完整正文及链接移入 results，并逐条正常 git pull/rebase/commit/push。R1315 的八件完整本地备份尚待恢复后提交，不能用摘要重造。恢复时须把最新远程索引、日志与所有实际同步回执合入原待提交稿，不可用旧备份覆盖后续登记。持久 Git 元数据为 /workspace/scratch/6b80cebbbeaf/rank2-git-persistent/.git；rank2-sha-active 工作树待窄范围稀疏重建。八件原件目录为 /workspace/scratch/6b80cebbbeaf/global-pending/R1315-publish/。完整备份为 old-checkout-recovery/active-through-r1314-with-pending-20261208.tgz，31992583 字节，SHA256 8f4bfe70819f20c29430ced6ee2d19cbae5e25a806566135928e296996375e30。原源稿、脚本和归档逐字恢复；共享索引与日志只合并新增行。

R1354 已把高斯 $C_{34}$ 的有限权原椭圆单位送到固定二次 Brauer 目标。对每个充分大且完全分裂于 $\mathbf Q(i,\sqrt[4]{34/3})$ 的 $p$，两处对数非零。若通常主部无限，则非分歧端整深度至少三、分歧端至少四。R1358、R1360 已把前三位的原非分歧读数化为固定旧挠点的留数；R1361 已把原分歧坐标与 Coates–Liang–Sujatha 整幂级数 $H_P(0)$ 精确比较。三份完整源稿均已复核，待分别登记。仍需要在无穷多个不同 $p$ 处证一个实际深度低于阈值。[两个阈值及源稿](open.md#k-高斯有限射线单位的两个局部指数)。

R1357、R1359 两份完整源稿已通过全文复核和独立审计，待正式登记。固定立方曲线族上的两次 Cartier 回到同一原新形式，两个权一延拓保留唯一混合槽；分别不能提升以及七处两项抵消都没有给出原标量非零。

## 本次继续登记

### R1355：原交叉旧向量的完全消失与两条秩二曲线的混合二阶矩

完整旧角色线和逐 Hecke 范数层反对合证明交叉向量为零，使原二阶矩只剩两个一阶角导数的乘积，所有旧剩余层仍保留。实际模 p 混合测试来自权 p²+1 的驯模形式；选定系数和原投影的无穷素数非零仍未证明。[完整证明](results/R1355-the-crossed-old-vector-and-the-mixed-second-moment-of-the-two-rank-two-curves.md)。

实际同步：2026-12-08 04:08:29 UTC，Actions run 47984201154 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **f63c2095f928eec38e63d0b97dd0def5a45c220e**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1356：第二诱导域原类的精确偶阶与领先严格直线

直接对原旧测试使用轨道非平凡定理，证明其环面函数非零；等变普通 Selmer 复形在 z² 上为交替矩阵。若原通常 Selmer 维数为二，则原类的阶为正偶数且首非零项落在原严格直线；因此这两条分支的一阶导数确实消失，不能代替高斯方向的非零判据。[完整证明](results/R1356-the-parity-and-leading-strict-line-of-the-second-field-beilinson-flach-classes.md)。

实际同步：2026-12-08 04:08:32 UTC，Actions run 47984201154 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **fbcd023748387f6695ce2f511577135ed22aca6c**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1357：两次 Cartier 操作还原原新形式与完整超奇异标量

完整范数层与所有旧局部项给出两次 Cartier 的全部 Fourier 恒等式；通过原模参数化与显式单位 Cartier 系数，把原二阶矩写成固定模曲线上完整超奇异值和。外部系数、旧同源次数和分歧导数均保留；此完整和在无穷素数处非零仍未证明。[完整证明](results/R1357-both-cartier-operations-recover-the-original-newform-and-its-supersingular-scalar.md)。

实际同步：2026-12-08 04:35:40 UTC，Actions run 47987733230 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **c40c021a0153f0426e51eb8a908d758a7b4a5ca6**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1358：高斯有限权原单位的三个整数普通范数项

在原未分歧局部格中，真正连通核范数把模 p³ 判据精确压到 p−1、2p−2、3p−3 三个系数；给出完整不变微分换元和两项进位算子，并明确 étale 核的 Artin–Schreier 方程。没有把单项非零当成完整单位估值上界。[完整证明](results/R1358-the-three-integral-ordinary-norm-terms-in-the-gaussian-finite-weight-unit.md)。

实际同步：2026-12-08 04:35:43 UTC，Actions run 47987733230 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **66671b2d932837a9f8fe86b85f98ee7146c4c258**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 04:35:47 UTC，Actions run 47987733230 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **35c30405127b1cf0ad28ffe6968cb8e6854871df**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 04:35:55 UTC，Actions run 47987733230 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **6cb0492d9d45d36b58d2c92efb82cd7535b35f9f**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1359：两个权一超奇异 Hecke 扩张与完整混合对应分拆

原两条权一截面各有非分裂 Hecke 扩张，因而对每个足够大研究素数都不能提升到固定层的全局权一形式；但原四个完整配对中前三项为零，目标只在最后一项。同核与异核的全部有序同源对给出精确抵消，不能由单截面非零推出原标量非零。[完整证明](results/R1359-the-two-weight-one-supersingular-extensions-and-the-complete-mixed-hecke-split.md)。

实际同步：2026-12-08 04:35:58 UTC，Actions run 47987733230 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **0a47538919b2b40f37d3f990542226be4afba23c**；相对前次已读提交，根 README 与本课题 README diff 均为空。
