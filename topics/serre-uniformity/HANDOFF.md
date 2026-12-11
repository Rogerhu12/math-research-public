# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：1679b355a952d7892b1af610ef989f24cf3a2dbe。

## 近期已证明

- **R2119-uniform-saving-for-all-outside-inertia-by-summing-the-split-isogeny-kernels**（已证明）：[完整证明](results/R2119-uniform-saving-for-all-outside-inertia-by-summing-the-split-isogeny-kernels.md)。用许多互素循环同源商同时逼近多个高斯 CM 目标，证明实际外型阶四分歧的全指数总和 W_out≪H exp(−c√log p/loglog p)。不再要求 H/(p log p) 趋于无穷。每个辅助分裂素数的两条稳定核都回到同一批目标，损失与增益已对实际标架逐项核算。

- **R2119-a-weighted-many-target-jet-inequality-on-the-four-point-line**（已证明）：[完整证明](results/R2119-a-weighted-many-target-jet-inequality-on-the-four-point-line.md)。在带一点四阶结构的全 p 标架曲线上证明多目标赋权插值不等式。目标可在不同 CM 纤维，测试点可分布于许多同源商，目标权重按平方和付费，所有测试点的首次非零导数只合付一次总次数。

- **R2119-the-whole-augmentation-of-the-original-small-lines-on-each-individual-mixed-new-quotient**（已证明）：[完整证明](results/R2119-the-whole-augmentation-of-the-original-small-lines-on-each-individual-mixed-new-quotient.md)。真极点处，在每一个精确层 r p²、p² 处 Fricke 号为正的新形式商上，原 r 条非典范线和一条典范线的整个增广表示都嵌入其 Mordell–Weil 群（r=2,3）。立方情形连两对三线之差与对内平面同时保留，适用于 K=K₃。

- **R2119-the-four-torsion-sign-for-both-sources-of-the-adjacent-trace**（已证明）：[完整证明](results/R2119-the-four-torsion-sign-for-both-sources-of-the-adjacent-trace.md)。确定 wα 的正负号。无论来自本图零型还是相邻图偶迹，在好模型特殊纤维上均等于 (−1)^(Tr F/2)。所以两种 Tr F 模四的偶迹投影各得至少 (1/12−o(1))H 的深度和近线性匹配。

- **R2119-both-signs-of-the-rational-trace-force-large-adjacent-even-contact-supports**（已证明）：[完整证明](results/R2119-both-signs-of-the-rational-trace-force-large-adjacent-even-contact-supports.md)。同一有理分数 w 的分母及两个互差两倍分母的分子，对数大小都为 (1/2+o(1))H。每种符号强迫相邻图的偶迹接触至少承担 (1/12−o(1))H 的深度。对原来三类分解又得两个符号可分的限制。

- **R2119-a-common-quadratic-torus-for-the-unsquared-oriented-theta-quotients**（已证明）：[完整证明](results/R2119-a-common-quadratic-torus-for-the-unsquared-oriented-theta-quotients.md)。在原四挠相容标架中消去 theta 乘子的最后符号。有向三项商 s 由原 Cartan 号与二挠置换号的乘积决定是否取逆。所有 w=(s+s⁻¹)/2 都有理，w²−1 具有相同的指定平方类，且其四次方等于 2^8 S₀,α² Fβ/Tα。

- **R2119-an-exact-adjacent-theta-identity-coupling-all-three-projector-types**（已证明）：[完整证明](results/R2119-an-exact-adjacent-theta-identity-coupling-all-three-projector-types.md)。在相邻图 α、β 上严格证明 Tα=Tβ，且有向三项商 r 的 (r−1)^8/r^4=2^16 S₀,α² Fβ/Tα。用二阶 theta 级数直接计算，保留全部常数，将三类局部接触放在同一有理权零比中。

- **R2119-three-separate-projector-types-their-individual-masses-and-the-forced-binary-line**（已证明）：[完整证明](results/R2119-three-separate-projector-types-their-individual-masses-and-the-forced-binary-line.md)。把偶迹分成模二为零和非零幂零。三类分别承担 H/12、H/4、H/2 的渐近深度，并同时给 p^{1−ε} 个互不重合的素数与 CM 判别式。幂零类迫使整个局部分解群固定非零二挠点且最优序判别式偶。

## 当前缺口和工作文件

统一的次线性分歧界尚不排除违反弱 Szpiro 界的序列。须把同一序列在所有高度上的导子和根基限制转化成无条件矛盾。

推导无高度假设的三元组和扭曲导子界，检查多导子放大在更一般加权族上的极限与能否控制实际原点。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
