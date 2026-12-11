# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：d57560531a0ff51fafb8fd8fed2fcc9659e4a500。

## 近期已证明

- **R2119-uniform-divided-derivatives-at-full-level-on-a-weierstrass-parameter-line**（已证明）：[完整证明](results/R2119-uniform-divided-derivatives-at-full-level-on-a-weierstrass-parameter-line.md)。改用 c₄=1 的单参数 Weierstrass 族，在每个有限素数的 Gauss 赋值处都好约化。任意整阶除幂导数在全 p 标架上的值高度为 O((L+r)(h(u)+log p)) 加系数高度，无覆盖次数损失。还得到同一阶所有单项式组成行的射影高度界。

- **R2119-the-level-prime-itself-and-a-global-radical-bound-for-dense-polarized-contacts**（已证明）：[完整证明](results/R2119-the-level-prime-itself-and-a-global-radical-bound-for-dense-polarized-contacts.md)。把有限平坦图保留到 p 的特殊纤维，给出 p 处正比例分解必有 h(J)≫p log p。全局所有 q≥p^δ（固定 0<δ≤1）（含 p）若有至少 cp 个表面分解，则其不同素数对数和 ≪c (h(J)+log p)/p。

- **R2119-a-rectangular-torsion-determinant-for-every-marked-small-quadratic-direction**（已证明）：[完整证明](results/R2119-a-rectangular-torsion-determinant-for-every-marked-small-quadratic-direction.md)。以乘法映射拉回的平移 theta 截面作矩形行列式。任一指定范数 m≤p²/2¹⁶ 的 Cartan 纯虚方向在所有潜在好素数的可提升深度加权和为 O(√m(h(J)+log p)/p)，包括满足截断挠截面条件的 p 处。独立证明，无 abc 假设。

- **R2119-a-uniform-square-root-saving-in-the-primitive-cm-direction-by-comparing-two-neighbor-primes**（已证明）：[完整证明](results/R2119-a-uniform-square-root-saving-in-the-primitive-cm-direction-by-comparing-two-neighbor-primes.md)。对任意原始虚二次方向范数 m，两种迹合计的接触标签数一致为 Oε(p m^{-1/2+ε})。因此 q≥p^δ 若覆盖固定正比例，来自一个绝对有界判别式的阶。证明比较同余的两个邻格算子，消去全部旋量特征。

- **R2119-one-small-quadratic-direction-controls-all-dense-simultaneous-contacts**（已证明）：[完整证明](results/R2119-one-small-quadratic-direction-controls-all-dense-simultaneous-contacts.md)。在 q≥5 的任意潜在好素数，除至多 Oε(p^{1+ε}/√q) 个标签外，两种迹的分解全由同一虚二次方向解释。该方向范数 m 再给 Oε(p^{1+ε}/√m) 个标签的上界。

- **R2119-fourth-third-and-first-power-counts-on-the-same-original-abelian-fourfold**（已证明）：[完整证明](results/R2119-fourth-third-and-first-power-counts-on-the-same-original-abelian-fourfold.md)。同一四维簇全部几何主极化约 p⁴ 类，粗模点有理的约 p³ 类，其中任意实模型可实现的只有约 p 类。至少常数倍 p³ 个互异有理粗模点同时几何不可分解、无实模型、非光滑 Jacobian。

- **R2119-the-first-changing-coefficient-and-linear-odd-trace-matchings-above-the-square-height-scale**（已证明）：[完整证明](results/R2119-the-first-changing-coefficient-and-linear-odd-trace-matchings-above-the-square-height-scale.md)。非对角六 theta 常数的乘积在第一变化系数给出圆上的严格对角占优。若 h(J)≥p^{2+δ}，迹为奇数的接触匹配达到线性；h(J)≫p³log p 时选定的全部比值乘法独立。分母与整不变量一同覆盖。

- **R2119-a-power-sized-even-trace-matching-from-the-height-at-all-cusps-and-cyclotomic-logarithms**（已证明）：[完整证明](results/R2119-a-power-sized-even-trace-matching-from-the-height-at-all-cusps-and-cyclotomic-logarithms.md)。若 h(J)≥p^{2+δ}，不同素数、CM 序与四维极化的偶迹分解匹配至少为 c·p^κ，任意固定 0<κ≤1、κ<2δ。δ>1/2 已达线性。关键是圆分首项对短乘法关系的二范数下界，同时计入所有真极及无穷处。

## 当前缺口和工作文件

需将导数估计用于同时在阶四 CM 标架上高阶消失且在实际点某个低阶导数非零的同一小高度截面。

用半线性元中心化子和平移后的实际 Galois 轨道扩大有效非消失集合。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
