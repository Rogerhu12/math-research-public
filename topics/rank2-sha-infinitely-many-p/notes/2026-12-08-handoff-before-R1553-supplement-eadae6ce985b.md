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

## 当前继续点与执行回执（2026-12-09 19:14 UTC）

主目标仍未完成；open.md 已在 0a0015cd1e5eff1b2bf80d41ae3592a28f3d7da0 更新，GAPS.md 已在 0a3505f47e118ea6aeb44e9e777fec464f8be527 更新。保留此前全部问题与归档；新增R1554并没有宣称通常Sha在无穷素数有限。

原生exec在本轮恢复尝试中仍于进程创建前报exec-server缺失；登记请求遇到GitHub并发409后，已立即尝试在工作树 /workspace/scratch/6b80cebbbeaf/rank2-sha-recovered-1717 执行 git pull --rebase origin main，仍因同一进程错误失败，随后刷新文件blob并正常重试成功（1634bb4f21846d57705c6af896137aa9ed595269）。Actions登记继续使用实际部分克隆、pull、普通commit/push；run167首次推送非快进后已实际rebase并成功，未强推。原生环境恢复后回到终端git。

已核 run165、166、167、168 均成功，最新一次实际pull为上面的2026-12-09 19:06:18 UTC、已读main b52ff7eae96927b9d8573704408849ab163c914e；两README差异为空。根README blob b9484a599d60e395cafa7258690df32bca330fc2，本课题README blob b886e004cde6a04de19351954aca986d939db3bb。下一次实际同步不得晚于20:06 UTC，新登记会提前触发并逐项记录。

继续的三个数学入口：惯性侧在保原系数的解析坐标内补整个单输入Frobenius窗及真实矩阵的坏专属秩/分母账；普通侧用固定整二指标Hecke值表、真实两方向总次数与非中央临界值外推回原二阶读数；全局侧用真实未稳定Heegner点的整差分与有理trace residue，并研究完整supersingular reduction后仍需的中间p层trace。三名原代理已接续，global_gap_review保持专做全局输入与缺口工作。非零子式和解析半径本身不推出横向非零；人为增加分母后省回一层亦不计为净收益。

### R1552补证：Fixed row excess and an unchanged Hankel determinant bound

原两实核的jump有限变号，给每个m在m+d行内的真正非零子式；双变量unitdiag变基保持原有理行列式，准确得−log4 m²复上界且无新增dyadic成本。Euler两次积分同样成立，原坏条件杀掉完整反对角最高分母层。[完整证明](results/R1552-the-full-cartier-image-and-the-native-inert-bockstein.md)。

实际同步：2026-12-09 19:20:15 UTC，Actions run 48384620787 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b4c9a4752865f910704f7874e813b4babb4aad66**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1552补证：Finite algebraic Landen charts and the exact dyadic comparison

任意固定R<16有真实代数chart保原惯性系数；显式8-chart逐系数2-adic陡度已付。第一修正核在双割平面全纯，原矩阵经单叶双变量变基有−log8 m²上界，不增加第二次dyadic分母，保留第一chart实际成本。[完整证明](results/R1552-the-full-cartier-image-and-the-native-inert-bockstein.md)。

实际同步：2026-12-09 19:20:18 UTC，Actions run 48384620787 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **47c2ef6b7ea7bebc5cee9adba1a4f4f3e3ac3fe6**；相对前次已读提交，根 README 与本课题 README diff 均为空。
