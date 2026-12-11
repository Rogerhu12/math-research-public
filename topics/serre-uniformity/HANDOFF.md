# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：49c8c8154f0802b6749377c135a0aceaaad668c7。

## 近期已证明

- [**R2119-a-strict-half-power-simultaneous-prime-for-arbitrary-coprime-cubic-and-quadratic-conductors**](results/R2119-a-strict-half-power-simultaneous-prime-for-arbitrary-coprime-cubic-and-quadratic-conductors.md) 已证明。设非平凡有理三次根特征与范数拉回的非平凡二次特征在 Eisenstein 域的互素有理导子为 R、T。存在绝对 c>0 及分裂素数 q≪(20+RT)^(1/2−c) 使两个特征同时非平凡。无导子相对大小限制，二次导子次幂增长的边界由积分方程的首零点排除。

- [**R2119-the-dyadically-selected-endpoint-and-an-unconditional-opposite-support-bound-on-the-odd-pure-cubic-line**](results/R2119-the-dyadically-selected-endpoint-and-an-unconditional-opposite-support-bound-on-the-odd-pure-cubic-line.md) 已证明。同一实际 Eisenstein 比较无需二挠同构，已由二进三同源及良好模型确定 σ=−εχ₋₄(N)。整 j 在所选端点六外赋值均为三倍时，结合已知共同接触，反向支撑至少为常数倍 p^(4+δ)。适用于全部奇参数 J=6912c³(1−c³)，故此前 L=1 对充分大 p 已排除。

- [**R2119-exact-additive-descent-in-the-noncyclic-bad-second-field**](results/R2119-exact-additive-descent-in-the-noncyclic-bad-second-field.md) 已证明。坏约化且局部野惯性第二层为三维时，给出加法导数所有方向的充要矩条件。若二维平面的上跳为 j，则局部有限重数为 p(p−1)−1+max(0,2j−p)。超过好约化基准的维数由这个实际跳跃唯一确定。

- [**R2119-the-multiplicative-first-differences-in-the-noncyclic-bad-second-field**](results/R2119-the-multiplicative-first-differences-in-the-noncyclic-bad-second-field.md) 已证明。坏约化且第二步局部野惯性非循环时，取其不变轴的生成元 τ。第二球面 (τ−1)^(p−2) 的各初始线组合满足乘法局部条件恰当一个二次剩余域矩为零。加上第一球面已有重数 2p，严格超过好约化同层全部乘法有限空间的 2p−1。

- [**R2119-the-first-and-fifth-binary-coefficients-from-the-trace-at-three**](results/R2119-the-first-and-fifth-binary-coefficients-from-the-trace-at-three.md) 已证明。对 Q(√−2) 诱导深度 s>0，用两个判别式 −8 的 CM 点确定首项关系 g(A+m)≡m(1+Δ₃) 至深度 s。若 g 是单位且 s>1/2，又有 c₅²≡m²(1+Δ₃/g) 至深度 2s−1，消去之前的对角变化参数。s<1 时这后一范围的 c₅ 约化为零。

- [**R2119-full-local-descent-and-transfer-in-deep-cm-residue-discs**](results/R2119-full-local-descent-and-transfer-in-deep-cm-residue-discs.md) 已证明。好约化及相应深 CM 邻域的第 m 层，两项局部条件都已确定。全部不变标记类中，恰为前 m−1 层的饱和格能在 p 处全部提升为局部点。仅加法导数就给出每份末边空间 2p^(m−1)+1 个一级扩张后消失的 Weil–Châtelet 方向，均在 p 处检出。

- [**R2119-the-forced-ternary-orientation-on-the-odd-pure-cubic-unit-line**](results/R2119-the-forced-ternary-orientation-on-the-odd-pure-cubic-unit-line.md) 已证明。整 B2 且 3∥p+1 时，在 J=6912c³(1−c³)、c 为奇整数的分支证明 k=−m、p∤c、c_m=0 并确定另一投影。反向支撑 L 在三处为立方，L 的每个素因子都使 2 成为局部立方。若 L≠1，其根基至少为常数倍 p^(4+δ)。

- [**R2119-five-coefficients-on-the-binary-annulus-from-a-global-dyadic-pairing**](results/R2119-five-coefficients-on-the-binary-annulus-from-a-global-dyadic-pairing.md) 已证明。在完全诱导且 a₃ 为二进单位处，将 +2 扭曲的局部非零类与固定的 +3 扭曲 CM 点配对。由全局互反得到环域对数微分的五项约束，c₁=c₂=c₄=A，c₃=A+m，(c₅+A)²=m²(h²+h) 模 2。无需斜率是单位。

## 当前缺口和工作文件

紧性证明没有给出节省指数的有效数值。只有一个特征非平凡时不能要求同时检测。

将严格指数传递到原曲线和共同伴随曲线的两条三次支撑及所有二幂深度。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
