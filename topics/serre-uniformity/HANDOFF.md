# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：4d3e24d2f3fc242a5bf9f70f7d6981ec1bf9cacf。

## 近期已证明

- [**R2119-a-square-root-rank-of-the-actual-first-variation-forms**](results/R2119-a-square-root-rank-of-the-actual-first-variation-forms.md) 已证明。全部互补权的一阶变化系数在几何超奇异点上的评价矩阵，秩至少为 ⌈⌊√((p−5)/2)/4⌋/2⌉。用二幂处的三阶递推消去 Bernoulli 常数项，再以有理频率和合流 Vandermonde 取得一致下界。

- [**R2119-a-nonzero-first-deformation-form-in-every-characteristic-above-thirty-seven**](results/R2119-a-nonzero-first-deformation-form-in-every-characteristic-above-thirty-seven.md) 已证明。对每个 p>37，原行列式的一阶变化系数 Ψ₄ 是非零的权 p+3 尖点形式，至少有一个非特殊几何超奇异点取值非零。只须比较首两个 Fourier 系数，不依赖 Bernoulli 数的正则性。

- [**R2119-the-full-twisted-period-spectrum-on-the-first-supersingular-deformation**](results/R2119-the-full-twisted-period-spectrum-on-the-first-supersingular-deformation.md) 已证明。超奇异点一阶形变上的仿射函数模常数，精确给出权 p+3 的尖点形式，作用为 ℓ⁻¹T_ℓ。二次求导给出权 p−1 尖点形式到此空间的显式同构，扭后的全部周期特征系在这里都出现。还给出原提升行列式下一位的变化量。

- [**R2119-the-isogeny-identity-and-automatic-vanishing-of-the-entire-shallow-hilbert-test**](results/R2119-the-isogeny-identity-and-automatic-vanishing-of-the-entire-shallow-hilbert-test.md) 已证明。在独立 p 标架处特化 Sharifi–Venkatesh 的 K₂ 余循环，证明平滑后的符号映射与 Hecke 作用相容。由不交定理，全部几何超奇异点上的归一化迹恒零。在每个有理好超奇异提升及其二次扭，首层坐标差比的所有 Hilbert 符号自动平凡。

- [**R2119-exact-universal-norms-on-the-point-and-cyclic-subgroup-towers**](results/R2119-exact-universal-norms-on-the-point-and-cyclic-subgroup-towers.md) 已证明。整 j、至多二次扭好超奇异时，判别式除以坐标差六次幂给出所有单点层的相容范数。取横坐标域后再沿生成元取范数，循环子群域唯一 p 理想的六次幂有逐层范数相容的显式生成元。相邻循环扩张的真单位范数指数等于普通类群投降核的阶。

- [**R2119-disjoint-hecke-support-of-the-shallow-symbol-and-the-supersingular-module**](results/R2119-disjoint-hecke-support-of-the-shallow-symbol-and-the-supersingular-module.md) 已证明。零数字模符号经良素数扭曲后的全部 Hecke 特征系与超奇异 Brandt 模不相交，即使略去任意有限多个素数。Brandt 的共同 Eisenstein 特征空间恰为常数。因此若经每个辅助差算子后的符号映射均与 Hecke 作用相容，则原映射恒零。

- [**R2119-a-supersingular-symbol-annihilating-every-inert-cm-orbit**](results/R2119-a-supersingular-symbol-annihilating-every-inert-cm-orbit.md) 已证明。将零数字行列式按 Frobenius 迹及 Cartier 系数归一化，延拓到所有几何超奇异点，值在原非裂曲线的抛物类中。它消去 p 惰性、导子素于 p 的每个虚二次阶的 CM 约化向量及全部 Brandt 平移，含 p 整除类数时。

- [**R2119-the-tate-mass-of-every-primitive-dual-orbit-at-a-first-failure-of-transitivity**](results/R2119-the-tate-mass-of-every-primitive-dual-orbit-at-a-first-failure-of-transitivity.md) 已证明。任意分母下，若某阶本原向量首次失去传递性，该层每个对偶轨道的 Tate 极点质量（含无穷位）等于轨道密度乘高度，误差为 O(1+n/Y)，所有密度有绝对正下界。分母质量为高度的小阶时，全部阶仍传递。

## 当前缺口和工作文件

秩下界允许许多零行，尚不能保证实际有理点的局部检测，且需把非零变化量接入真正的高层必要条件。

核查有理超奇异点的共同零点、横向高层配对及其提升精度。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地执行环境中断，暂以远程方式逐条提交，恢复后接回部分克隆。
