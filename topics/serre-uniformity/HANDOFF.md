# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：9787e48a5f7c566f3fae39103533d9fc10ecf86e。

## 近期已证明

- [**R2119-all-quadratic-forms-of-the-fixed-base-jacobians-and-uniform-bounds-for-unpolarized-twists**](results/R2119-all-quadratic-forms-of-the-fixed-base-jacobians-and-uniform-bounds-for-unpolarized-twists.md) 已证明。固定两个底域之一和同一个二次扩张，上一分类的每个 n 层恰好是其中任一 Jacobian 在该扩张上平凡的全部非极化扭曲。所有扭曲都仍是底域单的二亏格 Jacobian。Serre 一致性等价于这些二次扩张中扭曲数一致有界，也等价于任意固定维数、底域次数和分裂扩张次数下，对几何同源于有理非 CM 椭圆曲线幂的整个族给出这样的界。

- [**R2119-the-full-unpolarized-isogeny-class-and-a-single-fixed-gaussian-base**](results/R2119-the-full-unpolarized-isogeny-class-and-a-single-fixed-gaussian-base.md) 已证明。完全去掉主极化条件，并只用底域 Q(i)。任一不同虚二次域 K 所定的四次扭曲 W 的大素数同源类，按 n|N_K、m|N_Q(i) 及各自参数精确分类。底域自同态整环导子 n，原始底域极化型 (1,m²)，最小几何椭圆限制次数 nm²，整求值核阶 (nm)²。每个 m 另有 2^{ω(m)} 个独立符号。Serre 一致性等价于只在高斯底域上限制最小椭圆次数的素因子。

- [**R2119-the-entire-large-prime-principally-polarized-isogeny-class-over-two-fixed-fields**](results/R2119-the-entire-large-prime-principally-polarized-isogeny-class-over-two-fixed-fields.md) 已证明。在两个固定底域之一对原平方簇作循环四次扭曲 W。完整分类所有与 W 由仅含大于 37 的素数的同源相连的主极化底域簇。除 W 外，按同一符号的真实导子乘积的每个非平凡因子 n 分层，恰为高斯整数环导子 n 的理想类群的主齐性空间。每一项都是底域单的二亏格 Jacobian，底域自同态环恰为 Z+niZ，底域主极化唯一。给出不使用高度的双向等价命题。

- [**R2119-a-cyclic-quartic-criterion-over-two-fixed-bases-and-one-descended-division-field**](results/R2119-a-cyclic-quartic-criterion-over-two-fixed-bases-and-one-descended-division-field.md) 已证明。给出两个固定底域 Q(i)、Q(√−2) 上只用一个点及其循环共轭的等价命题。任一实际符号下每个 n>1 都迫使某一固定底域 F 上的无穷多个循环四次扩张 N，存在原曲线上的 P，γ²P=−P，P 与 γP 在每个 p|n 模 p 独立，所有本原组合的相容 n 除点在 N 上生成同一个 n² 次域，且该域从 F 下降。满像时次数必为 p⁴。相对判别式范数至多 X 时至少有 ≫X^{1/6}/log⁷X 个这样的 N。

- [**R2119-reading-the-pole-valuations-from-rank-correlations-and-a-triple-exponential-height-test**](results/R2119-reading-the-pole-valuations-from-rank-correlations-and-a-triple-exponential-height-test.md) 已证明。从实际二无穷 Selmer 余秩的联合分布中，对每个非平凡 Frobenius 型 v 精确读出该型全部真极点 q 的 v_p(q−ε_p(q)) 总和，同时适用于全部实际异常素数。令 n 为这些真幂的积，m 为符号域合成次数。若斜率分布在任一单值之外都保留固定正质量，则极点数至少 exp exp(c φ(n)/m)，分母至少三重指数。单一符号时不损失其他域的因子。

- [**R2119-the-joint-two-infinity-selmer-law-over-all-actual-cartan-fields-and-simultaneous-sha-transport**](results/R2119-the-joint-two-infinity-selmer-law-over-all-actual-cartan-fields-and-simultaneous-sha-transport.md) 已证明。取任意一组实际异常素数，令 M 为全部符号域合成，X 为其二次特征群。在有符号平方自由扭曲族中，密度一的整个 X 组的二无穷 Selmer 余秩为仿射线性函数，斜率分布由真极点独立局部概率的有限傅里叶公式给出。M 上总余秩只取 0、[M:Q]/2、[M:Q]。给出正密度子族的精确密度，其全部有理秩为零且各实际异常幂上的两侧 Sha 核同时相同，整 j 时密度为一半。

- [**R2119-two-operators-on-the-class-group-of-a-single-real-division-point-field**](results/R2119-two-operators-on-the-class-group-of-a-single-real-division-point-field.md) 已证明。把恢复全部 Selmer 层所需的模下降到单个实 p^e 阶挠点生成的域 F。完整挠点域 L/F 二次。整 j 时只须 F 的普通类群对一个标量自同构和一个二次范数对应施加两条特征值关系，所得商的对偶就是在 p 处为零的 Selmer 群。一般情形只加一次射线模及真极点处的明确线性关系。无需在 p 部分对 Cartan 群取平均。

- [**R2119-recovering-the-whole-selmer-tower-from-one-class-module-and-the-root-number**](results/R2119-recovering-the-whole-selmer-tower-from-one-class-module-and-the-root-number.md) 已证明。对每个实际异常幂 p^e、任意有理二次扭曲 B，只用最高层 L=Q(B[p^e]) 的一个有限类群模和一个根数，就可逐层恢复所有 i≤e 的 p^i Selmer 群的抽象群结构。整 j 只用普通类群。一般只用真极点上一次射线模和两条明确 Tate 直线。类群模的每个长度增量向上取到根数指定的最近奇偶数，就是相应 Selmer 增量。无需假定 Sha 有限，容许 p 整除挠点域次数。

## 当前缺口和工作文件

有限扩张的扭曲数问题缩小到了两个固定底域上的二次扩张。已知固定自同构群的有限性仍容许自同构群的同余指数随原点变化。

把这些扭曲之间的同源限制到固定的次数 25，并计算每个闭链的精确长度与其在几何同构上的退化。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端曾中断，其间远程稀疏检出逐条推送，现已恢复本地部分克隆。
