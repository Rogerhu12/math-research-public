# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：ae6311b16b80662d7c00ff6ea230f493a9ebd6d4。

## 近期已证明

- [**R2119-equality-of-all-p-division-fields-in-a-plane-of-actual-points-and-an-all-height-equivalence**](results/R2119-equality-of-all-p-division-fields-in-a-plane-of-actual-points-and-an-all-height-equivalence.md) 已证明。对每个实际异常 p>37 和任意非标量范数负一的 Cartan 元，在原 Cartan 二次域 K 上存在一个六次扭曲族及非空局部开集。开集中每个 K 参数的扭曲曲线都有两个模 p 独立的 K 点。加入 p 挠点后，所有非零线性组合的 p 除点域完全相同、次数均为 p²。反之若原残余满像，则所有二次域和全部二次扭曲上任意两个模 p 独立点的联合次数都是 p⁴。给出无高度和分母限制的双向归约。

- [**R2119-subpower-multiplicity-of-a-fixed-contact-boundary-across-the-entire-large-minimum-spectrum**](results/R2119-subpower-multiplicity-of-a-fixed-contact-boundary-across-the-entire-large-minimum-spectrum.md) 已证明。固定原 j 分母素因子数上界。r≥c√p 的全部实际极化中，同一扭曲和同一接触边界（允许正负）至多出现 Oε,c(p^ε) 次。故有至少 p^{1/2−o(1)} 个不同的实际匹配类，且在同一三维簇的同一 Kummer 商上，不同极化合计至少这么多个互异非挠点，均在同一个 F 上有理。用模 p 同一直线内的短向量强制秩至多四，再由对偶格取值把各二元型限制到有界多整数的表示。

- [**R2119-simultaneous-mordell-weil-lifts-of-the-quartic-boundaries-at-bounded-pole-count**](results/R2119-simultaneous-mordell-weil-lifts-of-the-quartic-boundaries-at-bounded-pole-count.md) 已证明。固定原 j 分母素因子数的上界，包括全部整 j。对 r≥c√p 的实际四次曲线，每个非挠双切线差在三维同源图上给出非零边界。它和它乘实际 Cartan 元 u 的像在至多 12 次的同一分裂域 F 上、同一个二次扭曲的椭圆曲线中同时由 Mordell–Weil 点实现，且模 p 线性无关。给出这两个类的具体表示和点的高度矩阵界。

- [**R2119-an-exact-ternary-representation-test-for-three-elliptic-factors-with-the-original-marking**](results/R2119-an-exact-ternary-representation-test-for-three-elliptic-factors-with-the-original-marking.md) 已证明。对 r≥5、q∤2p 普通好约化且二挠 Frobenius 为三轮换，把独立投影的判别式界压至 |Δ|<2p。若 |Δ|≥2p，三椭圆因子分解等价于实际 Cartan 代数来自约化自同态环且 M 是三个原始整线性型平方的正奇数加权和，权两两互素、三个二阶子式非零，权积为 |Δ| 乘平方。充分性在原图核上证明，二处无额外选择。因而全分解必有 |Δ|≤max(2p,(2p/3)^{3/2}/2)。

- [**R2119-at-least-nine-nontorsion-contact-pairs-on-every-actual-plane-quartic**](results/R2119-at-least-nine-nontorsion-contact-pairs-on-every-actual-plane-quartic.md) 已证明。对充分大的实际 p，每条四次曲线的双切线接触点之差给同一个三维簇的 Kummer 商上至少九个互异的非挠点，均在原二挠域与 Cartan 域的同一合成域上有理。除 K=Q(i) 且四分点模正负号的域恰为该合成域外，所有真正双切线都给非挠差，至少十六个。唯一有理双切线若非超拐切线，给有理非挠 Kummer 点。证明用射影挠点的共同域、二倍典范线系的分歧和轨道长度。

- [**R2119-an-inert-cm-test-for-every-ordinary-product-reduction-of-the-actual-quartics**](results/R2119-an-inert-cm-test-for-every-ordinary-product-reduction-of-the-actual-quartics.md) 已证明。最小次数 r≥5 的四次曲线若在原曲线的普通好素数 q∤2p 上有可分解的极化约化，则 q 在实际 Cartan 域分裂，原来的整个非分裂 Cartan 代数恰为约化自同态环模 p，p 在相应虚二次域惰性且不除环导子。写 Δ 为约化自同态环判别式，或 |Δ|≤32p/3，或存在二元型表示的 L≥r 与正整数 d,k 使 |Δ|k²=4d(2p−dL)≤4p²/r。特别在所有普通不分裂素数上稳定约化光滑。

- [**R2119-the-stable-graph-a-primitive-cross-ratio-and-the-common-sign-at-every-true-pole**](results/R2119-the-stable-graph-a-primitive-cross-ratio-and-the-common-sign-at-every-true-pole.md) 已证明。对约化二次型最小值 r≥5 且非对角元绝对值至少二的每条有理四次曲线，在每个真极点都给出同一个局部下降特征，恰是使原曲线成为分裂乘法约化的特征。稳定图有三个有理几何分量，双边、双边、单边，四价分量的指定交比恰有 p 阶。以精确乘法周期区分同度量回路格的两种图。条件只丢弃 Oε(p^ε) 个极化。

- [**R2119-the-sharp-elliptic-degree-distribution-and-a-plane-quartic-equivalence-for-uniformity**](results/R2119-the-sharp-elliptic-degree-distribution-and-a-plane-quartic-equivalence-for-uniformity.md) 已证明。对每个实际异常素数 p，上述全部有理平面四次曲线的最小几何椭圆映射次数除以 √p 后按模曲面标准区域上 √2/y 的分布趋近，最大值趋于 √(8/3)。Jacobian 上原椭圆曲线的全部几何同态的求值核指数恰为 p。Serre 一致性等价于对几何 Jacobian 同源于一个有理非 CM 椭圆曲线三次幂、恰一条有理双切线且几何自同构平凡的有理平面四次曲线给出统一椭圆次数界，甚至只需对该指数平方根的系数严格低于 √(8/3)，允许绝对加项。

## 当前缺口和工作文件

要排除单个实际任大素数，须证明双点联合次数的统一下界严格大于 p²，或从整族交叠中产生矛盾。单点 p² 的下界在全部组合上已经取等。

对二次域上的六次多项式计数，量化同一原点的扭曲数和彼此独立的域，并寻找二点 Kummer 下界的输入。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
