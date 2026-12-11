# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：1c214520c1a37155e7fc8f92d57bd495d41c4187。

## 近期已证明

- [**R2119-polynomial-root-discriminant-with-the-exact-local-degree-and-a-single-torsion-row**](results/R2119-polynomial-root-discriminant-with-the-exact-local-degree-and-a-single-torsion-row.md) 已证明。逐个深度保持预置次数精确最小，同时 log 根判别式至多为预置次数对数的四十倍。原类群基域及其整个非分歧扩张仅需 log rad 导子加 O_r(u+n log p)。首层有 O_r(p⁷) 次基域及删去 p 和真极点后 Ω_r(p) 秩。

- [**R2119-a-single-invariant-row-saves-two-powers-per-depth-and-is-optimal-among-mixed-intermediate-fields**](results/R2119-a-single-invariant-row-saves-two-powers-per-depth-and-is-optimal-among-mixed-intermediate-fields.md) 已证明。目标扭点改取一条原始不变行，深度 n 仅需 (p²−1)p^{2n−2} 次，保留每个原标记方向的一条循环因子。任意混合中间域中，经范数拉回仍满且来自该标记商时，最大因子数具有匹配的三次根上界。

- [**R2119-many-distinct-large-primes-from-the-degree-six-five-isogeny-polynomial-at-the-two-shallow-depths**](results/R2119-many-distinct-large-primes-from-the-degree-six-five-isogeny-polynomial-at-the-two-shallow-depths.md) 已证明。整 B2 的五处深度一、二时，五同源六次多项式在每段长度取整 p²/16 的指定参数区间强制出现 Ω(p²) 个不同大素因子，均大于 p²/16，惰性时大于 p²/4。根的素数下界对所有深度成立。

- [**R2119-a-large-free-corestriction-module-over-the-original-projective-fields-alone**](results/R2119-a-large-free-corestriction-module-over-the-original-projective-fields-alone.md) 已证明。对全部充分大实际异常对，不加辅助分点域。确定主同余群的加权三层生成结构，在原射影域上给出来自任意高层核转移的加性空间，其余维 O(p^{2m−2})。同时扣除 p 处有限条件的代价至多为域次数的 2/(p+1) 加同阶误差。

- [**R2119-one-preselected-tower-at-the-exact-local-degree-with-every-original-direction-retained**](results/R2119-one-preselected-tower-at-the-exact-local-degree-with-every-original-direction-retained.md) 已证明。a_p(A)≠±1（含 A=X₀(17) 的全部大 p）时，预先指定不依赖原曲线的嵌套数域，保留全部原标记类群商。按局部型次数恰等于局部分点域次数，对所有型首层同一个 p² 次域足够。

- [**R2119-simultaneous-full-cyclic-cartan-class-quotients-at-all-split-auxiliary-powers-with-all-small-primes-deleted**](results/R2119-simultaneous-full-cyclic-cartan-class-quotients-at-all-split-auxiliary-powers-with-all-small-primes-deleted.md) 已证明。整 B2 不加五处限制，全部 37<ℓ<p²/16 且 ℓ≡1 mod 3 同时任取深度。相应非分裂 Cartan 直积固定域删去所有小素数和所有三次缺陷素数后，普通类群仍满射到整个射影 Cartan 直积，首层二秩至少渐近 p²/(64 log p)。

- [**R2119-uniform-positive-density-of-receivers-with-large-nondivisible-sha-over-the-wild-tower**](results/R2119-uniform-positive-density-of-receivers-with-large-nondivisible-sha-over-the-wild-tower.md) 已证明。固定一个接收素数后，在同一非空 Frobenius 条件中，相对自然密度一的另一素数与它组成的固定对在所有充分高层给出正比例不可除 Sha。单项在密度一集合上至少有正的标准化上极限。

- [**R2119-a-positive-proportion-of-nondivisible-tate-shafarevich-classes-for-pairs-of-fixed-receiving-primes**](results/R2119-a-positive-proportion-of-nondivisible-tate-shafarevich-classes-for-pairs-of-fixed-receiving-primes.md) 已证明。非循环第二层上取一个固定兄弟型，可选 p 个固定接收素数，任意两者之积的不可除 Sha[p] 重数在每个充分高层均至少占塔次数的正常数比例。逐层至多一项低于一半下界。

## 当前缺口和工作文件

逐次的小判别式选择尚未要求嵌套。反序列中根判别式对数可为原高度小量，仍需限制该复杂度下的实际类群。

须区分基域根判别式、正规闭包及未归一化判别式。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
