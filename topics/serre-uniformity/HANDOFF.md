# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：4618a4d195ebec8143022034dbb4a39fb781c435。

## 近期已证明

- **R2119-a-scalar-or-simultaneously-inert-dichotomy-for-the-full-mass-of-each-cm-polynomial**（已证明）：[完整证明](results/R2119-a-scalar-or-simultaneously-inert-dichotomy-for-the-full-mass-of-each-cm-polynomial.md)。除 O_Δ(ηH) 的对数质量外，每个固定 CM 类多项式的素因子只能同时惰于实际 K 与 CM 域，或模 p Frobenius 为标量且 q 由导子乘 p 的主范数型表示。惰性支的标记和 q 另满足同一有限域范数关系。可对任意固定有限批不同 CM 序同时要求素数和相对位置分离。

- **R2119-every-fixed-cm-class-polynomial-forces-many-primes-and-distinct-torsion-positions**（已证明）：[完整证明](results/R2119-every-fixed-cm-class-polynomial-forces-many-primes-and-distinct-torsion-positions.md)。对任一固定虚二次序 Δ，B^h H_Δ(J) 的对数大小为 hH+O_Δ(ηH)。每个素数及每个指定的实际 G 共轭类至多贡献 O_Δ(ηH)，即使没有惯性限制。可同时选出 ≫_Δ1/η 个素数和互异的模 p 复乘标架位置。含 2、p 及无穷处。

- **R2119-jet-records-at-the-level-prime-two-and-infinity-for-the-isogeny-tests**（已证明）：[完整证明](results/R2119-jet-records-at-the-level-prime-two-and-infinity-for-the-isogeny-tests.md)。将多目标高度不等式推广到二进、层素数和无穷处。在 2 用五阶点正规式，在 p 缩放局部参数并兼容同源运输，在复处沿固定周期圆盘同时控制所有测试商的导数。

- **R2119-a-weighted-divisor-operator-for-outside-inertia-and-its-range-of-savings**（已证明）：[完整证明](results/R2119-a-weighted-divisor-operator-for-outside-inertia-and-its-range-of-savings.md)。将分裂同源求和转为平方自由除数算子，选非均匀权把所有高度的分歧、三元组误差与对数导子因子进一步压到 exp(−c√(log p/loglog p))。并证明固定幂次范围内仅此算子范数不能节省 p 的固定正次幂。

- **R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height**（已证明）：[完整证明](results/R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md)。在所有高度无条件得 log rad(1728ABT)≤(5/6+O(η))H，η=exp(−c√log p/loglog p)。按同一个有理二次扭转后，E 和它的 K 扭曲均有 log N≪ηH，故任何无界反例列都迫使 h_F/log N 趋于无穷。定量给出所有分点域的根判别式上界。

- **R2119-uniform-saving-for-all-outside-inertia-by-summing-the-split-isogeny-kernels**（已证明）：[完整证明](results/R2119-uniform-saving-for-all-outside-inertia-by-summing-the-split-isogeny-kernels.md)。用许多互素循环同源商同时逼近多个高斯 CM 目标，证明实际外型阶四分歧的全指数总和 W_out≪H exp(−c√log p/loglog p)。不再要求 H/(p log p) 趋于无穷。每个辅助分裂素数的两条稳定核都回到同一批目标，损失与增益已对实际标架逐项核算。

- **R2119-a-weighted-many-target-jet-inequality-on-the-four-point-line**（已证明）：[完整证明](results/R2119-a-weighted-many-target-jet-inequality-on-the-four-point-line.md)。在带一点四阶结构的全 p 标架曲线上证明多目标赋权插值不等式。目标可在不同 CM 纤维，测试点可分布于许多同源商，目标权重按平方和付费，所有测试点的首次非零导数只合付一次总次数。

- **R2119-the-whole-augmentation-of-the-original-small-lines-on-each-individual-mixed-new-quotient**（已证明）：[完整证明](results/R2119-the-whole-augmentation-of-the-original-small-lines-on-each-individual-mixed-new-quotient.md)。真极点处，在每一个精确层 r p²、p² 处 Fricke 号为正的新形式商上，原 r 条非典范线和一条典范线的整个增广表示都嵌入其 Mordell–Weil 群（r=2,3）。立方情形连两对三线之差与对内平面同时保留，适用于 K=K₃。

## 当前缺口和工作文件

两种 Frobenius 支均仍可能承担大质量。要利用同一原有理数对应不同类多项式时的加法关系或同一分点域的关联。

检验惰性支能否同时通过方向限制与原二挠字符，及主范数支能否与同一有理分母结合。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
