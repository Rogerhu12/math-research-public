# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：a78e685a67c9f578fb9df563a571d31e941b94bb。

## 近期已证明

- [**R2119-simultaneous-detection-for-each-small-cartan-discriminant-and-separation-of-the-exceptions**](results/R2119-simultaneous-detection-for-each-small-cartan-discriminant-and-separation-of-the-exceptions.md) 已证明。p≡3 mod 4、0<η≤1，在与 (·/p) 相扭的较小导子 ≤p^{1−η} 时逐域保证 p^{1−η/4} 以下至少 ⌊p^{η/7}⌋ 个同时分裂的中间指标检测素数。少量一层极点的全部实际域共用密度 ≤p^{−η⌊p^{η/7}⌋/8} 的条件。检测极少的任意固定偶数个域之积，在上述扭转下导子只能为一或 >p^{3/2−η}。

- [**R2119-the-actual-cartan-fields-with-few-small-middle-character-tests**](results/R2119-the-actual-cartan-fields-with-few-small-middle-character-tests.md) 已证明。p≡3 mod 4，有绝对 ρ>0。√p 以下中间指标检测素数在实际二次域非惰性的数目若少于 n=⌊p^ρ⌋，这种域在任意固定多项式判别式范围内仅 p^{o(1)} 个，在 p≤Y≤exp(p^{2ρ}) 内至多 √Y 个，更高范围至多 O(Y exp(−cn)) 个。非例外域且 1≤t≤n/4 的全部未达二层极点元组满足相对密度 ≤p^{−n/5} 的条件。

- [**R2119-the-middle-character-with-all-denominator-corrections-including-negative-one-primes**](results/R2119-the-middle-character-with-all-denominator-corrections-including-negative-one-primes.md) 已证明。p≡3 mod 4 时，中间指标在任意分母的全部小检测素数上满足同一线性方程。每个深度未达二层的极点恰贡献一列，q≡±1 两种符号都有效。给出列满秩的精确密度。若 N 个不超过 √p 的检测素数中至少四分之一在实际二次域非惰性，且此类极点数 t 在 1 到 N/16，则全部 t 元组满足相对密度 ≤p^{−N/17} 的必要条件。

- [**R2119-many-small-primes-detecting-one-and-the-same-middle-character**](results/R2119-many-small-primes-detecting-one-and-the-same-middle-character.md) 已证明。p≡3 mod 4 时，对于 1/4<α≤1/2，至少 p^{α−1/4−ε} 个 ℓ≤p^α 单独检出中间指标 r=(p+1)/2 的圆分单位类。对整点或该指标除子为零模 p 的原点，各自确定同一提升多项式的值。以虚二次域短理想积在类群中的唯一性控制检测失败的分裂素数，再用 Burgess 与 Siegel。阈值无效。

- [**R2119-recovering-the-original-local-classes-with-a-small-product-of-auxiliary-primes**](results/R2119-recovering-the-original-local-classes-with-a-small-product-of-auxiliary-primes.md) 已证明。只用乘积对数 O(p log p) 的辅助素数和相应标记约化，恢复任意分母下全部通过极点检验方向的 p 局部类，含不正则方向。整点及固定一般 j₀ 用一个 ℓ≡1 mod p、ℓ≤(3+2/(p−1))^{(p−1)/2} 就至多余两个提升。另一组乘积同界的素数只留 ≤(p−3)/6 对歧义，任意分母单用后一组至多余 p/3 个提升。

- [**R2119-a-common-field-at-the-split-poles-and-a-two-prime-restriction-without-a-class-number-hypothesis**](results/R2119-a-common-field-at-the-split-poles-and-a-two-prime-restriction-without-a-class-number-hypothesis.md) 已证明。无条件地，对每条原曲线有同一初等交换扩张 M/Q(ζ_p)，次数 p^b，b≥(log 24)p/(4 log p)−O(1)，使每个 q≡1 mod p 的真极点都有一个上位在 M 中全分裂。域取自只依赖 p 的有限表。所有原曲线的这类极点对共同通过一个相对密度 ≤exp(−(log 24)p/4+O(log p)) 的显式条件。

- [**R2119-a-cubic-split-pole-cutoff-preserving-the-full-cartan-depth**](results/R2119-a-cubic-split-pole-cutoff-preserving-the-full-cartan-depth.md) 已证明。在原满正规化子、非二次自素数型、深度 ν≥h≥1 且 p 不除原 p 分点域类数的分支，全部实际分裂极点 q≥1+p^h s(s−1)，s=(p−1)/2。在剩余域取 1/(2−z^a−z^{−a})，差的幂剩余自动消掉最后一个二次项，保留完整深度。有限域部分只用显式矩条件。

- [**R2119-independent-covers-of-the-original-curve-and-a-joint-residue-bound-for-all-denominators**](results/R2119-independent-covers-of-the-original-curve-and-a-joint-residue-bound-for-all-denominators.md) 已证明。从尖点展开一次项证明全部 s−1 个特征在原曲线上模 p 次幂几何独立，适用于每个 ℓ≡1 mod p 的约化。任意分母至少 m≥p/16+(log 24)p/(8 log p)−O(1) 个方向给出无分歧覆盖。在任意有限多个此类 ℓ 上，所有原点的联合射影 j 剩余元组数 ≤p(p+2)∏(1+(ℓ+1)/p^m+(p(p−1)/12+2/p^m)√ℓ)，整点 m 可取全部正则指标数。

## 当前缺口和工作文件

处理没有小判别式上界的单一实际域，以及确实处于稀少元组中的原点。

进一步比较分母各列和同一曲线在这些素数的实际迹，避免只依靠密度。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
