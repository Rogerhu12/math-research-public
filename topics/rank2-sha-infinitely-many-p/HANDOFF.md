# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1360-b3036b5f6e53.md](notes/2026-12-08-handoff-before-R1360-b3036b5f6e53.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

原固定 E24/E−648 与参考 E−8、E−72 的 Heegner 比，在普通与惰素处都已接到通常主部；未闭的是同一原一阶导数在无穷素数处非零。固定 K=Q(√−7) 的 ±506 曲线族仍保留原整阈值，不能用被抵消的首位代替。高斯固定曲线 C34 的原二维类及其首反循环判据已由 R1350 明确；同一原首导数在无穷素数处非零仍须证明。

终端中断期间通过 GitHub 文本接口保存完整原稿，Actions 逐条实际 git pull/rebase/commit/push。R1315 的八原件已逐字取回；[原证明](notes/2026-12-07-four-fixed-twists-and-the-four-degree-eight-cm-isogeny-norms.md)（d4af2bef）、[原整数脚本](scripts/check_odd_conductor_rows_at_253.py)（8312c22a）与[旧交接](notes/2026-12-08-handoff-through-r1314.md)（b38f04e7）已独立保存，待 253 整数证书成功后登记。共享索引和日志仅合并新增条目。

持久 Git 元数据为 /workspace/scratch/6b80cebbbeaf/rank2-git-persistent/.git，工作树为 rank2-sha-active；两处 core.worktree 覆盖均已修复。八原件在 global-pending/R1315-publish/，完整旧归档 old-checkout-recovery/active-through-r1314-with-pending-20261208.tgz 的 SHA256 为 8f4bfe70819f20c29430ced6ee2d19cbae5e25a806566135928e296996375e30。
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

实际同步：2026-12-08 04:55:16 UTC，原生终端完成窄稀疏工作树重建后实际 git pull --rebase origin main；本次已读 origin/main **cea494f6aab9fa03ee41960666d25fa231187095**，相对 0a06854fd2ef7d3f6808cabdb88ac75f4e5c77bc，两份 README diff 均为空。后续复制原稿时磁盘写满，原备份无损，改从完整原件读取并通过文本接口逐字保存。原证明回读已验证与本地原件完全相同，SHA256 93cad327391c2346f28431b89a9c937d4877d2af8d00c356ab731ab98fb56da1。

R1362 最新全文及 E5625 CI 附节已于 17de99e757400b52a74b51a64e135c30625f147a 保存，blob 7002a0de2dfce7914abb20cf80653d4d5ba08547；根与两独立审阅者均通过原单因子证明。R1363 已通过根与全局审阅；R1365 四真实单位对数的线性独立也已两方审阅通过，明确不推出二次行列式或估值上界。R1364 正核原完整权 p+3 CM 本征投影。

### R1362：原 E−648 通常主部的单广义权一因子判据

以固定 D′=E−200 为真实源，秩零参考 E5625 的独立整数证书完成归一。原一阶矩非零即迫 E−648 整个通常主部有限；完整旧环面与交叉消项把该矩化为仅一槽广义权一的超奇异配对，仍须证明无穷素数处非零。[完整证明](results/R1362-one-generalized-weight-one-factor-in-the-usual-selmer-test-for-e-minus648.md)。

实际同步：2026-12-08 05:00:32 UTC，Actions run 47990833606 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **0bd4446b406dbf8b95f3f1faa90cfe6f45edc761**；相对前次已读提交，根 README 与本课题 README diff 均为空。
