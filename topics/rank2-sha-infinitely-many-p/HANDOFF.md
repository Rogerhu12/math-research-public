# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1560-supplement-d30c11972d42.md](notes/2026-12-08-handoff-before-R1560-supplement-d30c11972d42.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1560补证：Usual Selmer equality on the bounded nontrivial Heegner character and its p-layer

对同一无界研究p，真α槽usual Sel_p(L)=kU，ramified p层Sel_p(L′)=k[C_p]X，两域该α的整个usual Sha[p∞]皆零。全joint evaluation、原finite–singular值、prime-to-p q惯性局部误差均支付；α非平且变域，仍未给固定E/Q平凡槽上界。[完整证明](results/R1560-bounded-degree-native-heegner-traces-and-saturated-cyclic-orbits-at-unbounded-primes.md)。

实际同步：2026-12-09 22:06:44 UTC，Actions run 48416565338 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **d30c11972d424cf07c5e599dce36a9136589dc9f**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1561：The analytic tail and integral frame of the original Euler kernels

原native P₁扣全部真首圈极点后，在r=p^(-4/M)有完整tail界p^{δ−4(p−2)/M}，δ惯1普0。p>17,m≥2h时原矩阵h个最大负Smith精确保留pure-pole两指数，其余块有明确全norm上界。没有把两native符号合成一核或忽略反类log圈。[完整证明](results/R1561-the-analytic-tail-and-integral-frame-of-the-original-euler-kernels.md)。

实际同步：2026-12-09 22:06:47 UTC，Actions run 48416565338 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **36d951928bf5c9e605e231fccc7b239f849fdb01**；相对前次已读提交，根 README 与本课题 README diff 均为空。
