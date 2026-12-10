# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1565-supplement-c9dd286522e5.md](notes/2026-12-08-handoff-before-R1565-supplement-c9dd286522e5.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1565补证：A single moving split prime completes every prescribed cubic companion marking

Jha–Majumdar–Sury的cube-sum恒等式与Heath-Brown–Moroz二元三次素值定理给u=dℓ，任意预设split ramification及有限Frobenius都可付，且参考真正秩、原bad迫二阶为零。唯一新增ℓ满足(30d/λ)3=1；整moving Godement角仍需保留。[完整证明](results/R1565-cubic-companion-families-and-quadratic-conditions-on-the-original-ordinary-period.md)。

实际同步：2026-12-10 00:23:10 UTC，Actions run 48439192553 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **c9dd286522e516dffaa21c5e53c55b700a75f590**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-10 00:25:32 UTC，本机部分克隆实际 `git pull --rebase --no-stat origin main`；本次已读 origin/main **573010753f4131a45687f657f6f67c95b37fb71b**，根 README 与本课题 README diff 均为空。

实际同步：2026-12-10 00:25:49 UTC，本机部分克隆实际 `git pull --rebase --no-stat origin main`；本次已读 origin/main **10580fe421e1db38d9964db01558e39b6e2e9a3e**，根 README 与本课题 README diff 均为空。

实际同步：2026-12-10 00:26:00 UTC，本机部分克隆实际 `git pull --rebase --no-stat origin main`；本次已读 origin/main **324e588b1c25f60af2d43c30d04126db3f4fa811**，根 README 与本课题 README diff 均为空。

### R1563补证：An effective linear window and exact 89 Smith exponents for the original ratios

原89简单极点给所有90倍数列的线性行窗，逐列归一后模89恰可逆反对角，已知c只需有限原比值即可求。保此非零仅需每项浅一阶精度，89的CRT二次成本真消失；同一原矩阵的bad研究p短差分下界也付。[完整证明](results/R1563-fixed-rational-binomial-returns-and-smith-lattices-of-the-original-signed-derivative.md)。

实际同步：2026-12-10 00:47:21 UTC，Actions run 48442792088 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **6b9e7913520e408edb7bac4960493b0ad2c03b1d**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1563补证：Finite-difference carries preserve the original derivative and isolate its denominator primes

逐阶Newton carry准确保持原一导而去掉每步i!成本，全高度二次项降至(1/2)Σlogp/(p+1)^2，89只付O(X)。J_n/(nM(n))²的分母prime support恰原通常主部有限素；单p短反角比较的两个主项准确相抵。[完整证明](results/R1563-fixed-rational-binomial-returns-and-smith-lattices-of-the-original-signed-derivative.md)。

实际同步：2026-12-10 00:47:23 UTC，Actions run 48442792088 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **099bebc4c7c1d52e6d0b3cdf8c3cfbce988bd7c4**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1563补证：Arbitrary derivative patterns satisfy the reconstructed height and determinant bounds

完整构造任意预设非零prime support：即只89好也能同享改进高度、原89非零反角和所有重构bad差分界。故一般CRT性质不能排除有限support，后续须保原theta有限层质量或其他真正原数据。[完整证明](results/R1563-fixed-rational-binomial-returns-and-smith-lattices-of-the-original-signed-derivative.md)。

实际同步：2026-12-10 00:47:26 UTC，Actions run 48442792088 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **625e0a054697b0d3f7cfe216ba66813df22aefda**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1563补证：The first positive Smith layer of the actual degree-ninety theta ratio

原level-p角质量的两次积分给首剩余Hankel；有限平坦范相位严格给Z=c z^(p+1)，矩阵等于两固定真Taylor串先取stride商的指定系数。保真实半Weil/Fermat相位，并给高λ区间精确rank，未改成任意模型质量。[完整证明](results/R1563-fixed-rational-binomial-returns-and-smith-lattices-of-the-original-signed-derivative.md)。

实际同步：2026-12-10 00:47:28 UTC，Actions run 48442792088 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **17f3c3a8f10e31c7f388d0b38f58570ea8dee469**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1564补证：A genuine balanced CM triple retaining both fixed rational target curves

真实13平移简单一阶零和Galois给两非零权四primitive中心；固定三weight2的全Euler张量恰含E37、E81289，余伴随sign−，总解析阶至少五。完整因子匹配已付，未将非零donor当原signed端点。[完整证明](results/R1564-fixed-rank-two-first-character-families-and-their-genuine-local-transfers.md)。

实际同步：2026-12-10 00:47:30 UTC，Actions run 48442792088 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **0ea8464e9b6a138d17edf6a45cf30b9558c192ec**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1564补证：The actual quartic Artin contraction and fixed Chow-Heegner point projections

两辅助槽的混合Hodge块精确为N·AI(κ)，13环类C4；真实Poincaré缩并七项对角给固定有理MW点。两目标联合p-adic代数对数独立，固定代数AJ若strict必零；仍需随p派生互反律，未偷用低rank定理。[完整证明](results/R1564-fixed-rank-two-first-character-families-and-their-genuine-local-transfers.md)。

实际同步：2026-12-10 00:47:32 UTC，Actions run 48442792088 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **55b0e51d69cc3b9bbaa43c0a6ff0ab97e83c1446**；相对前次已读提交，根 README 与本课题 README diff 均为空。
