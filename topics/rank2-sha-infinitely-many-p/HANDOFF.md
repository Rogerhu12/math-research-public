# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1405-4a9bb1999153.md](notes/2026-12-08-handoff-before-R1405-4a9bb1999153.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1405：两原秩二曲线的正型二元比较、完整三处旧投影及27点两轴恒等式

用norm5正型二轴变换比较D×E81与D′×E5625，逐一证明2、3、5三处完整投影非零及相对常数−1/√3；真实逆五进三次角与非零rankzero参考保留。经物理双角投影得到完整27旧点trace和另一轴恒零关系，所有odd–odd项仍在；这些恒等式尚未给出无穷素数原首位不同时为零。[完整证明](results/R1405-the-positive-binary-comparison-and-the-three-complete-old-projections-for-the-two-cubic-curves.md)。

实际同步：2026-12-08 11:17:27 UTC，Actions run 48048243258 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **4a9bb1999153bbf6e7abe358feb034af9fd165dc**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际原生同步：2026-12-08T11:22:35.459737+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **9364d249d4a2b2bcc6e11ea5e4f9548c08fa8f93**，两 README diff 均为空。

R1402已合并任意有限阶居中原函数完整补篇：[正文](results/R1402-simultaneous-integrality-of-the-centered-primitive-on-products-of-the-original-split-cm-rays.md)。整Adams算子消去2至r次项而保留原一次导数，所以原一阶bad已足以给这些真多重整性，不要求原二次导数消失；反侧分母仍为各barπ的k+1次，独立生成元平均给log的r次幂。现有复处界仍不迫整性失效，主目标继续未完成。

实际原生同步：2026-12-08T11:31:58.840771+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **a7b4500751ee11a27fd25862dc5fd8cf3db2d3f9**，两 README diff 均为空。

实际原生同步：2026-12-08T11:32:11.651003+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **9edd75d0bd18ffcc35cf8b7d124d3889ddcb1b34**，两 README diff 均为空。
