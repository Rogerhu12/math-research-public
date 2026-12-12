# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：2333fe1665f278c0056c813a59e5dfef01f03e30。

## 近期已证明

- [**R2119-three-binary-rotations-and-a-marked-frobenius-field-criterion-for-infinite-rank**](results/R2119-three-binary-rotations-and-a-marked-frobenius-field-criterion-for-infinite-rank.md) 已证明。二挠像 S3 且二挠符号域等于奇判别式原 K 时，原点有理 CM 函数反向比的无限秩，等价于无穷多个普通约化的 Frobenius 域为 K 且三个典范二挠旋转至少一个反向分开。任意导子深度通过连通子群商和局部整格计数严格归到这三项。有限多个合格素数的估值像余核由一个固定有限生成群的商控制。

- [**R2119-the-remaining-binary-orbits-and-the-unique-possible-cm-field**](results/R2119-the-remaining-binary-orbits-and-the-unique-possible-cm-field.md) 已证明。完整二挠像为 S3、符号域 k 在 p 不分歧时，实偶 k 的全部 CM 及尖点有理闭轨道均反向不变。虚奇 k 只有 CM 域恰为 k 才能例外。该例外域中，导子被一个固定整数整除且 p 处标记与 CM 无迹方向的迹配对非零时，六个二挠标记恰两个反向不变、四个分开。给出其余阶的局部群检验。

- [**R2119-when-binary-markings-split-the-actual-cartan-field-integrally**](results/R2119-when-binary-markings-split-the-actual-cartan-field-integrally.md) 已证明。在完整二挠标记层，原有理二挠非零、二挠符号实奇或虚偶、或符号域在级别处分歧时，原 K 中的反向比都有整单位估值阵，消除了先前的二倍因子。全部其余情形在任一与 K 不同的固定奇判别式虚二次域上同样成立，也可改用次数至多三的实二挠点域。

- [**R2119-saturated-norm-one-values-on-the-original-pair-alone-in-every-allowed-quadratic-field**](results/R2119-saturated-norm-one-values-on-the-original-pair-alone-in-every-allowed-quadratic-field.md) 已证明。完全去掉一次比较除子。对每个可行二次域 R，在原有向曲线上取系数域为 RK 的第三个二次域的函数，除子只含单边 CM 轨道，原点和反向点的比值直接落在 R 并有范数一，分裂位估值矩阵为整单位阵。包括模二在内全部幂次同时独立。只需两个固定虚二次系数域之一即可无条件得到实二次取值。

- [**R2119-exact-quadratic-dichotomy-and-split-integral-evaluation-of-cm-divisors**](results/R2119-exact-quadratic-dichotomy-and-split-integral-evaluation-of-cm-divisors.md) 已证明。在原点的同时反向扭曲上，完全判定任意二次系数域的反不变 CM 取值。虚且在级别处全部不分歧时恒为一。其余各域都有一个固定的有理一次比较除子，使原点的范数一取值包含可由分裂素点估值整分裂的无穷秩自由群。以普通约化的导子乘 q 提升得到精确交数一，用 Hilbert 不可约与独立 Frobenius 保证比较除子不相交。

- [**R2119-infinitely-many-independent-actual-anti-invariant-cm-unit-values-with-positive-odd-binary-sign**](results/R2119-infinitely-many-independent-actual-anti-invariant-cm-unit-values-with-positive-odd-binary-sign.md) 已证明。当原二挠符号域为奇判别式实二次域或符号平凡时，在带原完整二挠标记的有向模曲线上构造无穷多有理 CM 支撑函数，其反向比在原始 K 点处给出乘法独立的范数一元素。逐个选取完全分裂的普通约化素数，把原标记提升到典范 CM 点，并用环类域上的二挠奇偶性证明正反闭轨道不同。由交数矩阵保证每一个主关系在原点上都被检出。

- [**R2119-a-local-square-test-for-a-real-conjugate-of-every-cm-point-on-the-actual-twist**](results/R2119-a-local-square-test-for-a-real-conjugate-of-every-cm-point-on-the-actual-twist.md) 已证明。实际反向扭曲的任一 CM 闭点有实嵌入，当且仅当每个水平素数的局部反交换共轭算子能取范数一。给出全深度的平方类公式，包含标记与 CM 代数部分重合及导子坏处。单素数幂层、给定阶且无额外单位时数出两类标记的精确比例。水平处有坏判别式的 CM 阶总能通过该处检验。

- [**R2119-complex-conjugation-and-simultaneous-reversal-on-all-oriented-cm-orbits**](results/R2119-complex-conjugation-and-simultaneous-reversal-on-all-oriented-cm-orbits.md) 已证明。对任意奇合数水平及所有 CM 导子，证明非分裂 Cartan 有向曲线上所有 CM 与尖点的轨道除子，在水平素数处不分歧且复共轭居中的系数域上，复共轭作用等于同时反向。阿贝尔系数域可放宽到惯性阶为奇数。实际符号扭曲后，任一此类闭点的剩余域都不能含在水平处不分歧的 CM 子域。给出 CM 支撑函数取值及 Jacobian 上迹的直接推论。

## 当前缺口和工作文件

若要无条件产生无限秩，仍须证明这种带标记的 Frobenius 域素数无穷多，通常的开像只处理有限多项同余。还没有从该判据推出 p 的绝对界。

转向不同素数同时出现的必要大小和分解条件，以及反向分离所需的导子条件。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
