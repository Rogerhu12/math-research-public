# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1530-854b57b56394.md](notes/2026-12-08-handoff-before-R1530-854b57b56394.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1530：完整首Hamilton壳与同一原除阶乘Hermite系数

完整首壳在连通theta群的整格中满足 H1/p mod p=48δ[p]^*(g1/ξ1)，ξ1为实际Weil配对给的单位，g1属于固定次数的第二槽空间。无角权整壳在特征零恒零；有限平坦trace的像为(p)，对称theta提升与CM不变量环精确付清分母。原全匹配旧投影的一维性使S=U225⊗V400^(6)，故g1仅为原第一槽p+1阶除阶乘Hermite系数乘同一个非零参考section；七处cutoff与原signed导数的倍率已逐项校准。它没有给第二个独立非零条件，也不把此前全六角平方公式已含的单I_(p+1)判据再报为新结论；无穷研究素数的非消仍待证明。[完整证明](results/R1530-the-complete-first-hamilton-shell-and-its-one-original-divided-hermite-coefficient.md)。

实际同步：2026-12-09 12:33:09 UTC，Actions run 48302722575 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **854b57b5639451a48db525a2ead5c8af2d545209**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1529补证：真实higher norm保留的一次二次标与固定纤维的准确对数

对原θ的每个MW纤维和P∈I^d，d=1,2，Sano higher norm精确为θ(A′+Q_i)⊗P mod I^(d+1)。完整旧标的分裂检测位使每个非零graded标仍非零，普通norm杀I的损失因而可由真实higher norm保留。固定有限S与原赋值阵另给每个纤维所有p-adic logs的代数线性独立。Huber–Kings的Kummer extension及torsion splitting明确说明首因子仍为非挠端点，未成为原primitive torsion θ值；准确log非零也没有提供随层数的赋值上界。[完整证明](results/R1529-full-robert-arrays-on-two-fixed-mordell-weil-fibres-and-their-kummer-quotients.md)。

实际同步：2026-12-09 12:37:20 UTC，Actions run 48303453504 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **15b31f09c611d21f883e129c3a804b3aef1cba94**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1531：原完整角权的整椭圆Fourier对偶与真加法矩阵

在E[p^h]上Tr/p^h给完美整配对，辛Weil Fourier为整对合；原G_s(P+Q)的固定Néron参数矩阵有O(m²)行列式高度，其m=p^(2h)惯性约化亏恰4或6，由固定Kronecker函数的primitive Gauss与绝收Hecke首系数支付。有限平坦商环的整Smith因子另精确为一个0、j−1个p^h和其余单位；固定Taylor截断仅在mod p与其同格，不免费继承高Smith。原二层binom(j,2)角权的Fourier均值修正由原零质量全消，给完整p⁻¹原Robert读数与同旧标Kronecker读数的特征零恒等式；任深primitive角权同样自对偶，全部低层端点修正已计。尚需这些原角读数的无穷研究素数非零，常数秩亏或别处首系数非零不替代它。[完整证明](results/R1531-the-complete-original-angular-weight-under-integral-elliptic-fourier-transform.md)。

实际同步：2026-12-09 12:37:23 UTC，Actions run 48303453504 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **c0da3e1d79c6830ecdcc9b8651b9f255e5842cd2**；相对前次已读提交，根 README 与本课题 README diff 均为空。
