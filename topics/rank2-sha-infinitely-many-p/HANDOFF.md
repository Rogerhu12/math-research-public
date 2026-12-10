# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1566-supplement-64f14e8699c5.md](notes/2026-12-08-handoff-before-R1566-supplement-64f14e8699c5.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1566补证：All first-layer Weil graphs descend to a fixed integral old theta group

全 p+1 原 Weil 图以真刚化下降到固定旧整 theta 格上的有限 isometry 群；逐图核斜率在 p² 层精确为 θ 的同一原 wild 标记，保留矩阵相位和旧 2、3、5。单图/中心非零仍不能代替全部图原和非零。[完整证明](results/R1566-heights-and-galois-orbits-of-the-original-torsion-theta-values.md)。

实际同步：2026-12-10 02:50:30 UTC，Actions run 48459624265 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **64f14e8699c5ccb5493461b37392266dfc54df92**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1567补证：The native sigma germ on the actual Verschiebung cover and its marked residue

在实际 étale Verschiebung 覆盖上以 ψ 的对数微分实现原 σ 所需有限 jet，把 y_p 写成旧 2-torsion 上一枚带完整 trace 的留数；全 Cartier 映像非零不等于原留数非零，primitive 修正保留其全部额外极点。[完整证明](results/R1567-wild-character-measures-and-the-original-theta-coefficient-sections.md)。

实际同步：2026-12-10 02:50:33 UTC，Actions run 48459624265 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **243fb16a4e12ffbaf5f250a3fffabd90db6aedf2**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1567补证：The complete second Cartier image of the native ordinary residue

p>110 时在有理商 P¹_Y 上精确 C_p²η_p=(y_p/6)dlog((Y−1)/Y)，因全部极阶小于 p²，原 y_p=0 等价整个第二 Cartier 像零。输入仍随 p 变化，不据此宣称固定连接 p-curvature 消失。[完整证明](results/R1567-wild-character-measures-and-the-original-theta-coefficient-sections.md)。

实际同步：2026-12-10 02:50:36 UTC，Actions run 48459624265 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **46075a83bede15cf168dd84f3fb72c63c3a824d5**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1568：Integral moments on all signed spheres of the original definite table

原 B3 定表每一偶半径球经真 j 中心、旧六单位及 signed 整除给 Θ_T∈Z_p[[S]]；a_{p,m}=(-1)^{m−1}p^{1−m}Σ_{k>0}k²h_{p,m}(k) 为整数并模 p^m 逼近 [S]Θ_T。与原 Rubin/Lubin–Tate F 的秩二导数比较后，整 usual p-primary 无限等价所有层原矩被 p^{2m−1} 整除；无限多个 p 的失败仍待证。[完整证明](results/R1568-integral-moments-on-all-signed-spheres-of-the-original-definite-table.md)。

实际同步：2026-12-10 02:50:38 UTC，Actions run 48459624265 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **77e0605e92472eb3c3b2385350e389d95417ed14**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1568补证：Order comparison at every good inert prime and three complete first spheres

以非零标尺的阶数比较消去原整归一的有限例外，p>5 惯性时原整数矩非零给完整 usual 主部有限。Actions 精确枚举 p=17,29,41 的整个首圈，二次矩模 p 分别为7、2、15，故这三枚 usual p-primary 均有限；未断言群为零或无穷素数。[完整证明](results/R1568-integral-moments-on-all-signed-spheres-of-the-original-definite-table.md)。

实际同步：2026-12-10 02:54:06 UTC，Actions run 48460154712 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **10a29a8808435ee5404512ae88bb16001bd0ac63**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1568补证：The all-depth old matrix alphabet and the integral first moment of the single original coordinate

真 nonbacktracking quaternion 分解把所有层 Weil 图放入同一固定整旧 isometry 群；mixed CB 行各系数统一 O(p)。保全部 signed 谱后整除给 F^ι 乘参考单位，故原单 F 一导由 p^{1-h}Σ_j j b_h(j) 模 p^h 精确读取，不再只读平方周期；所有层强整除仍可同时发生。[完整证明](results/R1568-integral-moments-on-all-signed-spheres-of-the-original-definite-table.md)。

实际同步：2026-12-10 02:54:09 UTC，Actions run 48460154712 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **10cba402837860d6a209f84c71078f43bfce9ead**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1568补证：Balanced lifting, the exact first-last-digit increment, and nonrationality

原行绝对值≤(p+1)/3<p/2，使 mod p 的 Θ 唯一恢复所有整层；下一原矩 digit 为首尾 wild digit 的真相关并须保旧 carry。Cornut–Vatsal 的真 norm 纤维与原非恒定表排除任何固定周期，给每个生成元下 mod p Θ 非有理；不由此排除 S² 因子。[完整证明](results/R1568-integral-moments-on-all-signed-spheres-of-the-original-definite-table.md)。

实际同步：2026-12-10 02:54:12 UTC，Actions run 48460154712 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **7a72e586280b4e3b90e85506b644986f221d0e73**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1566补证：The exact level-180 action including every quaternion graph sign

刚化 correspondence 的 Lefschetz 真迹化为非退化 Hermitian Gauss 和；避固定旧集合后 Tr=χ_{−3}(D0)。固定旧 correction 定完全部 scalar，得 U_Q=(−1)^hρ((Q/p^h)^{-1} mod180)，ρ 为同一有限 pullback 表示；原圆上全部 multiplicity 和一导非零仍需证明。[完整证明](results/R1566-heights-and-galois-orbits-of-the-original-torsion-theta-values.md)。

实际同步：2026-12-10 02:54:15 UTC，Actions run 48460154712 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **da0a157b311c424e0f9bf64cb76f0cb2f041c2ed**；相对前次已读提交，根 README 与本课题 README diff 均为空。
