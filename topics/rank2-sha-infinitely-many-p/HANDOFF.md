# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1567-supplement-b442518b39fd.md](notes/2026-12-08-handoff-before-R1567-supplement-b442518b39fd.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1567补证：The genuine divided CM Frobenius behind the native ordinary primitive

固定 E1 的实际 CM Frobenius 在双盖坐标上给 Δπw=wQ_p(w⁶)+κ_pw^p，含全局次数和 κ_p=(d_k−barπ)/p 的精确缺位校准；输入 primitive 是原同源的除 π 缺陷，仍未得无穷非零。[完整证明](results/R1567-wild-character-measures-and-the-original-theta-coefficient-sections.md)。

实际同步：2026-12-10 02:54:19 UTC，Actions run 48460154712 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b442518b39fd954197bd0ba440a1927e7a1df0bf**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1567补证：Both canonical Frobenius coordinates and the complete two-pole Cartier residue

同一 π 的整 reciprocal 分子给 Nπ=(1−Fπ)/(2p)=log L 的所需全部 jet；真实有理三挠点定 κ_p=Hq_p(2)/3。以完整分子/分母和通用 Witt 加法、有限指数构成仅0与∞两极的 Ψ_p，p>110 时完整 C_p²Ψ_p=y_p dt/t。仍保原225多项式，输入随 p 变，未宣称固定连接结论。[完整证明](results/R1567-wild-character-measures-and-the-original-theta-coefficient-sections.md)。

实际同步：2026-12-10 02:54:22 UTC，Actions run 48460154712 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **660236ee3f3957678556855929ea935d90d4bef6**；相对前次已读提交，根 README 与本课题 README diff 均为空。
