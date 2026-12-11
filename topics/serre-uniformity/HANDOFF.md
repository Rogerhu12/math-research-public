# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：580d7b551ae4ff8e121bba402e9a1c03054750fe。

## 近期已证明

- [**R2119-the-iwasawa-rank-the-entire-torsion-killed-by-powers-of-the-coefficient-prime-and-weak-leopoldt**](results/R2119-the-iwasawa-rank-the-entire-torsion-killed-by-powers-of-the-coefficient-prime-and-weak-leopoldt.md) 已证明。对相对密度一的固定接收素数，射影塔上的通常 Selmer 对偶模 X 在 Λ 上秩为 2(p+1)，X/pX 在模 p 群代数上秩为 2(p+1)+r。全部 p 主扭结已被 p 杀死，等于剩余核限制逆极限。二阶上同调沿系数包含映射为零，得弱 Leopoldt。

- [**R2119-one-cubic-ratio-across-different-denominator-exponents-and-a-count-independent-of-their-number**](results/R2119-one-cubic-ratio-across-different-denominator-exponents-and-a-count-independent-of-their-number.md) 已证明。固定 p≡1 模三及分母底数 B，对所有 1≤d≤D 的分母 B^{pd} 同时计数。实高度 T≥Cp(1+R)log(2pD log(2B)) 以上的实际 J 至多为 3^{ω(B)}((p−1)/2+O(p² log p/T))，无 D 乘因子。同一理想取向内所有 d 的单位乘积经 d 次根归一后绝对值相同，并有指数差总和界。

- [**R2119-a-linear-bound-in-the-primitive-logarithmic-denominator-from-one-cubic-fractional-ideal**](results/R2119-a-linear-bound-in-the-primitive-logarithmic-denominator-from-one-cubic-fractional-ideal.md) 已证明。非整 J 且 p≡1 模三时，写分母为 B^{pd}，pd 为所有极点阶的最大公约数。三次域的消尖乘积产生一个类阶 b 的分式理想，实高度 ≪p² log²p log(pd) log B·b/h，h 为三次域类数。若 |J|≥分母，则 d≪p log³p。

- [**R2119-exact-persistence-zero-integral-universal-norms-and-the-divisible-part-of-the-limiting-tate-shafarevich-group**](results/R2119-exact-persistence-zero-integral-universal-norms-and-the-divisible-part-of-the-limiting-tate-shafarevich-group.md) 已证明。对相对密度一的固定接收素数，持久不可除商的主系数恰为全精细秩 r，极限 Sha 的最大可除子群恰是 p 倍子群。所有高度的 Selmer 核限制逆极限经包含同构，经投影为零，故整系数的相容系统为零。某层限制后再提升一次等价于限制后能提升任意有限次。

- [**R2119-a-matrix-over-the-projective-tower-for-the-second-lift-differences-on-the-full-fine-selmer-group**](results/R2119-a-matrix-over-the-projective-tower-for-the-second-lift-differences-on-the-full-fine-selmer-group.md) 已证明。在全剩余精细 Selmer 正则源上构造单一分式矩阵。在两接收素位同时分裂的行上，它逐层准确给出二次提升配对之差，极限分布有全秩反对称矩阵给出的平移不变性。证明通过有理域上的诱导系数和 Poitou–Tate 对偶修正局部原函数。

- [**R2119-odd-valuations-at-every-translated-quadratic-throughout-an-interval-at-a-fixed-rotation-field**](results/R2119-odd-valuations-at-every-translated-quadratic-throughout-an-interval-at-a-fixed-rotation-field.md) 已证明。若整 J=P(z) 且旋转域固定，则对固定非零 r 和所有 |t|≤|z|exp(−H/p) 的整中心同时有 (z−t)²−r 的奇赋值素数积 ≫p/log⁸p。允许变化旋转域和有理中心的定量界不损失中心分子高度，固定二挠符号时又给全部小高度 J−a 的奇赋值下界。

- [**R2119-one-cubic-unit-line-and-a-linear-count-of-large-integral-invariants-at-a-single-prime**](results/R2119-one-cubic-unit-line-and-a-linear-count-of-large-integral-invariants-at-a-single-prime.md) 已证明。固定任意 p≡1 模三，所有非 CM 实际整 J 在 H≥Cp log p 时的三次消尖单位落在同一条对数格直线。全部 H≥T 的整 J 不超过 (p−1)/2+O(p² log p/T)，并且除 O(p² log p/Y) 个外高度集中在同一长 O(Y) 的区间，Cp log p≤Y≤T。无须固定旋转域或四标记。

- [**R2119-a-regular-source-for-the-full-residual-fine-selmer-group-and-a-sharper-bound-for-simultaneous-lifts**](results/R2119-a-regular-source-for-the-full-residual-fine-selmer-group-and-a-sharper-bound-for-simultaneous-lifts.md) 已证明。在原射影塔上，全剩余精细 Selmer 群有正则源，核余核均为 O(p^{2m−2})。若主秩为 r，则同一子空间任意高度提升的损失至多 r[K_m:K₁]+O_t(p^{2m−2})，并将秩与 Sha 的联合下界主系数提升至 k−4−r。

## 当前缺口和工作文件

还需控制其他 Λ 扭结及原塔实际产生的精细主秩。

研究原塔与接收塔的局部交及能否对不同接收素数同时独立。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
