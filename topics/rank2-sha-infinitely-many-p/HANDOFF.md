# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1556-supplement-e92870a24d90.md](notes/2026-12-08-handoff-before-R1556-supplement-e92870a24d90.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1556补证：The integral modular-symbol measure and the two original Hessian entries

全部有限character及两Euler使CM归一MTT轴严格等同一双Katz测度推送；整行mod p⁴精确化为W0 mod p⁴及W2 mod p²。固定weight2的p²-cusp二次Fermat和读cyclotomic，W0/p²−(d/2)W2以同单位读原anti Hessian，未混同二者。[完整证明](results/R1556-the-modular-symbol-row-and-its-native-ordinary-conditions.md)。

实际同步：2026-12-09 19:57:39 UTC，Actions run 48391983315 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e92870a24d90fd9d223bb46c59152ee322cb1224**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1554补证：An integral ternary theta test with a varying imaginary quadratic field

原389模参数化在ss点的q-log权定义实际三元coset theta，全部定向、old trace、非optimal conductor升降和p^a Sturm窗均付清；任一系数非零迫通常有限，不需新twist秩一。局部Cartan权张满augmentation仍未证明全局theta非零。[完整证明](results/R1554-finite-layer-heegner-points-for-two-fixed-rank-two-curves.md)。

实际同步：2026-12-09 19:57:42 UTC，Actions run 48391983315 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **dbe4804b41a44957f508fb0f3d98817c124608fc**；相对前次已读提交，根 README 与本课题 README diff 均为空。
