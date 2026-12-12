# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：9ead07fc3fadfc59cb3d8a1688ab8a6bb32b0dd3。

## 近期已证明

- [**R2119-simultaneous-attainment-of-every-prescribed-positive-division-depth-over-all-torsion**](results/R2119-simultaneous-attainment-of-every-prescribed-positive-division-depth-over-all-torsion.md) 已证明。固定 E 和同一 Cartan 二次域 K。真异常幂乘积的每个非平凡因子 n，都能在一个六次扭曲族和有限局部开条件下由同一对 K 点实现。对 n 中每个 p^r，加入全部挠点后的联合 p 进平移像恰为指定反辛 Cartan 元的模 p^r 图。还可同时指定有限个其他大素数上满平移。所有非零组合逐素仍取满，指数乘积可达真实深度乘积的平方。可取前条数量级的不同二面体扭曲。

- [**R2119-the-entire-adelic-kummer-defect-is-bounded-by-the-actual-cartan-depth**](results/R2119-the-entire-adelic-kummer-defect-is-bounded-by-the-actual-cartan-depth.md) 已证明。对任意非 CM 有理 E、二次域 K 和其上任意二次扭曲 B，加入 B 全部挠点后，任意 m 个模 p 独立的 K 点的 p 进联合平移像 W 含 p^e 倍全格。e 是原 E 在符号域 K 的真实 Cartan 深度，p>37。指数为平方，至多 p^{2e⌊m/2⌋}。两点时恰为模 p^r 的单个图关系，0≤r≤e。逐素分析证明加入所有其他挠点不再损失任何平移，包括其他异常素数同时存在的情形。

- [**R2119-many-independent-dihedral-quadratic-twists-with-the-same-division-field-defect**](results/R2119-many-independent-dihedral-quadratic-twists-with-the-same-division-field-defect.md) 已证明。在每个实际异常 p 的二亏格族上，相对判别式范数 ≤X 的扭曲中，至少 ≫_{E,p} X^{1/3}/log⁷X 个在全部非零组合上有同一 p² 次除点域。这些二次域与各自共轭域在 K(E[p]) 上一起线性无关，每个四次域的正规闭包是八阶二面体扩张。取共同合成域后，每对点的相同除点域与其他各对（含共轭）全部独立。无整性或高度限制。

- [**R2119-equality-of-all-p-division-fields-in-a-plane-of-actual-points-and-an-all-height-equivalence**](results/R2119-equality-of-all-p-division-fields-in-a-plane-of-actual-points-and-an-all-height-equivalence.md) 已证明。对每个实际异常 p>37 和任意非标量范数负一的 Cartan 元，在原 Cartan 二次域 K 上存在一个六次扭曲族及非空局部开集。开集中每个 K 参数的扭曲曲线都有两个模 p 独立的 K 点。加入 p 挠点后，所有非零线性组合的 p 除点域完全相同、次数均为 p²。反之若原残余满像，则所有二次域和全部二次扭曲上任意两个模 p 独立点的联合次数都是 p⁴。给出无高度和分母限制的双向归约。

- [**R2119-subpower-multiplicity-of-a-fixed-contact-boundary-across-the-entire-large-minimum-spectrum**](results/R2119-subpower-multiplicity-of-a-fixed-contact-boundary-across-the-entire-large-minimum-spectrum.md) 已证明。固定原 j 分母素因子数上界。r≥c√p 的全部实际极化中，同一扭曲和同一接触边界（允许正负）至多出现 Oε,c(p^ε) 次。故有至少 p^{1/2−o(1)} 个不同的实际匹配类，且在同一三维簇的同一 Kummer 商上，不同极化合计至少这么多个互异非挠点，均在同一个 F 上有理。用模 p 同一直线内的短向量强制秩至多四，再由对偶格取值把各二元型限制到有界多整数的表示。

- [**R2119-simultaneous-mordell-weil-lifts-of-the-quartic-boundaries-at-bounded-pole-count**](results/R2119-simultaneous-mordell-weil-lifts-of-the-quartic-boundaries-at-bounded-pole-count.md) 已证明。固定原 j 分母素因子数的上界，包括全部整 j。对 r≥c√p 的实际四次曲线，每个非挠双切线差在三维同源图上给出非零边界。它和它乘实际 Cartan 元 u 的像在至多 12 次的同一分裂域 F 上、同一个二次扭曲的椭圆曲线中同时由 Mordell–Weil 点实现，且模 p 线性无关。给出这两个类的具体表示和点的高度矩阵界。

- [**R2119-an-exact-ternary-representation-test-for-three-elliptic-factors-with-the-original-marking**](results/R2119-an-exact-ternary-representation-test-for-three-elliptic-factors-with-the-original-marking.md) 已证明。对 r≥5、q∤2p 普通好约化且二挠 Frobenius 为三轮换，把独立投影的判别式界压至 |Δ|<2p。若 |Δ|≥2p，三椭圆因子分解等价于实际 Cartan 代数来自约化自同态环且 M 是三个原始整线性型平方的正奇数加权和，权两两互素、三个二阶子式非零，权积为 |Δ| 乘平方。充分性在原图核上证明，二处无额外选择。因而全分解必有 |Δ|≤max(2p,(2p/3)^{3/2}/2)。

- [**R2119-at-least-nine-nontorsion-contact-pairs-on-every-actual-plane-quartic**](results/R2119-at-least-nine-nontorsion-contact-pairs-on-every-actual-plane-quartic.md) 已证明。对充分大的实际 p，每条四次曲线的双切线接触点之差给同一个三维簇的 Kummer 商上至少九个互异的非挠点，均在原二挠域与 Cartan 域的同一合成域上有理。除 K=Q(i) 且四分点模正负号的域恰为该合成域外，所有真正双切线都给非挠差，至少十六个。唯一有理双切线若非超拐切线，给有理非挠 Kummer 点。证明用射影挠点的共同域、二倍典范线系的分歧和轨道长度。

## 当前缺口和工作文件

这些条件精确描述一致性失败会造成的二点 Kummer 缺陷，仍须从与原残余像无关的输入限制该缺陷。固定曲线的定性有限性无法给统一常数。

继续比较全深度升降所迫使的多点、局部与域条件，另检验这些实际图在原曲线上给出的有理下降。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
