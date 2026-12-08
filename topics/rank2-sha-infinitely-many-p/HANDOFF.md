# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1335-e6ad2476a3e0.md](notes/2026-12-08-handoff-before-R1335-e6ad2476a3e0.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

原固定 E24/E−648 与参考 E−8、E−72 的 Heegner 比，在普通与惰素处都已接到通常主部；未闭的是同一原一阶导数在无穷素数处非零。固定 K=Q(√−7) 的 ±506 曲线族仍保留原整阈值，不能用被抵消的首位代替。新高斯 D4 族的单位与分支比较仍须补至高秩曲线的原类。

本地终端离线时已证明的完整源稿以 GitHub 文本接口保存；本工作流只把指定完整正文及链接移入 results，并逐条正常 git pull/rebase/commit/push。R1315 的八件完整本地备份尚待恢复后提交，不能用摘要重造。恢复时须把最新远程索引、日志与所有实际同步回执合入原待提交稿，不可用旧备份覆盖后续登记。可重建 Git 元数据此前移到内存目录；工作文件及备份仍保留在原工作目录。

## 本次继续登记

### R1335：六个原矩的移动高指标带及完整首阶极限

精确定位随深度移动的高指标带，算出每一固定偏移的有限部与首阶极限，并证明可交换的统一尾项界。原球迹消去常数，高阶带合回同一原导数。[完整证明](results/R1335-the-moving-upper-band-and-all-fixed-offset-limits-of-the-six-heegner-moments.md)。

实际同步：2026-12-08 02:12:30 UTC，Actions run 47968879657 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e6ad2476a3e0334467227d340942c0dea46328cc**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1336：完整两位 Heegner 留数在固定覆盖上的最高系数

保留全部超奇有理部分、尖点系数与嵌套对数后，经真实微分迹把原两位检验化为固定次数多项式的指定最高系数。先前变动 Lang 同源也由一个固定覆盖替代。[完整证明](results/R1336-the-complete-two-digit-heegner-residue-at-one-fixed-two-torsion-target.md)。

实际同步：2026-12-08 02:12:33 UTC，Actions run 47968879657 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **f067935d1eb441fab5bfb681e2f49aa9a755f159**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1337：同一 Rankin 单位的两条塔及三个全局二阶类

真实椭圆单位全塔给有限角色的两个异常导数；已证的 Mazur–Rubin–Sano 公式进一步给三个实际全局二阶类，构成三维单位空间的一组基并合回原 graph 单位。原秩二扭分支的首导仍须另证。[完整证明](results/R1337-the-same-gaussian-rankin-unit-in-the-split-elliptic-unit-tower-and-its-two-exceptional-derivatives.md)。

实际同步：2026-12-08 02:12:36 UTC，Actions run 47968879657 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **ccda1ad8cb265beeafe138e96c13f12cc3ea901d**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1338：原比值的负有限部及正负素数幂读数

从同一真实第一壳证明负整数有限部、互补角分量的相反 Taylor 系数和正幂端点积分都读取原算术比值。三种参考最终非零，全部归一与极限误差严格；跨素数原分子非零仍开。[完整证明](results/R1338-the-negative-finite-parts-and-both-prime-power-heegner-readings.md)。

实际同步：2026-12-08 02:12:38 UTC，Actions run 47968879657 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **f88c96172fabb81420b40ffececb82f2d6fc5eb0**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1339：由同一相对晶体 Frobenius 矩阵读取完整原留数

固定源椭圆族的两个整 Frobenius 列统一普通与惰素原周期，给完整模平方核、全局线性极阶界及严格特征零幂留数恒等式。指定最高系数现在使用真实固定晶体输入，非零仍须新的算术论证。[完整证明](results/R1339-the-complete-heegner-residue-from-one-relative-crystalline-frobenius-matrix.md)。

实际同步：2026-12-08 02:12:41 UTC，Actions run 47968879657 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **08f4fc5f6965c511ab17edd135f7ad93bac7e11e**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1340：高斯权一四分支的整正规化导子

由原 Galois 迹与 U_p 特征精确确定四支整 Hecke 像、正规化商与导子，区分整斜率差和倒 p 后的权参数。该导子控制分支分离代价，原 Euler 类的首次非零阶仍须另证。[完整证明](results/R1340-the-integral-normalization-conductor-of-the-four-gaussian-weight-one-branches.md)。

实际同步：2026-12-08 02:52:35 UTC，Actions run 47974307955 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e799df793ef8b4bbb63afc3d2473c5716834d5aa**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1341：原 Heegner 映射的两种 Frobenius 像及目标提升障碍

计算同一原映射两次 Frobenius 提升的完整两位差，并构造普通和惰素处的真实目标算术微分读数。全局提升障碍在所有大惰素处非零，原点有极点测试与完整 Serre 配对之间的边界比较仍须补齐。[完整证明](results/R1341-the-two-actual-frobenius-images-of-the-marked-heegner-map-and-its-target-obstruction.md)。

实际同步：2026-12-08 02:52:37 UTC，Actions run 47974307955 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **4fbae32146746f6b3e60119ab7e995a1415459a9**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1342：固定原 Heegner 展开的两种 Newton 斜率及共同分母

同一固定整数列的两类素数幂斜率精确读取原比值的零阶；互补角系数同时给出精确局部收敛半径与全局最大分母增长。后者在原导数全坏的反设下仍成立，故整体分母改进不能替代原跨素数非零。[完整证明](results/R1342-the-two-newton-slopes-and-the-common-denominators-of-the-original-fixed-heegner-germ.md)。

实际同步：2026-12-08 02:52:40 UTC，Actions run 47974307955 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **132d320a4696f6f709f228f3205b86e488836625**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 两次短暂恢复的实际同步与原件位置

以下实际拉取发生在登记工作流之前；推送遭非快进拒绝后已立即变基重试，随后执行器重连丢失当时的内存克隆，故现补记完整回执。它们均已检查根 README 与本课题 README；基线 blob 为 b9484a599d60e395cafa7258690df32bca330fc2、b886e004cde6a04de19351954aca986d939db3bb。

- 2026-12-08 02:37:47 UTC；部分克隆后 git pull --rebase；本次已读 origin/main **f734c27f414d3be2dc193337f8edea53908add27**；两份 README 的 diff 均空。
- 2026-12-08 02:41:37 UTC；推送前 git pull --rebase --autostash；本次已读 origin/main **677541cbe2197dbce2bde387c34a3c3d30932f3e**；两份 README 的 diff 均空。
- 2026-12-08 02:41:45 UTC；非快进后立即 git pull --rebase --autostash；本次已读 origin/main **f59339433981c4faad7bab5b2683fa192fcdd35f**；两份 README 的 diff 均空。
- 2026-12-08 02:45:15 UTC；持久 Git 元数据部分克隆后 git pull --rebase；本次已读 origin/main **9295fc5a88db761dddae6c2dc7d9e017e5880b6d**；两份 README 的 diff 均空。

R1315 原件仍在工作目录 global-pending/R1315-publish，正式登记尚未完成。完整旧工作树已逐文件校验 5234 件后保存为 old-checkout-recovery/active-through-r1314-with-pending-20261208.tgz，大小 31992583 字节，SHA256 8f4bfe70819f20c29430ced6ee2d19cbae5e25a806566135928e296996375e30；原工作树已清理以释放空间。最新部分克隆的 Git 元数据已保存在 /workspace/scratch/6b80cebbbeaf/rank2-git-persistent/.git，指向 /dev/shm/rank2-sha-worktree；若内存工作树消失，应改 core.worktree 到持久的窄稀疏工作树并恢复 index 所指文件，不重写或丢弃可能未推的 commit。02:49 起执行器再次离线，继续用已授权文本接口保存完整源稿及 Actions 实际拉取/逐条推送。主目标未完成。

## 最新整数证书与规则复核

Actions run 47977655507 / job 147178948038 成功。2026-12-08 03:17:47 UTC 实际 git pull --rebase，已读 origin/main **aabdc9bb1af53023d6a97ce1ad402b1369d7bd8b**；相对已读 132d320a4696f6f709f228f3205b86e488836625，两份 README diff 均空。R1345 六曲线整数区间证书与十五个完整局部投影断言全部通过，脚本 SHA256 与完整日志回执已记入原证明源稿。执行器仍不可用，R1315 原件尚待恢复；继续用文本接口及实际 Git 工作流逐条登记。
