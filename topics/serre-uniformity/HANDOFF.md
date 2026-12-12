# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：dab71285e2218cc7b1852eecc3a27a0b10656de6。

## 近期已证明

- [**R2119-the-two-opposite-ternary-contact-supports-under-the-actual-binary-sign**](results/R2119-the-two-opposite-ternary-contact-supports-under-the-actual-binary-sign.md) 已证明。K=Q(√−3)、真极点全为偶深、二进符号与旋转的二次惯性相消时，按二、三处实际三次方向判定哪些非三倍正接触子集必须含高度奇异因子或 ≥p^{1−2ε} 个不同奇异因子。二处三次且三处同向、极点深度全被六整除时，两个互不相交的子集各自满足此结论。允许二挠符号域不同。

- [**R2119-the-split-binary-sign-in-the-norm-seven-pairing-and-an-all-level-dichotomy**](results/R2119-the-split-binary-sign-in-the-norm-seven-pairing-and-an-all-level-dichotomy.md) 已证明。K=Q(√−3) 时，二挠符号、三挠分划角和大旋转的乘积在二、三均未歧，也可用判别式三的范数七配对。去 6p 若均为三次局部因子，则每个充分大惰性层均须击中 p^{2−o(1)} 个不可约剩余系统对应的线，故或有极低相对密度因子，或有 ≥p^{1−2ε} 个不同奇异素因子。二挠符号域任意。

- [**R2119-removing-the-entire-dyadic-reducible-exception-by-a-radial-difference**](results/R2119-removing-the-entire-dyadic-reducible-exception-by-a-radial-difference.md) 已证明。二处分歧四型在每个充分大惰性 p 上均必须击中 p² exp(−C log₂p log₃p) 个不可约剩余系统对应的复线。故要么有一个在任意可解域条件下相对密度 ≤exp(−p^ε) 的奇异因子，要么有 ≥p^{1−2ε} 个不同奇异因子。用径向差分消去全部可能可约的标号，孤立图项的范数比只能成正负一比例，故秩下界保留。

- [**R2119-a-nearly-linear-number-of-distinct-singular-primes-or-one-exponential-tail-prime**](results/R2119-a-nearly-linear-number-of-distinct-singular-primes-or-one-exponential-tail-prime.md) 已证明。在每个充分大的惰性层，K=Q(√−3) 的两种实际配对若去 6p 全为三次局部因子，则导子或含小阶剩余类 q^{2a}=1（模 p，a≤exp((log₂p)²)），或含一个相对密度 ≤exp(−p^ε) 的奇异素数，或至少有 p^{1−2ε} 个不同的奇异素因子。相对密度对任意可解域条件成立。二处分歧型在除 X^{o(1)} 个层外可删首项。

- [**R2119-unconditional-in-the-inert-level-nearly-quadratic-singular-multiplicity**](results/R2119-unconditional-in-the-inert-level-nearly-quadratic-singular-multiplicity.md) 已证明。去掉三幂大小和 p+1 分解的全部限制。在 K=Q(√−3) 的两种实际配对且去 6p 全为三次局部因子的条件下，每个充分大惰性 p 的实际导子必须击中至少 p² exp(−C log₂p log₃p) 个带标号的复系统，仅计主系列指数 ≤exp((log₂p)²)。这里 log_j 是迭代对数。没有预设可逆性或奇异素数数目。

- [**R2119-a-high-three-part-obstruction-in-each-individual-principal-series**](results/R2119-a-high-three-part-obstruction-in-each-individual-principal-series.md) 已证明。三幂部分 P=3^{v₃(p+1)} 超过 C·4^{ω(d)}log⁷p 时，每一个指数 ≤p^{1/3} 的主系列单独就必须有 ≫p/(4^{ω(d)}log⁴p) 个系统被导子击中。包括 d=1,2。取两组三进余类后各自在特征零反演，正规化子项因每个纤维除三后仍被三整除而消失。

- [**R2119-retaining-three-power-angular-fibres-at-the-entire-actual-conductor**](results/R2119-retaining-three-power-angular-fibres-at-the-entire-actual-conductor.md) 已证明。对两种实际配对，固定角指数模 B=3^b 的一个单位余类，把该余类的全部三幂共轭列先反演为 H 个整示性列。保留 dH 个角坐标，N/(dH)≤108B，不再因高三幂而坍缩。完整导子上的分解水平项变为两个加权平移。坏剩余分量的总秩损失仍只计一次，允许两边余类不同。

- [**R2119-nearly-quadratic-compulsory-singular-multiplicity-at-every-small-three-part-level**](results/R2119-nearly-quadratic-compulsory-singular-multiplicity-at-every-small-three-part-level.md) 已证明。对两种实际配对，若剩余角指数 g≤exp(c log₃p·log₄p) 且去 6p 局部全为三次，则每个充分大惰性 p 上必须有 p^{2−o(1)} 个带主系列标号的复系统在同一模三约化中被实际素因子击中。只需指数 ≤exp(C log₂p·log₃p) 的主系列。这里 log_j 表示迭代对数。此结论对导子素因子没有预设 Frobenius 限制。

## 当前缺口和工作文件

三处分歧方向不匹配时还可能只能检出正接触总支撑。须处理三进方向、相反的二进二次惯性和奇深极点。

利用三进二挠 Cardano 类和三挠 Kummer 类确定上述方向相合的精确赋值条件，寻找需两边同时有大支撑的实际分支。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
