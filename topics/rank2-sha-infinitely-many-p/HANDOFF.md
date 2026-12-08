# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1444-supplement-e5b0d77c9fe1.md](notes/2026-12-08-handoff-before-R1444-supplement-e5b0d77c9fe1.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1444补证：两个固定Euler乘积的精确惯素半径与真实分裂损失

从原完整乘积构造F、G，在每个好惯素处原导数为零恰给半径至少一；若赋值为ν，两个半径分别精确为p^{−(2+1/(p−1))/p^{2(ν+1)}}及p^{−(2+1/(p−1))/p^{ν+1}}。两者有复单位圆自然边界。固定权一theta的变层Petersson范数给所有分裂赋值O(N^{2/3+ε})，从而F在分裂处零点被排除，且原private primes强迫分裂处log半径损失的和发散。没有把该损失忽略成全局容量证明；无穷研究素数的原导数非零仍待证明。[完整证明](results/R1444-a-fixed-rational-dilogarithm-series-for-the-original-frobenius-integrality-test.md)。

实际同步：2026-12-08 21:39:55 UTC，Actions run 48167620312 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e5b0d77c9fe1a1407418c7a9af4ea4ca3b9c1d52**；相对前次已读提交，根 README 与本课题 README diff 均为空。
