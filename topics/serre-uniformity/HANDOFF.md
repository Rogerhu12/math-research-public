# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：7bdf61fe49eb2815aa10c6dff101953325f823c4。

## 近期已证明

- [**R2119-the-local-odd-angular-index-test-and-its-variation-on-supersingular-lifts**](results/R2119-the-local-odd-angular-index-test-and-its-variation-on-supersingular-lifts.md) 已证明。每个奇 j≥3 的实际角单位在 p 处饱和当且仅当 ℘ 展开的第 (p+1)j−2 项模 p 非零。给出随提升参数的精确多项式和次数界。其余加性约化行可直接用相应的 CM 方程作同一检验。

- [**R2119-first-cartan-exit-and-the-two-divided-classes-of-the-actual-pole-ideal**](results/R2119-first-cartan-exit-and-the-two-divided-classes-of-the-actual-pole-ideal.md) 已证明。横坐标差比值在 t²、t^{2p} 两权上模 p 非零当且仅当实际正规化子深度恰一，含任意极点、全部 p 处局部类型。深度至少二时，同一极点理想的重数还能同时除以 p 后在两权消失。整点情形相应最高阶指数至少被 p² 整除。

- [**R2119-one-ideal-in-the-whole-torsion-coordinate-field-and-three-integral-annihilators**](results/R2119-one-ideal-in-the-whole-torsion-coordinate-field-and-three-integral-annihilators.md) 已证明。在整个横坐标域内，以 Tate 线性泛函定向全部真极点。用实际重数形成的同一个理想在 t²、t^{p+1}、t^{2p} 三个整 p 进类群分量同时为零。每个子域上的共轭理想比生成群阶又有只依赖 p、次数的统一整除式。

- [**R2119-all-exact-order-class-numbers-on-the-actual-torsion-coordinate-field**](results/R2119-all-exact-order-class-numbers-on-the-actual-torsion-coordinate-field.md) 已证明。整点在整个 p 挠横坐标域上，所有非平凡旋转角的实对数同时具有 pH 量级，各精确阶都有整指数公式。h_K>1 且 H≤p^{2+o(1)} 时，每个在 p 分歧的精确阶类数因子几何均值至少 p^{2/3+δ}，相对类数至少 p^{(2/3+δ/2)(p²−1)/2}。

- [**R2119-a-common-tate-normalization-and-simultaneous-ray-orders-on-the-odd-side**](results/R2119-a-common-tate-normalization-and-simultaneous-ray-orders-on-the-odd-side.md) 已证明。在实际 K(μ_p) 最大实子域的奇角各层，统一配对根和 Tate 根可精确消掉坐标差的首单位。所有余下共轭方向的射线类群直积中，极点理想比共同生成群的阶仍整除同一个 Δ_m，不按模数数目重复支付。

- [**R2119-the-odd-pole-ideal-with-the-exact-multiplicities-and-simultaneous-class-orders**](results/R2119-the-odd-pole-ideal-with-the-exact-multiplicities-and-simultaneous-class-orders.md) 已证明。非整点在 K(μ_p) 的最大实子域内，可对每个极点统一选一处上方素理想。保留实际重数 −v_q(j)/p 后，其乘积在 ω ε_K 整 p 进类群分量严格为零。所有奇角子域上相反理想的共轭生成群阶同时整除只由 p 与子域次数决定的显式整数。

- [**R2119-all-odd-angular-regulators-and-their-exact-order-class-number-factors**](results/R2119-all-odd-angular-regulators-and-their-exact-order-class-number-factors.md) 已证明。整点实际坐标差构成的单位格在每个奇旋转角都满秩，首野权上 p 饱和。所有精确阶角的相对类数因子几何均值同时 ≫ε (pD)^{1/2−ε}/(pH)。类数大于一且 H≤p^{2+o(1)} 时每项均 ≥p^{1/6+δ}，全域相对类数至少 p^{(1/12+δ/3)p}。

- [**R2119-the-exact-count-over-fixed-inertias-and-the-affine-correction-at-depth-one**](results/R2119-the-exact-count-over-fixed-inertias-and-the-affine-correction-at-depth-one.md) 已证明。任意层固定可行极点惯性后，允许首位为零的精确歧义数为指定类群核的阶乘 1 或 p。首层另给出含全部不可见首位的精确公式，区分普通虚单位能否单独校正 p 处规范。

## 当前缺口和工作文件

局部零值仍有两种来源，全局指数或单位局部化退化。提升参数的平均不能代替实际点。

在整个横坐标域同时测试两个共轭权的局部化，寻找不依赖提升参数的非消失或反射障碍。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
