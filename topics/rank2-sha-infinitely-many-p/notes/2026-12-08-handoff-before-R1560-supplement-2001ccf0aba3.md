# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1560-supplement-7baf1628873d.md](notes/2026-12-08-handoff-before-R1560-supplement-7baf1628873d.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1560补证：Actual first Heegner derivatives in a fixed ring-class tower and at maximal CM orders

同一无界研究p批次，对固定F及任意预定有限多个惯素t，各固定t塔有无穷偶层的真实未扭q首导非零；亦有无穷新基本CM判别式在Hilbert基活。q处非平M角已去，底迹仍是显式Hecke标量乘原底类，未有与p无关的层数上界或全理想类迹非零。[完整证明](results/R1560-bounded-degree-native-heegner-traces-and-saturated-cyclic-orbits-at-unbounded-primes.md)。

实际同步：2026-12-09 22:26:24 UTC，Actions run 48420156114 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **7baf1628873d578a5a8331d32e5cfeddf97d5c65**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1562：The global old component and fixed flagged readings of the original theta kernel

原global Π四维old空间真Gram反演付两split flag投影，其study measure为原measure乘显式两平移多项式；c=−1仅增一阶。投影源在再插双incidence的三shell可非零，有限p^d块有真norm分离与双CM角；aux在深度后选，未将marked读取冒作unmarked原端点。[完整证明](results/R1562-the-global-old-component-and-fixed-flagged-readings-of-the-original-theta-kernel.md)。

实际同步：2026-12-09 22:26:26 UTC，Actions run 48420156114 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **9a6ea74bbf0e188f3209fac513d6a21b8dc3cf33**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 22:45 UTC 通道恢复后的续作

Actions run 184（48420156114；job 148718895255）已实际完成五条补证和R1562主文，逐条推送成功。最后实际拉取为2026-12-09 22:26:26 UTC的9a6ea74bbf0e188f3209fac513d6a21b8dc3cf33；末次登记提交5f8e8fc49afa7be555aa7427df16ae0a52caf27a。此前各次拉取与README差异为空的记录保存在上述交接归档链。22:45 UTC再次只核两README的blob，仍分别为b9484a599d60e395cafa7258690df32bca330fc2和b886e004cde6a04de19351954aca986d939db3bb，未重读不变正文。

22:27起的GitHub API配额限制已恢复，原生终端在22:35和22:45均于进程启动前报exec-server WebSocket 502。保持原生工作树/workspace/scratch/rank2-sha-root-2132；在终端恢复前按根README使用已授权的小文本API及执行真实partial clone/pull的Actions。私有QUEUE本课题仍为本会话进行中，未改动其他行。

继续登记限流期间冻结的完整稿：R1561的完整惯性角平方负整数值和有限Fourier精度；R1562的固定两辅助素数任意深flag投影；R1560的固定反圆塔全部充分高字符。原未标记范数13壳的精确Actions输出已报非零，待将数学读数和原端点传递分别写全。目标仍未完成：高字符的通常Sha、加标记读数、移位插值值和未投影的非零壳均须真正返回同一固定有理曲线的通常主部；不把这些非零性自行升级。

### R1561补证：The complete inert angular square and its actual negative-integer interpolation values

完整B_p(X,λ)双restricted插值及真实μ_(p+1)平均逐项给N_p(X−d)^2；X=0留下全部负整数值。原坏只杀常项并加各d精度，平均完整germ仍非零；尚需同一物理theta图的回传，不把负移当原端点。[完整证明](results/R1561-the-analytic-tail-and-integral-frame-of-the-original-euler-kernels.md)。

实际同步：2026-12-09 22:51:01 UTC，Actions run 48424497764 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **17d055aea312d294180a99bb8be1b3bc3a11231f**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1561补证：The actual analytic angular loss and the integral finite Fourier extraction of both orientations

真高度二torsion双盘上裸解析角乘子需rn量级精度，原p^(2n)不足。有限Weil相位的Teich筛与主单位Vandermonde可精确分离u^(d(p+1))，成本d+v_p(d!)并付有限Fourier最多一位；原H_m可用调制接口明确待核。[完整证明](results/R1561-the-analytic-tail-and-integral-frame-of-the-original-euler-kernels.md)。

实际同步：2026-12-09 22:51:05 UTC，Actions run 48424497764 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **7774aff4330c39d9982d79f802c6424372ea4876**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1562补证：Two fixed split primes at every flag depth and the full global old projection

同两固定aux任意深K0真Gram正交并显式投Π，所有分母固定。深度在p主同余类可任意大，既隔离任意长mixed norm块又使原投影有限jets回深1；marked后再次投影与原unmarked measure区别保留。[完整证明](results/R1562-the-global-old-component-and-fixed-flagged-readings-of-the-original-theta-kernel.md)。

实际同步：2026-12-09 22:51:08 UTC，Actions run 48424497764 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **fcdd846f64fac05f031429b7f4938f03c25debf1**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1560补证：All sufficiently high characters of the fixed anticyclotomic tower, with the entire finite torsion trace

原q首导及Heegner点在固定Z_t塔每个充分高χ非零，CV真联合约化付全部Hilbert与有限torsion迹，余有限投影以固定Hasse因子排零；同χusual Selmer为点线、Sha主部零。阈值依p,q；同超奇中心另有d_F²t^(2a)/4≥p−1，未付底层χ1。[完整证明](results/R1560-bounded-degree-native-heegner-traces-and-saturated-cyclic-orbits-at-unbounded-primes.md)。

实际同步：2026-12-09 22:51:11 UTC，Actions run 48424497764 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **997920d2da2d1b06f70bb250837afda1d7295d45**；相对前次已读提交，根 README 与本课题 README diff 均为空。
