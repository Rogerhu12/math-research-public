# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：1c65c3aa093aa9da345db23857a754482eeb2865。

## 近期已证明

- **R2119-ramified-cm-torsion-gives-exact-parity-and-the-1728-square-is-forced**（已证明）：[完整证明](results/R2119-ramified-cm-torsion-gives-exact-parity-and-the-1728-square-is-forced.md)。对导子含 p 的 CM 类多项式，所有好素处 χ_F≠χ_K 的因子必须有偶赋值，类根碰撞不影响此结论。若 p 在 F 分裂，p 处类多项式值为单位。另证明 H_{Dp²}(1728) 总为整数平方，解释在 K 分歧处用 Elkies 负值思路为何不能直接产生矛盾。

- **R2119-a-low-degree-unit-equation-hierarchy-with-negligible-field-discriminant**（已证明）：[完整证明](results/R2119-a-low-degree-unit-equation-hierarchy-with-negligible-field-discriminant.md)。任意无界反例列在次数 1、2、3、4、6 的实际小分点域上分别强迫单位方程根基/高度≤5/6、2/3、1/2、1/3、o(1)，各域的归一判别式对数亦为 o(高度)。完整推导两个 X₀ 参数及统一误差，不假设域固定。

- **R2119-a-scalar-or-simultaneously-inert-dichotomy-for-the-full-mass-of-each-cm-polynomial**（已证明）：[完整证明](results/R2119-a-scalar-or-simultaneously-inert-dichotomy-for-the-full-mass-of-each-cm-polynomial.md)。除 O_Δ(ηH) 的对数质量外，每个固定 CM 类多项式的素因子只能同时惰于实际 K 与 CM 域，或模 p Frobenius 为标量且 q 由导子乘 p 的主范数型表示。惰性支的标记和 q 另满足同一有限域范数关系。可对任意固定有限批不同 CM 序同时要求素数和相对位置分离。

- **R2119-every-fixed-cm-class-polynomial-forces-many-primes-and-distinct-torsion-positions**（已证明）：[完整证明](results/R2119-every-fixed-cm-class-polynomial-forces-many-primes-and-distinct-torsion-positions.md)。对任一固定虚二次序 Δ，B^h H_Δ(J) 的对数大小为 hH+O_Δ(ηH)。每个素数及每个指定的实际 G 共轭类至多贡献 O_Δ(ηH)，即使没有惯性限制。可同时选出 ≫_Δ1/η 个素数和互异的模 p 复乘标架位置。含 2、p 及无穷处。

- **R2119-jet-records-at-the-level-prime-two-and-infinity-for-the-isogeny-tests**（已证明）：[完整证明](results/R2119-jet-records-at-the-level-prime-two-and-infinity-for-the-isogeny-tests.md)。将多目标高度不等式推广到二进、层素数和无穷处。在 2 用五阶点正规式，在 p 缩放局部参数并兼容同源运输，在复处沿固定周期圆盘同时控制所有测试商的导数。

- **R2119-a-weighted-divisor-operator-for-outside-inertia-and-its-range-of-savings**（已证明）：[完整证明](results/R2119-a-weighted-divisor-operator-for-outside-inertia-and-its-range-of-savings.md)。将分裂同源求和转为平方自由除数算子，选非均匀权把所有高度的分歧、三元组误差与对数导子因子进一步压到 exp(−c√(log p/loglog p))。并证明固定幂次范围内仅此算子范数不能节省 p 的固定正次幂。

- **R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height**（已证明）：[完整证明](results/R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md)。在所有高度无条件得 log rad(1728ABT)≤(5/6+O(η))H，η=exp(−c√log p/loglog p)。按同一个有理二次扭转后，E 和它的 K 扭曲均有 log N≪ηH，故任何无界反例列都迫使 h_F/log N 趋于无穷。定量给出所有分点域的根判别式上界。

- **R2119-uniform-saving-for-all-outside-inertia-by-summing-the-split-isogeny-kernels**（已证明）：[完整证明](results/R2119-uniform-saving-for-all-outside-inertia-by-summing-the-split-isogeny-kernels.md)。用许多互素循环同源商同时逼近多个高斯 CM 目标，证明实际外型阶四分歧的全指数总和 W_out≪H exp(−c√log p/loglog p)。不再要求 H/(p log p) 趋于无穷。每个辅助分裂素数的两条稳定核都回到同一批目标，损失与增益已对实际标架逐项核算。

## 当前缺口和工作文件

两个虚二次字符之积为偶字符，无穷处没有负号障碍；在 J=1728 附近又有强制平方。仍须找到有限坏处的新信息。

考察非导子型 p 分歧的 CM 序、相容的多项式范数以及真实 p 进特化。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
