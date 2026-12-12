# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：3b48e8bcee2d4a9e0260129999ea51298e9836b0。

## 近期已证明

- [**R2119-an-exact-ternary-representation-test-for-three-elliptic-factors-with-the-original-marking**](results/R2119-an-exact-ternary-representation-test-for-three-elliptic-factors-with-the-original-marking.md) 已证明。对 r≥5、q∤2p 普通好约化且二挠 Frobenius 为三轮换，把独立投影的判别式界压至 |Δ|<2p。若 |Δ|≥2p，三椭圆因子分解等价于实际 Cartan 代数来自约化自同态环且 M 是三个原始整线性型平方的正奇数加权和，权两两互素、三个二阶子式非零，权积为 |Δ| 乘平方。充分性在原图核上证明，二处无额外选择。因而全分解必有 |Δ|≤max(2p,(2p/3)^{3/2}/2)。

- [**R2119-at-least-nine-nontorsion-contact-pairs-on-every-actual-plane-quartic**](results/R2119-at-least-nine-nontorsion-contact-pairs-on-every-actual-plane-quartic.md) 已证明。对充分大的实际 p，每条四次曲线的双切线接触点之差给同一个三维簇的 Kummer 商上至少九个互异的非挠点，均在原二挠域与 Cartan 域的同一合成域上有理。除 K=Q(i) 且四分点模正负号的域恰为该合成域外，所有真正双切线都给非挠差，至少十六个。唯一有理双切线若非超拐切线，给有理非挠 Kummer 点。证明用射影挠点的共同域、二倍典范线系的分歧和轨道长度。

- [**R2119-an-inert-cm-test-for-every-ordinary-product-reduction-of-the-actual-quartics**](results/R2119-an-inert-cm-test-for-every-ordinary-product-reduction-of-the-actual-quartics.md) 已证明。最小次数 r≥5 的四次曲线若在原曲线的普通好素数 q∤2p 上有可分解的极化约化，则 q 在实际 Cartan 域分裂，原来的整个非分裂 Cartan 代数恰为约化自同态环模 p，p 在相应虚二次域惰性且不除环导子。写 Δ 为约化自同态环判别式，或 |Δ|≤32p/3，或存在二元型表示的 L≥r 与正整数 d,k 使 |Δ|k²=4d(2p−dL)≤4p²/r。特别在所有普通不分裂素数上稳定约化光滑。

- [**R2119-the-stable-graph-a-primitive-cross-ratio-and-the-common-sign-at-every-true-pole**](results/R2119-the-stable-graph-a-primitive-cross-ratio-and-the-common-sign-at-every-true-pole.md) 已证明。对约化二次型最小值 r≥5 且非对角元绝对值至少二的每条有理四次曲线，在每个真极点都给出同一个局部下降特征，恰是使原曲线成为分裂乘法约化的特征。稳定图有三个有理几何分量，双边、双边、单边，四价分量的指定交比恰有 p 阶。以精确乘法周期区分同度量回路格的两种图。条件只丢弃 Oε(p^ε) 个极化。

- [**R2119-the-sharp-elliptic-degree-distribution-and-a-plane-quartic-equivalence-for-uniformity**](results/R2119-the-sharp-elliptic-degree-distribution-and-a-plane-quartic-equivalence-for-uniformity.md) 已证明。对每个实际异常素数 p，上述全部有理平面四次曲线的最小几何椭圆映射次数除以 √p 后按模曲面标准区域上 √2/y 的分布趋近，最大值趋于 √(8/3)。Jacobian 上原椭圆曲线的全部几何同态的求值核指数恰为 p。Serre 一致性等价于对几何 Jacobian 同源于一个有理非 CM 椭圆曲线三次幂、恰一条有理双切线且几何自同构平凡的有理平面四次曲线给出统一椭圆次数界，甚至只需对该指数平方根的系数严格低于 √(8/3)，允许绝对加项。

- [**R2119-one-rational-bitangent-and-the-full-bitangent-field-on-every-actual-quartic**](results/R2119-one-rational-bitangent-and-the-full-bitangent-field-on-every-actual-quartic.md) 已证明。上条三维簇产生的每条曲线都是光滑平面四次曲线，恰一条有理双切线，故有次数至多二的闭点。所有曲线的 28 条双切线作为 Galois 集完全相同，分裂域恰为原二挠域与 Cartan 域之合成。给出两种交域情形的轨道表。最小几何椭圆次数 r 可在有理数域上以次数至多 4r 实现为到某个椭圆曲线的映射。

- [**R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph**](results/R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md) 已证明。每个实际异常素数 p>37 给出同一个有理三维簇，其全部有理主极化按有理同构计恰有 h(−8p)/4+(1−(2/p))/4 个，在代数闭包上仍互异，全部是光滑三亏格曲线的几何 Jacobian。各曲线都有有理模型，Jacobian 允许二次扭曲。给出每条曲线到任意椭圆曲线的最小几何次数，除至多两个极化外几何极化自同构群仅正负一。

- [**R2119-a-super-square-threshold-for-the-ramified-prime-selected-by-the-dyadic-unit-test**](results/R2119-a-super-square-threshold-for-the-ramified-prime-selected-by-the-dyadic-unit-test.md) 已证明。对 p≡3 mod 4 的实际退化实标记，若整点超过四次界、所有检出 2 的轨道都有非零半区变换及同一唯一分裂分歧素数 q，且每轨有一个非零原点乘积在二进模四为平方，则 q≥4p²/3−2p+1。包含 q≡3 mod 4，无需普通约化。用平方剩余迫使 μ_p 中任意不同两点的和同属一个平方类，再对稀疏多项式的相邻系数比插值。

## 当前缺口和工作文件

此判据刻画普通三轮换处的全分解，允许部分判别式和表示同时发生。仍需从这些变化判别式上的实际展开得出对原点不相容的限制。

继续由稳定约化限制 Torelli 特征的分歧，并比较不同极化在同一 CM 标记上能否同时通过上述表示判据。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
