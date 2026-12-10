# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-RR1571-supplement-632e240fac0c.md](notes/2026-12-08-handoff-before-RR1571-supplement-632e240fac0c.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

实际同步：2026-12-10 04:19:22 UTC，Actions run 48471043426 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **632e240fac0c8254436cc5f6ea84cd9c83ff0d57**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1571补证：The genuine overconvergent angular differential and its CM cohomology component

对固定正密度惯性素数集，原完整角导数是真正严格邻域的过收敛尖形式。全q估计给唯一低斜率CM投影κF′f；余差在普通wide open有真实原函数，cup pairing精确读F′，尚未证明该配对跨p非零。[完整证明](results/R1571-fixed-multiplicative-eichler-coefficients-and-the-original-global-dwork-class.md)。

实际同步：2026-12-10 04:19:30 UTC，Actions run 48471043426 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b9a4451dc2f2dcf0646506b8801d38a4ef9dd3eb**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1572：The four ordinary refinements of the fixed cubic diagonal class

固定(f144,g300,g300)在三循环p的Castella类保Hsieh真实(10,81,1)、U10与trace。四refinement仅++之reversed分量达E225，底层类非零等价整个usual Sha有限；primitive Katz交叉乘精确比较原ordinary Hamilton一导，尚无跨p非零。[完整证明](results/R1572-the-four-ordinary-refinements-of-the-fixed-cubic-diagonal-class.md)。

实际同步：2026-12-10 04:19:32 UTC，Actions run 48471043426 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **010c5f1d4994233a30fdb8d65a0dbdb5ff773bfc**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1573：Common divisors of the actual rank-zero reference derivatives

真实a5625整数导数的整乘法区间gcd仅支于小惯性素数；椭圆函数V(2z)/V(z)^4排大q，真实Katz与Newton公式付精确惯性线性主项及O(√N logN)余量。仅为同一固定参考整块，未冒充单个或增长stride分母界。[完整证明](results/R1573-common-divisors-of-the-actual-rank-zero-reference-derivatives.md)。

实际同步：2026-12-10 04:19:35 UTC，Actions run 48471043426 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **037f0e710c599fa669eefd0cb6b086ebcafcb725**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### 源稿复核与终端状态

已逐字核读 Actions run 48471043426 的日志：登记提交依次为 `b9a4451dc2f2dcf0646506b8801d38a4ef9dd3eb`、`010c5f1d4994233a30fdb8d65a0dbdb5ff773bfc`、`037f0e710c599fa669eefd0cb6b086ebcafcb725`、`5a0fd2f46f37f4388d625298553a4aa42de612d3`。首次推送因远端前进被拒，脚本已立即实际 rebase 并重推成功；04:19:19 与 04:19:22 的两次真实拉取回执已连同两份 README 空差异保存在本页归档链中。

R1572 源稿与正式结果已同步澄清 Hsieh 记号：`c_l(gh)=max(c_l(g),c_l(h))=2`；张量惯性不变元计算确认 IIa 的 Euler 因子，实际旧测试 `(10,81,1)` 及结论保持。更正源稿提交 `911fce9fd16ffbbac3abc489c6a8f166e3cea5ab`，正式结果同步提交 `6513b2d063370c59b7bcc33577a9c89925fdedef`。

2026-12-10 04:23:40 UTC 的终端恢复探测实际失败（exec-server transport disconnected）；此探测不计为 git pull。按已读根规矩继续保存和登记小文本完整证明，并通过仍可用的 Actions 实际部分克隆、拉取、逐条推送。下一批包含真实常系数 Beilinson–Kato 导数、逐 Fourier 核同一性、固定 stride/整窗 Smith 因子，以及固定圆锥的原生最优嵌入与标记除子。主目标继续未完成。

### R1572补证：The transverse diagonal class on the fixed coefficient-144 Beilinson–Kato line

异号refinement在X=0整盘有真正恒定V144表示；每个global Taylor系数都落非零zBK,144的一维reversed线。其一阶系数恰原ordinary Hamilton导数乘非零regulator因子，固定生成元本身仍不强制该系数非零。[完整证明](results/R1572-the-four-ordinary-refinements-of-the-fixed-cubic-diagonal-class.md)。

实际同步：2026-12-10 04:25:34 UTC，Actions run 48471826777 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **ae736519475439cffe9662ba4dad286c756780c9**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1572补证：Equality of the two ordinary cubic kernels at every Fourier index

真实CM ideal共轭逐q补足Hsieh twisting，++ equal线与+- transverse线在V81、U10、ordinary、trace及f投影全过程相等，统一规范b_p=1。U10后q13是固定7-unit非零对数；尚未证其最终f144投影非零。[完整证明](results/R1572-the-four-ordinary-refinements-of-the-fixed-cubic-diagonal-class.md)。

实际同步：2026-12-10 04:25:36 UTC，Actions run 48471826777 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **25bfa17f6815f02ac90343fc8b3810ed0d66dfc3**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1573补证：The fixed-stride reference gcd and recovery from finitely many filtered derivatives

每一固定6倍stride先归并μ6，再以磁平移分离全部分量并在真实轨迹闭包上有限jets双有理恢复椭圆函数；得到实际同stride参考gcd的惯性主项和小素支撑。Cs、Ss依stride，未断言随研究p增长时统一。[完整证明](results/R1573-common-divisors-of-the-actual-rank-zero-reference-derivatives.md)。

实际同步：2026-12-10 04:25:39 UTC，Actions run 48471826777 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **df23afa87ada01a72d745df3ae9c97a9327e9cbf**；相对前次已读提交，根 README 与本课题 README diff 均为空。
