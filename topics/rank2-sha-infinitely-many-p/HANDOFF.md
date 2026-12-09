# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1542-b10d446cdfdc.md](notes/2026-12-08-handoff-before-R1542-b10d446cdfdc.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1542：一条全局代数系数读取原普通四阶门

对原 $DG,J,J,J,J$ 在真实 connected $p^m$ 核做有限 Fourier 后取完整乘法卷积，得到反侧射线域中的代数数组 $R_m$。$h_p\ge4$ 时全部 raw residue 均在 connected 位整；在原 tame 权的单个固定剩余类 $r_m(0)$，若 $h_p<4$，则 $p^{m-1}r_m(0)\to A\ne0$ 且最终赋值恰 $1-m+v_p(A)$。非零来自真实本地 Frobenius 的非扭平移，它排除了二阶极在此单类读数中的偶然抵消。五个因子、四次平滑逆、全部 tame 和非unit residue 都保留；对侧位另有分母，复高度上界及乘积公式本身尚不能证明无穷研究素数非整。[完整证明](results/R1542-one-global-algebraic-coefficient-for-the-original-fourth-order-ordinary-test.md)。

实际同步：2026-12-09 14:34:41 UTC，Actions run 48325483459 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b10d446cdfdc946368a9c79bc637491392f6f79c**；相对前次已读提交，根 README 与本课题 README diff 均为空。
