# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：4c751cb2bfef55f365d1ebf0c82d0b01b09510b1。

## 近期已证明

- **R2119-the-level-prime-itself-and-a-global-radical-bound-for-dense-polarized-contacts**（已证明）：[完整证明](results/R2119-the-level-prime-itself-and-a-global-radical-bound-for-dense-polarized-contacts.md)。把有限平坦图保留到 p 的特殊纤维，给出 p 处正比例分解必有 h(J)≫p log p。全局所有 q≥p^δ（固定 0<δ≤1）（含 p）若有至少 cp 个表面分解，则其不同素数对数和 ≪c (h(J)+log p)/p。

- **R2119-a-rectangular-torsion-determinant-for-every-marked-small-quadratic-direction**（已证明）：[完整证明](results/R2119-a-rectangular-torsion-determinant-for-every-marked-small-quadratic-direction.md)。以乘法映射拉回的平移 theta 截面作矩形行列式。任一指定范数 m≤p²/2¹⁶ 的 Cartan 纯虚方向在所有潜在好素数的可提升深度加权和为 O(√m(h(J)+log p)/p)，包括满足截断挠截面条件的 p 处。独立证明，无 abc 假设。

- **R2119-a-uniform-square-root-saving-in-the-primitive-cm-direction-by-comparing-two-neighbor-primes**（已证明）：[完整证明](results/R2119-a-uniform-square-root-saving-in-the-primitive-cm-direction-by-comparing-two-neighbor-primes.md)。对任意原始虚二次方向范数 m，两种迹合计的接触标签数一致为 Oε(p m^{-1/2+ε})。因此 q≥p^δ 若覆盖固定正比例，来自一个绝对有界判别式的阶。证明比较同余的两个邻格算子，消去全部旋量特征。

- **R2119-one-small-quadratic-direction-controls-all-dense-simultaneous-contacts**（已证明）：[完整证明](results/R2119-one-small-quadratic-direction-controls-all-dense-simultaneous-contacts.md)。在 q≥5 的任意潜在好素数，除至多 Oε(p^{1+ε}/√q) 个标签外，两种迹的分解全由同一虚二次方向解释。该方向范数 m 再给 Oε(p^{1+ε}/√m) 个标签的上界。

- **R2119-fourth-third-and-first-power-counts-on-the-same-original-abelian-fourfold**（已证明）：[完整证明](results/R2119-fourth-third-and-first-power-counts-on-the-same-original-abelian-fourfold.md)。同一四维簇全部几何主极化约 p⁴ 类，粗模点有理的约 p³ 类，其中任意实模型可实现的只有约 p 类。至少常数倍 p³ 个互异有理粗模点同时几何不可分解、无实模型、非光滑 Jacobian。

- **R2119-the-first-changing-coefficient-and-linear-odd-trace-matchings-above-the-square-height-scale**（已证明）：[完整证明](results/R2119-the-first-changing-coefficient-and-linear-odd-trace-matchings-above-the-square-height-scale.md)。非对角六 theta 常数的乘积在第一变化系数给出圆上的严格对角占优。若 h(J)≥p^{2+δ}，迹为奇数的接触匹配达到线性；h(J)≫p³log p 时选定的全部比值乘法独立。分母与整不变量一同覆盖。

- **R2119-a-power-sized-even-trace-matching-from-the-height-at-all-cusps-and-cyclotomic-logarithms**（已证明）：[完整证明](results/R2119-a-power-sized-even-trace-matching-from-the-height-at-all-cusps-and-cyclotomic-logarithms.md)。若 h(J)≥p^{2+δ}，不同素数、CM 序与四维极化的偶迹分解匹配至少为 c·p^κ，任意固定 0<κ≤1、κ<2δ。δ>1/2 已达线性。关键是圆分首项对短乘法关系的二范数下界，同时计入所有真极及无穷处。

- **R2119-a-conic-unit-equation-for-many-odd-trace-contacts-and-local-agreement-of-the-two-sign-fields**（已证明）：[完整证明](results/R2119-a-conic-unit-equation-for-many-odd-trace-contacts-and-local-agreement-of-the-two-sign-fields.md)。三个归一化分枝二次式给出六个新函数。用圆锥的三个判别式相等及非退化单位方程，强迫 ≫log p 个迹为奇数的不同接触素数及不同 CM 序和标签。每个素数上二挠分解群阶至多二，且符号限制等于实际 Cartan 商号。

## 当前缺口和工作文件

稀疏分解仍可能分担全部高度，正比例只约束各图接触的交集。还需处理各标签的真实重数。

研究高重数如何转为同一矩形行列式的截断提升，以及小高度时实际接触松散程度。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
