# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：653c15d434bf2eba7077c7775255511cb489d123。

## 近期已证明

- [**R2119-two-real-quadratic-cm-twists-and-a-local-plane-test-on-the-untwisted-factor**](results/R2119-two-real-quadratic-cm-twists-and-a-local-plane-test-on-the-untwisted-factor.md) 已证明。在分裂基本商的指定半周期为零且三处特征值为二进单位时，用两个实二次域上的 CM 点构造原商的两个 Sha[2] 类。由周期平方类和第五个环域系数给出局部行列式 D，D 是单位时取满二处环面 Kummer 空间，并给出一般非零时的长度下界。

- [**R2119-all-auxiliary-primes-and-depths-for-additive-differences-over-an-initial-line**](results/R2119-all-auxiliary-primes-and-depths-for-additive-differences-over-an-initial-line.md) 已证明。对任意实际异常对、每个许可辅助素数、每层 m≥2，同一初始线上的加法末导数之差均在 p 外满足 Kummer 条件。普通辅助约化用连通与 étale 两支的分量，超奇异约化由尖点单位直接计算。第二层 Selmer 和横平面二择一的额外 Frobenius 假设全部消去。

- [**R2119-a-transverse-rank-alternative-from-the-second-field-selmer-classes**](results/R2119-a-transverse-rank-alternative-from-the-second-field-selmer-classes.md) 已证明。对 v_p(j)=4 的第二层全局加法类，向非分裂轴的互补平面限制后，外来有理点解释的核每种末边类型重数至多一。因此每种类型或者有至少 n/3−2 份相对 Sha[p]，或者有至少 n(p−1)/2 份平面非平凡的额外秩。

- [**R2119-global-selmer-classes-and-a-weighted-rank-bound-at-the-bad-second-level**](results/R2119-global-selmer-classes-and-a-weighted-rank-bound-at-the-bad-second-level.md) 已证明。坏约化指数三或六且 v_p(j)=4 时，对相对密度至少 1−1/p 的许可辅助素数，第二层额外的 n/3−1 个加法方向全为全局 Selmer 类。按末边总维数加权，它们给出第一层实际标记之外的非平凡秩除以 p−1 加第三层消失的 Sha[p] 维数下界。

- [**R2119-the-exact-transverse-ramification-jump-at-the-first-noncyclic-second-level**](results/R2119-the-exact-transverse-ramification-jump-at-the-first-noncyclic-second-level.md) 已证明。令 n=p+1。坏约化无好扭时，设 h 为 v_p(j)/3 或 v_p(j−1728)/2。第二层惯性在驯基变换后非循环当且仅当 1<h<2，此时横平面的上跳恰为 n−1−(h−1)n。故额外加法有限类仅在 v_p(j)=4 的三、六指数情形出现，每份多 n/3−1 维。

- [**R2119-strict-simultaneous-support-bounds-on-both-orientations-and-every-first-escaping-dyadic-layer**](results/R2119-strict-simultaneous-support-bounds-on-both-orientations-and-every-first-escaping-dyadic-layer.md) 已证明。非平方分母时两条非立方有向支撑各满足 R_r T≫P^(4+δ)，二挠不同则 R_* T²≫P^(8+2δ)。二挠共同且为 S₃ 时，给定同一 2^b 标记并在该深度首次出现极点，R_* T_b≫(2^bP)^(4+δ)，节省对 b 统一。分别匹配但伴随曲线不同的总积也得到严格节省。

- [**R2119-a-strict-half-power-simultaneous-prime-for-arbitrary-coprime-cubic-and-quadratic-conductors**](results/R2119-a-strict-half-power-simultaneous-prime-for-arbitrary-coprime-cubic-and-quadratic-conductors.md) 已证明。设非平凡有理三次根特征与范数拉回的非平凡二次特征在 Eisenstein 域的互素有理导子为 R、T。存在绝对 c>0 及分裂素数 q≪(20+RT)^(1/2−c) 使两个特征同时非平凡。无导子相对大小限制，二次导子次幂增长的边界由积分方程的首零点排除。

- [**R2119-the-dyadically-selected-endpoint-and-an-unconditional-opposite-support-bound-on-the-odd-pure-cubic-line**](results/R2119-the-dyadically-selected-endpoint-and-an-unconditional-opposite-support-bound-on-the-odd-pure-cubic-line.md) 已证明。同一实际 Eisenstein 比较无需二挠同构，已由二进三同源及良好模型确定 σ=−εχ₋₄(N)。整 j 在所选端点六外赋值均为三倍时，结合已知共同接触，反向支撑至少为常数倍 p^(4+δ)。适用于全部奇参数 J=6912c³(1−c³)，故此前 L=1 对充分大 p 已排除。

## 当前缺口和工作文件

D 可能为零，所获局部类也不直接限制原点与变量三次域 CM 除子的比例。

对深全分歧三次域先作固定方向的精确计数，检查能否排除原点与 CM 点同向。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
