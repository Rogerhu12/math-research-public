# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：d495c24e8c0adcbbcf24d4550110a3fbfd585d68。

## 近期已证明

- [**R2119-five-coefficients-on-the-binary-annulus-from-a-global-dyadic-pairing**](results/R2119-five-coefficients-on-the-binary-annulus-from-a-global-dyadic-pairing.md) 已证明。在完全诱导且 a₃ 为二进单位处，将 +2 扭曲的局部非零类与固定的 +3 扭曲 CM 点配对。由全局互反得到环域对数微分的五项约束，c₁=c₂=c₄=A，c₃=A+m，(c₅+A)²=m²(h²+h) 模 2。无需斜率是单位。

- [**R2119-the-positive-two-twist-at-large-induction-depth**](results/R2119-the-positive-two-twist-at-large-induction-depth.md) 已证明。二进诱导深度 s>1/2 时，+2 扭曲有一个在二处周期商上非零的 Selmer 类，局部投影长度至少 ⌈e(s−1/2)⌉。s=1 时模极大理想投影即平方类 2 的非零倍。无需反号伙伴或 Eisenstein 同余。

- [**R2119-exact-local-multiplicative-descent-at-every-good-exceptional-level**](results/R2119-exact-local-multiplicative-descent-at-every-good-exceptional-level.md) 已证明。对 p 处二次扭后良好的实际异常对，所有距离的乘法投影下降到第 m 射影域后，恰好是前 m−1 层饱和格的投影满足 p 处全部局部条件。每份末边空间的重数精确等于 2p^(m−1)−1，且每对驯惯性权都有精确长度。

- [**R2119-separate-lower-bounds-for-the-two-oriented-cubic-supports-of-one-actual-eisenstein-comparison**](results/R2119-separate-lower-bounds-for-the-two-oriented-cubic-supports-of-one-actual-eisenstein-comparison.md) 已证明。把同一实际 Eisenstein 比较的正三次支撑分成 R₊、R₋，令 T 为分母参数的无平方因子部分。T=1 时指定一边若根式非立方则单边 R≫P^(4+c)。T>1 时每个非立方分支均有 RᵢT≫P^(4−ε)，两条二挠模不同时合得 R₊R₋T²≫P^(8−ε)。包含相互抵消的接触素数和任意极点深度。

- [**R2119-a-strict-half-power-probe-at-seven-modulo-twelve-for-any-rational-cubic-radical**](results/R2119-a-strict-half-power-probe-at-seven-modulo-twelve-for-any-rational-cubic-radical.md) 已证明。任意非立方有理数的三次分歧支撑为 R（略去 2、3）。证明存在 q≡7 mod12，q∤6R，使该数在 q 处不是立方，且 q≪(20+R)^(1/2−c)，c>0 绝对有效。用六阶扭曲的非负有理系数，在指定剩余类中保留严格指数。

- [**R2119-twice-the-induction-precision-for-split-traces-and-the-dyadic-tate-period**](results/R2119-twice-the-induction-precision-for-split-traces-and-the-dyadic-tate-period.md) 已证明。在 Q(√−2) 诱导深度为 s 的二处分裂基本型商上，Tate 周期的 log₂(q)/(4ord₂(q)) 与 2 同余至深度 2s。每个好素数 ℓ≡1 mod8 的迹也确定至 2s，符号由固定二次剩余符号给出。只用 2p² 层的局部型，无需 Eisenstein 同余。

- [**R2119-a-total-slope-bound-for-all-embeddings-over-a-fixed-fundamental-type**](results/R2119-a-total-slope-bound-for-all-embeddings-over-a-fixed-fundamental-type.md) 已证明。固定基本型的一个二进嵌入，对全部分裂 Eisenstein 新形式及其上方嵌入同时求和。各嵌入取所有 Frobenius 固定标记的最小斜率赋值 b 截至一，则 Σ(1−b)≤1。故每个轨道的平均 b 至少为 1−1/[F:E]。任一单位斜率迫使恰一个分裂提升且没有反号提升。

- [**R2119-multiplicity-one-at-the-dyadic-ramified-cm-system-with-binary-level**](results/R2119-multiplicity-one-at-the-dyadic-ramified-cm-system-with-binary-level.md) 已证明。在 Q(√−2) 诱导的基本型二进系统上，非分裂正规化子加二级的雅可比簇 Tate 格在好 Hecke 代数上自由秩二。排除旧部后用满射影层的图留数及两种有限环面的不变量比较，约化到一个尖点的首个系数。负号商的每条 p 惯性线因而在对应整代数上自由秩一。

## 当前缺口和工作文件

五项约束仍含 Galois 对角变化参数和首个正则系数。对实际点还需比较各个局部方向与全局点所在的直线。

核对负八判别式 CM 点对首个正则系数的影响，并把定向支撑用于整 B2 纯三次族。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
