# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1553-supplement-eadae6ce985b.md](notes/2026-12-08-handoff-before-R1553-supplement-eadae6ce985b.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1553补证：Integral two-index critical values with actual linear-size full-rank minors

以原有限轨道双微分给J_ab∈Z[1/30]，全原CM权复插值证明O(d)索引矩阵真满秩；固定2×2子式在每个足够大权非零并给原7主项。任阶有理整数外推从非中央绝对收敛值返回原二阶读数，保全部period、Euler及tame条件。[完整证明](results/R1553-the-full-augmentation-index-and-the-two-variable-native-condition.md)。

实际同步：2026-12-09 19:20:21 UTC，Actions run 48384620787 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **eadae6ce985b6febcd4ad6339a2289f3a8f68b1d**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1553补证：Two critical coefficients of one original CM period polynomial

原level24300形式的Fricke对称与真实两槽测度给中心2k阶差分。固定C(h)=4M^h J_4h,2h−J_5h,h准确等于3M^2h I_3h模p^{4e}；其二阶极限非零等价通常Sha有限。剥(5h)!后的生成函数具有原理想索引的无穷真单极，保阶乘p损。[完整证明](results/R1553-the-full-augmentation-index-and-the-two-variable-native-condition.md)。

实际同步：2026-12-09 19:20:23 UTC，Actions run 48384620787 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **7c31c8648441abc26c00e2bf4cee2a7eec2f9948**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1554补证：Common supersingular reductions and the full span of fixed Heegner windows

一组真Kummer Chebotarev素数同时把13域检验嵌入原E(Q)/p^b的有限域两维群；Cornut全tame trace及固定任意Laurent窗口的差张满全部坐标。准确保留从任意后层传回指定本层的额外p层trace，未把前者满秩误作目标非零。[完整证明](results/R1554-finite-layer-heegner-points-for-two-fixed-rank-two-curves.md)。

实际同步：2026-12-09 19:20:25 UTC，Actions run 48384620787 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b5aeadd58ca0100464ee2373571379a1feaaeb71**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1554补证：Saturation of one cyclic Heegner orbit and simultaneous prime exchange

原单素Heegner类的整数阶精确为f_q(1)/#C_q[t]再作gcd修正；BCGS真vanishing order给有限通常主部恰由这些真整数的研究p因子检测。全深度有限素交换可把所有已见研究p的任意高幂同步到同一辅助ℓ，保准确饱和损失；仍须产生无穷不同研究p。[完整证明](results/R1554-finite-layer-heegner-points-for-two-fixed-rank-two-curves.md)。

实际同步：2026-12-09 19:27:40 UTC，Actions run 48386106834 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **7e70b4561d6b1a9a04b8a55868876eeabedbad35**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1555：One fixed integer-weight primitive for the complete inert endpoint

把原六项Eisenstein平方的共振删除和全部短log准确合为单一固定核 P=W/(AB)(3θ+5)^−1(f₂WA/B²)；在n=(p−5)/3，其系数整且为原N_p(0)^2的明确单位倍。唯一除p由真实原Cartier支付，给同一实际primitive的全精度对象，继续求其跨素数非零。[完整证明](results/R1555-the-single-original-primitive-and-its-arithmetic-determinants.md)。

实际同步：2026-12-09 19:27:43 UTC，Actions run 48386106834 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **54397cc3a6c61531f5b9e072cf4d43be96bcde5c**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1555补证：An exact Bezout kernel for the original quotient determinants

真正unit Toeplitz变基保持原J=N/D的Hankel行列式；逐prime-power区分A惯性层和B分裂层，外固定S给保守15m²分母预算，固定row excess额外仅O(m logm)。此预算没有替代完整Euler积分，也尚不足闭合。[完整证明](results/R1555-the-single-original-primitive-and-its-arithmetic-determinants.md)。

实际同步：2026-12-09 19:44:34 UTC，Actions run 48389432900 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **ae574bca8c342002b1074e433dd0c4e52abffc08**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-09 19:44:36 UTC，Actions run 48389432900 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **ade6f634c9cb316311c160491397cf461f00ed41**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1555补证：Actual period zeros and the periodic copies of the native coefficient

支付A、B第一Newton边与完整原primitive非零留数；惯性p的全横带给原Np(0)^2在n+phL无限指标的准确额外一层读数。原T与P的prefix分母分别为1.5NlogN、3NlogN，区别于det预算；中心−I证明完整primitive非代数。[完整证明](results/R1555-the-single-original-primitive-and-its-arithmetic-determinants.md)。

实际同步：2026-12-09 19:44:39 UTC，Actions run 48389432900 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **1f23b3f69a56ec7488196016ccff0438e8611e57**；相对前次已读提交，根 README 与本课题 README diff 均为空。
