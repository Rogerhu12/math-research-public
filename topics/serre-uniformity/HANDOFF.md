# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：6b83b6c6e6903ae2fcd6ab722978af9778214678。

## 近期已证明

- [**R2119-two-operators-on-the-class-group-of-a-single-real-division-point-field**](results/R2119-two-operators-on-the-class-group-of-a-single-real-division-point-field.md) 已证明。把恢复全部 Selmer 层所需的模下降到单个实 p^e 阶挠点生成的域 F。完整挠点域 L/F 二次。整 j 时只须 F 的普通类群对一个标量自同构和一个二次范数对应施加两条特征值关系，所得商的对偶就是在 p 处为零的 Selmer 群。一般情形只加一次射线模及真极点处的明确线性关系。无需在 p 部分对 Cartan 群取平均。

- [**R2119-recovering-the-whole-selmer-tower-from-one-class-module-and-the-root-number**](results/R2119-recovering-the-whole-selmer-tower-from-one-class-module-and-the-root-number.md) 已证明。对每个实际异常幂 p^e、任意有理二次扭曲 B，只用最高层 L=Q(B[p^e]) 的一个有限类群模和一个根数，就可逐层恢复所有 i≤e 的 p^i Selmer 群的抽象群结构。整 j 只用普通类群。一般只用真极点上一次射线模和两条明确 Tate 直线。类群模的每个长度增量向上取到根数指定的最近奇偶数，就是相应 Selmer 增量。无需假定 Sha 有限，容许 p 整除挠点域次数。

- [**R2119-selmer-intersection-at-all-true-poles-and-an-every-digit-rank-bound**](results/R2119-selmer-intersection-at-all-true-poles-and-an-every-digit-rank-bound.md) 已证明。对任意共同二次扭曲和同一符号下每个实际 p^e，两个 Selmer 群相交恰为所有真极点处局部为零的严格群。每个匹配点在那里自动局部 p^e 可除。逐层比较两边长度的增量，差的绝对值至多 h 且与 h 同奇偶，h 是乘法约化惰性极点数加两倍分裂极点中分裂乘法处数。根数积为 (−1)^h。仅一个活跃惰性极点时给出全部层的指数路径和两个定位像。

- [**R2119-the-entire-subfield-lattice-and-the-exact-compositum-degree-for-two-rational-division-points**](results/R2119-the-entire-subfield-lattice-and-the-exact-compositum-degree-for-two-rational-division-points.md) 已证明。对两条非 CM 有理二次扭曲任意两个逐素不可除的有理点，a,b 除点域（素因子均大于 37）各自的所有子域恰是各因子层。交域必为 h² 次，h 整除共同层和原 Cartan 真导子。用 p 进图的深度和单个错位挠点给出交域、合成域次数的精确公式。真导子充分大时，每种允许交域深度均可实现。即使交域只有 Q，合成次数也可严格小于次数乘积。

- [**R2119-simultaneous-positive-even-analytic-ranks-on-the-matched-rational-twists**](results/R2119-simultaneous-positive-even-analytic-ranks-on-the-matched-rational-twists.md) 已证明。所有实际充分大图水平 n 的有理扭曲族可强制两侧根数同时为 +1，解析秩同时至少二，各素数的无穷层 Selmer 余秩也同时至少二，保留公共 n² 次除点域、任意预选有限处的局部 n 可除性及处处不分歧商。对固定原数据仍有 ≫X^{1/(g+1)}/log²X 个独立平方类。整 j 时两曲线对所有共同二次扭曲的 p^a Selmer 条件在每个实际图层完全相同。

- [**R2119-everywhere-unramified-common-division-fields-and-relative-class-group-quotients**](results/R2119-everywhere-unramified-common-division-fields-and-relative-class-group-quotients.md) 已证明。匹配有理扭曲可同时在任意预选有限地点集上取平凡局部平方类和局部 n 倍点。加入原 n 挠点和两个扭曲符号后，公共 n 除点扩张在所有有限处不分歧、在指定处全分裂，给相对理想类群的满 E[n] 商，两条曲线的同一有理点对实现。对 X^{1/(g+1)}/log²X 量级的独立平方类可一起实现，并在共同合成域上得独立的类群商。

- [**R2119-identical-division-point-fields-over-the-rationals-on-two-different-elliptic-twists**](results/R2119-identical-division-point-fields-over-the-rationals-on-two-different-elliptic-twists.md) 已证明。给出有理数域上的等价命题。每个充分大的实际异常素数 p 都迫使无穷多对同 j、互为非平凡二次扭曲的有理曲线，各有一个有理点，其选定 p 除点在未加任何挠点时已生成同一个 p² 次域；满像时绝不可能。对同一 Cartan 域的所有真水平 n 同时给出 n² 次公共域和全部挠点域上的精确图关系。固定 n 有 ≫X^{1/(g+1)}/log²X 个独立平方类，g 为所构造超椭圆曲线亏格。

- [**R2119-a-rational-hyperelliptic-curve-through-the-full-cartan-graph-at-all-actual-depths**](results/R2119-a-rational-hyperelliptic-curve-through-the-full-cartan-graph-at-all-actual-depths.md) 已证明。对同一实际 Cartan 域 K 的任意充分大真水平 n（含合数及高次幂），在 E 与 E 的 K 扭曲的有理图商上构造几何整的有理除子。其正规化为有有理 Weierstrass 点的超椭圆曲线，亏格 Oε(n^{1/4+ε})，到图商的映射诱导全部 p|n 的模 p 同调满射。取 d=3(2N+1) 在每个 p|n 非剩余，用三平方表示指定二挠点重数，使 Kummer 曲面上严格变换为有理光滑负二曲线。适用于任何高度。

## 当前缺口和工作文件

真正需估计的是带两个指定算子的类群商。次数仍随 p 增长，通常的类数界没有排除这个商。

比较不同扭曲的单点域在同一坐标子域上的相对类群，并利用已构造的全分裂商检验所需的一致上界。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
