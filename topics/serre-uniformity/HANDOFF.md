# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：be45b3480fe2cac5b7e58ebd8117df0709560463。

## 近期已证明

- [**R2119-octic-residues-and-ideal-classes-of-the-actual-ramified-primes**](results/R2119-octic-residues-and-ideal-classes-of-the-actual-ramified-primes.md) 已证明。p≡1 mod8 时，四次射线符号等于模 p 八次特征乘 Q(√−p) 导子二环类群上的任一八次特征。以 h 为剩余指数、i 为理想类指数，所有实际反射分歧素数都须满足 (2/h)(2/i)=同一常号乘 η(r)^{(p−1)/8}。整点中 1 mod4 分歧素数若为模 p 四次幂，必有 h≡i mod8。特别 n≥8 时二类投影平凡强制八次幂。

- [**R2119-the-ramified-cm-trace-calibrates-every-reflection-sign**](results/R2119-the-ramified-cm-trace-calibrates-every-reflection-sign.md) 已证明。反射素数 r 的判别式 −r 最大阶 CM 迹在其自身分歧素数 r 的形式约化模二恰等于 1728 上由 Frobenius 给定的标记。由此每两个射线符号之比等于同一对 CM 迹在 p 和无穷处的两个标记差之积。纳入 r=3 后可由任一反射素数与原点的两位直接定标。

- [**R2119-the-integral-sign-field-and-all-prime-divisors-at-the-gaussian-fibre**](results/R2119-the-integral-sign-field-and-all-prime-divisors-at-the-gaussian-fibre.md) 已证明。p≡1 mod8 的实际整 j 满足 K=Q(√−|j−1728|)，判别式为奇数，二进赋值只可能为 0、4、至少 12。所有反射分歧素数 r≥5 共享同一四次射线符号。每个 1 mod4 的素因子 r∣j−1728，包括偶重因子，均为 A²+4p²B²。按实际域分裂型把两种符号检验延伸到偶重因子。

- [**R2119-the-quartic-ray-character-of-the-actual-1728-obstruction**](results/R2119-the-quartic-ray-character-of-the-actual-1728-obstruction.md) 已证明。对任意 p≡1 mod8，1728 上两个独立标记特征的反射符号可由 Q(√−p) 上任一指定局部阶的四次射线类特征算出，仅差一个共同常号。导子在 p 上指数一，在二上按 −4 是否八次幂恰为零或二。分裂素数上也得到无标记的显式禁号对。

- [**R2119-all-actual-nonquadratic-weights-and-every-logarithm-in-the-cubic-range**](results/R2119-all-actual-nonquadratic-weights-and-every-logarithm-in-the-cubic-range.md) 已证明。任一检出的非二次实际旋转投影，在所有联合嵌入、所有有限处均给出逐盘非恒定且每个尖点为简单零的配对方程。复乘局部型恰删去两个四阶权，其他阶用点空间上两个中心化子嵌入的互换证明标量对数单射。因此全部 p 在 h_K=o(p³) 时均有这种方程。

- [**R2119-rank-one-even-when-the-actual-rotation-field-contains-the-cm-field**](results/R2119-rank-one-even-when-the-actual-rotation-field-contains-the-cm-field.md) 已证明。对实际旋转特征 θ⁴≠1，即使新形式的复乘域包含在特征域内，非零 Heegner 投影也强制两个方向各恰为秩一。通过 σ² 分离两种权，σ 互换复乘直线，单个 Kolyvagin 素数的互反关系足以排除第二个独立点。因而不再损失最小非剩余因子，全部 p 的类数范围统一为 o(p³)。

- [**R2119-one-scalar-logarithm-detects-all-relations-even-with-inner-twists**](results/R2119-one-scalar-logarithm-detects-all-relations-even-with-inner-twists.md) 已证明。非 CM 模因子任一 Hecke 嵌入下的单个标量对数，在点模挠并沿该嵌入扩至代数数以后仍单射。满标记配对方程因此覆盖四阶及一切非二次特征，允许全部内扭，并在每个检出的联合嵌入和每个有限处同时有简单尖点。

- [**R2119-an-extra-weight-half-prime-in-the-actual-imaginary-character**](results/R2119-an-extra-weight-half-prime-in-the-actual-imaginary-character.md) 已证明。对 p≡9 mod16 的全部素级二进 Eisenstein 形式及其 p 扭，实际虚符号中允许一个二类投影阶恰为二的奇素数或判别式八，再添任意多权小于 e 的素数（e=1 另有互反条件）。所有这类虚扭的中心值均非零，实际符号域上不增秩。相应的实扭也得到精确秩。

## 当前缺口和工作文件

此同余直接限制真实分歧素数，仍允许两种高权类。须把同时符合的类与实际秩、原点方向以及所有其他相遇条件联立。

用分歧理想的二类权与八次条件比较实际域上模二新形式的秩和非整极点符号，删除与实际数据不相容的混合迹条件。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
