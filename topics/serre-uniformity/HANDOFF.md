# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：05cd5c33c705a1d5585529df89ca42ef4ca881fb。

## 近期已证明

- [**R2119-an-absolute-bound-for-the-support-of-all-real-nonsplit-quadratic-relations**](results/R2119-an-absolute-bound-for-the-support-of-all-real-nonsplit-quadratic-relations.md) 已证明。同一有理非 CM 曲线上，任意多个奇素数的非裂正规化子所给实二次角色若乘积平凡，参与素数的乘积有绝对上界。允许任意分母和变化二次域。证明用一个指定有限尖系和其余偶主系的中央非消失及实际真极点首系数。

- [**R2119-one-fewer-lifting-digit-for-all-transverse-point-field-symbols**](results/R2119-one-fewer-lifting-digit-for-all-transverse-point-field-symbols.md) 已证明。对每个 n≥2，好超奇异方程的系数模 p^{n+1} 一致时，点域中所有带 p 挠偏移的 pⁿ 阶坐标差比之间的 p-Hilbert 符号相同，包含相容范数单位。证明保留临界深度差二的项，由标量惯性消去。

- [**R2119-a-square-root-rank-of-the-actual-first-variation-forms**](results/R2119-a-square-root-rank-of-the-actual-first-variation-forms.md) 已证明。全部互补权的一阶变化系数在几何超奇异点上的评价矩阵，秩至少为 ⌈⌊√((p−5)/2)/4⌋/2⌉。用二幂处的三阶递推消去 Bernoulli 常数项，再以有理频率和合流 Vandermonde 取得一致下界。

- [**R2119-a-nonzero-first-deformation-form-in-every-characteristic-above-thirty-seven**](results/R2119-a-nonzero-first-deformation-form-in-every-characteristic-above-thirty-seven.md) 已证明。对每个 p>37，原行列式的一阶变化系数 Ψ₄ 是非零的权 p+3 尖点形式，至少有一个非特殊几何超奇异点取值非零。只须比较首两个 Fourier 系数，不依赖 Bernoulli 数的正则性。

- [**R2119-the-full-twisted-period-spectrum-on-the-first-supersingular-deformation**](results/R2119-the-full-twisted-period-spectrum-on-the-first-supersingular-deformation.md) 已证明。超奇异点一阶形变上的仿射函数模常数，精确给出权 p+3 的尖点形式，作用为 ℓ⁻¹T_ℓ。二次求导给出权 p−1 尖点形式到此空间的显式同构，扭后的全部周期特征系在这里都出现。还给出原提升行列式下一位的变化量。

- [**R2119-the-isogeny-identity-and-automatic-vanishing-of-the-entire-shallow-hilbert-test**](results/R2119-the-isogeny-identity-and-automatic-vanishing-of-the-entire-shallow-hilbert-test.md) 已证明。在独立 p 标架处特化 Sharifi–Venkatesh 的 K₂ 余循环，证明平滑后的符号映射与 Hecke 作用相容。由不交定理，全部几何超奇异点上的归一化迹恒零。在每个有理好超奇异提升及其二次扭，首层坐标差比的所有 Hilbert 符号自动平凡。

- [**R2119-exact-universal-norms-on-the-point-and-cyclic-subgroup-towers**](results/R2119-exact-universal-norms-on-the-point-and-cyclic-subgroup-towers.md) 已证明。整 j、至多二次扭好超奇异时，判别式除以坐标差六次幂给出所有单点层的相容范数。取横坐标域后再沿生成元取范数，循环子群域唯一 p 理想的六次幂有逐层范数相容的显式生成元。相邻循环扩张的真单位范数指数等于普通类群投降核的阶。

- [**R2119-disjoint-hecke-support-of-the-shallow-symbol-and-the-supersingular-module**](results/R2119-disjoint-hecke-support-of-the-shallow-symbol-and-the-supersingular-module.md) 已证明。零数字模符号经良素数扭曲后的全部 Hecke 特征系与超奇异 Brandt 模不相交，即使略去任意有限多个素数。Brandt 的共同 Eisenstein 特征空间恰为常数。因此若经每个辅助差算子后的符号映射均与 Hecke 作用相容，则原映射恒零。

## 当前缺口和工作文件

这排除了多素数的实二次关系，尚不排除没有这种关系的孤立大异常素数。须同时审查三次商和更一般的联合像。

用同一真极点的多素数三次角和联合单点传递性，限制全部辅助层与原异常素数的交域。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
