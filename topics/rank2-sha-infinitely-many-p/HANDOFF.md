# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1566-supplement-64f14e8699c5.md](notes/2026-12-08-handoff-before-R1566-supplement-64f14e8699c5.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1566补证：All first-layer Weil graphs descend to a fixed integral old theta group

全 p+1 原 Weil 图以真刚化下降到固定旧整 theta 格上的有限 isometry 群；逐图核斜率在 p² 层精确为 θ 的同一原 wild 标记，保留矩阵相位和旧 2、3、5。单图/中心非零仍不能代替全部图原和非零。[完整证明](results/R1566-heights-and-galois-orbits-of-the-original-torsion-theta-values.md)。

实际同步：2026-12-10 02:50:30 UTC，Actions run 48459624265 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **64f14e8699c5ccb5493461b37392266dfc54df92**；相对前次已读提交，根 README 与本课题 README diff 均为空。
