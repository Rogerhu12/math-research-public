# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：3d43ba83cd1166f2e61ecf17c695075e8868722f。

## 近期已证明

- **R2119-outside-inertia-at-every-ramified-prime-via-two-distinct-tori**（已证明）：[完整证明](results/R2119-outside-inertia-at-every-ramified-prime-via-two-distinct-tori.md)。把 R1851 的真实外型阶四分歧总权重改进到 W_out≪H/p+√(p(H+1)log p)+p log p，故 H/(p log p)→∞ 时 log|Disc K|=o(H)。在实际 Cartan 和外元中心化子产生的每个标架逐素证明权重，不引入额外共轭损失。

- **R2119-small-auxiliary-sections-tested-on-a-two-torus-orbit**（已证明）：[完整证明](results/R2119-small-auxiliary-sections-tested-on-a-two-torus-orbit.md)。在带全 p 标架的参数曲线上，用一个小高度截面及其低阶导数控制 p² 个互异标架中至少一个的 CM 接触和，界为 H/p²+εH/p+ε⁻¹log p。通过剩余零数控制实际导数阶，避免整组截面系数的损失。

- **R2119-uniform-divided-derivatives-at-full-level-on-a-weierstrass-parameter-line**（已证明）：[完整证明](results/R2119-uniform-divided-derivatives-at-full-level-on-a-weierstrass-parameter-line.md)。改用 c₄=1 的单参数 Weierstrass 族，在每个有限素数的 Gauss 赋值处都好约化。任意整阶除幂导数在全 p 标架上的值高度为 O((L+r)(h(u)+log p)) 加系数高度，无覆盖次数损失。还得到同一阶所有单项式组成行的射影高度界。

- **R2119-the-level-prime-itself-and-a-global-radical-bound-for-dense-polarized-contacts**（已证明）：[完整证明](results/R2119-the-level-prime-itself-and-a-global-radical-bound-for-dense-polarized-contacts.md)。把有限平坦图保留到 p 的特殊纤维，给出 p 处正比例分解必有 h(J)≫p log p。全局所有 q≥p^δ（固定 0<δ≤1）（含 p）若有至少 cp 个表面分解，则其不同素数对数和 ≪c (h(J)+log p)/p。

- **R2119-a-rectangular-torsion-determinant-for-every-marked-small-quadratic-direction**（已证明）：[完整证明](results/R2119-a-rectangular-torsion-determinant-for-every-marked-small-quadratic-direction.md)。以乘法映射拉回的平移 theta 截面作矩形行列式。任一指定范数 m≤p²/2¹⁶ 的 Cartan 纯虚方向在所有潜在好素数的可提升深度加权和为 O(√m(h(J)+log p)/p)，包括满足截断挠截面条件的 p 处。独立证明，无 abc 假设。

- **R2119-a-uniform-square-root-saving-in-the-primitive-cm-direction-by-comparing-two-neighbor-primes**（已证明）：[完整证明](results/R2119-a-uniform-square-root-saving-in-the-primitive-cm-direction-by-comparing-two-neighbor-primes.md)。对任意原始虚二次方向范数 m，两种迹合计的接触标签数一致为 Oε(p m^{-1/2+ε})。因此 q≥p^δ 若覆盖固定正比例，来自一个绝对有界判别式的阶。证明比较同余的两个邻格算子，消去全部旋量特征。

- **R2119-one-small-quadratic-direction-controls-all-dense-simultaneous-contacts**（已证明）：[完整证明](results/R2119-one-small-quadratic-direction-controls-all-dense-simultaneous-contacts.md)。在 q≥5 的任意潜在好素数，除至多 Oε(p^{1+ε}/√q) 个标签外，两种迹的分解全由同一虚二次方向解释。该方向范数 m 再给 Oε(p^{1+ε}/√m) 个标签的上界。

- **R2119-fourth-third-and-first-power-counts-on-the-same-original-abelian-fourfold**（已证明）：[完整证明](results/R2119-fourth-third-and-first-power-counts-on-the-same-original-abelian-fourfold.md)。同一四维簇全部几何主极化约 p⁴ 类，粗模点有理的约 p³ 类，其中任意实模型可实现的只有约 p 类。至少常数倍 p³ 个互异有理粗模点同时几何不可分解、无实模型、非光滑 Jacobian。

## 当前缺口和工作文件

小判别式的对数与高度之比尚不能排除实际 Cartan 域。还需处理 H=O(p log p)，并从强根基上界得到无条件矛盾。

将线性型惯性也纳入并与 J、J−1728 的完幂分解结合，分析强 abc 型例外序列必须满足的附加限制。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
