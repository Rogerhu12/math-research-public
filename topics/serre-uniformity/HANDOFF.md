# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：dd9a43f2966c709f37660663d643cf027e441dcc。

## 近期已证明

- [**R2119-simultaneously-exact-preselection-degree-and-polynomial-root-discriminant-for-one-row-or-a-supersingular-target**](results/R2119-simultaneously-exact-preselection-degree-and-polynomial-root-discriminant-for-one-row-or-a-supersingular-target.md) 已证明。以有理横坐标点的符号和直线截出的三点轨道替代先加可解域，仿射作用零点稳定子给出嵌套且正规闭包根判别式可控的预置域。单行和超奇异全向量直接达到精确相对次数，普通全向量只余至多 16 次多二次域。

- [**R2119-an-explicit-polynomial-of-degree-one-more-than-each-shallow-inert-auxiliary-prime-forcing-many-large-odd-valuations**](results/R2119-an-explicit-polynomial-of-degree-one-more-than-each-shallow-inert-auxiliary-prime-forcing-many-large-odd-valuations.md) 已证明。整 B2 的浅惰性辅助素数 ℓ 上，用每条直线的横坐标乘积构造 ℓ+1 次整系数多项式。无需假设满像，每段长度取整 p²/16 的参数区间强制 Ω(p²/ℓ) 个大素因子取奇数阶，且原 J 在各处阶数为三倍。

- [**R2119-exact-inertia-in-the-real-cyclotomic-class-extension-at-every-inert-auxiliary-prime**](results/R2119-exact-inertia-in-the-real-cyclotomic-class-extension-at-every-inert-auxiliary-prime.md) 已证明。整 B2 中所有满像的惰性辅助素数可同时取正负点对域，实圆分合成的最大普通非分歧部分逐项次数 (ℓ−1)/d；浅层 d=gcd(4,ℓ−1)，其他 d=1。一次指定惰性的扩张即可同时删除所有小素位和全部三次缺陷。

- [**R2119-all-three-rational-fibers-and-all-small-primes-split-in-a-nontrivial-class-field-of-bounded-base-degree**](results/R2119-all-three-rational-fibers-and-all-small-primes-split-in-a-nontrivial-class-field-of-bounded-base-degree.md) 已证明。全部充分大实际异常对均有次数至多 96、对数判别式 o(H) 的域，其与旋转域的合成是非平凡普通二次类域，所有 q<p²/4、全部真极点和两个椭圆纤维全部素位全分裂。还可处理任意指定有限素集，每个素数新增对数根判别式代价至多常数。

- [**R2119-a-quadratic-class-extension-with-every-small-nonpole-split-for-arbitrary-rotation-field**](results/R2119-a-quadratic-class-extension-with-every-small-nonpole-split-for-arbitrary-rotation-field.md) 已证明。任意旋转域、整与非整原点均可用 19 或 23 挠直线域作有界次扩张，得到次数至多 96 的基域，其与实际旋转域的合成给出非平凡普通二次类域，全部 q<p²/4 的非极点上方素理想全分裂。

- [**R2119-nested-preselection-at-an-anomalous-ordinary-target-with-bounded-loss-in-depth**](results/R2119-nested-preselection-at-an-anomalous-ordinary-target-with-bounded-loss-in-depth.md) 已证明。普通异常剩余也可预选嵌套域，正规闭包对数根判别式仍为 O(n log p)。单行在 K₀ 无 p 挠时不增层，有 p 挠时加一层。全向量只须在下一扭点层取相对 p³ 次子域。

- [**R2119-nondivisible-classes-over-the-original-projective-fields-for-all-sufficiently-large-exceptional-pairs**](results/R2119-nondivisible-classes-over-the-original-projective-fields-for-all-sufficiently-large-exceptional-pairs.md) 已证明。修正原射影域未扭接收配对的定义域。两端均要求在两个接收素数处分裂，消去局部嵌入和核转移的标量歧义。在共同分裂域内作交换子变化，逐层归一化损失的几何和任意小，原不可除 Sha 下界不变。

- [**R2119-nested-preselection-at-bounded-degree-overhead-and-root-discriminant-polynomial-in-the-torsion-level**](results/R2119-nested-preselection-at-bounded-degree-overhead-and-root-discriminant-polynomial-in-the-torsion-level.md) 已证明。显式选取有界次可解域上的局部基，预置域嵌套，正规闭包的对数根判别式 O(n log p)，次数仅损失绝对常数；普通目标两列投影对每个共轭形式直线同时可逆。单行和全向量均保留对应原标记商。

## 当前缺口和工作文件

普通情形还要兼顾目标各共轭下的形式直线及输入点的符号。高层类群商单独未给出异常排除。

继续利用原曲线的全局 Cartan 符号，在有界次数域中检验这些必要条件。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
