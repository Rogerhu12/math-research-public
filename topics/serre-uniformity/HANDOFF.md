# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：91632595ce23426f8ee178ba1a5d53bab337c840。

## 近期已证明

- [**R2119-global-selmer-classes-and-a-weighted-rank-bound-at-the-bad-second-level**](results/R2119-global-selmer-classes-and-a-weighted-rank-bound-at-the-bad-second-level.md) 已证明。坏约化指数三或六且 v_p(j)=4 时，对相对密度至少 1−1/p 的许可辅助素数，第二层额外的 n/3−1 个加法方向全为全局 Selmer 类。按末边总维数加权，它们给出第一层实际标记之外的非平凡秩除以 p−1 加第三层消失的 Sha[p] 维数下界。

- [**R2119-the-exact-transverse-ramification-jump-at-the-first-noncyclic-second-level**](results/R2119-the-exact-transverse-ramification-jump-at-the-first-noncyclic-second-level.md) 已证明。令 n=p+1。坏约化无好扭时，设 h 为 v_p(j)/3 或 v_p(j−1728)/2。第二层惯性在驯基变换后非循环当且仅当 1<h<2，此时横平面的上跳恰为 n−1−(h−1)n。故额外加法有限类仅在 v_p(j)=4 的三、六指数情形出现，每份多 n/3−1 维。

- [**R2119-strict-simultaneous-support-bounds-on-both-orientations-and-every-first-escaping-dyadic-layer**](results/R2119-strict-simultaneous-support-bounds-on-both-orientations-and-every-first-escaping-dyadic-layer.md) 已证明。非平方分母时两条非立方有向支撑各满足 R_r T≫P^(4+δ)，二挠不同则 R_* T²≫P^(8+2δ)。二挠共同且为 S₃ 时，给定同一 2^b 标记并在该深度首次出现极点，R_* T_b≫(2^bP)^(4+δ)，节省对 b 统一。分别匹配但伴随曲线不同的总积也得到严格节省。

- [**R2119-a-strict-half-power-simultaneous-prime-for-arbitrary-coprime-cubic-and-quadratic-conductors**](results/R2119-a-strict-half-power-simultaneous-prime-for-arbitrary-coprime-cubic-and-quadratic-conductors.md) 已证明。设非平凡有理三次根特征与范数拉回的非平凡二次特征在 Eisenstein 域的互素有理导子为 R、T。存在绝对 c>0 及分裂素数 q≪(20+RT)^(1/2−c) 使两个特征同时非平凡。无导子相对大小限制，二次导子次幂增长的边界由积分方程的首零点排除。

- [**R2119-the-dyadically-selected-endpoint-and-an-unconditional-opposite-support-bound-on-the-odd-pure-cubic-line**](results/R2119-the-dyadically-selected-endpoint-and-an-unconditional-opposite-support-bound-on-the-odd-pure-cubic-line.md) 已证明。同一实际 Eisenstein 比较无需二挠同构，已由二进三同源及良好模型确定 σ=−εχ₋₄(N)。整 j 在所选端点六外赋值均为三倍时，结合已知共同接触，反向支撑至少为常数倍 p^(4+δ)。适用于全部奇参数 J=6912c³(1−c³)，故此前 L=1 对充分大 p 已排除。

- [**R2119-exact-additive-descent-in-the-noncyclic-bad-second-field**](results/R2119-exact-additive-descent-in-the-noncyclic-bad-second-field.md) 已证明。坏约化且局部野惯性第二层为三维时，给出加法导数所有方向的充要矩条件。若二维平面的上跳为 j，则局部有限重数为 p(p−1)−1+max(0,2j−p)。超过好约化基准的维数由这个实际跳跃唯一确定。

- [**R2119-the-multiplicative-first-differences-in-the-noncyclic-bad-second-field**](results/R2119-the-multiplicative-first-differences-in-the-noncyclic-bad-second-field.md) 已证明。坏约化且第二步局部野惯性非循环时，取其不变轴的生成元 τ。第二球面 (τ−1)^(p−2) 的各初始线组合满足乘法局部条件恰当一个二次剩余域矩为零。加上第一球面已有重数 2p，严格超过好约化同层全部乘法有限空间的 2p−1。

- [**R2119-the-first-and-fifth-binary-coefficients-from-the-trace-at-three**](results/R2119-the-first-and-fifth-binary-coefficients-from-the-trace-at-three.md) 已证明。对 Q(√−2) 诱导深度 s>0，用两个判别式 −8 的 CM 点确定首项关系 g(A+m)≡m(1+Δ₃) 至深度 s。若 g 是单位且 s>1/2，又有 c₅²≡m²(1+Δ₃/g) 至深度 2s−1，消去之前的对角变化参数。s<1 时这后一范围的 c₅ 约化为零。

## 当前缺口和工作文件

额外 Mordell–Weil 点能解释部分方向，饱和本身没有排除该可能。

用横平面限制来提高外来秩的代价，再检查遗漏的辅助 Frobenius。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
