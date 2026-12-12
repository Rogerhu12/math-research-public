# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：f1b4d0eb9c20e608ede872efaa9ff5341845205a。

## 近期已证明

- [**R2119-norms-and-transfer-on-the-maximal-split-quotients-at-all-point-levels**](results/R2119-norms-and-transfer-on-the-maximal-split-quotients-at-all-point-levels.md) 已证明。在原曲线无限分点塔内，相邻单点域最大 p 全分裂未分歧商的范数均为自然约化，理想延拓为乘 p²。逆极限保留一个 Z_p 因子和一个由极点最小深度决定的有限因子，延拓正极限为零，含任意分母。

- [**R2119-an-absolute-polynomial-bound-for-all-nontrivial-reflection-indices**](results/R2119-an-absolute-polynomial-bound-for-all-nontrivial-reflection-indices.md) 已证明。每个 d∣N、d∤p−1 的原始角单位指数几何均值至多常数乘 p²d⁵ log(2d)log(2p)，无需限制高度和导子。任一该纯分量的非扭单位高度至少为常数乘 H/(p d⁴ log(2d)log(2p))。得到全部这些类数因子的双边界。

- [**R2119-the-maximal-split-class-fields-of-one-point-in-the-infinite-torsion-tower**](results/R2119-the-maximal-split-class-fields-of-one-point-in-the-infinite-torsion-tower.md) 已证明。在完整无穷分点塔中精确求出 K(P_n)、Q(P_n) 及单横坐标域的最大处处未分歧且 p 全分裂阿贝尔商，含任意极点。整点时后两域每层均有阶 p^n 的循环商，前者另有阶 p^{min(n,h)} 的因子。

- [**R2119-the-period-polynomial-space-of-all-three-term-coordinate-symbol-identities**](results/R2119-the-period-polynomial-space-of-all-three-term-coordinate-symbol-identities.md) 已证明。坐标差的全部三项 Steinberg 关系，等价于浅层配对反对称多项式的三项和落在一条 Dickson 直线上。精确解空间维数为 ⌊(p+3)/4⌋−⌊(p+1)/6⌋−1，不能仅凭这些关系推出全消失。

- [**R2119-height-free-upper-bounds-for-the-three-small-primitive-angular-indices**](results/R2119-height-free-upper-bounds-for-the-three-small-primitive-angular-indices.md) 已证明。对 d=3,4,6 整除 p+1 的各层，实际精确阶角单位指数至多 O(p⁴ log²p)，常数不依赖高度、符号域及导子。反射负方向的基本单位高度至少为常数乘 H/(p log p)。

- [**R2119-the-rational-point-and-single-coordinate-fields-at-every-torsion-depth**](results/R2119-the-rational-point-and-single-coordinate-fields-at-every-torsion-depth.md) 已证明。在 Q(P_n)、Q(x(P_n)) 上，H_n 内 p 全分裂最大商均为阶 p^{max(0,n−h)} 的实圆分扩张，任意分母都处处未分歧。两域的最大绝对阿贝尔子域精确为 (K Q(μ_{p^{min(n,h)}}))⁺，且 K(P_n) 对 Q(P_n) 有限位未分歧。

- [**R2119-the-complete-first-level-local-symbol-obstruction-on-rational-good-disks**](results/R2119-the-complete-first-level-local-symbol-obstruction-on-rational-good-disks.md) 已证明。好或二次扭好超奇异行的首层坐标差比之间，所有有序 Hilbert 符号同时消失等价于全部互补零数字行列式消失。它们仅依赖有理特殊纤维。增设本题 Actions 工作流 serre-hurwitz-pair-272e.yml 检验联合零集。

- [**R2119-the-zero-digit-determinant-is-constant-on-every-rational-supersingular-disk**](results/R2119-the-zero-digit-determinant-is-constant-on-every-rational-supersingular-disk.md) 已证明。对每个互补偶权 a+b=p+1，G_bD_a−G_aD_b 模 p 只依赖原超奇异特殊纤维。在指定横切变形上，整个多项式严格等于常数加一个倍数的 t−t^p。单用形式导数会误判一阶提升的可见性。

## 当前缺口和工作文件

这些映射只计算完整分点塔内的商，不能把正极限为零误作原类群主化。须把未取范数的单位或其它额外关系接入。

核查实际超奇异剩余配对与权 p−1 的模符号对应，结合固定次数与 p 次角单位的共同子域。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
