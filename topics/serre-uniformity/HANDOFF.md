# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：07bd5f756989784950861b3e1d9b6cc97a0491c3。

## 近期已证明

- [**R2119-an-odd-sign-coset-of-nonzero-dyadic-traces-and-a-solvable-class-field-base-of-degree-at-most-twenty-four**](results/R2119-an-odd-sign-coset-of-nonzero-dyadic-traces-and-a-solvable-class-field-base-of-degree-at-most-twenty-four.md) 已证明。在旋转符号与二进像的联合群中取一个负号陪集，使每个元素的迹有同一有限二进阶。原三纤维全分裂二次类域的基域次数降到 24，正规闭包可解且对数判别式 o(H)。二挠像有换位时小素数全分裂界提高至 p²，满 S₃ 且旋转域包含在二分点域时次数至多 12。

- [**R2119-near-half-the-degree-for-a-single-receiving-factor-uniformly-in-the-prime-count-and-the-tower-height**](results/R2119-near-half-the-degree-for-a-single-receiving-factor-uniformly-in-the-prime-count-and-the-tower-height.md) 已证明。在原射影塔上把成对接收改成单个接收，不可除 Sha 的维数下界系数趋于 1/2。接收素数计数上界和塔高分别充分大时，低于指定系数减任意固定正数的比例一致趋零。每条预定无限子列上，密度一的固定接收素数满足同一下界的上极限版本。

- [**R2119-a-single-matrix-of-fractions-for-the-varying-second-lift-differences-on-the-original-fields**](results/R2119-a-single-matrix-of-fractions-for-the-varying-second-lift-differences-on-the-original-fields.md) 已证明。用首层分点域上的相容 Shapiro 上闭链及局部有理修正，将双端分裂域上的二次提升差表示成同一个分式环矩阵的近似截断，误差阶至少 s−w。接收素数变化的极限分布在指定斜矩阵平移下不变。

- [**R2119-simultaneously-exact-preselection-degree-and-polynomial-root-discriminant-for-one-row-or-a-supersingular-target**](results/R2119-simultaneously-exact-preselection-degree-and-polynomial-root-discriminant-for-one-row-or-a-supersingular-target.md) 已证明。以有理横坐标点的符号和直线截出的三点轨道替代先加可解域，仿射作用零点稳定子给出嵌套且正规闭包根判别式可控的预置域。单行和超奇异全向量直接达到精确相对次数，普通全向量只余至多 16 次多二次域。

- [**R2119-an-explicit-polynomial-of-degree-one-more-than-each-shallow-inert-auxiliary-prime-forcing-many-large-odd-valuations**](results/R2119-an-explicit-polynomial-of-degree-one-more-than-each-shallow-inert-auxiliary-prime-forcing-many-large-odd-valuations.md) 已证明。整 B2 的浅惰性辅助素数 ℓ 上，用每条直线的横坐标乘积构造 ℓ+1 次整系数多项式。无需假设满像，每段长度取整 p²/16 的参数区间强制 Ω(p²/ℓ) 个大素因子取奇数阶，且原 J 在各处阶数为三倍。

- [**R2119-exact-inertia-in-the-real-cyclotomic-class-extension-at-every-inert-auxiliary-prime**](results/R2119-exact-inertia-in-the-real-cyclotomic-class-extension-at-every-inert-auxiliary-prime.md) 已证明。整 B2 中所有满像的惰性辅助素数可同时取正负点对域，实圆分合成的最大普通非分歧部分逐项次数 (ℓ−1)/d；浅层 d=gcd(4,ℓ−1)，其他 d=1。一次指定惰性的扩张即可同时删除所有小素位和全部三次缺陷。

- [**R2119-all-three-rational-fibers-and-all-small-primes-split-in-a-nontrivial-class-field-of-bounded-base-degree**](results/R2119-all-three-rational-fibers-and-all-small-primes-split-in-a-nontrivial-class-field-of-bounded-base-degree.md) 已证明。全部充分大实际异常对均有次数至多 96、对数判别式 o(H) 的域，其与旋转域的合成是非平凡普通二次类域，所有 q<p²/4、全部真极点和两个椭圆纤维全部素位全分裂。还可处理任意指定有限素集，每个素数新增对数根判别式代价至多常数。

- [**R2119-a-quadratic-class-extension-with-every-small-nonpole-split-for-arbitrary-rotation-field**](results/R2119-a-quadratic-class-extension-with-every-small-nonpole-split-for-arbitrary-rotation-field.md) 已证明。任意旋转域、整与非整原点均可用 19 或 23 挠直线域作有界次扩张，得到次数至多 96 的基域，其与实际旋转域的合成给出非平凡普通二次类域，全部 q<p²/4 的非极点上方素理想全分裂。

## 当前缺口和工作文件

群环模二的三维理想以及三阶共轭分解无需有限层二进像分类。次数和分裂尚未排除相应类群。

继续检查能否在完全固定的低次模型中读出同一旋转字符。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
