# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：d9617c5c2688b7dbb59f2a5918af69d74cc1fc0a。

## 近期已证明

- [**R2119-recovering-the-original-local-classes-with-a-small-product-of-auxiliary-primes**](results/R2119-recovering-the-original-local-classes-with-a-small-product-of-auxiliary-primes.md) 已证明。只用乘积对数 O(p log p) 的辅助素数和相应标记约化，恢复任意分母下全部通过极点检验方向的 p 局部类，含不正则方向。整点及固定一般 j₀ 用一个 ℓ≡1 mod p、ℓ≤(3+2/(p−1))^{(p−1)/2} 就至多余两个提升。另一组乘积同界的素数只留 ≤(p−3)/6 对歧义，任意分母单用后一组至多余 p/3 个提升。

- [**R2119-a-common-field-at-the-split-poles-and-a-two-prime-restriction-without-a-class-number-hypothesis**](results/R2119-a-common-field-at-the-split-poles-and-a-two-prime-restriction-without-a-class-number-hypothesis.md) 已证明。无条件地，对每条原曲线有同一初等交换扩张 M/Q(ζ_p)，次数 p^b，b≥(log 24)p/(4 log p)−O(1)，使每个 q≡1 mod p 的真极点都有一个上位在 M 中全分裂。域取自只依赖 p 的有限表。所有原曲线的这类极点对共同通过一个相对密度 ≤exp(−(log 24)p/4+O(log p)) 的显式条件。

- [**R2119-a-cubic-split-pole-cutoff-preserving-the-full-cartan-depth**](results/R2119-a-cubic-split-pole-cutoff-preserving-the-full-cartan-depth.md) 已证明。在原满正规化子、非二次自素数型、深度 ν≥h≥1 且 p 不除原 p 分点域类数的分支，全部实际分裂极点 q≥1+p^h s(s−1)，s=(p−1)/2。在剩余域取 1/(2−z^a−z^{−a})，差的幂剩余自动消掉最后一个二次项，保留完整深度。有限域部分只用显式矩条件。

- [**R2119-independent-covers-of-the-original-curve-and-a-joint-residue-bound-for-all-denominators**](results/R2119-independent-covers-of-the-original-curve-and-a-joint-residue-bound-for-all-denominators.md) 已证明。从尖点展开一次项证明全部 s−1 个特征在原曲线上模 p 次幂几何独立，适用于每个 ℓ≡1 mod p 的约化。任意分母至少 m≥p/16+(log 24)p/(8 log p)−O(1) 个方向给出无分歧覆盖。在任意有限多个此类 ℓ 上，所有原点的联合射影 j 剩余元组数 ≤p(p+2)∏(1+(ℓ+1)/p^m+(p(p−1)/12+2/p^m)√ℓ)，整点 m 可取全部正则指标数。

- [**R2119-a-positive-proportion-of-the-original-power-classes-for-every-denominator**](results/R2119-a-positive-proportion-of-the-original-power-classes-for-every-denominator.md) 已证明。无条件求出任意分母原点至少 p/16+(log 6)p/(8 log p)−O(1) 个特征上的全局 p 次幂类，均为指定圆分单位类。利用低指标的极点消去和高指标配对计数，全部同时向量在共同平移颜色后至多 p(p+2) 种，不依赖极点数、赋值和实圆分域类数。

- [**R2119-one-digit-for-every-irregular-eisenstein-test-on-the-original-color-products**](results/R2119-one-digit-for-every-irregular-eisenstein-test-on-the-original-color-products.md) 已证明。在原曲线算出全部非平凡偶特征的精确局部对数模 p。整点的每个正则方向由一个提升参数决定下降单位模 p 次幂的类。全部不正则方向给出同一参数的多项式方程，任意分母保留 r>(p+1)/2 及通过极点检验的低指标。整点和一般点的可能失效数分别 ≤v_p(h⁺) 和 2v_p(h⁺)，明确全部首项及退化范围。

- [**R2119-exact-simultaneous-signs-in-the-pole-ray-groups-after-signed-descent**](results/R2119-exact-simultaneous-signs-in-the-pole-ray-groups-after-signed-descent.md) 已证明。在每个真极点的完整射线模数上，用半纤维求出二十四次根的相对符号，只有水平线上的向量贡献。分母共轭理想比生成子群的阶整除 2^r D_p/24^{s−1}，r 为显式二元矩阵的秩。二次符号相同的比还可再除 (p²−1)/24 并缩小矩阵。

- [**R2119-joint-defects-for-two-free-parameters-of-receiving-fields-in-the-good-supersingular-case**](results/R2119-joint-defects-for-two-free-parameters-of-receiving-fields-in-the-good-supersingular-case.md) 已证明。好约化至扭曲时，取 p^{2s} 个不同接收域，固定点格的饱和商与标记的 Sha 关系群同时满足 |Q||R₀|≥p^{aN}，a=⌊m/2⌋−⌊(b+s−1)/2⌋，N 为域数减一。原第 2b 层在秩增长有指数节省时，模去交域的关系群中有数量级 p^b 的独立大阶元素。

## 当前缺口和工作文件

这些检验仍依赖原标记约化，须排除同一原点在各辅助处都给出相容值。

针对残余标记不能由 j 决定的情形，考察同一批小素数上局部数据的联合限制。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
