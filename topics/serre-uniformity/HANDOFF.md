# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：f3dc3c310dbc83d64a979e9a7f666b77d7fce114。

## 近期已证明

- **R2119-fourth-third-and-first-power-counts-on-the-same-original-abelian-fourfold**（已证明）：[完整证明](results/R2119-fourth-third-and-first-power-counts-on-the-same-original-abelian-fourfold.md)。同一四维簇全部几何主极化约 p⁴ 类，粗模点有理的约 p³ 类，其中任意实模型可实现的只有约 p 类。至少常数倍 p³ 个互异有理粗模点同时几何不可分解、无实模型、非光滑 Jacobian。

- **R2119-the-first-changing-coefficient-and-linear-odd-trace-matchings-above-the-square-height-scale**（已证明）：[完整证明](results/R2119-the-first-changing-coefficient-and-linear-odd-trace-matchings-above-the-square-height-scale.md)。非对角六 theta 常数的乘积在第一变化系数给出圆上的严格对角占优。若 h(J)≥p^{2+δ}，迹为奇数的接触匹配达到线性；h(J)≫p³log p 时选定的全部比值乘法独立。分母与整不变量一同覆盖。

- **R2119-a-power-sized-even-trace-matching-from-the-height-at-all-cusps-and-cyclotomic-logarithms**（已证明）：[完整证明](results/R2119-a-power-sized-even-trace-matching-from-the-height-at-all-cusps-and-cyclotomic-logarithms.md)。若 h(J)≥p^{2+δ}，不同素数、CM 序与四维极化的偶迹分解匹配至少为 c·p^κ，任意固定 0<κ≤1、κ<2δ。δ>1/2 已达线性。关键是圆分首项对短乘法关系的二范数下界，同时计入所有真极及无穷处。

- **R2119-a-conic-unit-equation-for-many-odd-trace-contacts-and-local-agreement-of-the-two-sign-fields**（已证明）：[完整证明](results/R2119-a-conic-unit-equation-for-many-odd-trace-contacts-and-local-agreement-of-the-two-sign-fields.md)。三个归一化分枝二次式给出六个新函数。用圆锥的三个判别式相等及非退化单位方程，强迫 ≫log p 个迹为奇数的不同接触素数及不同 CM 序和标签。每个素数上二挠分解群阶至多二，且符号限制等于实际 Cartan 商号。

- **R2119-forcing-logarithmically-many-distinct-even-trace-decompositions-of-the-original-fourfolds**（已证明）：[完整证明](results/R2119-forcing-logarithmically-many-distinct-even-trace-decompositions-of-the-original-fourfolds.md)。不用分母、类数、局部限制，强迫 ≫log p 个不同有理素数、不同 CM 序判别式及不同四维极化的匹配。每一次均发生指定偶迹分解。用三个交比与配对判别式组成的单位方程，处理所有退化子和并消去奇迹分解贡献。

- **R2119-the-even-trace-test-on-two-adjacent-graphs-for-every-fourfold-decomposition**（已证明）：[完整证明](results/R2119-the-even-trace-test-on-two-adjacent-graphs-for-every-fourfold-decomposition.md)。将每一次四维分解精确化成两张相邻 p 图之一的偶迹 Kani 判据。给定 X 后至多 2(p−1) 个候选范数，纯虚自同态在模 p 上的方向也完全指定。

- **R2119-absolute-exclusion-of-smooth-jacobians-and-the-precise-binary-lift-for-a-paired-decomposition**（已证明）：[完整证明](results/R2119-absolute-exclusion-of-smooth-jacobians-and-the-precise-binary-lift-for-a-paired-decomposition.md)。四维簇的交替 Weil 配对排除一切奇特征光滑 Jacobian，不要求 Frobenius 条件。所有几何分解必为同一极化曲面的平方。显式还原为二维图曲面的二挠粘合，并给出指定对合提升的充要判据。

- **R2119-the-exact-rational-principal-spectrum-on-a-fourfold-with-no-geometric-jacobians**（已证明）：[完整证明](results/R2119-the-exact-rational-principal-spectrum-on-a-fourfold-with-no-geometric-jacobians.md)。同一有理四维簇的全部有理主极化精确计数为 (p−χ(−1)+2(1−χ(2)))/8。每一个均几何不可分解且大 p 时无一是几何 Jacobian；在二挠点 Frobenius 为三轮换的好素数约化后仍不能是光滑曲线的 Jacobian。

## 当前缺口和工作文件

有理粗模点不能当作有理对象计数。尚无这组伪实极化的无条件上界。

研究该族在共同阿贝尔簇上的水平除子与反对易等距的整数提升。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
