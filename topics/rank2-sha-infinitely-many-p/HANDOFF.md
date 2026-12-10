# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1593-049e7618339b.md](notes/2026-12-08-handoff-before-R1593-049e7618339b.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1593：The exact opposite-ray transform of all ordinary cylinders

原C,V各加法筒恰为反向单一射线的原截面代数值乘η^h/ā^h，所有复嵌入平方根界，研究位各层最多90个非单位。[完整证明](results/R1593-the-exact-opposite-ray-transform-of-the-original-ordinary-cylinders.md)。

实际同步：2026-12-10 11:40:56 UTC，Actions run 48537771192 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **049e7618339b345e60f6759e7801e03d5cba12ed**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1594：Successive Hasse coordinates of the actual ordinary section

第p^(N−1)阶单个归一Hasse导数精确生成p^N阶非分离对偶的可分除点域，原截面芽模p超越，有限精度由真除法函数控制。[完整证明](results/R1594-the-ordinary-hasse-coordinates-of-the-original-section.md)。

实际同步：2026-12-10 11:40:59 UTC，Actions run 48537771192 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **3201dc5f8e78eddddd09c7ceb64d9cf2cf540934**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1593补证：The two local denominator ideals on a single ordinary ray

同一列反向代数除点值的零均值循环原函数，在连通素位总整，非分歧素位分母指数精确为(h−1−v_p(A))的正部，所有非p处分母固定。[完整证明](results/R1593-the-exact-opposite-ray-transform-of-the-original-ordinary-cylinders.md)。

实际同步：2026-12-10 11:41:55 UTC，Actions run 48537956620 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b5874b1293f55c9cc3ed07d3ddd9bb52539b2b89**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1593补证：Every sufficiently deep tame cylinder of the actual section

固定充分大普通p时，每个允许的tame投影在所有充分深的单位乘法筒都是单位。原截面及参考分别适用，不能自动传至卷积商或原矩。[完整证明](results/R1593-the-exact-opposite-ray-transform-of-the-original-ordinary-cylinders.md)。

实际同步：2026-12-10 11:41:57 UTC，Actions run 48537956620 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **6a433c7fd25462b5612eb3fe973876f3fa32cf53**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1591补证：All ordinary height directions of the original plane and Heegner packets

每个合格普通p，原两点的三个高度模代数对数空间独立，固定Heegner包的各方向也独立；非平包两秩一圆分一导非零去掉本原根限制，未证原行列式非零。[完整证明](results/R1591-the-cyclotomic-derivatives-of-the-fixed-rankin-product.md)。

实际同步：2026-12-10 11:41:59 UTC，Actions run 48537956620 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **8af5e49309a1bcba4f56238e7628337ea3e952cd**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1591补证：Integral inversion for both signs and fixed Heegner reductions

惯性p用真有界组合同其反演整恢复两有符号芽；非平因子零点读数的赋值等于固定Heegner点归一化形式对数赋值的两倍。[完整证明](results/R1591-the-cyclotomic-derivatives-of-the-fixed-rankin-product.md)。

实际同步：2026-12-10 11:42:01 UTC，Actions run 48537956620 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **c3c7f86e93b665016754fac0bea8275220f7daac**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 原生重连与当前缺口

2026-12-10 UTC，重建 /tmp/rank2-1143 部分克隆，11:45:12 初读 94fbf1c2364cd8a1d43cf3d40c58d61d3dfbf1d0，实际 git pull --rebase origin main：11:45:24 de6243349ef6d59641ff968375a0fab2bb5eac00、推送非快进后 11:46:26 25577edcb26c4a78d8cc56817087e7a5c131ec56。逐次检查两份 README，均无变化。原生 git push 已成功 6aeeabb3bdeb08898b15749d5ea09095939b1442。登记前终端再断，恢复小文本通道。

最新两项直接算术目标：一、在无穷普通 p 证明 R1593 反向射线的第一零均值原函数在某层有分母；高阶的分母斜率不会随阶数放大。二、在 p≡−1 (mod 360) 上压低[惯性伴随](notes/2026-12-10-the-conjugate-residual-weight-two-companion-at-an-inert-study-prime-and-its-whole-finite-selmer-group.md)的有限 BK 群 p 挠至少于 p^4，现已得和原 Sel_p 相同的局部条件。另用 [R1590](results/R1590-the-connected-trace-defect-and-the-raw-euler-primitive.md) 的单表秩和 R1592 同步次线性界。尚无无穷个原研究素数的通常余秩二证明。

### R1593补证：All higher cyclic primitive denominators on the ordinary ray

非分歧素位从第t阶起斜率恒一，主项为在Zp无根的多项式。连通素位损失至多ceil((r−t_a)₊/(p−1))，与层数无关。[完整证明](results/R1593-the-exact-opposite-ray-transform-of-the-original-ordinary-cylinders.md)。

实际同步：2026-12-10 11:50:29 UTC，Actions run 48539398805 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **3ec2d4f5cccfaf849565139077fec3911c25a66b**；相对前次已读提交，根 README 与本课题 README diff 均为空。
