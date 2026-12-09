# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1558-supplement-8d20f34bac6a.md](notes/2026-12-08-handoff-before-R1558-supplement-8d20f34bac6a.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1558补证：Every Cartan multiplicity coordinate lies in each primitive strict rational Selmer line

任意Galois-equivariant μ 都有两真实辅助素的norm、整descent和finite–singular公式，无须μ升精度；原坐标落每个primitive q-strict Selmer循环线，任非零即迫通常有限，先给有限Sha exponent共同下界。[完整证明](results/R1558-the-nonsplit-cartan-visibility-map-and-the-original-heegner-classes.md)。

实际同步：2026-12-09 20:57:42 UTC，Actions run 48403560891 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **8d20f34bac6a43001df3318165fa4ad6ce241d33**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1558补证：The exact transverse Cartan Kummer image and the common full Sha half-length

q处任μ的全部Kummer像恰为标准transverse条件；每个finite-artinian vertex用两辅助素直接付free cyclic line，完成stub半长度归纳。所有乘数坐标同被½len usual Sha[p^a]压低；ordinary深q原Ψ达等号，因此扩大Hom仍不能降低共同H_p。[完整证明](results/R1558-the-nonsplit-cartan-visibility-map-and-the-original-heegner-classes.md)。

实际同步：2026-12-09 20:57:45 UTC，Actions run 48403560891 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **bcbad337d2e8fcbc7e233f733c7d332604100b88**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1559：Fixed boundaries and weight-two readings of the original ordinary geodesic derivatives

固定tame Hecke projector给实际有限2-chain边界，逐simplex先除weight参数消去未知eigencocycle首导；深旧level integral ordinary control及forward父点均付。原signed geodesic首导准确为固定weight2 projective log配对，非零等价整个通常Sha主部有限。[完整证明](results/R1559-fixed-boundaries-and-weight-two-readings-of-the-original-ordinary-geodesic-derivatives.md)。

实际同步：2026-12-09 20:57:48 UTC，Actions run 48403560891 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **d3911785999dbd491b81663ef377966960f43322**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1557补证：One fixed even Euler kernel detects both ordinary and inert pole-lattice savings

单一固定B=v⁻²(D_Z²−1)⁻⁶Y在两类研究p的同一非零near-principal矩阵给精确负格：inert 5L降至≤3L，ordinary 4L降至≤2L，总允许分母节省(3+o(1))m²。完整低阶Hurwitz块回归保留非native单位，仍未闭合全部p的分母账。[完整证明](results/R1557-the-full-parent-trace-and-successive-cartier-returns-of-the-original-kernel.md)。

实际同步：2026-12-09 21:10:15 UTC，Actions run 48405967296 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b452e63a097c3ad3bd32f223a560d00c4b64038e**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1559补证：A definite CM point and the original ordinary quadratic coefficient

原K=Q√−3 CM点在definite B3有两个真标记且r_K²=(L1/L6)²/6；完整双轴Euler使其普通函数D_p准确二阶。两次有限Hecke在真正finite test columns逐项消常数和模p一阶，给原weight2 Fermat二次配对；两real inert标记处D_p=cH5H30有同一固定有理符号。[完整证明](results/R1559-fixed-boundaries-and-weight-two-readings-of-the-original-ordinary-geodesic-derivatives.md)。

实际同步：2026-12-09 21:10:18 UTC，Actions run 48405967296 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **277dbe54ff8a98941382cfa4f8ffdf08b18a2130**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1557补证：Sharp complex size of the same rational primitive minors

固定行窗最大原有理minor精确满足logΔ_m=−log4·m²+o(m²)。Chebyshev节点盒的正矩行列式下界经Cauchy–Binet回同一原矩阵，不在条目换实权；两核同阶真det比的复log为o(m²)，其算术仍需支付分母det的正Smith因子。[完整证明](results/R1557-the-full-parent-trace-and-successive-cartier-returns-of-the-original-kernel.md)。

实际同步：2026-12-09 21:18:33 UTC，Actions run 48407572982 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **1c276ea6f22096bf8980acef25c76a4888c7d8ab**；相对前次已读提交，根 README 与本课题 README diff 均为空。
