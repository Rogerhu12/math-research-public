# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1426-e97f2b29dedb.md](notes/2026-12-08-handoff-before-R1426-e97f2b29dedb.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1426：同号角族全盘消失与同一原始 theta 对的两个半首导

已证同一原始 theta 对的同号角族整个野圆盘投影为零，两个单对数投影各自精确给出原首导的一半；无须额外二次范数掩码，原首导非零仍未证。[完整证明](results/R1426-the-same-sign-angular-family-and-the-two-half-derivatives-of-one-primitive-theta-pair.md)。

实际同步：2026-12-08 17:36:01 UTC，原生终端 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e97f2b29dedb1d17aab0527169a5a04784a3f183**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 17:36:12 UTC，原生终端 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **0b40ffaa0bea8c186474bc0f194bd25728e37558**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1427：两个秩一 Gaussian 补全的原始惯性增广非零

对固定 E405、E10125，证明所有充分大的好惯素数处原始有界 signed 商的增广非零；完整证明保留深三球模 p 检测、辅助环类轨道和同一局部 signed 生成元下的有界全函数比较。尚不等于原秩二非线性测试的非零。[完整证明](results/R1427-nonzero-primitive-inert-augmentations-for-the-two-rank-one-gaussian-completions.md)。

实际同步：2026-12-08 17:36:22 UTC，原生终端 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **6931f6bf8e011d1adf98fdaa23d69d53f0105462**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1428：原始三线性参考单位与实际两周期的精确相对中心值

构造固定原始秩零参考，在整个 t 区间给出确定单位同余；以一般 Ichino 公式保留真实退化因子和完整周期，精确比较原两周期的平方。正文已修正特殊经典层级定理的适用范围。[完整证明](results/R1428-a-primitive-trilinear-reference-unit-and-exact-relative-central-values.md)。

实际同步：2026-12-08 17:36:33 UTC，原生终端 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e566a06026145c80865aaccd9f27b8b4cf94727b**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1429：实际两周期的未平方相对符号与无抵消定理

已证在 12|n 的完整适用区间内，实际两周期满足未平方交叉恒等式，参考比为 1 mod p；同号和无抵消，且各自估值之两倍等于原秩二对角值估值。无穷多 p 的估值恰为二仍未证。[完整证明](results/R1429-the-unsquared-relative-sign-and-no-cancellation-of-the-two-physical-periods.md)。

实际同步：2026-12-08 17:36:43 UTC，原生终端 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **0ba3c524d31dd0901170c5fa6c318886ffa5081e**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 当前继续位置

最短未证命题仍为固定两行原首导在无穷多个惯素处不同时为零，允许任意有限估值。R1429的估值等式只在其明确的 $12\mid n$ 区间使用；非抵消已证，横向非零未证。全局代理继续检查genus对数微分的实际proper de Rham类；文献代理继续原Gaussian奇邻的整个非线性核与真实秩一输入；审计代理继续原高中心值的研究素位控制。

当前原生部分克隆：`/workspace/scratch/6b80cebbbeaf/rank2-sha-recovered-1717`。根统一git操作，代理在各自唯一笔记写完整推导。私有QUEUE既有本会话“进行中”状态仍有效。

实际同步：2026-12-08 17:38:51 UTC，原生部分克隆实际执行 git pull --rebase origin main；已读 origin/main **4bbd7fb26da4eca5c786c5c75edd4e2b932f3ae8**，根 README 与本课题 README 相对前次已读提交 diff 均为空。

### 完整奇邻原对数矩

已证同一个完整奇邻向量上未额外投影的原log矩非零：有理u=δj在2处给负号、在p处使log变号，两个实际秩一分量的原矩因此精确同号相等，总矩为任一分量的二倍。尚需比较传回原偶行的整个分段非线性核。[全部证明](notes/2026-12-08-the-nonzero-full-logarithmic-moment-on-the-odd-translate-with-both-rank-one-components.md)。根已核原signed分解的BHKO定义4.6与命题4.7。

实际同步：2026-12-08 17:39:53 UTC，原生部分克隆实际执行 git pull --rebase origin main；已读 origin/main **f86d3c996c6075aabf2d44acf430453d0a5675e0**，根 README 与本课题 README 相对前次已读提交 diff 均为空。

实际同步：2026-12-08 17:40:04 UTC，原生部分克隆实际执行 git pull --rebase origin main；已读 origin/main **80e31894d1a4564ff548623fd2eb072fc3ca85d6**，根 README 与本课题 README 相对前次已读提交 diff 均为空。

### R1430：同一完整奇邻向量的两个秩一分量与原对数总矩非零

已证同一个完整奇邻向量上未额外投影的原log矩非零：有理u=δj在2处给负号、在p处使log变号，两个实际秩一分量的原矩因此精确同号相等，总矩为任一分量的二倍。尚需比较传回原偶行的整个分段非线性核。[完整证明](results/R1430-the-nonzero-full-logarithmic-moment-on-the-odd-translate-with-both-rank-one-components.md)。

实际同步：2026-12-08 17:40:15 UTC，原生终端 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **68c9d5de4688a6dde1a49135d937a64edff61a87**；相对前次已读提交，根 README 与本课题 README diff 均为空。
