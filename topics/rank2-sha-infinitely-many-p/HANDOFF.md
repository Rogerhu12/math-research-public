# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1591-cc3d0b2c8459.md](notes/2026-12-08-handoff-before-R1591-cc3d0b2c8459.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1591：Ordinary derivatives of the fixed Rankin product

正密度普通研究素数的每一非平分量，两秩一因子的真研究素数圆分一导均非零，Rankin二导仅余平凡项原曲线二导。[完整证明](results/R1591-the-cyclotomic-derivatives-of-the-fixed-rankin-product.md)。

实际同步：2026-12-10 11:38:43 UTC，Actions run 48537416551 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **cc3d0b2c8459c45a0aed62813f952020ee181ede**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-10 11:38:47 UTC，Actions run 48537416551 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5e1d71035840f224336dfad40edc0ea74b3cd712**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-10 11:38:55 UTC，Actions run 48537416551 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **6f54531d90967dbab04bd544054ae751d1e5d77d**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1592：Sublinear bounds for the whole residual Selmer rank

在一列无界普通研究素数上，原Sel_p维数乘loglog p/p的下极限至多e^(−γ)/2。包含通常Sha可除贡献，未给绝对常数。[完整证明](results/R1592-sublinear-ranks-of-the-original-residual-selmer-groups.md)。

实际同步：2026-12-10 11:38:57 UTC，Actions run 48537416551 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **55dae979cc4f7227c3dfbdd0578cf4b35676b420**；相对前次已读提交，根 README 与本课题 README diff 均为空。
