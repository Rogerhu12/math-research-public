# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：ab889e787c10ee548fbbc44218c2c9c78e4410d2。

## 近期已证明

- [**R2119-the-irreducible-singular-support-alternative-over-every-fixed-nonsplit-dyadic-cartan-field**](results/R2119-the-irreducible-singular-support-alternative-over-every-fixed-nonsplit-dyadic-cartan-field.md) 已证明。任意固定二处不分裂的虚二次 Cartan 域、p≡2 模三，在二挠符号或同域二挠三次角匹配且二与 p 外局部阶均整除三时，去 6p 导子必须击中 p^{2−o(1)} 条有不可约剩余表示的复特征线。故或含相对密度 ≤exp(−p^ε) 的因子，或有 ≥p^{1−2ε} 个不同奇异素因子。允许非平凡类群和三处野导子。

- [**R2119-protecting-the-leading-graph-from-every-lower-hecke-degree-at-three**](results/R2119-protecting-the-leading-graph-from-every-lower-hecke-degree-at-three.md) 已证明。任意固定的二处不分裂虚二次域 K≠Q(√−3) 中，三处的两边导子多项式可直接放入全类群分离引理。选三进范数赋值恰为最高次数的图，所有低次项均因三处局部整性而不能重合。覆盖三处分裂、惰性和分歧，并容许水平理想造成的额外平移。

- [**R2119-three-fixed-hecke-indices-separate-the-whole-ideal-class-sum**](results/R2119-three-fixed-hecke-indices-separate-the-whole-ideal-class-sum.md) 已证明。对任意固定的虚二次域 K≠Q(√−3)、二处不分裂，在 Hurwitz 序预选三个奇 Hecke 指数。角核大小 O_K(log²p) 时，至少一项经全类群加权后在模三中仍有线性多个不相消的矩阵位置。若三个都失败，则三个有互不相交分裂支撑的独立元素模 p 落入同一个小群，短乘法关系与高度矛盾。含二分歧、二理想类与高斯单位修正。

- [**R2119-the-actual-dyadic-correction-and-a-valuation-test-for-singular-support**](results/R2119-the-actual-dyadic-correction-and-a-valuation-test-for-singular-support.md) 已证明。实际 K=Q(√−3) 时，二挠符号乘忠实旋转的二进二次部分恰在 v₂(J)=4,6 为 χ₋₄ 的限制，其他行均平凡。真极点全偶深时，只要二、三进赋值满足列出的任一行，去 6p 的非三倍赋值素数就必须包含相对密度 ≤exp(−p^ε) 的奇异因子，或至少 p^{1−2ε} 个不同奇异素数。无需预设符号域或局部方向。

- [**R2119-the-binary-sign-at-ring-exponent-two-with-the-ternary-division-marking**](results/R2119-the-binary-sign-at-ring-exponent-two-with-the-ternary-division-marking.md) 已证明。K=Q(√−3) 的符号分划乘积在三处未歧、二处为 χ₋₄ 的限制乘任意温三次时，也得到每个惰性层的不可约奇异重数和素数二择一。用二处基导子二的最后幺幂字符实现符号，恒等配对中两个非正规化子双陪集的系数为四，无需范数七算子。

- [**R2119-the-actual-three-adic-rank-of-the-rotation-and-partition-inertias**](results/R2119-the-actual-three-adic-rank-of-the-rotation-and-partition-inertias.md) 已证明。K=Q(√−3) 时完全确定三处旋转与分划两个惯性特征的秩。二者非零且成比例恰在 v₃(J)=4 且 J/81≡−1 模三，或 v₃(J)≥6 被三整除且单位部分 ≡±7 模九。还给出各自消失及独立的全部行，从而在许多真实赋值条件下直接选出必须有奇异素因子的正接触方向。

- [**R2119-the-two-opposite-ternary-contact-supports-under-the-actual-binary-sign**](results/R2119-the-two-opposite-ternary-contact-supports-under-the-actual-binary-sign.md) 已证明。K=Q(√−3)、真极点全为偶深、二进符号与旋转的二次惯性相消时，按二、三处实际三次方向判定哪些非三倍正接触子集必须含高度奇异因子或 ≥p^{1−2ε} 个不同奇异因子。二处三次且三处同向、极点深度全被六整除时，两个互不相交的子集各自满足此结论。允许二挠符号域不同。

- [**R2119-the-split-binary-sign-in-the-norm-seven-pairing-and-an-all-level-dichotomy**](results/R2119-the-split-binary-sign-in-the-norm-seven-pairing-and-an-all-level-dichotomy.md) 已证明。K=Q(√−3) 时，二挠符号、三挠分划角和大旋转的乘积在二、三均未歧，也可用判别式三的范数七配对。去 6p 若均为三次局部因子，则每个充分大惰性层均须击中 p^{2−o(1)} 个不可约剩余系统对应的线，故或有极低相对密度因子，或有 ≥p^{1−2ε} 个不同奇异素因子。二挠符号域任意。

## 当前缺口和工作文件

阈值仍依赖 K；三处以外有二次惯性、二处分裂、p≡1 模三以及单个极端奇异素数仍可能发生。给出统一界还要排除同一曲线上的两类支撑。

对照实际符号域、接触和极点深度，把全类群定理用于原始素数集，研究这些素数上的局部相容性。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
