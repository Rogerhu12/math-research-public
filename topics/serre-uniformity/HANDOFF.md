# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：6e2e67412a8415800b184fb5e3669a329de16637。

## 近期已证明

- [**R2119-opposite-central-characters-and-simultaneous-local-triples-in-deep-b2**](results/R2119-opposite-central-characters-and-simultaneous-local-triples-in-deep-b2.md) 已证明。整 B2 且 9 整除 p+1，若 k 为零，则两条真实大块有理点的三分点中心特征精确互为相反数。在 p 与二处两点都局部三整除。两特征在三以外只能分歧于 p 为局部立方的分裂三次亏损素数。

- [**R2119-a-positive-part-second-moment-for-all-the-true-pole-phases-together**](results/R2119-a-positive-part-second-moment-for-all-the-true-pole-phases-together.md) 已证明。双零分支在每个尖点对所有射影向量同时得到带显式常数和中心的二次矩上界，任意固定比例的极点质量至少分散在常数倍 min(p²,H/(p log p)) 个不同向量及素数上。

- [**R2119-a-single-cubic-residue-test-at-all-elliptic-contacts-in-the-deep-b2-branch**](results/R2119-a-single-cubic-residue-test-at-all-elliptic-contacts-in-the-deep-b2-branch.md) 已证明。整 B2 且 9 整除 p+1 时，若原点在 p 处的 k 非零，则 p 在所有 6p 外整除 J(J−1728) 的素数处均为局部立方。两个椭圆接触的全部深度都受检验，包括无三次亏损的素数。

- [**R2119-coarse-ordered-blocks-and-two-explicit-descent-classes-when-nine-divides-p-plus-one**](results/R2119-coarse-ordered-blocks-and-two-explicit-descent-classes-when-nine-divides-p-plus-one.md) 已证明。整 B2 且 9 整除 p+1 时，按三大块求和后，未经挠点平移的有序提升直接给出两条形式群有理点。它们的实际下降类恰为 ±k[p]，其中 k 由 p 处约化给出。在每个 6p 外三次亏损素数处两点都约化为原点。

- [**R2119-exact-third-digit-law-at-every-residual-scalar-prime-with-independent-lift-matrices**](results/R2119-exact-third-digit-law-at-every-residual-scalar-prime-with-independent-lift-matrices.md) 已证明。在任意有限批剩余标量素数上，实际接收层的 Frobenius 矩阵模 p² 在指定迹的三维仿射空间中独立均匀。因此第三位迹经平移后精确服从三元二次型分布，且与此前非标量第二位及全部交替矩阵独立。

- [**R2119-an-independent-dyadic-endomorphism-test-for-both-actual-descent-classes**](results/R2119-an-independent-dyadic-endomorphism-test-for-both-actual-descent-classes.md) 已证明。整 B2 且 3 恰整除 p+1 时，二处的两个下降指数可独立从固定特征二超奇异曲线的度 p 自同源及三挠标记计算。给出一条必须与奇素数乘积在三进单位线中吻合的显式等式。

- [**R2119-both-individual-descent-classes-from-the-ordered-binary-cover-of-the-actual-b2-blocks**](results/R2119-both-individual-descent-classes-from-the-ordered-binary-cover-of-the-actual-b2-blocks.md) 已证明。整 B2 且 3 恰整除 p+1 时，给每个真实同源邻点加上二挠全序，显式提升到 1−ω 覆盖。实际两条有理三分之一点的下降类分别由 p 处的原点约化及各亏损素数的符号唯一确定，三进两种情形全含。此前至多三组的歧义消除。

- [**R2119-a-multiscale-taylor-argument-for-all-three-fibers-on-the-double-zero-branch**](results/R2119-a-multiscale-taylor-argument-for-all-three-fibers-on-the-double-zero-branch.md) 已证明。双零分支按射影剩余向量的总质量估计 Oδ(H/p^(1+δ)) 对所有大 p 统一提高到分母及 T 的 δ<1/3 和 A 的 δ<3/7。特别 H 至少为 p^(7/3−ε)log p 的常数倍，不再区分 p 模 3。

## 当前缺口和工作文件

仍需排除这对相反特征的实现。即便两条特征均为零，也只给两点同时全局三整除，未排除更深或非零细块。

用在复共轭下唯一归一的 1−ω 除点，使两点之和等于有序大块。利用二处的消失同时消去可能的导子九特征。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
