# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1512-e96d3e45a143.md](notes/2026-12-08-handoff-before-R1512-e96d3e45a143.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1512：纯全纯值的通常Selmer下界及原648旧标上的两个显式余数

在真实Honda参数与原椭圆单位上构造积分全纯系数行；完整范数关系使这些行在指定深度与原有限Kummer行同余，故出版basic-element方阵给通常Selmer下界。两次Cartier下降及原90等分多项式的zeta值，把首四个Honda读数化为同一648旧标上的有限和；其中前两项无条件为零，后二项任一非零即推出整个通常 Sha 主部为零。高阶非零不能代替这两项；它们在无穷研究素数上不同时为零仍待证明。[完整证明](results/R1512-pure-holomorphic-selmer-bounds-and-two-explicit-residues-over-the-original-648-marks.md)。

实际同步：2026-12-09 09:56:39 UTC，Actions run 48275930401 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e96d3e45a143a849d20fccc6b4826b9eb9c29de9**；相对前次已读提交，根 README 与本课题 README diff 均为空。
