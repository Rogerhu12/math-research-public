# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：5d0e3ee06ec58c7bd66862e5b59d4ae35c06742c。

## 近期已证明

- [**R2119-two-pell-sequences-and-eight-residue-classes-for-integral-invariants-with-a-nonsplit-marking-at-eight**](results/R2119-two-pell-sequences-and-eight-residue-classes-for-integral-invariants-with-a-nonsplit-marking-at-eight.md) 已证明。模八保持非分裂正规化子的整 J 无须立方条件即在两条固定 Pell 列中。算出八到四的有理映射 a=3+32(z−1)/(z²−2)²。若 K=D，通过 6000 以下辅助素数检验后模 156993135980040360 只余八行，各有 p 惰性条件。

- [**R2119-at-most-three-high-rational-invariants-per-oriented-denominator-and-an-exponential-separation-otherwise**](results/R2119-at-most-three-high-rational-invariants-per-oriented-denominator-and-an-exponential-separation-otherwise.md) 已证明。固定 p≡1 模三及分母底数 B，在 |J|≥分母、H≥Cp(1+R)log p 且 H/d≥Cp² log p 时，全部分母 B^{pd} 的不同 J 至多 3^{ω(B)+1} 个。每组定向与同一实尖点三次类至多一个，去掉实高度主导假设仍有指数间隔。

- [**R2119-the-iwasawa-rank-the-entire-torsion-killed-by-powers-of-the-coefficient-prime-and-weak-leopoldt**](results/R2119-the-iwasawa-rank-the-entire-torsion-killed-by-powers-of-the-coefficient-prime-and-weak-leopoldt.md) 已证明。对相对密度一的固定接收素数，射影塔上的通常 Selmer 对偶模 X 在 Λ 上秩为 2(p+1)，X/pX 在模 p 群代数上秩为 2(p+1)+r。全部 p 主扭结已被 p 杀死，等于剩余核限制逆极限。二阶上同调沿系数包含映射为零，得弱 Leopoldt。

- [**R2119-one-cubic-ratio-across-different-denominator-exponents-and-a-count-independent-of-their-number**](results/R2119-one-cubic-ratio-across-different-denominator-exponents-and-a-count-independent-of-their-number.md) 已证明。固定 p≡1 模三及分母底数 B，对所有 1≤d≤D 的分母 B^{pd} 同时计数。实高度 T≥Cp(1+R)log(2pD log(2B)) 以上的实际 J 至多为 3^{ω(B)}((p−1)/2+O(p² log p/T))，无 D 乘因子。同一理想取向内所有 d 的单位乘积经 d 次根归一后绝对值相同，并有指数差总和界。

- [**R2119-a-linear-bound-in-the-primitive-logarithmic-denominator-from-one-cubic-fractional-ideal**](results/R2119-a-linear-bound-in-the-primitive-logarithmic-denominator-from-one-cubic-fractional-ideal.md) 已证明。非整 J 且 p≡1 模三时，写分母为 B^{pd}，pd 为所有极点阶的最大公约数。三次域的消尖乘积产生一个类阶 b 的分式理想，实高度 ≪p² log²p log(pd) log B·b/h，h 为三次域类数。若 |J|≥分母，则 d≪p log³p。

- [**R2119-exact-persistence-zero-integral-universal-norms-and-the-divisible-part-of-the-limiting-tate-shafarevich-group**](results/R2119-exact-persistence-zero-integral-universal-norms-and-the-divisible-part-of-the-limiting-tate-shafarevich-group.md) 已证明。对相对密度一的固定接收素数，持久不可除商的主系数恰为全精细秩 r，极限 Sha 的最大可除子群恰是 p 倍子群。所有高度的 Selmer 核限制逆极限经包含同构，经投影为零，故整系数的相容系统为零。某层限制后再提升一次等价于限制后能提升任意有限次。

- [**R2119-a-matrix-over-the-projective-tower-for-the-second-lift-differences-on-the-full-fine-selmer-group**](results/R2119-a-matrix-over-the-projective-tower-for-the-second-lift-differences-on-the-full-fine-selmer-group.md) 已证明。在全剩余精细 Selmer 正则源上构造单一分式矩阵。在两接收素位同时分裂的行上，它逐层准确给出二次提升配对之差，极限分布有全秩反对称矩阵给出的平移不变性。证明通过有理域上的诱导系数和 Poitou–Tate 对偶修正局部原函数。

- [**R2119-odd-valuations-at-every-translated-quadratic-throughout-an-interval-at-a-fixed-rotation-field**](results/R2119-odd-valuations-at-every-translated-quadratic-throughout-an-interval-at-a-fixed-rotation-field.md) 已证明。若整 J=P(z) 且旋转域固定，则对固定非零 r 和所有 |t|≤|z|exp(−H/p) 的整中心同时有 (z−t)²−r 的奇赋值素数积 ≫p/log⁸p。允许变化旋转域和有理中心的定量界不损失中心分子高度，固定二挠符号时又给全部小高度 J−a 的奇赋值下界。

## 当前缺口和工作文件

尚需限制这两条 Pell 列的指数，处理 K 与 D 的分歧差异。

结合混合层单位的实高度展开和实际旋转域的局部检验。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
