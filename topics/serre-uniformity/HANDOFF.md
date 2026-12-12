# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：346cc95e06beb162cf0dcb58fe3abf0e75f550f3。

## 近期已证明

- [**R2119-the-actual-dyadic-correction-and-a-valuation-test-for-singular-support**](results/R2119-the-actual-dyadic-correction-and-a-valuation-test-for-singular-support.md) 已证明。实际 K=Q(√−3) 时，二挠符号乘忠实旋转的二进二次部分恰在 v₂(J)=4,6 为 χ₋₄ 的限制，其他行均平凡。真极点全偶深时，只要二、三进赋值满足列出的任一行，去 6p 的非三倍赋值素数就必须包含相对密度 ≤exp(−p^ε) 的奇异因子，或至少 p^{1−2ε} 个不同奇异素数。无需预设符号域或局部方向。

- [**R2119-the-binary-sign-at-ring-exponent-two-with-the-ternary-division-marking**](results/R2119-the-binary-sign-at-ring-exponent-two-with-the-ternary-division-marking.md) 已证明。K=Q(√−3) 的符号分划乘积在三处未歧、二处为 χ₋₄ 的限制乘任意温三次时，也得到每个惰性层的不可约奇异重数和素数二择一。用二处基导子二的最后幺幂字符实现符号，恒等配对中两个非正规化子双陪集的系数为四，无需范数七算子。

- [**R2119-the-actual-three-adic-rank-of-the-rotation-and-partition-inertias**](results/R2119-the-actual-three-adic-rank-of-the-rotation-and-partition-inertias.md) 已证明。K=Q(√−3) 时完全确定三处旋转与分划两个惯性特征的秩。二者非零且成比例恰在 v₃(J)=4 且 J/81≡−1 模三，或 v₃(J)≥6 被三整除且单位部分 ≡±7 模九。还给出各自消失及独立的全部行，从而在许多真实赋值条件下直接选出必须有奇异素因子的正接触方向。

- [**R2119-the-two-opposite-ternary-contact-supports-under-the-actual-binary-sign**](results/R2119-the-two-opposite-ternary-contact-supports-under-the-actual-binary-sign.md) 已证明。K=Q(√−3)、真极点全为偶深、二进符号与旋转的二次惯性相消时，按二、三处实际三次方向判定哪些非三倍正接触子集必须含高度奇异因子或 ≥p^{1−2ε} 个不同奇异因子。二处三次且三处同向、极点深度全被六整除时，两个互不相交的子集各自满足此结论。允许二挠符号域不同。

- [**R2119-the-split-binary-sign-in-the-norm-seven-pairing-and-an-all-level-dichotomy**](results/R2119-the-split-binary-sign-in-the-norm-seven-pairing-and-an-all-level-dichotomy.md) 已证明。K=Q(√−3) 时，二挠符号、三挠分划角和大旋转的乘积在二、三均未歧，也可用判别式三的范数七配对。去 6p 若均为三次局部因子，则每个充分大惰性层均须击中 p^{2−o(1)} 个不可约剩余系统对应的线，故或有极低相对密度因子，或有 ≥p^{1−2ε} 个不同奇异素因子。二挠符号域任意。

- [**R2119-removing-the-entire-dyadic-reducible-exception-by-a-radial-difference**](results/R2119-removing-the-entire-dyadic-reducible-exception-by-a-radial-difference.md) 已证明。二处分歧四型在每个充分大惰性 p 上均必须击中 p² exp(−C log₂p log₃p) 个不可约剩余系统对应的复线。故要么有一个在任意可解域条件下相对密度 ≤exp(−p^ε) 的奇异因子，要么有 ≥p^{1−2ε} 个不同奇异因子。用径向差分消去全部可能可约的标号，孤立图项的范数比只能成正负一比例，故秩下界保留。

- [**R2119-a-nearly-linear-number-of-distinct-singular-primes-or-one-exponential-tail-prime**](results/R2119-a-nearly-linear-number-of-distinct-singular-primes-or-one-exponential-tail-prime.md) 已证明。在每个充分大的惰性层，K=Q(√−3) 的两种实际配对若去 6p 全为三次局部因子，则导子或含小阶剩余类 q^{2a}=1（模 p，a≤exp((log₂p)²)），或含一个相对密度 ≤exp(−p^ε) 的奇异素数，或至少有 p^{1−2ε} 个不同的奇异素因子。相对密度对任意可解域条件成立。二处分歧型在除 X^{o(1)} 个层外可删首项。

- [**R2119-unconditional-in-the-inert-level-nearly-quadratic-singular-multiplicity**](results/R2119-unconditional-in-the-inert-level-nearly-quadratic-singular-multiplicity.md) 已证明。去掉三幂大小和 p+1 分解的全部限制。在 K=Q(√−3) 的两种实际配对且去 6p 全为三次局部因子的条件下，每个充分大惰性 p 的实际导子必须击中至少 p² exp(−C log₂p log₃p) 个带标号的复系统，仅计主系列指数 ≤exp((log₂p)²)。这里 log_j 是迭代对数。没有预设可逆性或奇异素数数目。

## 当前缺口和工作文件

剩余赋值行可能同时需要二进分歧符号和三进野标记，现有两个四元数模型不能直接同时实现。还须排除奇深极点以及两类奇异支撑。

研究无二标记的三进分划行和它的二进移位，在不同二进导子上比较同一上层配对，继续削减未覆盖的真实分支。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
