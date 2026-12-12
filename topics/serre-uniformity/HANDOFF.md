# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：a8dcd89a0e0896835eb54bdee3c52afea979a277。

## 近期已证明

- [**R2119-saturated-norm-one-values-on-the-original-pair-alone-in-every-allowed-quadratic-field**](results/R2119-saturated-norm-one-values-on-the-original-pair-alone-in-every-allowed-quadratic-field.md) 已证明。完全去掉一次比较除子。对每个可行二次域 R，在原有向曲线上取系数域为 RK 的第三个二次域的函数，除子只含单边 CM 轨道，原点和反向点的比值直接落在 R 并有范数一，分裂位估值矩阵为整单位阵。包括模二在内全部幂次同时独立。只需两个固定虚二次系数域之一即可无条件得到实二次取值。

- [**R2119-exact-quadratic-dichotomy-and-split-integral-evaluation-of-cm-divisors**](results/R2119-exact-quadratic-dichotomy-and-split-integral-evaluation-of-cm-divisors.md) 已证明。在原点的同时反向扭曲上，完全判定任意二次系数域的反不变 CM 取值。虚且在级别处全部不分歧时恒为一。其余各域都有一个固定的有理一次比较除子，使原点的范数一取值包含可由分裂素点估值整分裂的无穷秩自由群。以普通约化的导子乘 q 提升得到精确交数一，用 Hilbert 不可约与独立 Frobenius 保证比较除子不相交。

- [**R2119-infinitely-many-independent-actual-anti-invariant-cm-unit-values-with-positive-odd-binary-sign**](results/R2119-infinitely-many-independent-actual-anti-invariant-cm-unit-values-with-positive-odd-binary-sign.md) 已证明。当原二挠符号域为奇判别式实二次域或符号平凡时，在带原完整二挠标记的有向模曲线上构造无穷多有理 CM 支撑函数，其反向比在原始 K 点处给出乘法独立的范数一元素。逐个选取完全分裂的普通约化素数，把原标记提升到典范 CM 点，并用环类域上的二挠奇偶性证明正反闭轨道不同。由交数矩阵保证每一个主关系在原点上都被检出。

- [**R2119-a-local-square-test-for-a-real-conjugate-of-every-cm-point-on-the-actual-twist**](results/R2119-a-local-square-test-for-a-real-conjugate-of-every-cm-point-on-the-actual-twist.md) 已证明。实际反向扭曲的任一 CM 闭点有实嵌入，当且仅当每个水平素数的局部反交换共轭算子能取范数一。给出全深度的平方类公式，包含标记与 CM 代数部分重合及导子坏处。单素数幂层、给定阶且无额外单位时数出两类标记的精确比例。水平处有坏判别式的 CM 阶总能通过该处检验。

- [**R2119-complex-conjugation-and-simultaneous-reversal-on-all-oriented-cm-orbits**](results/R2119-complex-conjugation-and-simultaneous-reversal-on-all-oriented-cm-orbits.md) 已证明。对任意奇合数水平及所有 CM 导子，证明非分裂 Cartan 有向曲线上所有 CM 与尖点的轨道除子，在水平素数处不分歧且复共轭居中的系数域上，复共轭作用等于同时反向。阿贝尔系数域可放宽到惯性阶为奇数。实际符号扭曲后，任一此类闭点的剩余域都不能含在水平处不分歧的 CM 子域。给出 CM 支撑函数取值及 Jacobian 上迹的直接推论。

- [**R2119-a-large-isogeny-on-every-five-cycle-and-the-limiting-law-on-individual-cycles**](results/R2119-a-large-isogeny-on-every-five-cycle-and-the-limiting-law-on-individual-cycles.md) 已证明。固定任一原点 A，记 s(B) 为到 B 的最小底域同源次数的平方根。任一水平 n 上每个 5 同源环都有相邻两点满足 5s(B)s(B')≥n²，且每个长于 2log₅ n+O(1) 的弧段都有这样的边。素水平 p 时，大多数单环上 s/p 分布趋于模曲面标准区域上的 1/y，最大值趋于 2/√3。给出任意固定长度相邻组的联合分布及短同源的精确计数。

- [**R2119-the-fixed-degree-twenty-five-cycles-and-a-uniform-isogeny-class-criterion**](results/R2119-the-fixed-degree-twenty-five-cycles-and-a-uniform-isogeny-class-criterion.md) 已证明。每个实际水平 n>1 迫使两个固定底域之一上的二亏格 Jacobian 出现次数固定为 25 的简单同源闭链。给定二次扩张上平凡的全部扭曲间的 (5,5) 同源图恰为等长环之并，环长是 (2+i)^r 的一个坐标首次被 n 整除的 r，严格大于 2log₅ n。Serre 一致性等价于仅对这些固定次数简单环限长，也等价于固定维数、底域次数下原椭圆曲线幂的整个底域同源类大小有一致上界。

- [**R2119-all-quadratic-forms-of-the-fixed-base-jacobians-and-uniform-bounds-for-unpolarized-twists**](results/R2119-all-quadratic-forms-of-the-fixed-base-jacobians-and-uniform-bounds-for-unpolarized-twists.md) 已证明。固定两个底域之一和同一个二次扩张，上一分类的每个 n 层恰好是其中任一 Jacobian 在该扩张上平凡的全部非极化扭曲。所有扭曲都仍是底域单的二亏格 Jacobian。Serre 一致性等价于这些二次扩张中扭曲数一致有界，也等价于任意固定维数、底域次数和分裂扩张次数下，对几何同源于有理非 CM 椭圆曲线幂的整个族给出这样的界。

## 当前缺口和工作文件

这一实现仍然允许变化判别式和新的分裂素因子，不能直接把取值当成固定支撑的单位。原虚二次域 K 在无辅助层上仍受反向恒等式阻止。

考察完整二挠标记的局部符号和辅助层，区分哪些取值真正落在原 K，哪些只能出现在相对扩域。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
