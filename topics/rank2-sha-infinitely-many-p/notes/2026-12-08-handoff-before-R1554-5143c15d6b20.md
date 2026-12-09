# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1550-supplement-9ab381f23600.md](notes/2026-12-08-handoff-before-R1550-supplement-9ab381f23600.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1550补证：A fixed two-point function and the full integral augmentation condition

用真正 W(P,R)=G(P+R)−G(P) 去掉全部tame分母；原 h_p≥k 等价full division field中(τ−1)^{k+1}整像，扩到原E²完整torsion网格和uniform bounded height，支付每个p外wild平凡投影。[完整证明](results/R1550-the-primitive-inverse-and-the-two-ordinary-coefficients-of-the-original-function.md)。

实际同步：2026-12-09 18:39:01 UTC，Actions run 48376344040 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **9ab381f2360097a89d175b3608c3395bf0949e95**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1552补证：Fixed coefficients for the original angle and its oriented square at every inert prime

在所有充分大惯性p，原N_p(0)模p准确为固定germ fW√A/B²的[v^{(p−2)/3}]单位倍；真a=1,2采样另给完整六项Eisenstein平方的整权判据且相减常数不消。保留所有旧theta标相并将原Cartier全式扩到全惯性集合。[完整证明](results/R1552-the-full-cartier-image-and-the-native-inert-bockstein.md)。

实际同步：2026-12-09 18:39:04 UTC，Actions run 48376344040 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **51cddcc764c86d2ee4733fb4216e86f43439d10a**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1551补证：Joint logarithmic independence and a fixed family of nondegenerate rank-three mixed heights

同时Poincaré扩张和真idèle sigma公式给全部3+2n个原高度模代数对数的代数线性独立；固定37个秩一辅助域中至少一域的全rank3真实混合高度非退化，保留原Sha quotient作为仍缺的上界。[完整证明](results/R1551-the-fixed-rank-zero-twist-in-the-anticyclotomic-ring-class-tower.md)。

实际同步：2026-12-09 18:39:06 UTC，Actions run 48376344040 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **8228d892e25cbf725dc9b97b345f56b20fea7981**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1553：The full augmentation index and the native local smallness

准确计算full orbit格两CM位的差分指数、含全部mixed素塔的总归一成本可和；区分真正原tame和的6/p小量与固定W的非平tame首项，并给depth2独立R参数的全部矩冗余恒等式。后续须增加真双方向输入。[完整证明](results/R1553-the-full-augmentation-index-and-the-two-variable-native-condition.md)。

实际同步：2026-12-09 18:39:09 UTC，Actions run 48376344040 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **17bc01594a5c5971094a34efe7a9d6fca8edc896**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1552补证：Infinite monodromy span and nonzero Hankel minors of the fixed inert kernels

原两个固定惯性核的解析延拓空间均无限维，故不满足任何有限阶代数系数线性微分方程；其有理系数Hankel矩阵有任意大的非零子式。给Cauchy上界，同时保留所选行号控制与坏素数统一秩下降为尚缺命题。[完整证明](results/R1552-the-full-cartier-image-and-the-native-inert-bockstein.md)。

实际同步：2026-12-09 18:55:22 UTC，Actions run 48379625206 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **de48002a9d8b1e88a22c479a539826a28416134d**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1553补证：Both original Katz directions and one rational sequence at split and inert primes

以原G的connected Fourier与étale平移构造全双变量Katz测度，支付实际CM分支的square Selmer presentation，得全augmentation总次数至少通常Selmer余秩；真双Euler格和同一I_h∈Z[1/30]给普通素数整除增长及无period比值极限=(4/3)^d，其中16/9等价整个通常主部有限。未证明跨素数无穷。[完整证明](results/R1553-the-full-augmentation-index-and-the-two-variable-native-condition.md)。

实际同步：2026-12-09 18:55:25 UTC，Actions run 48379625206 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **90042b80450bce5444599795d4bc5c2547406e2e**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1552补证：The actual first two-input iterated period and its tame trace

实际α=dZ/Z²、β=YdZ/Z的长度≤6全部p次残数归为五个字母计数；首新αββ准确为原theta Hadamard平方的完整有限tame trace，保留非平η与η逆配对，说明须补对角输入才能由原坏门推此消失。[完整证明](results/R1552-the-full-cartier-image-and-the-native-inert-bockstein.md)。

实际同步：2026-12-09 19:01:58 UTC，Actions run 48380946320 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **c0c6c4b9cf0befa2e3e11e028142ee081cdcdf33**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1552补证：Linear row bounds for the actual nonzero Hankel minors

直接Wronskian零点重数界与真正旧代数因子的field norm，证明两个固定惯性核的Pade接触阶O(N)；因此每阶r的非零Hankel子式可在O(r)行内找到，常数在研究p之前固定。仍须建立同一矩阵的坏素数秩下降与分母成本。[完整证明](results/R1552-the-full-cartier-image-and-the-native-inert-bockstein.md)。

实际同步：2026-12-09 19:02:01 UTC，Actions run 48380946320 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **7c3e8525b13b4032e7b5fbf5dffbd9964c440608**；相对前次已读提交，根 README 与本课题 README diff 均为空。
