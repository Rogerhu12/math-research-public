# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：5af9d910e426149b060eded966408bfbf2ac05b0。

## 近期已证明

- [**R2119-a-linear-radical-bound-for-the-square-of-every-original-cartan-cluster**](results/R2119-a-linear-radical-bound-for-the-square-of-every-original-cartan-cluster.md) 已证明。设 S 为原 j 的非三倍正接触和 j−1728 的奇正接触在五以上的素数积。同一二次域的全部原 Cartan 层数值之积 P 在整点满足 P²≤82944 S。任意分母时，惰性真极点 q 直接给 2P≤q+1，全部分裂时每个极点只在右端添 (q+1)/2。多个不同域有共同的按秩计因子的乘积界。

- [**R2119-simultaneous-residual-sturm-at-all-cusps-of-common-local-type**](results/R2119-simultaneous-residual-sturm-at-all-cusps-of-common-local-type.md) 已证明。对同一组指定素数局部表示相同的权二新形式和其余各处升层的线性组合，给出剩余 Sturm 界。每个公用二次导子素数 q 贡献 q+1 个尖点，恰好把 q(q+1) 缩至 q。系数素数可以整除其余水平，包含全部降层特征和非平凡整系数组合。

- [**R2119-three-distinct-poles-force-the-cyclotomic-tower-in-every-minimal-analytic-base**](results/R2119-three-distinct-poles-force-the-cyclotomic-tower-in-every-minimal-analytic-base.md) 已证明。若有至少三个不同真极点，任何使相对射影塔有无限未分歧且 p 全分裂商的最小三维可解解析底均含圆分 Z_p 塔。其 Lie 导出线按圆分特征乘有限特征作用，阿贝尔化另一方向来自在 p 惰性且复共轭为负的循环域。无圆分时只能有至多两个真极点，由 p 进六指数定理限制。

- [**R2119-the-three-quarter-cubic-conductor-window-over-every-actual-cartan-field**](results/R2119-the-three-quarter-cubic-conductor-window-over-every-actual-cartan-field.md) 已证明。对任意实际 Cartan 二次域，若原 j 在三处是立方而在有理数中不是立方，去 3p 的真实三次环类导子 f≤p^{3/4−ε} 强制原点整。故所有此类有理点均满足 f·|disc K|^{3/4}≥p^{3/4−o(1)}。在近线性导子窗内还得到非整点的支撑量限制。

- [**R2119-the-minimum-analytic-base-and-uniform-obstructions-over-every-inert-quadratic-direction**](results/R2119-the-minimum-analytic-base-and-uniform-obstructions-over-every-inert-quadratic-direction.md) 已证明。在所有有可解 Lie 代数的有理 Galois 解析底上，原分点塔存在无限未分歧且 p 全分裂商要求 p 处至多二次扭后好约化。此时底的最小维数在整点为一，在非整点为三。每个 p 惰性的不同虚二次域都能替代原反圆分方向，原射影相对群恰为 U(a,1)，由此得到不损失轴向层数的同时类群商。

- [**R2119-a-square-root-of-cusp-support-in-every-residual-characteristic-and-two-uniform-conductor-bounds**](results/R2119-a-square-root-of-cusp-support-in-every-residual-characteristic-and-two-uniform-conductor-bounds.md) 已证明。用三段平方根参数和四次加法平移，在每个固定剩余尖点对两种奇偶性证明乘法支撑的二重积集有正密度，支撑至少为 p 的平方根量级。两条适用二次行的原非整点去 p 导子至少 p^{5/2−ε}，有利二进型的虚符号 S3 三次域判别式至少 p^{1/2−ε}。

- [**R2119-one-radical-removes-all-pole-inertia-with-exact-finite-level-control**](results/R2119-one-radical-removes-all-pole-inertia-with-exact-finite-level-control.md) 已证明。在原剩余射影域合成反圆分第 m 层后，只加入 p^n 次单位根和原 j 的一个 p^n 次根，即可把未分歧且 p 全分裂商公式中 t 精确替换为 max(t,n)，其余参数不变。两塔取极限时，无论分母，存在无限商当且仅当 p 处至多二次扭后有好约化。

- [**R2119-the-class-exponent-cost-of-the-initial-unramified-layers-and-exact-derived-groups**](results/R2119-the-class-exponent-cost-of-the-initial-unramified-layers-and-exact-derived-groups.md) 已证明。取 k=min(2a,t)−1。若反圆分塔起始未分歧长度 s_K>0，符号域的类群有 p^{s_K+k} 阶循环商。起始全分歧时有 p^{k−h} 阶循环商。计入真极点的射线类群有更强的 p^{s_K+2a−1−h} 阶循环商。给出各层未分歧、p 全分裂商的阿贝尔化与全部导出群。

## 当前缺口和工作文件

真极点大小与两组正接触的根基仍可随原点无界增长。尚须把这条界同降层后能删去的极点和真实有理点的算术联系起来。

在辅助剩余特征上逐项核对保留 3、4、6 阶惯性时的共同局部型，缩短不收费极点的模 Sturm 检验。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
