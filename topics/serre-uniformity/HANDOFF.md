# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：efb698b1abda3df93324400346620a1f05980dd8。

## 近期已证明

- [**R2119-joint-three-pair-images-from-the-original-denominator-depth**](results/R2119-joint-three-pair-images-from-the-original-denominator-depth.md) 已证明。任何固定有限组 ℓ≥5，在半次幂个实际剖面上，三对曲线在 L 合成全部阿贝尔扩张上同时包含深度 h_ℓ=min_q v_ℓ(d_q) 的三个主同余核。若各 h_ℓ=0，满直积在加入全部有理椭圆挠点后仍保持。用同一真极点的三种惯性位置及共轭简单商的非稳定性。

- [**R2119-separate-simple-collisions-of-all-three-cyclic-ratios-on-the-elliptic-tower**](results/R2119-separate-simple-collisions-of-all-three-cyclic-ratios-on-the-elliptic-tower.md) 已证明。任意平衡剖面在原椭圆模曲线的所有更深挠点级上，三个 W(r_i) 的函数域幂类逐一独立。Poisson 次项把第三标记分开，再比较十六个目标的简单原像数和次项零点数。特别地原始三分点的旋转范数在这些函数域中不能成为立方。

- [**R2119-the-three-conjugate-two-root-curves-are-never-geometrically-isogenous**](results/R2119-the-three-conjugate-two-root-curves-are-never-geometrically-isogenous.md) 已证明。三个共轭的两根曲线在所有高度两两几何不同源，也不与任何有理椭圆曲线同源。若同源，每棵素数同源树的等距中心给出有理曲线。奇方向由固定奇级满群排除，二方向只剩边次数 4 或 16，三个尖点参数的比不可能同时是本原二次或四次单位根。

- [**R2119-full-joint-odd-level-images-for-the-actual-two-root-elliptic-curves**](results/R2119-full-joint-odd-level-images-for-the-actual-two-root-elliptic-curves.md) 已证明。由原始三次标记中固定两根 z_i,z_j 及零组成的椭圆曲线，对任意固定互异正幂 d 同时有固定奇级满特殊线性群。在全部阿贝尔域上任意固定有限组 ℓ≥5 的完整 Tate 模亦是直积。尽管端点分歧，x^{48d} 在 1 上的新分支足以通过亏格检验。

- [**R2119-no-shifted-pair-power-on-any-elliptic-torsion-level-by-two-poisson-limits**](results/R2119-no-shifted-pair-power-on-any-elliptic-torsion-level-by-two-poisson-limits.md) 已证明。全部原平衡剖面的有序对商作为模函数，同时对每个非零复数 a 都有 R_i/R_j−a 的内部单零点。选旋转的下左元同时控制两个约化方向，再由 Poisson 极限、第二次缩放及全分歧值上界得出。任何更深的原椭圆挠点级都不能使移位成为幂。

- [**R2119-full-specialization-of-fixed-regular-covers-at-the-raw-theta-values**](results/R2119-full-specialization-of-fixed-regular-covers-at-the-raw-theta-values.md) 已证明。原始两两商及 z_i 对任何固定且在 0、∞ 不分歧的正则 Galois 覆盖，在十六次根生成的次数至多六的域上保持全群，在标记域上指数至多二。极大子群商经十六次拉回后亏格至少 15(n−1)，原始性把 Faltings 论证推广到合数次数。

- [**R2119-adjacent-rotation-obstructions-in-two-actual-quadratic-class-groups**](results/R2119-adjacent-rotation-obstructions-in-two-actual-quadratic-class-groups.md) 已证明。相邻退化给出的两列三秩分别下推到 K 和 K_{εδ} 的真极点分裂类群商。仅可能另损失二挠三阶惯性素数个数及绝对常数，第二列仅损失其中 q≡1 mod3 者；p≡1 mod3 时此项全无。

- [**R2119-successive-rotation-coincidences-force-unramified-cubic-rank-in-the-original-field**](results/R2119-successive-rotation-coincidences-force-unramified-cubic-rank-in-the-original-field.md) 已证明。原始 r,z,r³,z³,… 相邻两组三次旋转都退化为单一立方类时，后一组在 L 中三以外全部不分歧。固定长度下所有这样的 z 列、r 列分别独立，二挠符号非平凡时两列直和。扣除三上局部维数后均进入真极点全分裂的无分歧类群商。

## 当前缺口和工作文件

深度可能任大，更未处理整源上的有限层三对独立性。满像已表明这些二根曲线不可能由有理椭圆挠点统一供应。

研究无极点时在全部有理挠点域上余下的李代数，并检验固定覆盖提升的几何必要条件。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
