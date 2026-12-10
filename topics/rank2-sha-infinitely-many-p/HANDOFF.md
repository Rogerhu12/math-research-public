# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1579-c23ea729584c.md](notes/2026-12-08-handoff-before-R1579-c23ea729584c.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1579：Both ordinary localizations of the fixed elliptic K2 class at 31

同一648旧标固定Ξ在31的第二ordinary regulator经connected-kernel真范数下降及W₂Fermat digit全19440项计算为unit；第一处已unit。全部惯性辅助p群层的两行P、Q皆群环unit，实际cup反Brauer行整满并split Kummer localization。底层同系数z_K∪η_K=−Q_K[v0]∪ν_a在每一p^a深本原；仍须控制不同的原BarT系数，未推出通常Sha上界。[完整证明](results/R1579-the-two-ordinary-localizations-of-the-fixed-elliptic-k2-class-and-the-original-elliptic-obstruction.md)。

实际同步：2026-12-10 07:04:39 UTC，Actions run 48492529300 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **c23ea729584c4b2401856a3cf80def93ddb3cb68**；相对前次已读提交，根 README 与本课题 README diff 均为空。
