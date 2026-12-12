# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：2f5bebec679f1e0d5c6fc272170b2dbdad3fb587。

## 近期已证明

- [**R2119-an-inert-cm-test-for-every-ordinary-product-reduction-of-the-actual-quartics**](results/R2119-an-inert-cm-test-for-every-ordinary-product-reduction-of-the-actual-quartics.md) 已证明。最小次数 r≥5 的四次曲线若在原曲线的普通好素数 q∤2p 上有可分解的极化约化，则 q 在实际 Cartan 域分裂，原来的整个非分裂 Cartan 代数恰为约化自同态环模 p，p 在相应虚二次域惰性且不除环导子。写 Δ 为约化自同态环判别式，或 |Δ|≤32p/3，或存在二元型表示的 L≥r 与正整数 d,k 使 |Δ|k²=4d(2p−dL)≤4p²/r。特别在所有普通不分裂素数上稳定约化光滑。

- [**R2119-the-stable-graph-a-primitive-cross-ratio-and-the-common-sign-at-every-true-pole**](results/R2119-the-stable-graph-a-primitive-cross-ratio-and-the-common-sign-at-every-true-pole.md) 已证明。对约化二次型最小值 r≥5 且非对角元绝对值至少二的每条有理四次曲线，在每个真极点都给出同一个局部下降特征，恰是使原曲线成为分裂乘法约化的特征。稳定图有三个有理几何分量，双边、双边、单边，四价分量的指定交比恰有 p 阶。以精确乘法周期区分同度量回路格的两种图。条件只丢弃 Oε(p^ε) 个极化。

- [**R2119-the-sharp-elliptic-degree-distribution-and-a-plane-quartic-equivalence-for-uniformity**](results/R2119-the-sharp-elliptic-degree-distribution-and-a-plane-quartic-equivalence-for-uniformity.md) 已证明。对每个实际异常素数 p，上述全部有理平面四次曲线的最小几何椭圆映射次数除以 √p 后按模曲面标准区域上 √2/y 的分布趋近，最大值趋于 √(8/3)。Jacobian 上原椭圆曲线的全部几何同态的求值核指数恰为 p。Serre 一致性等价于对几何 Jacobian 同源于一个有理非 CM 椭圆曲线三次幂、恰一条有理双切线且几何自同构平凡的有理平面四次曲线给出统一椭圆次数界，甚至只需对该指数平方根的系数严格低于 √(8/3)，允许绝对加项。

- [**R2119-one-rational-bitangent-and-the-full-bitangent-field-on-every-actual-quartic**](results/R2119-one-rational-bitangent-and-the-full-bitangent-field-on-every-actual-quartic.md) 已证明。上条三维簇产生的每条曲线都是光滑平面四次曲线，恰一条有理双切线，故有次数至多二的闭点。所有曲线的 28 条双切线作为 Galois 集完全相同，分裂域恰为原二挠域与 Cartan 域之合成。给出两种交域情形的轨道表。最小几何椭圆次数 r 可在有理数域上以次数至多 4r 实现为到某个椭圆曲线的映射。

- [**R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph**](results/R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md) 已证明。每个实际异常素数 p>37 给出同一个有理三维簇，其全部有理主极化按有理同构计恰有 h(−8p)/4+(1−(2/p))/4 个，在代数闭包上仍互异，全部是光滑三亏格曲线的几何 Jacobian。各曲线都有有理模型，Jacobian 允许二次扭曲。给出每条曲线到任意椭圆曲线的最小几何次数，除至多两个极化外几何极化自同构群仅正负一。

- [**R2119-a-super-square-threshold-for-the-ramified-prime-selected-by-the-dyadic-unit-test**](results/R2119-a-super-square-threshold-for-the-ramified-prime-selected-by-the-dyadic-unit-test.md) 已证明。对 p≡3 mod 4 的实际退化实标记，若整点超过四次界、所有检出 2 的轨道都有非零半区变换及同一唯一分裂分歧素数 q，且每轨有一个非零原点乘积在二进模四为平方，则 q≥4p²/3−2p+1。包含 q≡3 mod 4，无需普通约化。用平方剩余迫使 μ_p 中任意不同两点的和同属一个平方类，再对稀疏多项式的相邻系数比插值。

- [**R2119-exact-ramified-ideal-relations-and-a-dyadic-test-on-the-actual-oriented-twist**](results/R2119-exact-ramified-ideal-relations-and-a-dyadic-test-on-the-actual-oriented-twist.md) 已证明。对 p≡3 mod 4、实际 ψ(a₀)=1 且 H 超过四次界的整点，在对应 f 维单分量上，实际定向域 E 的所有单位到 F 的范数模平方为零。设 t 个判别式素因子满足 ψ(q)=1，分歧理想给出的二类群子空间恰有 (t−1)f 维，全部 f 维关系由实际原点产生。t=1、ψ 忠实且正反变换非零时给出二进初等条件与 q 处圆分单位平方剩余的等价，后者在 q≡1 mod p 中相对密度 2^{-f}。

- [**R2119-density-one-uniform-height-and-mass-bounds-and-the-actual-ramification-exception**](results/R2119-density-one-uniform-height-and-mass-bounds-and-the-actual-ramification-exception.md) 已证明。有一组相对密度一的素数，所有实际奇整点在其上有同一上界 H≪p⁴。平方分母且 H/p⁴ 趋于无穷时，每个真极及实处的质量比例一致趋零，唯一保留的情形须同时满足 p≡3 mod 4、J 在二处非单位、实际 a₀=1、某 q 整除 Cartan 判别式且 q≡1 mod p。用稀疏群环投影强制忠实轨道存在，小子群的全部特征提供任意多个方向。

## 当前缺口和工作文件

此条件仅控制普通处的乘积分解。普通光滑纤维也可能变成超椭圆，且超奇异约化的自同态代数不交换。尚无对变化圆盘上总接触的矛盾。

继续研究同一标记下多个极化同时可分解及其对下降特征分歧的约束。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端曾中断，其间远程稀疏检出逐条推送，现已恢复本地部分克隆。
