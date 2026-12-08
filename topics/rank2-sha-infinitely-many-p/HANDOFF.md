# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1316-bd26d098d85b.md](notes/2026-12-08-handoff-before-R1316-bd26d098d85b.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

原固定 E24/E−648 与参考 E−8、E−72 的 Heegner 比，在普通与惰素处都已接到通常主部；未闭的是同一原一阶导数在无穷素数处非零。固定 K=Q(√−7) 的 ±506 曲线族仍保留原整阈值，不能用被抵消的首位代替。新高斯 D4 族的单位与分支比较仍须补至高秩曲线的原类。

本地终端离线时已证明的完整源稿以 GitHub 文本接口保存；本工作流只把指定完整正文及链接移入 results，并逐条正常 git pull/rebase/commit/push。R1315 的八件完整本地备份尚待恢复后提交，不能用摘要重造。恢复时须把最新远程索引、日志与所有实际同步回执合入原待提交稿，不可用旧备份覆盖后续登记。可重建 Git 元数据此前移到内存目录；工作文件及备份仍保留在原工作目录。

## 本次继续登记

### R1316：原普通 Heegner 比与固定 Serre–Tate 矩

同一固定高秩曲线的原 Heegner 比在全部充分大普通素数处定义，并把通常主部无限接到原一阶导数及固定矩的整除条件；包含异常普通素数。跨素数非零仍待证明。[完整证明](results/R1316-the-original-ordinary-heegner-ratio-and-fixed-serre-tate-moments.md)。

实际同步：2026-12-08 01:43:44 UTC，Actions run 47964958573 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **bd26d098d85bc1a0bfd5eebfbcdd3f47757d751a**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1317：典范普通 Frobenius 与原留数的权十四形式

由真实普通 Frobenius 恢复惰素处原第三位，并用 Cartier 送入固定水平权十四空间。仍须读取指定原 CM 点的二阶系数。[完整证明](results/R1317-the-canonical-ordinary-frobenius-and-a-weight-fourteen-form-for-the-original-heegner-residue.md)。

实际同步：2026-12-08 01:43:48 UTC，Actions run 47964958573 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **4381f9266a46d4dffb453d69f0b9ed4c189287b0**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1318：原立方导数的两个独立球周期极限

两个完整有向球周期分别收敛至原切向周期，原零常数项保证旧截口无关；共同实相位不提供符号或原和的非零性。[完整证明](results/R1318-the-two-individual-spherical-period-limits-at-the-native-cubic-derivative.md)。

实际同步：2026-12-08 01:43:51 UTC，Actions run 47964958573 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **ddd3aa4f3efe494d539d6ecca31595c0947853b4**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1319：同一原立方包的全部旧水平测试

所有固定旧水平测试的算术首导数都是同一个原导数的明确倍数。辅助分裂素数十九的零首项能读回更高切向，但未提供新的独立非零行。[完整证明](results/R1319-all-tame-old-tests-on-the-same-cubic-packet-give-one-arithmetic-first-derivative.md)。

实际同步：2026-12-08 01:43:54 UTC，Actions run 47964958573 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **41d8b67d3d0c89b42fbc6d7201692ae4062d8953**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 01:43:58 UTC，Actions run 47964958573 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **4ca541ea9da688c72a9ab484805a512e3db12015**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1320：水平三同源分支与权十四全局向量

完整水平三同源分支的原 CM 主部差为零，而所得全局权十四形式在充分大惰素处非零。指定原系数的非零仍未由全局非零推出。[完整证明](results/R1320-the-horizontal-degree-three-branch-and-the-nonzero-global-weight-fourteen-output.md)。

实际同步：2026-12-08 01:44:06 UTC，Actions run 47964958573 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **14b54a4ed2d600222900c8413ddf056391e54d1f**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1321：普通 Heegner 商的零权函数与 CM 特征

同一原商导数是完整 Igusa 零权亚纯函数在原 CM 点的值，真实 Hom 特征与张量分量均确定。全尖点芽含无穷维固定对数，单个原 CM 值的算术比较仍开。[完整证明](results/R1321-the-ordinary-heegner-quotient-as-a-weight-zero-function-and-its-cm-character.md)。

实际同步：2026-12-08 01:44:09 UTC，Actions run 47964958573 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5b0cf448bedcc56a9c0b02e08e4ded75c19332ea**；相对前次已读提交，根 README 与本课题 README diff 均为空。
