# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：9d024e6901c9162ecd5e85dc79770bf864f28a6f。

## 近期已证明

- [**R2119-a-cyclic-quartic-criterion-over-two-fixed-bases-and-one-descended-division-field**](results/R2119-a-cyclic-quartic-criterion-over-two-fixed-bases-and-one-descended-division-field.md) 已证明。给出两个固定底域 Q(i)、Q(√−2) 上只用一个点及其循环共轭的等价命题。任一实际符号下每个 n>1 都迫使某一固定底域 F 上的无穷多个循环四次扩张 N，存在原曲线上的 P，γ²P=−P，P 与 γP 在每个 p|n 模 p 独立，所有本原组合的相容 n 除点在 N 上生成同一个 n² 次域，且该域从 F 下降。满像时次数必为 p⁴。相对判别式范数至多 X 时至少有 ≫X^{1/6}/log⁷X 个这样的 N。

- [**R2119-reading-the-pole-valuations-from-rank-correlations-and-a-triple-exponential-height-test**](results/R2119-reading-the-pole-valuations-from-rank-correlations-and-a-triple-exponential-height-test.md) 已证明。从实际二无穷 Selmer 余秩的联合分布中，对每个非平凡 Frobenius 型 v 精确读出该型全部真极点 q 的 v_p(q−ε_p(q)) 总和，同时适用于全部实际异常素数。令 n 为这些真幂的积，m 为符号域合成次数。若斜率分布在任一单值之外都保留固定正质量，则极点数至少 exp exp(c φ(n)/m)，分母至少三重指数。单一符号时不损失其他域的因子。

- [**R2119-the-joint-two-infinity-selmer-law-over-all-actual-cartan-fields-and-simultaneous-sha-transport**](results/R2119-the-joint-two-infinity-selmer-law-over-all-actual-cartan-fields-and-simultaneous-sha-transport.md) 已证明。取任意一组实际异常素数，令 M 为全部符号域合成，X 为其二次特征群。在有符号平方自由扭曲族中，密度一的整个 X 组的二无穷 Selmer 余秩为仿射线性函数，斜率分布由真极点独立局部概率的有限傅里叶公式给出。M 上总余秩只取 0、[M:Q]/2、[M:Q]。给出正密度子族的精确密度，其全部有理秩为零且各实际异常幂上的两侧 Sha 核同时相同，整 j 时密度为一半。

- [**R2119-two-operators-on-the-class-group-of-a-single-real-division-point-field**](results/R2119-two-operators-on-the-class-group-of-a-single-real-division-point-field.md) 已证明。把恢复全部 Selmer 层所需的模下降到单个实 p^e 阶挠点生成的域 F。完整挠点域 L/F 二次。整 j 时只须 F 的普通类群对一个标量自同构和一个二次范数对应施加两条特征值关系，所得商的对偶就是在 p 处为零的 Selmer 群。一般情形只加一次射线模及真极点处的明确线性关系。无需在 p 部分对 Cartan 群取平均。

- [**R2119-recovering-the-whole-selmer-tower-from-one-class-module-and-the-root-number**](results/R2119-recovering-the-whole-selmer-tower-from-one-class-module-and-the-root-number.md) 已证明。对每个实际异常幂 p^e、任意有理二次扭曲 B，只用最高层 L=Q(B[p^e]) 的一个有限类群模和一个根数，就可逐层恢复所有 i≤e 的 p^i Selmer 群的抽象群结构。整 j 只用普通类群。一般只用真极点上一次射线模和两条明确 Tate 直线。类群模的每个长度增量向上取到根数指定的最近奇偶数，就是相应 Selmer 增量。无需假定 Sha 有限，容许 p 整除挠点域次数。

- [**R2119-selmer-intersection-at-all-true-poles-and-an-every-digit-rank-bound**](results/R2119-selmer-intersection-at-all-true-poles-and-an-every-digit-rank-bound.md) 已证明。对任意共同二次扭曲和同一符号下每个实际 p^e，两个 Selmer 群相交恰为所有真极点处局部为零的严格群。每个匹配点在那里自动局部 p^e 可除。逐层比较两边长度的增量，差的绝对值至多 h 且与 h 同奇偶，h 是乘法约化惰性极点数加两倍分裂极点中分裂乘法处数。根数积为 (−1)^h。仅一个活跃惰性极点时给出全部层的指数路径和两个定位像。

- [**R2119-the-entire-subfield-lattice-and-the-exact-compositum-degree-for-two-rational-division-points**](results/R2119-the-entire-subfield-lattice-and-the-exact-compositum-degree-for-two-rational-division-points.md) 已证明。对两条非 CM 有理二次扭曲任意两个逐素不可除的有理点，a,b 除点域（素因子均大于 37）各自的所有子域恰是各因子层。交域必为 h² 次，h 整除共同层和原 Cartan 真导子。用 p 进图的深度和单个错位挠点给出交域、合成域次数的精确公式。真导子充分大时，每种允许交域深度均可实现。即使交域只有 Q，合成次数也可严格小于次数乘积。

- [**R2119-simultaneous-positive-even-analytic-ranks-on-the-matched-rational-twists**](results/R2119-simultaneous-positive-even-analytic-ranks-on-the-matched-rational-twists.md) 已证明。所有实际充分大图水平 n 的有理扭曲族可强制两侧根数同时为 +1，解析秩同时至少二，各素数的无穷层 Selmer 余秩也同时至少二，保留公共 n² 次除点域、任意预选有限处的局部 n 可除性及处处不分歧商。对固定原数据仍有 ≫X^{1/(g+1)}/log²X 个独立平方类。整 j 时两曲线对所有共同二次扭曲的 p^a Selmer 条件在每个实际图层完全相同。

## 当前缺口和工作文件

固定了底域和循环共轭关系，但四次扩张的相对判别式还在变化，且点高无界。仍须在这些固定底域上限制共同除点域的素数。

确定这些循环点的最小下降域及其仿射作用，考察在不加入四次域时的单点限制和类群后果。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端曾中断，其间远程稀疏检出逐条推送，现已恢复本地部分克隆。
