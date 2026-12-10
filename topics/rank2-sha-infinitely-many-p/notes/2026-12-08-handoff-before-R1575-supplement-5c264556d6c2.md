# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1575-f45de91b4eb3.md](notes/2026-12-08-handoff-before-R1575-f45de91b4eb3.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1575：The asymptotic capacity of the original Hankel numerator ideals

同一个原J_m(L)定义有限二次系数C(L)。若几乎全部ordinary研究素坏，则固定90|k的区间平均≥[τ(k)−τ(k/3^v3k)/2]logX/[F:Q]，取整成本O(1)；保3|d的Fan–Pollack真实构造还迫limsup log(1+C(L))loglogL/logL≥0.6736log2。严格较小的统一上界即足∞，当前逐L上界尚未达到。[完整证明](results/R1575-the-asymptotic-capacity-of-the-original-hankel-numerator-ideals.md)。

实际同步：2026-12-10 05:05:50 UTC，Actions run 48476868926 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **f45de91b4eb3b0356b0c5bae081323a2626c59ef**；相对前次已读提交，根 README 与本课题 README diff 均为空。

原生非快进同步：2026-12-10 05:09:19 UTC 实际 `git pull --rebase origin main` 至 **fd6bcb5492042329bb3e78cec1c39ed32c6b951e**；相对 **9c64792750ca13c7f2f8949a340eb80dc87256f7**，根 README 与本课题 README 差异均为空。

原生恢复同步：2026-12-10 05:41:27 UTC 在新部分克隆实际 `git pull --rebase origin main` 至 **6ad2322ecd5ddb3a23501eb5b89fc72b519b1f28**；根 README 与本课题 README 的 blob 与此前完整已读版本均相同，差异为空。

原生非快进同步：2026-12-10 05:42:53 UTC 实际 `git pull --rebase origin main` 至 **b8609df551bff972387e0ac0bff8295873e2be35**；相对 **6ad2322ecd5ddb3a23501eb5b89fc72b519b1f28**，根 README 与本课题 README 差异均为空。

### R1574补证：The full native tame projection on each wild cylinder

CV Th2.9在原principal180级与全部tame/μ6标记上给固定p、任意固定coarse wild cylinder的联合旧态独立均匀分布。原native primitive能量极限精确为6(1−p^-2)A/(p+1)，且每coarse cylinder深处有raw行p-unit；起始深度未统一于p，仍不等同中心一阶矩。[完整证明](results/R1574-the-fixed-conic-and-marked-hecke-correspondences-of-the-original-angular-product.md)。

实际同步：2026-12-10 05:43:19 UTC，Actions run 48481660669 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **58f526a8f384af8cb35f887ba7053e602a8f5daf**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1574补证：Every native shift correlation and its split-prime spherical density

真实native shift由主torus元转成away-p Hecke矩阵系数，精确C_p(k)=A/m·conjϑ(b)^±k∏Φ_ℓ(|k|e_ℓ)。频率极限密度与Haar的误差O_ε(p^-1+ε)，固定长度方差保全cross项；极限固定p和长度，不据此替换随深度增长的p进中心矩。[完整证明](results/R1574-the-fixed-conic-and-marked-hecke-correspondences-of-the-original-angular-product.md)。

实际同步：2026-12-10 05:43:21 UTC，Actions run 48481660669 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e0f2b09d41b65021743e7000fedaef3adf9cec12**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1572补证：The actual adjoint Beilinson–Flach prime unit and its anticyclotomic lift

RR ThB/Prop5.1将split3-cycle真实adjoint derived BF锁在χK·Kum(π/π̄)非零线上。Chevalley与相对cyclotomic Artin给两ramified素理想差的统一p^s主化及norm-compatible anti p-unit lift；真一步cup目标为opposite严格Selmer的对偶，非零cyclotomic二步Yoneda在原H1上的H3目标为零，不能代替该一步值。[完整证明](results/R1572-the-four-ordinary-refinements-of-the-fixed-cubic-diagonal-class.md)。

实际同步：2026-12-10 05:43:24 UTC，Actions run 48481660669 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **f78512f19db393a1297a731e96ce538de5f74a04**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1575补证：Smith convexity and the sharp first-layer lower limit

无限原analytic格的各阶minimum由同一有限矩形实现，Smith凸性把极点清除的D²损耗改为D。若原bounded Amice第一层非零，双primitive的真实Newton反对角子列给liminf e_m/m²≤τ，native下等号；此处各p子列仍不得直接相加。[完整证明](results/R1575-the-asymptotic-capacity-of-the-original-hankel-numerator-ideals.md)。

实际同步：2026-12-10 05:43:26 UTC，Actions run 48481660669 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **3fa03103a0ca4d36de59c9feb3eb02662cb073f9**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1575补证：The full residue-disk algebra and the two local Hankel bounds

h为原measure首个有disk质量或一阶矩非零的层，d=p^(h−1),b=v_p(d!)。用d个真disk的完整有限自由代数和原整格行列操作得任意stride liminf e_m/m²≤dτ+b；native连同ordinary inner尾得下界τ+b/d。单盘精确τ+h−1仅作校准，未把restriction子列误传全原理想。[完整证明](results/R1575-the-asymptotic-capacity-of-the-original-hankel-numerator-ideals.md)。

实际同步：2026-12-10 05:43:28 UTC，Actions run 48481660669 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **6c2efa7bed306cda9f459aae36c95ff275cabfb0**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1576：The fixed torus spectrum and the original central Euler product

任意固定有限split素方向上的原primitive频谱，对所有保留惯p有同一product spherical极限，不需非Wieferich。outer factor径向收缩的真Euler乘积在收敛区等于ζ^(30)(2+4u)L(E225,1+u)L(E22500,1+u)/(L(χK,1+2u)L(Adπ144,1+2u))；续拓中心阶保留原复杂rank2，尚无与原p进切线的比较。[完整证明](results/R1576-the-fixed-torus-spectrum-and-the-original-central-euler-product.md)。

实际同步：2026-12-10 05:43:31 UTC，Actions run 48481660669 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **1bb0e015bc7c8ad5a1b5043bc4498a7f4b48e6cc**；相对前次已读提交，根 README 与本课题 README diff 均为空。
