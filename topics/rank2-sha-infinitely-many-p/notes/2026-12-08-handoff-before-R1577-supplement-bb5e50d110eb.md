# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1577-supplement-f5f848c9df42.md](notes/2026-12-08-handoff-before-R1577-supplement-f5f848c9df42.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1577补证：The inverse-character Robert unit and the opposite obstruction

原648旧轨的Robert unit U91在inverse tame整局部对数坐标中，以k=p−2的同一CM Eisenstein trace检测opposite H²_rev(T/p(1))。有限层Gras、完整椭圆单位生成与marked局部index共同给精确unit等价，且unit时所有p^a target消失；这不是原CLS的k=p矩。[完整证明](results/R1577-the-marked-prime-unit-obstruction-and-the-opposite-selmer-group.md)。

实际同步：2026-12-10 06:19:09 UTC，Actions run 48486333585 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **f5f848c9df420a76ef38e5d2a63d427ec45b8886**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1577补证：A fixed motivic K2 class and the exact opposite Fitting ideal

固定Xi=Eis_M^1(Tr[Ω/90])的真实p-regulator给Fitt0 H²_rev(K,T(1))=(locπ z_p)，含零理想；两变量整perfect复形的cofactor向量保留全global index，Kings比较付清所有Euler/旧因子。Actions 48483150377直接原648轨核p=31、67的逆矩为unit，故两处opposite全层acyclic；未把它当原Sha的非零证书。[完整证明](results/R1577-the-marked-prime-unit-obstruction-and-the-opposite-selmer-group.md)。

实际同步：2026-12-10 06:19:13 UTC，Actions run 48486333585 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **afde228e5a379511d74d80a768f99456decd5def**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### 继续执行与已核证据

登记213的完整Actions日志已核：48486333585 / 148946036536，五条证明逐条真实拉取、提交、推送成功。限流退避后恢复；本机旧临时工作树消失，现重新部分克隆。当前重排open/GAPS以全尺寸Padé/多盘界、native Gram、原多位乘积与固定K2整Fitting为准；继续研究原中央一导及全局统一成本。

实际同步：2026-12-10 06:45:26 UTC，本会话在 /tmp/rank2-sha-root-0645 原生部分克隆实际 git pull --rebase origin main；已读 origin/main **cbd691eb1a981e92672aef47e62b4b2ba92d481f**。根 README blob b9484a599d60e395cafa7258690df32bca330fc2、课题 README blob b886e004cde6a04de19351954aca986d939db3bb 与前次已读相同，diff 均为空。

实际同步：2026-12-10 06:45:49 UTC，本会话在 /tmp/rank2-sha-root-0645 原生部分克隆实际 git pull --rebase origin main；已读 origin/main **f1e48fd75a79d6d7c450b8f892213fb329a0c8cd**。根 README blob b9484a599d60e395cafa7258690df32bca330fc2、课题 README blob b886e004cde6a04de19351954aca986d939db3bb 与前次已读相同，diff 均为空。

### R1577补证：Auxiliary prime units separate the entire finite Selmer quotient

同一个inverse CM全局类η及auxiliary范一单位，在任指定p^a精度以真实compact杯积生成整个H¹(G_S,T/p^a)对偶，含usual Sha商；strict版可一组辅助素贯穿所有a。四tame字符、Heisenberg中央Frobenius、两p位及旧位frames全部支付。辅助行数仍依未知Selmer维数，未给秩上界。[完整证明](results/R1577-the-marked-prime-unit-obstruction-and-the-opposite-selmer-group.md)。

实际同步：2026-12-10 06:46:20 UTC，Actions run 48490035108 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **31fe063b897cdd53673b124fd89a9a07bbc536ef**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1577补证：The actual Rubin–Stark first higher norm in the elliptic coefficient

无条件MRS把同p-unit动机的真rank1 Rubin–Stark单位首高范数降为u(indℓ(v0)vℓ−indℓ(vℓ)v0)，主系数可选为单位；不是另造局部Kummer读数。opposite单位时同一上层η_L由整Shapiro唯一定位，真实B_j在原椭圆H²满足ΣB_j=0和−ΣjB_j=dℓ∪η，新增vℓ项未被删除。[完整证明](results/R1577-the-marked-prime-unit-obstruction-and-the-opposite-selmer-group.md)。

实际同步：2026-12-10 06:46:23 UTC，Actions run 48490035108 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **ab28f00181375e572a5f51b33a46ae77d6a54cb2**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1578：The tree capacity and first active layers of the physical Hankel measure

原measure的任意有限不等深支撑cover上，两低矩各零时，正有理树电流c_i及能量E给全m limsup e_m/m²≤(τ+E)/Σactive c_i。单个全局多项式的双半径Weierstrass/CRT展开将全部盘测试同时拉回原整数格，含p整除分歧次数。全active时native惯性极限τ+E，普通在L≥τ+E时同样；未假定真实活动电流随p统一。[完整证明](results/R1578-the-tree-capacity-and-the-first-active-layers-of-the-physical-hankel-measure.md)。

实际同步：2026-12-10 06:46:25 UTC，Actions run 48490035108 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5383a5f5b9aff949209fd4559a18cad8895ea317**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1578补证：The true active children from one integrally corrected theta layer

在原双jet商O[X]/(X^{p^n}−1)^2中，(κ_n,λ_n)在真参考unit与反演下不变，完整质量/一阶矩给首次h及2p^(h−1)≤λ_h。λ_h的低p进数码γ_i强迫至少∏(γ_i+1)个真实active父盘，并有逐prefix下界。原signed theta整除完整Pollack多项式后，单层H≥⌊(n+1)/2⌋+κ_n+1即精确恢复这两个指标，不把raw单系数unit冒充ratio质量。[完整证明](results/R1578-the-tree-capacity-and-the-first-active-layers-of-the-physical-hankel-measure.md)。

实际同步：2026-12-10 06:52:47 UTC，Actions run 48490906967 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **7b9b0f720c95fd09ec28d57868bdfd1ec6dc157a**；相对前次已读提交，根 README 与本课题 README diff 均为空。
