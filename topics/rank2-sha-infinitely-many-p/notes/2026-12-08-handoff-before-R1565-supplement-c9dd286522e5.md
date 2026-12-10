# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1564-supplement-c1d7cc6c91b6.md](notes/2026-12-08-handoff-before-R1564-supplement-c1d7cc6c91b6.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1564补证：Every angular term in the genuine nonscalar return at 109

同一代数theta群的54态Fourier–shear全式精确返回三个原rank2端点，并保全部非六次角和两old坐标。切old的3×3正矩阵只在平凡角，p>109与目标非平角真整直和；尚需非平加权和的独立非零。[完整证明](results/R1564-fixed-rank-two-first-character-families-and-their-genuine-local-transfers.md)。

实际同步：2026-12-10 00:06:58 UTC，Actions run 48436709618 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **c1d7cc6c91b6c4e89d97874f1a4fca32f0463521**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1564补证：The full thirteen-translation space on two fixed rank-at-least-two curves

精确Actions模5联合约化证E81289两点独立，与原E37组成固定两曲；degree962完整13平移在μ6投影后恰两条真first labels，整restricted functions显式由原两N_p组成。无rankzero余槽；需实际原平移非零及新标的绝对Selmer比较。[完整证明](results/R1564-fixed-rank-two-first-character-families-and-their-genuine-local-transfers.md)。

实际同步：2026-12-10 00:07:02 UTC，Actions run 48436709618 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **23bf0b046987dc892f6c5e95ab7d804798280169**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1565：Cubic companion families and quadratic conditions on the original ordinary period

显式E225u²非挠点给每个参考中央值零，全部旧2/3/5、真三次角色方向与新split Godement conductor1因子均付，bad原E225迫整个变参考族二阶为零。可独立预置有限三次Frobenius与ramification；无限period的统一尾界仍需证明。[完整证明](results/R1565-cubic-companion-families-and-quadratic-conditions-on-the-original-ordinary-period.md)。

实际同步：2026-12-10 00:07:05 UTC，Actions run 48436709618 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **64ab0d6166177d9a8844e2b261e161929e0a75ea**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 原生恢复、完整登记与当前主缺口

2026-12-10 00:18 UTC 原生部分克隆恢复并实际执行 `git pull --rebase --no-stat origin main`，已读 origin/main **3fbf0048f515700cbb053d6c459f91a8535cc5d6**；相对已读 a3283b9105b9afb0180af7f17194fffb4042698c，根 README 与本课题 README diff 均为空。00:10 后终端暂失联，00:13 起 GitHub API 限流；期间持续用已保留文本推导，现恢复正常 git 写入。

注册190（run 48436709618 / job 148777322433）五项均成功：R1562 单列有界投影 f88ce307，R1563 的89统一锚 c1d7cc6c，R1564 全109返回 23bf0b04、完整13双曲线 64ab0d61，R1565 三次伴随族 dd8e9792。所有实际pull逐项回执已在本交接归档链。

本次请求191补入：原有理theta无限Hankel秩与连续minor；双曲线 E37/E81289 对所有充分大惯素的绝对通常Selmer比较；只增加一个split素的正秩三次伴随族。固定两曲线任一原端点无穷次非零足以完成，但该非零仍未证。ordinary侧唯一移动素的完整Godement权仍不能仅以有限Frobenius观测替代。89处低阶极点正用于构造有效非零行列式；全素成本与bad专有增量须在同一矩阵上比较。主目标继续进行，未宣告完成。

实际同步：2026-12-10 00:22:32 UTC，本机非快进后立即 `git pull --rebase --no-stat origin main`；本次已读 origin/main **978b126caf9490dee3caf71f331ccad800f5e4f0**，根 README 与本课题 README diff 均为空。

### R1563补证：Infinite support and infinite Hankel rank for the original rational ratios

真有理theta比值的任一native列不能为有限指数和：相同曲率的磁平移分开不可公度格，整CM旋转再由split有限theta群逐壳分离，迫原C成为B倍数而矛盾。给真实测度有限层support下界，未把无限support误当一导非零。[完整证明](results/R1563-fixed-rational-binomial-returns-and-smith-lattices-of-the-original-signed-derivative.md)。

实际同步：2026-12-10 00:23:00 UTC，Actions run 48439192553 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **13da03c58b4111782bbd3ea951af8e4f4504a91e**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1563补证：Consecutive nonzero original minors with polynomial weights

有界紧测度的多项式微分湮灭关系会迫有限support，故原序列无P-recursive关系。任一固定步长、移位、次数的连续Casoratian在所有充分大整数起点非零；起点尚未对形状给统一界。[完整证明](results/R1563-fixed-rational-binomial-returns-and-smith-lattices-of-the-original-signed-derivative.md)。

实际同步：2026-12-10 00:23:04 UTC，Actions run 48439192553 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **cdf9286d5fb9f187392f11c24c77410fbcd0ee36**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1564补证：Absolute usual Selmer comparison for both curves in the complete thirteen-translation test

真Q13先降K再降Q；Yang真split 37/13环带与全部旧因子、Kp原生成元、rankzero E1参照及k=2p^j逐项给所有充分大惯p上ordΓℒB=2ordXM_B。任一13原端点非零即固定两条rank≥2曲线之一通常主部有限；无穷p非零仍待证。[完整证明](results/R1564-fixed-rank-two-first-character-families-and-their-genuine-local-transfers.md)。

实际同步：2026-12-10 00:23:07 UTC，Actions run 48439192553 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **d72c0146c89a97546b57854841e5408b2e3fdbf8**；相对前次已读提交，根 README 与本课题 README diff 均为空。
