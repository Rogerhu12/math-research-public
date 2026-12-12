# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：2149b9314145472c3527ad7ebb703d5bdf155c57。

## 近期已证明

- [**R2119-precision-two-at-every-transverse-depth-in-the-original-point-tower**](results/R2119-precision-two-at-every-transverse-depth-in-the-original-point-tower.md) 已证明。任意好超奇异短式的系数模 p² 同时确定所有深度 n≥2、所有 [m]P_n+R（R 为 p 挠点）的横向坐标差比值及相容判别式函数的 p-Hilbert 符号。非本原倍数由加法缺陷恒等式和奇数次 Cartier 化到同一权二消失。

- [**R2119-an-absolute-cutoff-for-all-primitive-torsion-transitivity-including-even-levels**](results/R2119-an-absolute-cutoff-for-all-primitive-torsion-transitivity-including-even-levels.md) 已证明。对每条有理非 CM 曲线，任意分母，所有按整除关系极小的本原挠点不传递次数皆有绝对上界，包括偶数和任意重数。给任一已传递的层添入任意个充分大素数及其幂，仍然传递。

- [**R2119-one-steinberg-place-and-every-even-product-of-principal-types**](results/R2119-one-steinberg-place-and-every-even-product-of-principal-types.md) 已证明。任意奇无平方 M>1 的各个指定正则主系，局部符号乘积为正。再指定任意互素素数 s（含 2,3）为乘法约化型。sM 充分大时，精确级 sM² 上必有 W_s=−1 且中心非零的新形式。第二尖的误差为 O_ε((sM)^{−1/2+ε})。

- [**R2119-precision-two-for-all-transverse-hilbert-symbols-at-level-p-squared**](results/R2119-precision-two-for-all-transverse-hilbert-symbols-at-level-p-squared.md) 已证明。好超奇异短式上，p² 阶点加任意 p 挠偏移的所有坐标差比值及相容判别式函数的 p-Hilbert 符号，仅依赖方程模 p²。关键残数由两次 Cartier 化为全级一权二形式，故为零。

- [**R2119-an-absolute-bound-for-every-minimal-odd-primitive-failure**](results/R2119-an-absolute-bound-for-every-minimal-odd-primitive-failure.md) 已证明。任意分母的有理非 CM 曲线，每一个按整除关系极小的奇数阶本原点不传递次数都有绝对上界。包括多个大素数与全部奇数辅助层的混合。对三次商另处理了 9 和 11 的射影四次对称群及二层。

- [**R2119-rank-zero-with-any-prescribed-regular-types-at-squarefree-level**](results/R2119-rank-zero-with-any-prescribed-regular-types-at-squarefree-level.md) 已证明。奇无平方 n 上逐个指定任意正则主系和深度零尖系。对与 n 互素且导子至多 n^{1/2−δ} 的二次扭，只要扭后总根数为正，就有恰为所选全部局部型且扭后解析秩零的权二新形式（n 充分大）。用局部矩阵系数的平方和同时处理任意多个尖系。

- [**R2119-an-absolute-bound-for-the-support-of-all-real-nonsplit-quadratic-relations**](results/R2119-an-absolute-bound-for-the-support-of-all-real-nonsplit-quadratic-relations.md) 已证明。同一有理非 CM 曲线上，任意多个奇素数的非裂正规化子所给实二次角色若乘积平凡，参与素数的乘积有绝对上界。允许任意分母和变化二次域。证明用一个指定有限尖系和其余偶主系的中央非消失及实际真极点首系数。

- [**R2119-one-fewer-lifting-digit-for-all-transverse-point-field-symbols**](results/R2119-one-fewer-lifting-digit-for-all-transverse-point-field-symbols.md) 已证明。对每个 n≥2，好超奇异方程的系数模 p^{n+1} 一致时，点域中所有带 p 挠偏移的 pⁿ 阶坐标差比之间的 p-Hilbert 符号相同，包含相容范数单位。证明保留临界深度差二的项，由标量惯性消去。

## 当前缺口和工作文件

任意高层在这些标记上至多读出形变首位，仍可能完全自动消失。还需处理有分母及非好约化。

用曲线上的互反将同一障碍降到有限个首层配对，查明首位是否可见。并行处理原点辅助标记上的全部轨道。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
