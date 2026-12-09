# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1554-5143c15d6b20.md](notes/2026-12-08-handoff-before-R1554-5143c15d6b20.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1554：Actual finite-layer Heegner points and the usual primary groups of two fixed curves

对E225与非CM389a分别固定13个秩一Heegner域；BCS已发表有理主猜想含CM、Howard导出高度及整t饱和给通常Sha有限当且仅当某实际有限层D_n Z_n不被p^n整除，给原点商中准确阶p^{max(0,n-d)}。未证明无穷研究p通过检验。[完整证明](results/R1554-finite-layer-heegner-points-for-two-fixed-rank-two-curves.md)。

实际同步：2026-12-09 19:02:03 UTC，Actions run 48380946320 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5143c15d6b2045a797f35a8fd69398f859d86cca**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-09 19:02:07 UTC，Actions run 48380946320 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **4ce7c186ead8ae55ec12aba1d667ea57c9b87bd2**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1552补证：A radius-four chart preserving the actual inert coefficient

证明全部原old theta标记的两个核在复割平面单值全纯；固定q(w)=w/(1+w/4)^2与准确algebraicweight给半径4新核，同时保留原[(p−2)/3]系数模p。非零子式仍可在O(r)行内选择，复上界带log4；坏专属rank估计仍待补。[完整证明](results/R1552-the-full-cartier-image-and-the-native-inert-bockstein.md)。

实际同步：2026-12-09 19:06:16 UTC，Actions run 48381816275 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **1634bb4f21846d57705c6af896137aa9ed595269**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1554补证：Integer differences of actual unstabilized points and rational Mordell-Weil traces

去除ordinary根与p-adic形式点：原Y_n在整数MW格中确有第一差分原像Q_n，真trace residue在E(Q)/p^n内且阶准确为p^{max(0,n-d_F)}；原主部无限时非零高度行还迫整二阶像。任意合格辅助域的一次有限层first-derivative witness均足以排除原Sha余秩。[完整证明](results/R1554-finite-layer-heegner-points-for-two-fixed-rank-two-curves.md)。

实际同步：2026-12-09 19:06:18 UTC，Actions run 48381816275 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b52ff7eae96927b9d8573704408849ab163c914e**；相对前次已读提交，根 README 与本课题 README diff 均为空。
