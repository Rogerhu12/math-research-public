# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：5ff0d9ba1a1d07d04f8b972696cc10e6bb6943d0。

## 近期已证明

- [**R2119-all-exact-order-class-numbers-on-the-actual-torsion-coordinate-field**](results/R2119-all-exact-order-class-numbers-on-the-actual-torsion-coordinate-field.md) 已证明。整点在整个 p 挠横坐标域上，所有非平凡旋转角的实对数同时具有 pH 量级，各精确阶都有整指数公式。h_K>1 且 H≤p^{2+o(1)} 时，每个在 p 分歧的精确阶类数因子几何均值至少 p^{2/3+δ}，相对类数至少 p^{(2/3+δ/2)(p²−1)/2}。

- [**R2119-a-common-tate-normalization-and-simultaneous-ray-orders-on-the-odd-side**](results/R2119-a-common-tate-normalization-and-simultaneous-ray-orders-on-the-odd-side.md) 已证明。在实际 K(μ_p) 最大实子域的奇角各层，统一配对根和 Tate 根可精确消掉坐标差的首单位。所有余下共轭方向的射线类群直积中，极点理想比共同生成群的阶仍整除同一个 Δ_m，不按模数数目重复支付。

- [**R2119-the-odd-pole-ideal-with-the-exact-multiplicities-and-simultaneous-class-orders**](results/R2119-the-odd-pole-ideal-with-the-exact-multiplicities-and-simultaneous-class-orders.md) 已证明。非整点在 K(μ_p) 的最大实子域内，可对每个极点统一选一处上方素理想。保留实际重数 −v_q(j)/p 后，其乘积在 ω ε_K 整 p 进类群分量严格为零。所有奇角子域上相反理想的共轭生成群阶同时整除只由 p 与子域次数决定的显式整数。

- [**R2119-all-odd-angular-regulators-and-their-exact-order-class-number-factors**](results/R2119-all-odd-angular-regulators-and-their-exact-order-class-number-factors.md) 已证明。整点实际坐标差构成的单位格在每个奇旋转角都满秩，首野权上 p 饱和。所有精确阶角的相对类数因子几何均值同时 ≫ε (pD)^{1/2−ε}/(pH)。类数大于一且 H≤p^{2+o(1)} 时每项均 ≥p^{1/6+δ}，全域相对类数至少 p^{(1/12+δ/3)p}。

- [**R2119-the-exact-count-over-fixed-inertias-and-the-affine-correction-at-depth-one**](results/R2119-the-exact-count-over-fixed-inertias-and-the-affine-correction-at-depth-one.md) 已证明。任意层固定可行极点惯性后，允许首位为零的精确歧义数为指定类群核的阶乘 1 或 p。首层另给出含全部不可见首位的精确公式，区分普通虚单位能否单独校正 p 处规范。

- [**R2119-the-ramified-module-and-the-odd-row-in-its-reflection-presentation**](results/R2119-the-ramified-module-and-the-odd-row-in-its-reflection-presentation.md) 已证明。温和 ω 分量的 p 分歧阿贝尔群，其 p^j 挠元与扣除 p 素点的类群商精确对偶。关系阵只需在原方阵上增加一行反射奇系数。反圆分阶大于圆分阶时，第 k 个行列式理想的赋值至少 2k−1。

- [**R2119-a-closed-count-for-all-final-wild-layers-over-any-intermediate-field**](results/R2119-a-closed-count-for-all-final-wild-layers-over-any-intermediate-field.md) 已证明。仅固定前 h−1 层、h≥2 时，无需普通单位基点或类群假设。满支撑关系可先消掉整个圆分加权和，再取类群商。通过全部首项检验的域数等于三个显式指数因子乘一个有限域仿射空间比例，含理想类在中间域主化的情形。

- [**R2119-one-actual-tate-period-realizes-all-the-interpolated-local-characters**](results/R2119-one-actual-tate-period-realizes-all-the-interpolated-local-characters.md) 已证明。用同一个有理 J=1728−d(A/q^P)² 的真正 Tate 参数，在唯一极点同时实现所有指定 p 的局部匹配，含模 p² 对角的非分歧值及二挠符号域。仍可用另一处良约化让全部大于 37 的剩余像满射。

## 当前缺口和工作文件

这个增长与一般类数上界仍相容。尤其判别式增长远快于高度时，只能得类数的对数接近判别式对数的一半。需加强原单位指数或约束相应类群。

把全旋转角的格指数与 p 局部饱和条件、非整点极点的对应除子比较，寻找同一标记的额外整性。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
