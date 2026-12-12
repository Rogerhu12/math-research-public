# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：6b08aabb04d4be5edcfc485fb2b5099fc5527108。

## 近期已证明

- [**R2119-linear-in-the-additive-radical-after-level-lowering-with-arbitrary-original-poles**](results/R2119-linear-in-the-additive-radical-after-level-lowering-with-arbitrary-original-poles.md) 已证明。辅助特征 r≥5 降层后，符号纤维上的原层乘积严格小于 20736 S c_r ∏(q+1)，只计 r 不整除其深度的真极点，r 不整除 S 时 c_r=1，否则 c_r=r+1。若用另一实际异常特征，所有真极点均免费。多个域有好辅助特征时得到全乘积 O(S²)，单域在 13 或 17 无极点余项时有 O(S)。

- [**R2119-quartic-inertia-at-all-cusps-and-removal-of-every-residual-radical-loss**](results/R2119-quartic-inertia-at-all-cusps-and-removal-of-every-residual-radical-loss.md) 已证明。对四次惯性的剩余主系列，在全部尖点将单位频率与高阶频率分开。前者对每个二次扭完全相同，后者的符号由两条实际整迹承担。因此若所有真极点在所选域均分裂，多域乘积界右端可删去 B 的全部附加因子。整点有 P²≤82944 S·4^{d−1}。

- [**R2119-a-linear-radical-bound-for-the-square-of-every-original-cartan-cluster**](results/R2119-a-linear-radical-bound-for-the-square-of-every-original-cartan-cluster.md) 已证明。设 S 为原 j 的非三倍正接触和 j−1728 的奇正接触在五以上的素数积。同一二次域的全部原 Cartan 层数值之积 P 在整点满足 P²≤82944 S。任意分母时，惰性真极点 q 直接给 2P≤q+1，全部分裂时每个极点只在右端添 (q+1)/2。多个不同域有共同的按秩计因子的乘积界。

- [**R2119-simultaneous-residual-sturm-at-all-cusps-of-common-local-type**](results/R2119-simultaneous-residual-sturm-at-all-cusps-of-common-local-type.md) 已证明。对同一组指定素数局部表示相同的权二新形式和其余各处升层的线性组合，给出剩余 Sturm 界。每个公用二次导子素数 q 贡献 q+1 个尖点，恰好把 q(q+1) 缩至 q。系数素数可以整除其余水平，包含全部降层特征和非平凡整系数组合。

- [**R2119-three-distinct-poles-force-the-cyclotomic-tower-in-every-minimal-analytic-base**](results/R2119-three-distinct-poles-force-the-cyclotomic-tower-in-every-minimal-analytic-base.md) 已证明。若有至少三个不同真极点，任何使相对射影塔有无限未分歧且 p 全分裂商的最小三维可解解析底均含圆分 Z_p 塔。其 Lie 导出线按圆分特征乘有限特征作用，阿贝尔化另一方向来自在 p 惰性且复共轭为负的循环域。无圆分时只能有至多两个真极点，由 p 进六指数定理限制。

- [**R2119-the-three-quarter-cubic-conductor-window-over-every-actual-cartan-field**](results/R2119-the-three-quarter-cubic-conductor-window-over-every-actual-cartan-field.md) 已证明。对任意实际 Cartan 二次域，若原 j 在三处是立方而在有理数中不是立方，去 3p 的真实三次环类导子 f≤p^{3/4−ε} 强制原点整。故所有此类有理点均满足 f·|disc K|^{3/4}≥p^{3/4−o(1)}。在近线性导子窗内还得到非整点的支撑量限制。

- [**R2119-the-minimum-analytic-base-and-uniform-obstructions-over-every-inert-quadratic-direction**](results/R2119-the-minimum-analytic-base-and-uniform-obstructions-over-every-inert-quadratic-direction.md) 已证明。在所有有可解 Lie 代数的有理 Galois 解析底上，原分点塔存在无限未分歧且 p 全分裂商要求 p 处至多二次扭后好约化。此时底的最小维数在整点为一，在非整点为三。每个 p 惰性的不同虚二次域都能替代原反圆分方向，原射影相对群恰为 U(a,1)，由此得到不损失轴向层数的同时类群商。

- [**R2119-a-square-root-of-cusp-support-in-every-residual-characteristic-and-two-uniform-conductor-bounds**](results/R2119-a-square-root-of-cusp-support-in-every-residual-characteristic-and-two-uniform-conductor-bounds.md) 已证明。用三段平方根参数和四次加法平移，在每个固定剩余尖点对两种奇偶性证明乘法支撑的二重积集有正密度，支撑至少为 p 的平方根量级。两条适用二次行的原非整点去 p 导子至少 p^{5/2−ε}，有利二进型的虚符号 S3 三次域判别式至少 p^{1/2−ε}。

## 当前缺口和工作文件

仍可能只有一个异常域，而且每个可用的辅助特征均留下很大的极点。要比较惯性带来的损失与真实曲线的分母或增加可用的无极点特征。

研究异常辅助特征本身是正接触素数时的权重变化，以及能否从解析零点密度约束单个剩余族。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
