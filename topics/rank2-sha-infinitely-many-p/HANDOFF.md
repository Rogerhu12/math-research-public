# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1555-supplement-1638a7cf51a9.md](notes/2026-12-08-handoff-before-R1555-supplement-1638a7cf51a9.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1555补证：Exact Smith factors of the full relative trace and the original primitive weight

归一Tr/p在全部p维子格上整且σ型严格为1^(h+1),b1^(2h−2)；同一原Qp权给1^(h−1),b1^(2h)，different与Norm(Qp)成本逐项支付。原corner消失不提高这些实际Smith指数，物理heat residue仍须独立比较。[完整证明](results/R1555-the-single-original-primitive-and-its-arithmetic-determinants.md)。

实际同步：2026-12-09 20:14:29 UTC，Actions run 48395294287 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **1638a7cf51a95b2300dabcd93ddd149781e7f938**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1557：The full parent trace and successive Cartier returns of the original kernel

真正两次Cartier在整个d<n窗返回同一固定R_d；首次p³+1边界完整保留B_<末block的A_<h尾项和除p主项。全原binary标记及两套Pochhammer阈值已付，外部R的读数未冒充物理GU^a。[完整证明](results/R1557-the-full-parent-trace-and-successive-cartier-returns-of-the-original-kernel.md)。

实际同步：2026-12-09 20:14:32 UTC，Actions run 48395294287 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **072182a42374801ada778d340e17c41c5ceb9936**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1557补证：The complete parent trace and its true supersingular derivative weights

原degree-p trace的全部h位由真实U_p/Cartier给出，低多项式像恰为J⁻¹F_p[v]≤m+1。完整Qp端点等cusp值减m个实际root导数和；全trace零另需J|Qp′及Qp(1)=0，未把corner零当全零。[完整证明](results/R1557-the-full-parent-trace-and-successive-cartier-returns-of-the-original-kernel.md)。

实际同步：2026-12-09 20:23:02 UTC，Actions run 48396976051 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5ee1b643f1bda4458df5f990f7717344a6350da9**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1556补证：One real quadratic geodesic and a fixed rank-zero normalization

两真实F=Q√5 torus旧型在不定B15上，三rank0参考严付并消共同JL/arch因子；原中央读数化为同一形式在1,5,24,120四固定路径族的正有理比24^(2n+1)S1S5/(S24S120)，在普通p上带完整usual Sha Smith下界。[完整证明](results/R1556-the-modular-symbol-row-and-its-native-ordinary-conditions.md)。

实际同步：2026-12-09 20:23:06 UTC，Actions run 48396976051 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e4414071708e44c9d2cf3dd980d7e89049cd8a8c**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1558：The nonsplit Cartan visibility map and the original Heegner classes

真实q-Cartan cover的Dq映射下降为E[p^a] torsor，给Q上degree p^{2a}有限isogeny。原rational Heegner trace的连接类准确等κq且阶相同；所有充分大好p含supersingular，一次非零即迫通常有限。几何满射不替代实际MW余核非零。[完整证明](results/R1558-the-nonsplit-cartan-visibility-map-and-the-original-heegner-classes.md)。

实际同步：2026-12-09 20:23:09 UTC，Actions run 48396976051 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **53bd13014fc0807cfb657c9584bcfe01ee06aaad**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1558补证：The ordinary reciprocity function on the original Cartan Heegner traces

Buium–Poonen 的原 ordinary-locus 函数逐项等真实算术微分 character；完整 Picard/q-log trace 非零即给通常 Sha 有限，所有深度仍准确保留共同 λ_p，不由局部 Fourier 单位替代全局非零。[完整证明](results/R1558-the-nonsplit-cartan-visibility-map-and-the-original-heegner-classes.md)。

实际同步：2026-12-09 20:36:30 UTC，Actions run 48399576474 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **6baf2eb8aa4be74fe279c90eefdd3422cb198d5c**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1558补证：The actual rank-one Heegner subgroup and its local isogeny index

真实 rank-one 因子上的 Hecke-Heegner 子群在 C(Q_p) 开；若原类全零则实际 arithmetic index i_C≥b_C，其中 b_C 是 Ψ 在 C[p^a] 上的实际像深度，local cokernel 精确 p^{b_C}，保留投影分母与 integral gluing。[完整证明](results/R1558-the-nonsplit-cartan-visibility-map-and-the-original-heegner-classes.md)。

实际同步：2026-12-09 20:36:33 UTC，Actions run 48399576474 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5ba33370d22796a746ff2742e3654dea5760cb9c**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-09 20:36:38 UTC，Actions run 48399576474 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **2a88fc1d93a2e64fadfd5a7cae54c4171aa7e25d**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1558补证：The exact image of each full tame inertial block

取 v_p(q+1)=a，真实 pure-p^t 全惯型块 B_t 满足 Ψ(B_S[p^a])=E[p^{|S|}]；分块 lattice 的 gluing 余商满射 E[p^{a−max|S_i|}]，精确支付深度并区分 char0 simple projection 与整 joint lattice。[完整证明](results/R1558-the-nonsplit-cartan-visibility-map-and-the-original-heegner-classes.md)。

实际同步：2026-12-09 20:36:47 UTC，Actions run 48399576474 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **abb7008b94802bdefa0ed6559d3a9a99afeedf3a**；相对前次已读提交，根 README 与本课题 README diff 均为空。
