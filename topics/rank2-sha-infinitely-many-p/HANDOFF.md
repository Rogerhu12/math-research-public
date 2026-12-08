# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1452-1a1ac8e3e1bf.md](notes/2026-12-08-handoff-before-R1452-1a1ac8e3e1bf.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1452：两有理点的水平Weil配对与原有限域符号的精确主阶

固定E225的两个独立有理点在完整辅助射线条件下具有满Kummer像。JLK原Robert determinant、高权整降层及BSS第一Fitting等式给两锚公式，无须除以被测辅助素的坐标；同一研究p的所有原q符号满足d_q²=C_p b_q²至统一有界精度损失。原p处双指数归一、反向tame生成元及严格群长度给有限时v_p(C_p)=v_p#Sha(E225/Q)[p∞]，无限时C_p=0。Weil配对为单位的辅助q有正密度，但无限多个研究p上的C_p非零仍未证。[完整证明](results/R1452-the-horizontal-weil-pairing-and-the-order-of-the-original-split-prime-symbol.md)。

实际同步：2026-12-08 22:52:24 UTC，Actions run 48180920876 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **1a1ac8e3e1bf4965b7af14c44ad4faf371f64567**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1453：两个惯性辅助素与固定秩二曲线的混合有限群符号

对两个互异好惯素q,r，在原四次向量的完整双第一球上取两个有限圆群的混合张量符号W及指数I；令d=gcd(q+1,r+1)。每个充分大惯素因子p|d/gcd(d,I²)均证固定E225整个通常Sha[p∞]有限。全射线的互Frobenius与p自动分裂，单轴原值精确零，两个未平均局部因子恰为qr；两符号下降与两个边际使二阶混合系数不丢相位。可容辅助对无限仍未保证所需混合符号非零，无穷研究素数的见证尚待证明。[完整证明](results/R1453-two-inert-auxiliary-primes-and-one-mixed-residue-symbol-for-the-fixed-rank-two-curve.md)。

实际同步：2026-12-08 22:56:44 UTC，Actions run 48181652739 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **9b716166f0b32b26c584f9d09c578de6b09be87d**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 22:56:47 UTC，Actions run 48181652739 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **fae446ced125f971366a0ab862b705990ec9c590**；相对前次已读提交，根 README 与本课题 README diff 均为空。
