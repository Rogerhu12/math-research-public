# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1512-e96d3e45a143.md](notes/2026-12-08-handoff-before-R1512-e96d3e45a143.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1512：纯全纯值的通常Selmer下界及原648旧标上的两个显式余数

在真实Honda参数与原椭圆单位上构造积分全纯系数行；完整范数关系使这些行在指定深度与原有限Kummer行同余，故出版basic-element方阵给通常Selmer下界。两次Cartier下降及原90等分多项式的zeta值，把首四个Honda读数化为同一648旧标上的有限和；其中前两项无条件为零，后二项任一非零即推出整个通常 Sha 主部为零。高阶非零不能代替这两项；它们在无穷研究素数上不同时为零仍待证明。[完整证明](results/R1512-pure-holomorphic-selmer-bounds-and-two-explicit-residues-over-the-original-648-marks.md)。

实际同步：2026-12-09 09:56:39 UTC，Actions run 48275930401 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e96d3e45a143a849d20fccc6b4826b9eb9c29de9**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1513：原Hamilton余数的单一固定旧指数与真实深射线Kummer比较

原全旧射线上真实Hamilton余数因原全局单位与物理对合而为144次幂。若成功研究素数只有有限个，一致小矩尾界及有限CRT给正密度辅助素数，其余数阶整除仅由固定旧模数决定的 m/gcd(m,144)，该指数不依赖未知例外集合。另在原深辅助射线上，以真局部惯性和赋值满秩子式证明固定代数数的Kummer指标可独立任取，而原Hamilton指标已被原范数关系强制深整除。固定指数关系的零密度或原余数阶的实际下界仍待证明。[完整证明](results/R1513-one-fixed-old-exponent-for-the-native-hamilton-residue-and-its-deep-kummer-comparison.md)。

实际同步：2026-12-09 09:56:42 UTC，Actions run 48275930401 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5069d8bc321cab67116591e2d9150f9556e2045c**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-09 09:56:45 UTC，Actions run 48275930401 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **da5e4363f81adcbf40534f71d8abcbf140abf153**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 主线程逐字复核与当前续做（2026-12-09）

R1508–R1510 的 run **48272873453**、job **148194968408** 全日志已读；正式提交依次为 **4e8909e277c69b14c36485411240596f8d35b69b**、**8c05cb6440130df8f679673d7f47b4af3fcdbb7c**、**b09a7b33592d92080f42dd21ab9653a4c4be823e**。五次并发拒推后均实际立即拉取、变基、再正常推送，逐次 README 差异为空；完整拉取回执已在上方交接归档。三篇正式正文与三方全文审过的源稿逐字相符，仅相对链接基准改变。

R1511 的 run **48273408380**、job **148196813034** 全日志已读，实际 09:42:03 UTC pull **e33814ac18a7fbb70c70292d269a8d8fcdc5325d** 后，于09:42:06正常推出 **7132994ffb759e3c8f1da70cf664bcb2da2fa187**。正式正文与源 **20400323329e4932d5cce721962dbd2fa272d340**、blob **f1cd5c1602766ce29f1ea6b815012354b606fc62** 完整相符；原两变量商段已按实际一变量弧截断限定，未假定弧替换下降到不适用的两变量商。

R1512–R1513 的 run **48275930401**、job **148205565680** 全日志已读。R1512 于09:56:41推出 **5069d8bc321cab67116591e2d9150f9556e2045c**；R1513 于09:56:44遇并发拒推，立即 pull --rebase，09:56:52成功正常推出 **38ae36cfe0eadad2c80024847ad7466071374b17**。两篇正式正文分别与源 blob **62ea96a5db19691b0f8e85254fe5f0f052ae45a8**、**0a1acfcc9876222affc58d86c80ce3ee925be9d3** 逐字相符，仅相对链接基准改变；主线程与两名交叉审稿者均全文复核通过。R1512 所用 Dokchitser–Dokchitser Annals 172 (2010) Theorem 1.4 已直接核原文，其有理曲线 $p$-parity 结论不预设 Sha 有限。

本轮最新实际 pull 是上方 **2026-12-09 09:56:45 UTC / da5e4363f81adcbf40534f71d8abcbf140abf153**。主线程另在该不可变提交直接核根 README blob **b9484a599d60e395cafa7258690df32bca330fc2** 与本课题 README blob **b886e004cde6a04de19351954aca986d939db3bb**，均与已全文读过版本相同。私有 QUEUE 在09:44:55 UTC已复核本会话“进行中”状态正确。09:58:21 UTC本地再次尝试原工作树的 git pull --rebase，执行环境仍在启动命令前不可用；API并发409以重新读文件和退避重试解决，未强推、未覆写他人内容。每小时实际拉取与两 README 差异检查继续由正常部分克隆中的工作流执行，本地恢复后仍优先使用原终端。

[此前问题页的完整归档](notes/2026-12-09-open-before-R1512-fc5e326f7851.md)保留所有旧入口；当前 open 与 GAPS 已推进到R1513。继续核证原 Coleman 单位的另一真实全纯系数行；同时完整计算移动同源的环类投影及固定小导子字符，检查非零项的去向。辅助余数方向继续寻求原全旧射线的实际阶下界或固定指数关系的零密度。这里没有新的无穷研究素数结论，主目标仍未完成。

### R1514：原奇层角分量全消与完整环类投影

奇准典范同源的Frobenius交换源靶CM标架，真实微分倍率把原完整奇层迹读成 n≡−1 mod(p+1) 角分量；由全部奇层确定其整函数恒零。两曲原μ3饱和标相同，故另一完整槽与秩零参考共享，并给保旧标混合返回的首角非零。全部optimal核的真实范数与理想Möbius反演给精确环类算子；原导子17的六个固定环类字符投影均在native偶盘消失。移动非零在这些完整投影中抵消，尚未回到原二次项。[完整证明](results/R1514-the-vanishing-odd-component-and-complete-native-ring-class-projections.md)。

实际同步：2026-12-09 10:09:01 UTC，Actions run 48278085029 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **99458965d0614cb8841c1ff6db9fac5b1f8f14de**；相对前次已读提交，根 README 与本课题 README diff 均为空。
