# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1360-b3036b5f6e53.md](notes/2026-12-08-handoff-before-R1360-b3036b5f6e53.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

原固定 E24/E−648 与参考 E−8、E−72 的 Heegner 比，在普通与惰素处都已接到通常主部；未闭的是同一原一阶导数在无穷素数处非零。固定 K=Q(√−7) 的 ±506 曲线族仍保留原整阈值，不能用被抵消的首位代替。高斯固定曲线 C34 的原二维类及其首反循环判据已由 R1350 明确；同一原首导数在无穷素数处非零仍须证明。

本地终端离线时已证明的完整源稿以 GitHub 文本接口保存；本工作流只把指定完整正文及链接移入 results，并逐条正常 git pull/rebase/commit/push。R1315 的八件完整本地备份尚待恢复后提交，不能用摘要重造。恢复时须把最新远程索引、日志与所有实际同步回执合入原待提交稿，不可用旧备份覆盖后续登记。持久 Git 元数据为 /workspace/scratch/6b80cebbbeaf/rank2-git-persistent/.git；rank2-sha-active 工作树待窄范围稀疏重建。八件原件目录为 /workspace/scratch/6b80cebbbeaf/global-pending/R1315-publish/。完整备份为 old-checkout-recovery/active-through-r1314-with-pending-20261208.tgz，31992583 字节，SHA256 8f4bfe70819f20c29430ced6ee2d19cbae5e25a806566135928e296996375e30。原源稿、脚本和归档逐字恢复；共享索引与日志只合并新增行。

## 本次继续登记

### R1360：第三类核把高斯移动 étale 轨道化成固定旧点留数

特征零 sigma 核在每个非零 étale 核点只有指定简单留数；Teichmüller 权的完整截断给任意有限精度的读数公式。原模 p³ 三项因此只需固定旧分点与原点的完整留数，不再输入移动 p 分点坐标；完整和的无穷素数非消失仍待证明。[完整证明](results/R1360-a-third-kind-kernel-eliminates-the-gaussian-etale-orbit-to-every-finite-precision.md)。

实际同步：2026-12-08 04:36:02 UTC，Actions run 47987733230 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b3036b5f6e53f35be326afdd8fed78bfe1852156**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 04:36:06 UTC，Actions run 47987733230 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **9efc69b0533c8023fc530ae5f928a512a69062f4**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 04:36:15 UTC，Actions run 47987733230 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **d330944bc3f45c288660a5de64d2f544391a2e97**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1361：高斯有限单位的分歧坐标与原单素函数零点值

真实分歧局部对数格、整数有界测度和有限 Gauss 因子证明原 Kummer 深度等于 CLS 单素级数 H_P(0) 的估值；下降中心是参数 p。通常 Selmer 余秩 s 迫此深度至少 s，并以模 p^(s+r) 比较原经典临界值；仍需无穷素数的严格上界。[完整证明](results/R1361-the-ramified-coordinate-of-the-gaussian-finite-unit-and-the-one-prime-value-at-zero.md)。

实际同步：2026-12-08 04:36:28 UTC，Actions run 47987733230 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **3527486c72a8c14be6a9818addb6bc1008848654**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 最新计算与待登记原稿

实际同步：2026-12-08 04:38:58 UTC，Actions run 47988151675（job 147213562258）在 blob:none 部分克隆中实际 git pull --rebase origin main；本次已读 origin/main **0a06854fd2ef7d3f6808cabdb88ac75f4e5c77bc**，相对已读 3527486c72a8c14be6a9818addb6bc1008848654，根 README 与本课题 README 的 diff 均空。

[原 E5625 整数证书](scripts/certify_e5625_fixed_reference.py) 在同一 run 成功。2500 项与完整两尾给 f(i/√24300)∈(8.803412120348,8.803412120349)、L(1)∈(2.992447285264,2.992447285265)；Fricke 固定点先确定符号为正。源码 SHA256 f88e7262e2634840fb975098f87871dd4759db9ae199970ea448b3bcf1b14996，系数 SHA256 20348df7a55ea4449f0ecfd66e5c19c245bdf6aeba95a31eda78512a217b17f5。完整算法及归一并入 R1362 原单源证明；此为实际秩零参考证书，不是跨无穷素数的证据。

[原单源一阶矩](notes/2026-12-08-one-generalized-weight-one-factor-in-the-usual-selmer-test-for-e-minus648.md) 已保存并正在独审；[原未分歧单位的精确二元测度](notes/2026-12-08-an-exact-two-variable-eisenstein-kronecker-moment-of-the-original-gaussian-etale-local-unit.md) 已两方独审通过，均待正式登记。后者保留真正有限 Teichmüller 特征，不能换成解析负权。

04:41 UTC 终端短暂恢复，已逐件确认 R1315 八原件及上述 31992583 字节备份仍在。Git 主配置 core.worktree 已改为 rank2-sha-active，指针已写；另一个 config.worktree 覆盖此前仍指 /dev/shm/rank2-sha-worktree。修正该覆盖并重建窄稀疏工作树的下一命令因连接再次失效而未获执行确认；没有新增本地 pull 成功回执。恢复后先核这两配置，再恢复原件。
