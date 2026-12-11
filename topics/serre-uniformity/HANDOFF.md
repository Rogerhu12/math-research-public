# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：e0041696c15394ffa5cc065dbcc236ad15b0a88b。

## 近期已证明

- [**R2119-all-admissible-receivers-in-the-single-factor-estimates**](results/R2119-all-admissible-receivers-in-the-single-factor-estimates.md) 已证明。单接收因子的不可除 Sha 维数两界扩至全部可用接收素数，其在有理素数中自然密度为 (p−3)/p。按残余 Frobenius 阶与首次非零主同余层分层，去掉在 K₁ 分裂以及首位非零的限制。

- [**R2119-the-fixed-small-prime-class-test-in-degree-at-most-forty-eight**](results/R2119-the-fixed-small-prime-class-test-in-degree-at-most-forty-eight.md) 已证明。对有限多个 j 以外，射影五挠满或七、十一挠同时满。由三个小素数的混合模曲线属表和 Faltings，固定辅助素数的非极点分裂类域测试降至次数 ≤48，可从固定挠域与固定二次域中取基域。

- [**R2119-an-error-of-order-one-over-the-exceptional-prime-for-a-single-receiving-factor**](results/R2119-an-error-of-order-one-over-the-exceptional-prime-for-a-single-receiving-factor.md) 已证明。单一接收素数的一致计数结论和任意预定子列的密度一上极限下界均加强到 k/|N|−866/(p+1)。证明将提升配对泛函限制到测试行，再在全部加权次数上计数，损失从 O(p^{−1/3}) 降到 O(1/p)。

- [**R2119-an-odd-sign-coset-of-nonzero-dyadic-traces-and-a-solvable-class-field-base-of-degree-at-most-twenty-four**](results/R2119-an-odd-sign-coset-of-nonzero-dyadic-traces-and-a-solvable-class-field-base-of-degree-at-most-twenty-four.md) 已证明。在旋转符号与二进像的联合群中取一个负号陪集，使每个元素的迹有同一有限二进阶。原三纤维全分裂二次类域的基域次数降到 24，正规闭包可解且对数判别式 o(H)。二挠像有换位时小素数全分裂界提高至 p²，满 S₃ 且旋转域包含在二分点域时次数至多 12。

- [**R2119-near-half-the-degree-for-a-single-receiving-factor-uniformly-in-the-prime-count-and-the-tower-height**](results/R2119-near-half-the-degree-for-a-single-receiving-factor-uniformly-in-the-prime-count-and-the-tower-height.md) 已证明。在原射影塔上把成对接收改成单个接收，不可除 Sha 的维数下界系数趋于 1/2。接收素数计数上界和塔高分别充分大时，低于指定系数减任意固定正数的比例一致趋零。每条预定无限子列上，密度一的固定接收素数满足同一下界的上极限版本。

- [**R2119-a-single-matrix-of-fractions-for-the-varying-second-lift-differences-on-the-original-fields**](results/R2119-a-single-matrix-of-fractions-for-the-varying-second-lift-differences-on-the-original-fields.md) 已证明。用首层分点域上的相容 Shapiro 上闭链及局部有理修正，将双端分裂域上的二次提升差表示成同一个分式环矩阵的近似截断，误差阶至少 s−w。接收素数变化的极限分布在指定斜矩阵平移下不变。

- [**R2119-simultaneously-exact-preselection-degree-and-polynomial-root-discriminant-for-one-row-or-a-supersingular-target**](results/R2119-simultaneously-exact-preselection-degree-and-polynomial-root-discriminant-for-one-row-or-a-supersingular-target.md) 已证明。以有理横坐标点的符号和直线截出的三点轨道替代先加可解域，仿射作用零点稳定子给出嵌套且正规闭包根判别式可控的预置域。单行和超奇异全向量直接达到精确相对次数，普通全向量只余至多 16 次多二次域。

- [**R2119-an-explicit-polynomial-of-degree-one-more-than-each-shallow-inert-auxiliary-prime-forcing-many-large-odd-valuations**](results/R2119-an-explicit-polynomial-of-degree-one-more-than-each-shallow-inert-auxiliary-prime-forcing-many-large-odd-valuations.md) 已证明。整 B2 的浅惰性辅助素数 ℓ 上，用每条直线的横坐标乘积构造 ℓ+1 次整系数多项式。无需假设满像，每段长度取整 p²/16 的参数区间强制 Ω(p²/ℓ) 个大素因子取奇数阶，且原 J 在各处阶数为三倍。

## 当前缺口和工作文件

计数界对塔高与素数上界分别充分大成立，固定素数沿预定子列仍是上极限。

继续处理固定素数的下极限及低秩障碍与实际点的关系。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
