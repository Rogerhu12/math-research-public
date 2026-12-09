# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1556-supplement-e92870a24d90.md](notes/2026-12-08-handoff-before-R1556-supplement-e92870a24d90.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1556补证：The integral modular-symbol measure and the two original Hessian entries

全部有限character及两Euler使CM归一MTT轴严格等同一双Katz测度推送；整行mod p⁴精确化为W0 mod p⁴及W2 mod p²。固定weight2的p²-cusp二次Fermat和读cyclotomic，W0/p²−(d/2)W2以同单位读原anti Hessian，未混同二者。[完整证明](results/R1556-the-modular-symbol-row-and-its-native-ordinary-conditions.md)。

实际同步：2026-12-09 19:57:39 UTC，Actions run 48391983315 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e92870a24d90fd9d223bb46c59152ee322cb1224**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1554补证：An integral ternary theta test with a varying imaginary quadratic field

原389模参数化在ss点的q-log权定义实际三元coset theta，全部定向、old trace、非optimal conductor升降和p^a Sturm窗均付清；任一系数非零迫通常有限，不需新twist秩一。局部Cartan权张满augmentation仍未证明全局theta非零。[完整证明](results/R1554-finite-layer-heegner-points-for-two-fixed-rank-two-curves.md)。

实际同步：2026-12-09 19:57:42 UTC，Actions run 48391983315 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **dbe4804b41a44957f508fb0f3d98817c124608fc**；相对前次已读提交，根 README 与本课题 README diff 均为空。


## 20:03 UTC 持续工作状态

Actions run172、173均成功；最后实际 git pull 为2026-12-09 19:57:42 UTC，已读 main 为 dbe4804b41a44957f508fb0f3d98817c124608fc。run173最后发布 ce5732f6c8fef04d241d715cd22e9296dc303e66。每次 pull 后两份 README diff 均空；根/课题 README blob 仍为 b9484a599d60e395cafa7258690df32bca330fc2 / b886e004cde6a04de19351954aca986d939db3bb。下一次实际拉取最迟20:57 UTC，继续登记时提前执行。

原生执行服务20:01 UTC重试 pwd 仍在创建进程前报 exec-server No such file or directory；未运行任何本地数学程序。小文本完整证明先经已授权API提交，Actions实际部分克隆、pull、README diff及正常推送继续成功。非快进回执和自动rebase重推完整保存在登记日志；无force push。私有QUEUE在20:01 UTC再次核对，本课题仍为本会话进行中，blob 750ecfb0532a304770792b3d4346fe96301995bd。

open 已更新至 db6fa28a6726db979750be94eab025a981105bb3，GAPS至022b871e51c8a5b3ee97a1e3b5f63ea89b21a604，加入全普通积分行与两Hessian的区别、389各辅助域共同通常Sha偏移、真实变化辅助域三元theta窗。前三项均已正式登记，不重做；仍无无穷研究p非零证明。

当前继续：literature_and_alternative已推真level2→level1逐parent degree-p trace与h维codifferent配对，源cbc92a417aa8b91887139cbc1b28b5a152a9ae11（待下一登记）；在算parent首两位Frobenius修正与原固定P矩阵的准确转移。audit_frontier继续把anti低量回固定Hamilton表并付周期单位、全部层Smith指数。global_gap_review继续变化辅助域theta的全局非零并核查one-prime见证对supersingular的充分方向。根处理原trace低权的Newton递推及跨p固定矩阵；h维parent矩阵还不等于固定Hankel，不扩大已证结论。

### R1555补证：The actual degree-p trace and the native parent-lattice pairing

GH轴首零真为level1/2 quasi-canonical quotient；原648标记norm给逐parent全物理germ trace=−Y，h维codifferent矩阵是native square乘unimodular trace格。精付parent首非Frobenius项始于p v^{2h−1}；原固定Hankel的转移仍需比较。[完整证明](results/R1555-the-single-original-primitive-and-its-arithmetic-determinants.md)。

实际同步：2026-12-09 20:05:52 UTC，Actions run 48393599442 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **95f7deb241d14b246f59eff214689e55d38872dc**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1556补证：The full ordinary Smith bound and two fixed weight-two input modules

原整Selmer方阵在(p,I)准确控制usual Sha[p^{m+1}]，全部critical row赋值下界2(m+1)+log_p#Sha[p^{m+1}]。同π300互补旧标记校准原Hamilton常数为unit，cosh消元把首层anti量接到原固定Hamilton表的一阶Fermat和平方；另一固定Manin表二阶和仍独立。[完整证明](results/R1556-the-modular-symbol-row-and-its-native-ordinary-conditions.md)。

实际同步：2026-12-09 20:05:58 UTC，Actions run 48393599442 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **4b68791574d4b871b30417384528467c448360c5**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1555补证：The actual Frobenius correction and the fixed complete primitive moments

原Φ_p严格给parent首修正(3p/c)v^{2h−1}U；全relative Newton列及固定H卷积得到原P反Hankel矩阵，corner真读τNp²。旧权完整保留，坏prime只消corner，反对角仍为单位。[完整证明](results/R1555-the-single-original-primitive-and-its-arithmetic-determinants.md)。

实际同步：2026-12-09 20:14:26 UTC，Actions run 48395294287 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **bca37a948592e1ae04654b4bcfa2a45da7adaf7a**；相对前次已读提交，根 README 与本课题 README diff 均为空。
