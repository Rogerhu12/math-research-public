# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1515-4b87c3723eb3.md](notes/2026-12-08-handoff-before-R1515-4b87c3723eb3.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1515：同一个有理临界值在两种约化下的通常Sha判据

在BKO原Z_p张量局部单位上，仅共轭真实Coleman系数而保留Hom槽的O线性，构造character为 bar(v)^p/v 的积分行。Cartier固定dlog使它模p等于原有限Kummer行；同一出版basic-element方阵给惯p处 v_p(c_p^+)≥2+dim Sha[p]。原648标点的固定导数数列T_p与此值严格等赋值，普通p则由CLS已出版定理控制：所有充分大p处v_p(T_p)≤3均足以通常有限，惯p更为主部零。Katz跨惯素数整除另给线性p规模上界，尚未给无穷p的常数三上界。[完整证明](results/R1515-one-rational-critical-value-for-both-reduction-types-and-the-full-inert-selmer-bound.md)。

实际同步：2026-12-09 10:09:04 UTC，Actions run 48278085029 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **4b87c3723eb32f1059dcbf05ff595556551d6bc1**；相对前次已读提交，根 README 与本课题 README diff 均为空。
