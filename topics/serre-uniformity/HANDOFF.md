# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：71c8e750cb04b58ac73ab095d0692f768db6683f。

## 近期已证明

- [**R2119-openness-of-the-actual-two-root-images-over-all-rational-elliptic-torsion**](results/R2119-openness-of-the-actual-two-root-images-over-all-rational-elliptic-torsion.md) 已证明。每个原始剖面三对根及任意固定有限个正幂，在加入全部有理椭圆曲线的一切挠点域后，任意固定有限组 ℓ≥7 的联合特殊线性像仍开。相同射影剩余核只容许有限多个有理 j，若像不开则其李代数被迫来自其中一条有理曲线，与几何不同源矛盾。

- [**R2119-geometric-separation-across-all-powers-of-the-three-two-root-curves**](results/R2119-geometric-separation-across-all-powers-of-the-three-two-root-curves.md) 已证明。同一实际剖面上任意预先固定有限个不同正幂和三对根的全部曲线两两几何不同源。不同幂的稳定高度主项相差线性量，次数有界的定义域上同源定理仅允许对数差。这也覆盖二挠的循环三次情形。

- [**R2119-all-fixed-covers-admitting-lifts-of-a-raw-pair-on-the-elliptic-torsion-tower**](results/R2119-all-fixed-covers-admitting-lifts-of-a-raw-pair-on-the-elliptic-torsion-tower.md) 已证明。对整个原椭圆挠点塔，原始有序对商能沿无界 p 提升的固定连通覆盖恰为次数整除 16 的幂映射。对相容十六次根则只有一次覆盖，所有固定 Galois 覆盖保持全群。三个局部极限均为指数函数的 Möbius 变换且遗漏值交集为空。

- [**R2119-joint-three-pair-images-from-the-original-denominator-depth**](results/R2119-joint-three-pair-images-from-the-original-denominator-depth.md) 已证明。任何固定有限组 ℓ≥5，在半次幂个实际剖面上，三对曲线在 L 合成全部阿贝尔扩张上同时包含深度 h_ℓ=min_q v_ℓ(d_q) 的三个主同余核。若各 h_ℓ=0，满直积在加入全部有理椭圆挠点后仍保持。用同一真极点的三种惯性位置及共轭简单商的非稳定性。

- [**R2119-separate-simple-collisions-of-all-three-cyclic-ratios-on-the-elliptic-tower**](results/R2119-separate-simple-collisions-of-all-three-cyclic-ratios-on-the-elliptic-tower.md) 已证明。任意平衡剖面在原椭圆模曲线的所有更深挠点级上，三个 W(r_i) 的函数域幂类逐一独立。Poisson 次项把第三标记分开，再比较十六个目标的简单原像数和次项零点数。特别地原始三分点的旋转范数在这些函数域中不能成为立方。

- [**R2119-the-three-conjugate-two-root-curves-are-never-geometrically-isogenous**](results/R2119-the-three-conjugate-two-root-curves-are-never-geometrically-isogenous.md) 已证明。三个共轭的两根曲线在所有高度两两几何不同源，也不与任何有理椭圆曲线同源。若同源，每棵素数同源树的等距中心给出有理曲线。奇方向由固定奇级满群排除，二方向只剩边次数 4 或 16，三个尖点参数的比不可能同时是本原二次或四次单位根。

- [**R2119-full-joint-odd-level-images-for-the-actual-two-root-elliptic-curves**](results/R2119-full-joint-odd-level-images-for-the-actual-two-root-elliptic-curves.md) 已证明。由原始三次标记中固定两根 z_i,z_j 及零组成的椭圆曲线，对任意固定互异正幂 d 同时有固定奇级满特殊线性群。在全部阿贝尔域上任意固定有限组 ℓ≥5 的完整 Tate 模亦是直积。尽管端点分歧，x^{48d} 在 1 上的新分支足以通过亏格检验。

- [**R2119-no-shifted-pair-power-on-any-elliptic-torsion-level-by-two-poisson-limits**](results/R2119-no-shifted-pair-power-on-any-elliptic-torsion-level-by-two-poisson-limits.md) 已证明。全部原平衡剖面的有序对商作为模函数，同时对每个非零复数 a 都有 R_i/R_j−a 的内部单零点。选旋转的下左元同时控制两个约化方向，再由 Poisson 极限、第二次缩放及全分歧值上界得出。任何更深的原椭圆挠点级都不能使移位成为幂。

## 当前缺口和工作文件

此为有限指数结论，指数可变。要应用于一致性须由实际异常点强迫这些表示的某个因子只能来自原有理分点塔，或产生别的直接矛盾。

分析移动分支的模函数覆盖，另找对原 p 处及所有真极点同时施加限制的算术条件。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
