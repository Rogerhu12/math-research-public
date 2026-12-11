# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：60d46e2005b093aa596630a194b43ee4f7167a85。

## 近期已证明

- **R2119-two-disjoint-nearly-square-root-matchings-for-every-original-exceptional-point**（已证明）：[完整证明](results/R2119-two-disjoint-nearly-square-root-matchings-for-every-original-exceptional-point.md)。完全去掉高度及分母限制。任意 ε>0，两种迹分别同时强迫至少 p^{1/2−ε} 个接触，跨两组的素数、原图标签、原始范数和 CM 判别式各自无重复，且 |Δ|>p^{1−ε}。对每个正比例子族亦成立。

- **R2119-the-two-separate-arithmetic-height-identities-on-the-original-graph-surfaces**（已证明）：[完整证明](results/R2119-the-two-separate-arithmetic-height-identities-on-the-original-graph-surfaces.md)。将两种 theta 乘积的有限赋值精确到截断分解深度，原素数 p 的微分格补项也计入。除次线性多个斜率外，两类分解分别须承担 (1/3+o(1))H 和 (1/2+o(1))H 的高度，二处只计总量。

- **R2119-extracting-primitive-lifts-from-deep-polarized-splittings-over-truncated-valuation-rings**（已证明）：[完整证明](results/R2119-extracting-primitive-lifts-from-deep-polarized-splittings-over-truncated-valuation-rings.md)。所有余特征同时处理。固定素数足够深的分解都在同一纯虚方向。由截断投影提取原始方向的提升，并证明 m≤p^{1−δ} 的全部分解深度加权和是 o(pH)，计入小素数和 p。

- **R2119-simultaneous-archimedean-bounds-for-the-two-separating-products-at-every-height**（已证明）：[完整证明](results/R2119-simultaneous-archimedean-bounds-for-the-two-separating-products-at-every-height.md)。无高度限制，除 Oε(p^{2/3+ε}) 个斜率外，两种分离 theta 乘积在复处的绝对值对数大小同时为 O(p^{2/3}+(H+log p)p^{-2/3})=o(H)。用短周期及唯一极近的带标架 CM 周期分开控制。

- **R2119-archimedean-proximity-to-a-marked-cm-graph-in-the-rectangular-determinant**（已证明）：[完整证明](results/R2119-archimedean-proximity-to-a-marked-cm-graph-in-the-rectangular-determinant.md)。将指定范数 m 的可提升深度估计扩展到复周期，允许与所有有限处同时求和。复处只计同一 Cartan 标架对齐的 CM 点，不对其余 CM 点作断言。

- **R2119-a-five-sixths-radical-bound-at-heights-above-p-log-p**（已证明）：[完整证明](results/R2119-a-five-sixths-radical-bound-at-heights-above-p-log-p.md)。无条件证明原三元组 A=J·B、T=A−1728B 的 log rad(1728ABT)≤5H/6+O(H/p+√(p(H+1)log p)+p log p)。若高度超过 p log p 一个趋于无穷的倍数，则质量至少 6/5−o(1)。给出分子和 T 的完整指数缺陷与分母因子分解。

- **R2119-outside-inertia-at-every-ramified-prime-via-two-distinct-tori**（已证明）：[完整证明](results/R2119-outside-inertia-at-every-ramified-prime-via-two-distinct-tori.md)。把 R1851 的真实外型阶四分歧总权重改进到 W_out≪H/p+√(p(H+1)log p)+p log p，故 H/(p log p)→∞ 时 log|Disc K|=o(H)。在实际 Cartan 和外元中心化子产生的每个标架逐素证明权重，不引入额外共轭损失。

- **R2119-small-auxiliary-sections-tested-on-a-two-torus-orbit**（已证明）：[完整证明](results/R2119-small-auxiliary-sections-tested-on-a-two-torus-orbit.md)。在带全 p 标架的参数曲线上，用一个小高度截面及其低阶导数控制 p² 个互异标架中至少一个的 CM 接触和，界为 H/p²+εH/p+ε⁻¹log p。通过剩余零数控制实际导数阶，避免整组截面系数的损失。

## 当前缺口和工作文件

许多大判别式的接触仍可能彼此兼容。必须利用这些阶在相同原曲线上的额外算术关系，或把总量进一步限制到与两种高度恒等式冲突。

研究哪些素数和方向能承担正比例高度，特别是普通与超奇方向、真正极处的相互约束。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
