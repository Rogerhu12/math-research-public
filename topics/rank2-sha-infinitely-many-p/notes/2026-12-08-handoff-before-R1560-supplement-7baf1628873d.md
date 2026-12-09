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

### 22:25 连续同步与新主文

本轮原生git restore仅恢复已另行成功提交的两份重复本地修改，随后实际git pull --rebase --no-stat成功；22:20复核最新已读origin/main为**85fd66844ccd5af06d2fb2676bd2da27c84b5dd5**，相对c0729f5092622e75746d8574a7f59694aebed9dd根README和本课题README的diff均空。run183三条已各自push，最后R1561主文为5ee7ef8fd088f5bb0654835ddf26fa151da040db。终端随后再offline，继续已授权小文本源及Actions实际partial clone/pull/push，不覆盖别的课题。

open已更新为d501bc5eda977a54ffe9f1376b3493a416b6b826（23778B），GAPS补入原矩阵余块、正规frame第一次除p、原Hecke输出与固定环类塔底迹四个明确任务。正登记R1561正period、真正regular frame和同一五场/原det剪切，R1559完整Hecke输出及两split轴，R1560固定塔真实未扭q导数；最新global双flag原Π投影为新R1562主文，留给audit_frontier继续。R1557约94KB、R1559本轮后也近95KB，不再加大；R1561和R1560仍有空间。全局独立上界或原常数跨p非零仍未完成，不能把新非平usual Sha消失或有限shell log²非零当作完成。

### R1559补证：The complete weight-two Hecke output and two split-axis markings

同一原W的全q展T_p(T_p+1)F=12S_p,2 Ha⁴ f225^(30)模p，所有n与p层及缺首列补项均付。两固定split axis在三shell给36相位log²2二差，完整非紧toric factor=(ℓ+1)/(ℓ+1+aℓ)，未将raw shell非零视作原Hecke像非零。[完整证明](results/R1559-fixed-boundaries-and-weight-two-readings-of-the-original-ordinary-geodesic-derivatives.md)。

实际同步：2026-12-09 22:26:14 UTC，Actions run 48420156114 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **38696942bca1d9f55e273af49937c46dd6a092a3**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1561补证：Positive-period differential identities for both original coefficient tests

固定整数插值在同p导数阶保两原系数任意p^k精度，并同读有界degree多项式测试；D₊=T−US₀完全去A且原weighted角精确有(p+1)因子。Gauss对照首带完整正负Smith可算，未赋原marked低块虚设满秩。[完整证明](results/R1561-the-analytic-tail-and-integral-frame-of-the-original-euler-kernels.md)。

实际同步：2026-12-09 22:26:17 UTC，Actions run 48420156114 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b656a76fa36a31a4ff4d9f5044cccfff542401bc**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1561补证：Both divided p-th derivatives at a genuine regular algebraic frame point

取z_j=KA^(Lj−1)及正period微分，原点Dt z=1，消除ambient K/t极点；两原值精确经D_j^p(D_jg)/(p+1)!及整数插值读回。显式普通t-PF式支付regular邻域，保原第一次除p，不把单槽条件升成全p-curvature零。[完整证明](results/R1561-the-analytic-tail-and-integral-frame-of-the-original-euler-kernels.md)。

实际同步：2026-12-09 22:26:19 UTC，Actions run 48420156114 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **ac55eee3d42a08db482f3da6ca1ba7ea2c76986f**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1561补证：Five fixed derivations for every first-circle multiple and the determinant-preserving shear

同五个真regular场至p⁵同时读所有1≤l<p原multiple，且全λ系数级保Pascal双边同det。惯第一竖场为b∂λ，原首剪切多项式保固定y₆非native单位；坏只给λ0本原角，未虚计全部multiple或λ为独立坏条件。[完整证明](results/R1561-the-analytic-tail-and-integral-frame-of-the-original-euler-kernels.md)。

实际同步：2026-12-09 22:26:22 UTC，Actions run 48420156114 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **349571c64b403fa9f0b938d747f9729da29524a2**；相对前次已读提交，根 README 与本课题 README diff 均为空。
