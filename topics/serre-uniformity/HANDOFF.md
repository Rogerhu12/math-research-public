# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：264a999a85774b0f0d02f9f686c07cfae4595486。

## 近期已证明

- [**R2119-a-large-free-corestriction-module-over-the-original-projective-fields-alone**](results/R2119-a-large-free-corestriction-module-over-the-original-projective-fields-alone.md) 已证明。对全部充分大实际异常对，不加辅助分点域。确定主同余群的加权三层生成结构，在原射影域上给出来自任意高层核转移的加性空间，其余维 O(p^{2m−2})。同时扣除 p 处有限条件的代价至多为域次数的 2/(p+1) 加同阶误差。

- [**R2119-one-preselected-tower-at-the-exact-local-degree-with-every-original-direction-retained**](results/R2119-one-preselected-tower-at-the-exact-local-degree-with-every-original-direction-retained.md) 已证明。a_p(A)≠±1（含 A=X₀(17) 的全部大 p）时，预先指定不依赖原曲线的嵌套数域，保留全部原标记类群商。按局部型次数恰等于局部分点域次数，对所有型首层同一个 p² 次域足够。

- [**R2119-simultaneous-full-cyclic-cartan-class-quotients-at-all-split-auxiliary-powers-with-all-small-primes-deleted**](results/R2119-simultaneous-full-cyclic-cartan-class-quotients-at-all-split-auxiliary-powers-with-all-small-primes-deleted.md) 已证明。整 B2 不加五处限制，全部 37<ℓ<p²/16 且 ℓ≡1 mod 3 同时任取深度。相应非分裂 Cartan 直积固定域删去所有小素数和所有三次缺陷素数后，普通类群仍满射到整个射影 Cartan 直积，首层二秩至少渐近 p²/(64 log p)。

- [**R2119-uniform-positive-density-of-receivers-with-large-nondivisible-sha-over-the-wild-tower**](results/R2119-uniform-positive-density-of-receivers-with-large-nondivisible-sha-over-the-wild-tower.md) 已证明。固定一个接收素数后，在同一非空 Frobenius 条件中，相对自然密度一的另一素数与它组成的固定对在所有充分高层给出正比例不可除 Sha。单项在密度一集合上至少有正的标准化上极限。

- [**R2119-a-positive-proportion-of-nondivisible-tate-shafarevich-classes-for-pairs-of-fixed-receiving-primes**](results/R2119-a-positive-proportion-of-nondivisible-tate-shafarevich-classes-for-pairs-of-fixed-receiving-primes.md) 已证明。非循环第二层上取一个固定兄弟型，可选 p 个固定接收素数，任意两者之积的不可除 Sha[p] 重数在每个充分高层均至少占塔次数的正常数比例。逐层至多一项低于一半下界。

- [**R2119-realizing-full-traces-of-alternating-differences-in-the-wild-projective-tower**](results/R2119-realizing-full-traces-of-alternating-differences-in-the-wild-projective-tower.md) 已证明。在主同余塔上把两个接收层的实际二次提升配对之差延拓到不加 p 处条件的加性空间，证明与限制及核转移相容。在任一指定层，通过交换子同时实现任意交替型的全群迹。

- [**R2119-inertia-residue-degree-and-the-change-of-elementary-divisors-at-an-anomalous-ordinary-target**](results/R2119-inertia-residue-degree-and-the-change-of-elementary-divisors-at-an-anomalous-ordinary-target.md) 已证明。普通异常剩余 a_p(A)=±1 时，全部原始标记除点扩张的分歧次数与其他情形相同，剩余次数恰为 p。用上三角核深度 c 决定循环因子，在 0<c<n 时一条 n 阶指数分成 n−1 与 1。

- [**R2119-a-positive-fraction-of-the-entire-principal-tower-outside-prescribed-rational-supports**](results/R2119-a-positive-fraction-of-the-entire-principal-tower-outside-prescribed-rational-supports.md) 已证明。修正主同余塔比例界 §1 中未经证明的辅助层不分歧断言。对可能的驯惯性逐阶计算 Brauer 特征，恒等元以外乘积均零，故每阶重数 b/n，原扣除量与结论不变。

## 当前缺口和工作文件

这里的自由模逼近在主群分式环上计算。有限层的加性类仍可能无法提升。

继续分析不加辅助分点域时接收素数本身的局部限制及提升障碍。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
