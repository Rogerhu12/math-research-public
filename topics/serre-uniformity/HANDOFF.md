# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：583d8cd1a1ae37f39086ea6fa343a6c27b1d7fa5。

## 近期已证明

- [**R2119-polynomial-independence-on-the-translated-ideal-table-at-every-short-column-scale**](results/R2119-polynomial-independence-on-the-translated-ideal-table-at-every-short-column-scale.md) 已证明。在完整普通类群与任意固定正指数的短理想列上，稠密图可选任意固定条不同的行，每行取一个整基坐标，使这些坐标任意预给固定次数以内的单项式在全部稠密子列上线性无关。用逐步保持的线性秩、三角方程和辅助素数行列式降维。

- [**R2119-simultaneous-contact-discriminants-and-local-binary-relations-over-the-actual-cartan-discriminant**](results/R2119-simultaneous-contact-discriminants-and-local-binary-relations-over-the-actual-cartan-discriminant.md) 已证明。同一原曲线上比例趋一的 2p 图极化，其有理双切接触域和四次半点域同时保留 Cartan 判别式 D 的全部素因子，所失乘积对数为 O_ε((log D)^{1/2+ε})。任取多条这样的极化，在共同保留的素数处，二下降类的偶和由合成扭曲字符模二挠符号精确给出。无极点数限制。

- [**R2119-nonzero-graph-isogeny-boundaries-at-the-actual-contacts-and-two-matched-rational-points**](results/R2119-nonzero-graph-isogeny-boundaries-at-the-actual-contacts-and-two-matched-rational-points.md) 已证明。对真极点数有界的原曲线（含整 j），所有大最小值极化的每个普通双切接触差在有界次数域上均有非零 p 图同源连接类。实际非主域中逐曲线比例趋一的 2p 图极化给两个相差 Cartan 扭曲的有理点，模 p Kummer 类均非零且匹配，首点还不可除二。以接触点的统一典范高度和 Silverman 下界比较。

- [**R2119-uniform-control-at-arbitrarily-slowly-growing-ramified-primes-in-the-quartic-spectra**](results/R2119-uniform-control-at-arbitrarily-slowly-growing-ramified-primes-in-the-quartic-spectra.md) 已证明。对完整 2p 图和两种早期图，每个实际分歧 q>3 的可分解约化比例至多 O_ε(q^{−1/2+ε})，无 p 损失。即使 q 增长任意慢也趋零。故任意实际非主域反序列逐曲线都有 1−o(1) 的极化给普通接触、指定扭曲无限阶点及满二进平移。用转换后的五族三元型和 Duke 的一致估计。

- [**R2119-the-full-two-adic-translation-of-the-rational-contact-over-all-original-torsion**](results/R2119-the-full-two-adic-translation-of-the-rational-contact-over-all-original-torsion.md) 已证明。若有 q>37 在原 Cartan 域分歧且 2p 图极化在 q 有不可分解特殊纤维，则原有理接触坐标在原 E 全部分点域上的二进 Kummer 平移恰为整个 T₂E。对一族互异合成扭曲，联合平移含指数由字符秩和绝对常数控制的整格。

- [**R2119-a-primitive-rational-contact-coordinate-and-its-totally-ramified-quartic-of-halves**](results/R2119-a-primitive-rational-contact-coordinate-and-its-totally-ramified-quartic-of-halves.md) 已证明。对完整 2p 图的每个不可分解分歧约化，唯一有理双切接触差在二挠上的特化为 (T,eT,eT)，T 是惯性固定的非零二挠。投到首个原椭圆因子，给指定二次扭曲上的无限阶点，在每个这样的 q 局部不可除二。四个半点给 S₄ 扩张，四次域在这些 q 全分歧。

- [**R2119-one-common-bielliptic-quartic-and-the-two-quadratic-fields-of-its-rational-contacts**](results/R2119-one-common-bielliptic-quartic-and-the-two-quadratic-fields-of-its-rational-contacts.md) 已证明。当 (2/p)=−1，原 p 图及 2p 图最小值二的主极化给同一几何双椭圆四次曲线。其有理模型相差经 Cartan 二次符号的双椭圆对合扭曲。两模型有同一带有理原点的二次椭圆商。普通有理双切的两个接触字符相乘恰还原原 Cartan 符号。

- [**R2119-counting-the-exceptional-quartics-at-each-ramified-prime-by-two-real-coordinates**](results/R2119-counting-the-exceptional-quartics-at-each-ramified-prime-by-two-real-coordinates.md) 已证明。对任何实际 Cartan 域分歧的 q>3，每种原图中几何特殊纤维可分解的二元极化类至多 O_ε(p^ε(1+√(p/q))) 个。对 q≥p^δ 只有幂节省比例的例外。用真实剩余 Frobenius 把高斯实部和虚部分别降为整数映射，迫使对偶二元型表示一条显式短整数序列。

## 当前缺口和工作文件

证明只给每行一个坐标。要从列理想的范数再节省行列式指数，须同时控制共轭方向的秩，或给出新的消元方式。

把成对坐标的障碍化为斜率在少数参数上的依赖，并用实际理想的整除约束排除。同步处理四次曲线的退化。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
