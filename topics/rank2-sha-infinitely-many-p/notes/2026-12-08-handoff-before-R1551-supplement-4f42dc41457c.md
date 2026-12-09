# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1549-supplement-5a1a75b83d99.md](notes/2026-12-08-handoff-before-R1549-supplement-5a1a75b83d99.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1549补证：联合Hermite截面的六个完整旧标记Eisenstein项

以原648点和指定Vélu三同源构造F₂的六项实际代数公式，先取90δ原像再同源以保留旧3标记。两个独立原Hermite角的平方与原中央Hecke值有准确共同尺度；由u₆、u₁₂及中央值正号付清相位，并得B₁₂/B₆=148720/1701及F₂=t⁶−29t⁹/162+…，不提前丢弃六项的低阶相消。[完整证明](results/R1549-the-explicit-degree-fourteen-input-for-the-full-inert-primary-criterion.md)。

实际同步：2026-12-09 17:38:24 UTC，Actions run 48363980195 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5a1a75b83d995c493e3b0d6b995140a9a2d40c48**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1550：原首槽的本原逆与外部分母素数的有效逃逸

原有理函数的真实tame投影有µ=0，连通位本原值准确为d_η,p/φ(p^{m−1})。外部非单位素数满足m≪_p1+v_p(ℓ^{D_p}−1)，故固定外部素数最终全是单位；证明给CM稳定子与实际极除子的统一Bézout界。四个原J参考在临界tame槽的赋值准确为−1/φ，因此d_{ω⁻¹,p}<4足够给整个通常主部有限。[完整证明](results/R1550-the-primitive-inverse-and-the-two-ordinary-coefficients-of-the-original-function.md)。

实际同步：2026-12-09 17:38:27 UTC，Actions run 48363980195 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **503c11df0d67c2120b2f47917d27f75bd07ae7c6**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1551：固定秩零扭曲在反圆周环类塔上的严格二层

以F=Q(√−2)反圆周首类和固定rankzero E−1800作中心，对每层实反射子域J_n得到(Z/pⁿ)^b注入严格Selmer；在全塔准确识别原compact cup核为(γ−1)²-torsion负部，正部恰原strict群。首层剩块明确为具体tame残余盖类群的E[p]同型商；标量p-rational性不自动控制它。[完整证明](results/R1551-the-fixed-rank-zero-twist-in-the-anticyclotomic-ring-class-tower.md)。

实际同步：2026-12-09 17:38:29 UTC，Actions run 48363980195 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **976cfa683913264c2c99593abab8ebf06827eebb**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1549补证：原两位期间的Jacobi多项式与固定Cauchy矩

同一二阶周期方程在λ₀=−4d(d+2)有真实degree d<p/4 Jacobi解，两条归一期及其一阶λ变分完整写成固定三cusp的log与一条迭代积分。m=floor(p/12)的移动多项式全由固定双边Cauchy矩b_j(β)及一阶对数矩子式读取；所需窗中参数变分余项真落p²。完整F₂加权留数及高极原样保留。[完整证明](results/R1549-the-explicit-degree-fourteen-input-for-the-full-inert-primary-criterion.md)。

实际同步：2026-12-09 17:45:09 UTC，Actions run 48365414131 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **4d47d74ac89711e986fcc57816bff54e595f6019**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1550补证：原有理函数的两个普通系数与split-7移动jet

原648标记给固定g(t)，整p-typical参数把唯一p分母准确化为Z=V°−Ht^k logZ。A_j=(jk)⁻¹[t^{jk−1}]g′Z^j的前两零和后两非零准确检测原首槽约化阶2或3，足以给通常有限。五个同源移动jet在足够深split-7非平单边投影上Fp独立，首两行U₁=G^p−HG；完整无权sphere仍在原坏条件下全零。[完整证明](results/R1550-the-primitive-inverse-and-the-two-ordinary-coefficients-of-the-original-function.md)。

实际同步：2026-12-09 17:45:12 UTC，Actions run 48365414131 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e3ee1835062a42be9b384163b0f804d757aba077**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1549补证：原单theta角与Jacobi双覆盖上的整两位约化

真热方程保留u_{2j}/j!的准确阶乘，给原单槽的固定半权代数函数。首Cartier在原点普遍为零，下一位才是原N_p端点；含补周期log(A/B)的全部p²校正已写成一个整超椭圆微分。整Hermite减法清掉所有移动Jacobi极，保留fixed old、无穷远及除p后不可丢的精确导数边界。[完整证明](results/R1549-the-explicit-degree-fourteen-input-for-the-full-inert-primary-criterion.md)。

实际同步：2026-12-09 17:58:13 UTC，Actions run 48368061748 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **95f6d369b16deefdc608e715d911805751285f60**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1550补证：全部原普通矩的固定3889维整旧函数迹

两极Kronecker核的完整p^n迹是单位，故每个原有限标签有真整椭圆插值。与原G相乘后trace落在固定3889维旧Riemann–Roch空间，O值准确为原普通矩。完整旧射线上底section严格等于(ρ^n−ρ^{n−1})G，全部旧留数为单位；相反connected处有无条件整系数界和精确logarithm wrap边界，未由section非零偷换O非零。[完整证明](results/R1550-the-primitive-inverse-and-the-two-ordinary-coefficients-of-the-original-function.md)。

实际同步：2026-12-09 17:58:16 UTC，Actions run 48368061748 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **bd0142bee4afb1e4243d48c629db2144c1ca94ea**；相对前次已读提交，根 README 与本课题 README diff 均为空。
