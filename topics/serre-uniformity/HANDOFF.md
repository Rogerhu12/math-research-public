# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：a82bcb0c847a805f3fb2edb0288fe239148eaa90。

## 近期已证明

- [**R2119-the-multiplicative-first-differences-in-the-noncyclic-bad-second-field**](results/R2119-the-multiplicative-first-differences-in-the-noncyclic-bad-second-field.md) 已证明。坏约化且第二步局部野惯性非循环时，取其不变轴的生成元 τ。第二球面 (τ−1)^(p−2) 的各初始线组合满足乘法局部条件恰当一个二次剩余域矩为零。加上第一球面已有重数 2p，严格超过好约化同层全部乘法有限空间的 2p−1。

- [**R2119-the-first-and-fifth-binary-coefficients-from-the-trace-at-three**](results/R2119-the-first-and-fifth-binary-coefficients-from-the-trace-at-three.md) 已证明。对 Q(√−2) 诱导深度 s>0，用两个判别式 −8 的 CM 点确定首项关系 g(A+m)≡m(1+Δ₃) 至深度 s。若 g 是单位且 s>1/2，又有 c₅²≡m²(1+Δ₃/g) 至深度 2s−1，消去之前的对角变化参数。s<1 时这后一范围的 c₅ 约化为零。

- [**R2119-full-local-descent-and-transfer-in-deep-cm-residue-discs**](results/R2119-full-local-descent-and-transfer-in-deep-cm-residue-discs.md) 已证明。好约化及相应深 CM 邻域的第 m 层，两项局部条件都已确定。全部不变标记类中，恰为前 m−1 层的饱和格能在 p 处全部提升为局部点。仅加法导数就给出每份末边空间 2p^(m−1)+1 个一级扩张后消失的 Weil–Châtelet 方向，均在 p 处检出。

- [**R2119-the-forced-ternary-orientation-on-the-odd-pure-cubic-unit-line**](results/R2119-the-forced-ternary-orientation-on-the-odd-pure-cubic-unit-line.md) 已证明。整 B2 且 3∥p+1 时，在 J=6912c³(1−c³)、c 为奇整数的分支证明 k=−m、p∤c、c_m=0 并确定另一投影。反向支撑 L 在三处为立方，L 的每个素因子都使 2 成为局部立方。若 L≠1，其根基至少为常数倍 p^(4+δ)。

- [**R2119-five-coefficients-on-the-binary-annulus-from-a-global-dyadic-pairing**](results/R2119-five-coefficients-on-the-binary-annulus-from-a-global-dyadic-pairing.md) 已证明。在完全诱导且 a₃ 为二进单位处，将 +2 扭曲的局部非零类与固定的 +3 扭曲 CM 点配对。由全局互反得到环域对数微分的五项约束，c₁=c₂=c₄=A，c₃=A+m，(c₅+A)²=m²(h²+h) 模 2。无需斜率是单位。

- [**R2119-the-positive-two-twist-at-large-induction-depth**](results/R2119-the-positive-two-twist-at-large-induction-depth.md) 已证明。二进诱导深度 s>1/2 时，+2 扭曲有一个在二处周期商上非零的 Selmer 类，局部投影长度至少 ⌈e(s−1/2)⌉。s=1 时模极大理想投影即平方类 2 的非零倍。无需反号伙伴或 Eisenstein 同余。

- [**R2119-exact-local-multiplicative-descent-at-every-good-exceptional-level**](results/R2119-exact-local-multiplicative-descent-at-every-good-exceptional-level.md) 已证明。对 p 处二次扭后良好的实际异常对，所有距离的乘法投影下降到第 m 射影域后，恰好是前 m−1 层饱和格的投影满足 p 处全部局部条件。每份末边空间的重数精确等于 2p^(m−1)−1，且每对驯惯性权都有精确长度。

- [**R2119-separate-lower-bounds-for-the-two-oriented-cubic-supports-of-one-actual-eisenstein-comparison**](results/R2119-separate-lower-bounds-for-the-two-oriented-cubic-supports-of-one-actual-eisenstein-comparison.md) 已证明。把同一实际 Eisenstein 比较的正三次支撑分成 R₊、R₋，令 T 为分母参数的无平方因子部分。T=1 时指定一边若根式非立方则单边 R≫P^(4+c)。T>1 时每个非立方分支均有 RᵢT≫P^(4−ε)，两条二挠模不同时合得 R₊R₋T²≫P^(8−ε)。包含相互抵消的接触素数和任意极点深度。

## 当前缺口和工作文件

这多出的一维只在乘法商通过检验，还不知道其完整提升的局部和全局性质。加法核也可能因平面的跳跃位置而改变。

计算同层每个加法方向的局部判别，另用已登记的共同反向接触定理处理奇参数单位线 L=1 的分支。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
