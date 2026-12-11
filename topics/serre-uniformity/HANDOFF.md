# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：335db4338041b6db90afa31d96a2340f7f3f6c8d。

## 近期已证明

- [**R2119-exact-persistence-zero-integral-universal-norms-and-the-divisible-part-of-the-limiting-tate-shafarevich-group**](results/R2119-exact-persistence-zero-integral-universal-norms-and-the-divisible-part-of-the-limiting-tate-shafarevich-group.md) 已证明。对相对密度一的固定接收素数，持久不可除商的主系数恰为全精细秩 r，极限 Sha 的最大可除子群恰是 p 倍子群。所有高度的 Selmer 核限制逆极限经包含同构，经投影为零，故整系数的相容系统为零。某层限制后再提升一次等价于限制后能提升任意有限次。

- [**R2119-a-matrix-over-the-projective-tower-for-the-second-lift-differences-on-the-full-fine-selmer-group**](results/R2119-a-matrix-over-the-projective-tower-for-the-second-lift-differences-on-the-full-fine-selmer-group.md) 已证明。在全剩余精细 Selmer 正则源上构造单一分式矩阵。在两接收素位同时分裂的行上，它逐层准确给出二次提升配对之差，极限分布有全秩反对称矩阵给出的平移不变性。证明通过有理域上的诱导系数和 Poitou–Tate 对偶修正局部原函数。

- [**R2119-odd-valuations-at-every-translated-quadratic-throughout-an-interval-at-a-fixed-rotation-field**](results/R2119-odd-valuations-at-every-translated-quadratic-throughout-an-interval-at-a-fixed-rotation-field.md) 已证明。若整 J=P(z) 且旋转域固定，则对固定非零 r 和所有 |t|≤|z|exp(−H/p) 的整中心同时有 (z−t)²−r 的奇赋值素数积 ≫p/log⁸p。允许变化旋转域和有理中心的定量界不损失中心分子高度，固定二挠符号时又给全部小高度 J−a 的奇赋值下界。

- [**R2119-one-cubic-unit-line-and-a-linear-count-of-large-integral-invariants-at-a-single-prime**](results/R2119-one-cubic-unit-line-and-a-linear-count-of-large-integral-invariants-at-a-single-prime.md) 已证明。固定任意 p≡1 模三，所有非 CM 实际整 J 在 H≥Cp log p 时的三次消尖单位落在同一条对数格直线。全部 H≥T 的整 J 不超过 (p−1)/2+O(p² log p/T)，并且除 O(p² log p/Y) 个外高度集中在同一长 O(Y) 的区间，Cp log p≤Y≤T。无须固定旋转域或四标记。

- [**R2119-a-regular-source-for-the-full-residual-fine-selmer-group-and-a-sharper-bound-for-simultaneous-lifts**](results/R2119-a-regular-source-for-the-full-residual-fine-selmer-group-and-a-sharper-bound-for-simultaneous-lifts.md) 已证明。在原射影塔上，全剩余精细 Selmer 群有正则源，核余核均为 O(p^{2m−2})。若主秩为 r，则同一子空间任意高度提升的损失至多 r[K_m:K₁]+O_t(p^{2m−2})，并将秩与 Sha 的联合下界主系数提升至 k−4−r。

- [**R2119-a-square-root-lower-bound-for-the-binary-sign-discriminant-at-every-integral-four-marking**](results/R2119-a-square-root-lower-bound-for-the-binary-sign-discriminant-at-every-integral-four-marking.md) 已证明。对所有具有模四非分裂 Cartan 正规化子标记的整 J，二挠符号域为虚二次域，判别式绝对值 ≫√p/log⁶p。p≡3 模四时，由互补分歧与 4p 层单位把对数幂次改为五，且在 d<p 时 R_d√d≫√p/log⁴p。

- [**R2119-the-split-class-group-controls-nondivisibility-under-restriction-through-the-entire-projective-tower**](results/R2119-the-split-class-group-controls-nondivisibility-under-restriction-through-the-entire-projective-tower.md) 已证明。原射影塔中 p 位分裂类秩有整数主系数 f₀。对相对密度一的固定接收素数，限制到无穷塔后仍不可除的分裂类像维数为 f₀[K_m:K₁]+O_t(p^{2m−2})，其直接极限满射到 f₀ 份连续函数正则模。若 f₀=0，则任意高度提升的秩与 Sha 重数下界无条件成立。

- [**R2119-the-actual-rotation-field-determines-the-large-pell-invariant-and-has-a-quadratic-discriminant-lower-bound**](results/R2119-the-actual-rotation-field-determines-the-large-pell-invariant-and-has-a-quadratic-discriminant-lower-bound.md) 已证明。在七行中，充分大 |s| 时，实际旋转域 K 唯一确定 s 及 J，允许 p 改变，且 |disc K|≫H²/log²(2+H)。由 1728−J 得到的实二次域的一个显式单位即基本单位。一般 d 下还有 H≪R_F R_d log(2+R_d)。

## 当前缺口和工作文件

仍需把极限模的精确结构转化为对实际异常对的矛盾。

研究通常 Iwasawa 代数上的秩和 p 主扭结，并与局部限制比较。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
