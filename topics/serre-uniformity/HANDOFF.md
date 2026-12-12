# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：2c84a0e147869b990c693c5d5e9755df308beb74。

## 近期已证明

- [**R2119-a-uniform-physical-rank-bound-at-true-poles-for-moving-fields-and-every-large-principal-order**](results/R2119-a-uniform-physical-rank-bound-at-true-poles-for-moving-fields-and-every-large-principal-order.md) 已证明。非整 j、二处不分裂的变化 Cartan 域，在二挠标记匹配和奇导子局部同为二次或三次时，任取大阶主系列标号 m 及可删因子乘积 Q，只要 m>(2DQ)^C·2^{ω(p−1)+ω(p+1)}τ(p+1)，其余导子必须击中 ≥p/(2DQ)^C 条复线。所有 p 同余类均可，C 绝对，允许三处野导子。含双有限和与三处剩余不可约判据。

- [**R2119-one-forbidden-split-prime-per-ideal-class-uniform-separation-for-moving-cartan-fields**](results/R2119-one-forbidden-split-prime-per-ideal-class-uniform-separation-for-moving-cartan-fields.md) 已证明。对变化的二处不分裂虚二次域，证明全类群分离的绝对多项式界。相同普通类中两个小的平移候选之比落入有界角核，故其分裂赋值差完全一致。每类只须避开一个分裂素数，用四维筛一次选出小范数代表。含任意移动奇导子乘积、模二与模三、单一主系列权重及正规化子。

- [**R2119-an-exponentially-rare-true-pole-is-required-at-many-inert-levels-with-no-congruence-exception**](results/R2119-an-exponentially-rare-true-pole-is-required-at-many-inert-levels-with-no-congruence-exception.md) 已证明。任取 η<1/8，在每个充分大二倍区间有 ≫X/log²X 个 p≡3 模四的素数层，使固定二处分歧域、二挠符号与旋转在二处相消的实际异常对必须有奇深真极点，且某个此类素数落在相对任意可解 Frobenius 条件密度 ≤exp(−p^η) 的集合。无 q 模 p 同余例外。可预设 p+1 含任意固定二三幂。

- [**R2119-deleting-a-moving-product-of-small-conductor-primes-at-a-single-principal-label**](results/R2119-deleting-a-moving-product-of-small-conductor-primes-at-a-single-principal-label.md) 已证明。非整 j、固定二处分歧域和 p≡3 模四，在阶 ≥p^ε 的单一主系列标号上，可任选乘积 Q≤p^{ε/(10⁵h_K)} 的奇二次导子因子先行排除。其余因子仍须使 ≫K p/Q⁵ 条线失效，双有限和条件下其中至多一条模二可约。特别可排除三，或任意固定有限集合。

- [**R2119-linear-irreducible-singular-support-on-a-single-odd-principal-type-at-a-true-pole**](results/R2119-linear-irreducible-singular-support-on-a-single-odd-principal-type-at-a-true-pole.md) 已证明。非整 j、固定二处分歧域、p≡3 模四，实际奇二次导子在任一满足双有限和条件且阶 ≥p^ε 的单个主系列标号上必须击中 ≫K p 条模二不可约特征线。无需 q 模 p 的小阶例外，允许所有 q≡±1 模 p。一般标号的失效维数也有同一下界，含可约部分。

- [**R2119-one-reducible-line-from-two-binary-sums-in-the-dyadic-sign-module**](results/R2119-one-reducible-line-from-two-binary-sums-in-the-dyadic-sign-module.md) 已证明。p≡3 模四、主系列标号为非平凡奇阶。若其平方特征及逆特征的两个显式模二有限和都非零且平方特征在二处非平凡，4p² 符号型每个该标号恰有一条模二可约的复特征线。直接用 Weierstrass 横坐标构造两个常数项，以 Hasse 正合列控制整个主分量。

- [**R2119-quadratic-conductor-multiplicity-without-a-congruence-condition-on-the-inert-prime**](results/R2119-quadratic-conductor-multiplicity-without-a-congruence-condition-on-the-inert-prime.md) 已证明。二处分歧的固定虚二次域，任意充分大惰性层 p，在二处和二挠符号匹配且奇局部因子均二次时，真实导子必须使 p^{2−o(1)} 条标号特征线的模二检验失效。消去了 p≡3 模四的限制。二阶元有固定射影直线时改用完整单位和的像格，截断系数环保留全部径向幂零信息。

- [**R2119-separating-two-angular-sets-of-unequal-orders-through-the-entire-radial-ramification**](results/R2119-separating-two-angular-sets-of-unequal-orders-through-the-entire-radial-ramification.md) 已证明。对 p−1 上二或三的任意幂，证明全径向的角阶分离定理。只要合并后有线性多个有界度的非零图项，及每个低指数角的好系统数为对数级，便迫使失效维数和达到 p² exp(−C L₂ L₃)。允许左右角阶不同，不要求特征形的伽罗瓦作用经角群分解。

## 当前缺口和工作文件

仍有二处分裂、判别式超过幂次范围及奇异素数任意大的缺口。纯三次检验暂未包括判别式三的额外单位。

给模二的双有限和建立大阶下界，在密度一的 p≡3 模四层上消去小阶同余例外，并让判别式随层增长。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
