# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1547-supplement-722201ec23b0.md](notes/2026-12-08-handoff-before-R1547-supplement-722201ec23b0.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1547补证：原十因子正相关与每个兼容首槽的统一下界

对同一原五因子保留完整primitive角色，证明每个兼容首槽满足N/log¹⁰N≪|S_f|≪NlogN，并构造真正正的十因子相关W_N(1)，上下界为N⁶/log²⁰N和N^{7−4Δ+ε}。原第四极条件给的2m斜率同时也是无条件primitive polar cancellation所给，故不把这个共同斜率当成Sha证书。[完整证明](results/R1547-the-native-fourier-boundary-and-the-common-cm-spectral-distribution.md)。

实际同步：2026-12-09 17:38:04 UTC，Actions run 48363980195 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **722201ec23b02cefa2322048a6cbbed49df60b1f**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1548补证：全部tame transfer与一个有限射线类群的长因子门槛

顶层weighted transfer在全部pⁿ精度上满射，所有decomposable norm tests精确读取r∪y、共轭r∪y两行。严格乘法Kummer像强迫唯一具体模p^{n+1}O_Y的射线类群至少1+[Y:K]+max(b_p−1,0)个长度≥n的因子；实际超额正是Leopoldt缺陷加p-ramified torsion的长因子数，未预设Leopoldt。[完整证明](results/R1548-the-projective-kummer-classes-and-global-norms-on-the-affine-division-tower.md)。

实际同步：2026-12-09 17:38:08 UTC，Actions run 48363980195 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **4d5d7d741cf4e38d764f46d8ffdae165be20e2ff**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1548补证：有理Weil首列与实除点域的射线门槛

在Q上用真正Weil首列把cup核单射进一个实除点域J_n=Q(R_n)的严格µ_{pⁿ}群。全Galois交换子与Sah引理支付投影单射；J_n的signature为(pⁿ,(p^{2n}−pⁿ)/2)，原rank-r曲线强迫至少1+r₂(J_n)+r−2+b_p个长射线类群因子。rank2时≤r₂+2的独立上界将给通常有限性。[完整证明](results/R1548-the-projective-kummer-classes-and-global-norms-on-the-affine-division-tower.md)。

实际同步：2026-12-09 17:38:11 UTC，Actions run 48363980195 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **c7f4b000b40f03cba594fc546e0d19cae93cd39b**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1548补证：所有层同一真正Robert单位与一个norm理想

由实际Robert函数及规范相容norm构成u_n，原tame投影在每层真生成伴随H¹且没有p^{n−1}损。单分歧循环X_n/V_n中选Nγ=u_n并取(γ)=B^{1−σ}，具体d_{R,n}=NB的Artin评价准确等于原cup行；第一augmentation商与同一理想的ω投影相合。[完整证明](results/R1548-the-projective-kummer-classes-and-global-norms-on-the-affine-division-tower.md)。

实际同步：2026-12-09 17:38:14 UTC，Actions run 48363980195 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **9c5b697f756cb878589ac711dbd5b4efcceac898**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1548补证：普通塔完整augmentation商与惯性位两个循环norm理想

把原普通单位格的ω²分量提升为Z_p[Γ]自由秩一，完整I/I²商由同一Robert norm理想的全Γ轨给出，保留pⁿ精度和真实α角色移位。惯性位拆成两个实际循环子扩张，各自构造norm理想，再组合读取原二维cup；不以循环Hasse定理冒充非循环定理。[完整证明](results/R1548-the-projective-kummer-classes-and-global-norms-on-the-affine-division-tower.md)。

实际同步：2026-12-09 17:38:16 UTC，Actions run 48363980195 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **658ca26b513c688e943c1708d868ff4570c77a0d**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1549补证：两个独立原角的Mehler公式与固定三同源曲线

Mehler公式在两个独立Hermite槽上准确给u_n²=35²·6!·(−540)^{n−6}n![Z^n](AF₂)，其中F₂∈t⁶Q[[t³]]是固定代数函数，A、B满足同一rank2 Picard–Fuchs方程而Z=tB/A。Lagrange将每个原层的平方矩变成真代数t中的留数；保留逆周期坐标，不把它假定为代数。[完整证明](results/R1549-the-explicit-degree-fourteen-input-for-the-full-inert-primary-criterion.md)。

实际同步：2026-12-09 17:38:19 UTC，Actions run 48363980195 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **111bc51c15b2bdd89402bd5569ff74a2ab52ced7**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1549补证：四个实际Hasse系数与首联合Hermite位的完整Frobenius校正

用H_p、H_{5p}、H_{7p}、H_{11p}构成真整J≡A、K/t≡B模p²，先付除p之前所需模p³精度。原联合首位准确为Res F₂WJ^{p+1}/K^{p+2}dt模p²；Wdt/K₀²在全部超奇异双极处无留数，但完整原高极仍保留，尚未得跨p非零。[完整证明](results/R1549-the-explicit-degree-fourteen-input-for-the-full-inert-primary-criterion.md)。

实际同步：2026-12-09 17:38:22 UTC，Actions run 48363980195 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **ad3c49e865e3a9d13c447037da44ecee01718261**；相对前次已读提交，根 README 与本课题 README diff 均为空。
