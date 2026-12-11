# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：7619c336a6cb38e50cdd0fed92c1102faea3c927。

## 近期已证明

- [**R2119-a-rational-trace-square-and-the-numerator-modulo-twenty-four-for-every-prime-five-modulo-eight**](results/R2119-a-rational-trace-square-and-the-numerator-modulo-twenty-four-for-every-prime-five-modulo-eight.md) 已证明。对所有 p≡5 mod 8，写 J=A/B^p，ε=sgn(J−1728)。若 2 不整除 A，则 A≡−ε mod 8，若 3 不整除 A，则 A≡−ε mod 3。特别 (A,6)=1 时 A≡−ε mod 24。用 p 处剩余确定平方根的范数符号，得到有理迹平方等式，可用于惰性辅助素数。两个有理 CM 点确定二进对数导数的首位。

- [**R2119-removing-every-pole-from-the-real-comparison-and-a-simultaneous-numerator-test-at-two-and-three**](results/R2119-removing-every-pole-from-the-real-comparison-and-a-simultaneous-numerator-test-at-two-and-three.md) 已证明。写 J=A/B^p、ε=sgn(J−1728)，允许任意分母。若 2 在颜色群中为偶阶，A 奇则 A≡−ε mod 4。若 3 的阶的二部严格小于 2 的阶的二部，3 不整除 A 则 A≡−ε mod 3。特别 p≡13 mod 24 且 (A,6)=1 时 A≡−ε mod 12。把全部极点的赋值奇偶同时降为常向量，以 B 精确修正。还得到任意合适奇素数的实标记与平方类等式。

- [**R2119-the-sylow-two-component-of-the-real-marking-and-the-two-ordinary-disks-at-primes-one-modulo-four**](results/R2119-the-sylow-two-component-of-the-real-marking-and-the-two-ordinary-disks-at-primes-one-modulo-four.md) 已证明。对 p≡1 mod 4、J 为二进单位且分母为平方的原点，选取实路径的一端后，实际标记在颜色群的 Sylow 二分量上必等于相应 CM 标记。若 2 在颜色群中为偶阶（含 p≡5 mod 8 全部情形），或满足文中奇阶部分的反演及大小条件，则 J<1728 当且仅当 J≡1 mod 4。证明保留特征二群环中根的重数。

- [**R2119-the-two-ordinary-disks-determine-the-real-type-for-every-prime-three-modulo-four**](results/R2119-the-two-ordinary-disks-determine-the-real-type-for-every-prime-three-modulo-four.md) 已证明。对所有 p≡3 mod 4、J 为二进单位且分母为平方的原点，J<1728 当且仅当 J≡1 mod 4。特别充分大 p 的奇整点满足 |J|≡3 mod 4。用随 p 选取的跳点计数证明符号自相关绝无周期 7，再用判别式 −28 的有理 CM 点处理另一圆盘。

- [**R2119-an-archimedean-exclusion-from-the-ordinary-dyadic-disk-and-the-signs-of-the-original-half-products**](results/R2119-an-archimedean-exclusion-from-the-ordinary-dyadic-disk-and-the-signs-of-the-original-half-products.md) 已证明。对 p≡19,27,31,47 mod 56，原分母为平方且 J≡1 mod 4 时，无条件排除 J>1728。特别充分大 p 的此类整点必有 J<0。比较 −7 的 CM 点，证明正实尖点分支会强迫圆分单位符号的自相关以 7 为周期，与显式区间计数矛盾。另有乘法阶推广，s 为素数时确定负型的两种可能实标记。

- [**R2119-an-unconditional-square-class-restriction-on-all-odd-order-poles-for-every-large-prime**](results/R2119-an-unconditional-square-class-restriction-on-all-odd-order-poles-for-every-large-prime.md) 已证明。对所有充分大 p，不加类数、Bernoulli 数或 Cartan 域条件，实际全体奇数阶极点的 t≥1 元组按任意 q≡±1 混合均满足相对密度 ≤Cp⁴s^t 2^{−c p^θ} 的条件。p≡3 mod 4、5 mod 8、1 mod 8 时 θ 分别为 1/2、1/4、1/8。由有符号下降的赋值奇偶矩阵、格点覆盖和真实单位格的商证明，极点阶数可被任意高 p 幂整除。

- [**R2119-two-simultaneous-characters-without-any-restriction-on-the-actual-cartan-field**](results/R2119-two-simultaneous-characters-without-any-restriction-on-the-actual-cartan-field.md) 已证明。对 p≡7 mod 12 或 p≡9 mod 16 且表列 Bernoulli 数模 p 非零的原点，同时取两个有极点修正的特征。允许实际二次域任意变化和所有迹零标记。若 N=⌊p^{1/11}⌋ 且 1≤t≤N/100，全部 t 个未达二层的极点元组必须满足相对密度 ≤p^{−N/32} 的同一条件，q≡±1 任意混合。

- [**R2119-simultaneous-detection-for-each-small-cartan-discriminant-and-separation-of-the-exceptions**](results/R2119-simultaneous-detection-for-each-small-cartan-discriminant-and-separation-of-the-exceptions.md) 已证明。p≡3 mod 4、0<η≤1，在与 (·/p) 相扭的较小导子 ≤p^{1−η} 时逐域保证 p^{1−η/4} 以下至少 ⌊p^{η/7}⌋ 个同时分裂的中间指标检测素数。少量一层极点的全部实际域共用密度 ≤p^{−η⌊p^{η/7}⌋/8} 的条件。检测极少的任意固定偶数个域之积，在上述扭转下导子只能为一或 >p^{3/2−η}。

## 当前缺口和工作文件

尚未排除分子同余相容的原点。须约束这些有理迹平方与同一原点的其他下降类。

构造定向 Cartan 标记随实际二次域扭曲的带符号乘积，处理颜色群为奇数阶时的二次范数。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
