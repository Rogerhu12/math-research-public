# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：77f3281d4c00087b6537f08133df69662ccec9c9。

## 近期已证明

- [**R2119-the-tate-mass-of-every-primitive-dual-orbit-at-a-first-failure-of-transitivity**](results/R2119-the-tate-mass-of-every-primitive-dual-orbit-at-a-first-failure-of-transitivity.md) 已证明。任意分母下，若某阶本原向量首次失去传递性，该层每个对偶轨道的 Tate 极点质量（含无穷位）等于轨道密度乘高度，误差为 O(1+n/Y)，所有密度有绝对正下界。分母质量为高度的小阶时，全部阶仍传递。

- [**R2119-joint-independence-above-any-complementary-primitive-point-and-the-abelian-closure**](results/R2119-joint-independence-above-any-complementary-primitive-point-and-the-abelian-closure.md) 已证明。整 j 高度充分大时，在任意互素补充挠点及全部阿贝尔扩张之上，每组大于 37 的素数的完整分点塔同时保有各自在阿贝尔闭包上的全部像，含无限多个素数。所有实际正规化子层的实阿贝尔子域彼此线性无交。

- [**R2119-simultaneous-transitivity-on-all-primitive-points-at-large-integral-height**](results/R2119-simultaneous-transitivity-on-all-primitive-points-at-large-integral-height.md) 已证明。整 j 高度充分大的有理非 CM 曲线，在每个正整数 n 的所有精确 n 阶挠点上都传递，连共同负号也不须商去。由最小坏层的标量角色得到所有本原频率上模长恰为 n 的有限 Fourier 变换。

- [**R2119-simultaneous-transitivity-on-all-cyclic-isogeny-degrees-at-large-integral-height**](results/R2119-simultaneous-transitivity-on-all-cyclic-isogeny-degrees-at-large-integral-height.md) 已证明。整 j 高度充分大的有理非 CM 曲线在每一个正整数 n 的循环子群上都传递，含任意复合次数。最小不传递次数须至少为高度平方量级，但实际惯性、独立性和 R1838 给出至多高度的 1+ε 次方。特别排除两个大异常素数共享 S₃。

- [**R2119-the-line-field-class-quotients-and-the-half-slope-at-an-actual-pole**](results/R2119-the-line-field-class-quotients-and-the-half-slope-at-an-actual-pole.md) 已证明。循环 pⁿ 子群的定义域次数仅为 (p+1)p^{n−1}，其在完整分点塔内的最大 p 全分裂未分歧阿贝尔商仍有阶 pⁿ 的循环因子（整 j）。存在极点时对数阶的最终斜率恰为一半。延拓为乘 p，整点正极限为 Q_p/Z_p，非整点为零。

- [**R2119-a-corrected-shallow-symbol-on-the-original-nonsplit-normalizer-curve**](results/R2119-a-corrected-shallow-symbol-on-the-original-nonsplit-normalizer-curve.md) 已证明。将零数字行列式的一级正号抛物类显式单射到原非裂正规化子曲线的负号抛物类。给出 Dickson 项的三分之一校正，且好素数 Hecke 特征值恰多乘该素数。

- [**R2119-the-exact-parabolic-symbol-of-the-shallow-hilbert-determinants**](results/R2119-the-exact-parabolic-symbol-of-the-shallow-hilbert-determinants.md) 已证明。将原局部配对多项式明确变为权 p−1 的一级限制偶周期多项式，Dickson 误差随变换消去。形式解空间恰是抛物上同调正部分，维数 ⌊p/12⌋。另证同权尖点形式可在超奇异特殊纤维上插值。

- [**R2119-norms-and-transfer-on-the-maximal-split-quotients-at-all-point-levels**](results/R2119-norms-and-transfer-on-the-maximal-split-quotients-at-all-point-levels.md) 已证明。在原曲线无限分点塔内，相邻单点域最大 p 全分裂未分歧商的范数均为自然约化，理想延拓为乘 p²。逆极限保留一个 Z_p 因子和一个由极点最小深度决定的有限因子，延拓正极限为零，含任意分母。

## 当前缺口和工作文件

总质量允许各方向按轨道比例分担，尚须从原点的局部符号或同源关系中排除这种分配。

用实际极点可出现的 Frobenius 及方向检验均匀性，在整点分支进一步检验超奇异剩余配对。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
