# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：1d1ea7ec1a197843f10d4a855f21c06a543b9faf。

## 近期已证明

- [**R2119-a-quadratic-class-extension-with-every-small-nonpole-split-for-arbitrary-rotation-field**](results/R2119-a-quadratic-class-extension-with-every-small-nonpole-split-for-arbitrary-rotation-field.md) 已证明。任意旋转域、整与非整原点均可用 19 或 23 挠直线域作有界次扩张，得到次数至多 96 的基域，其与实际旋转域的合成给出非平凡普通二次类域，全部 q<p²/4 的非极点上方素理想全分裂。

- [**R2119-nested-preselection-at-an-anomalous-ordinary-target-with-bounded-loss-in-depth**](results/R2119-nested-preselection-at-an-anomalous-ordinary-target-with-bounded-loss-in-depth.md) 已证明。普通异常剩余也可预选嵌套域，正规闭包对数根判别式仍为 O(n log p)。单行在 K₀ 无 p 挠时不增层，有 p 挠时加一层。全向量只须在下一扭点层取相对 p³ 次子域。

- [**R2119-nondivisible-classes-over-the-original-projective-fields-for-all-sufficiently-large-exceptional-pairs**](results/R2119-nondivisible-classes-over-the-original-projective-fields-for-all-sufficiently-large-exceptional-pairs.md) 已证明。修正原射影域未扭接收配对的定义域。两端均要求在两个接收素数处分裂，消去局部嵌入和核转移的标量歧义。在共同分裂域内作交换子变化，逐层归一化损失的几何和任意小，原不可除 Sha 下界不变。

- [**R2119-nested-preselection-at-bounded-degree-overhead-and-root-discriminant-polynomial-in-the-torsion-level**](results/R2119-nested-preselection-at-bounded-degree-overhead-and-root-discriminant-polynomial-in-the-torsion-level.md) 已证明。显式选取有界次可解域上的局部基，预置域嵌套，正规闭包的对数根判别式 O(n log p)，次数仅损失绝对常数；普通目标两列投影对每个共轭形式直线同时可逆。单行和全向量均保留对应原标记商。

- [**R2119-the-sharp-weighted-split-kernel-gain-with-a-total-degree-budget**](results/R2119-the-sharp-weighted-split-kernel-gain-with-a-total-degree-budget.md) 已证明。在同源次数总和至多 p 的加权平方自由算子中，增益对数的精确主项常数为 √(2 log 2)。因此全高度外惯性质量及归一化对数导子节省因子 exp(−c√(log p/log log p)) 可取任一 c<√(2 log 2)。条件集中素数经第二次选取全部覆盖。

- [**R2119-nondivisible-classes-over-the-original-projective-fields-for-all-sufficiently-large-exceptional-pairs**](results/R2119-nondivisible-classes-over-the-original-projective-fields-for-all-sufficiently-large-exceptional-pairs.md) 已证明。全部充分大异常对的原射影分点域上，无需辅助分点域，任一指定接收素数与同条件下密度一的另一素数组成固定对，其不可除 Sha[p] 维数之和至少是域次数乘 1/2−4/(p+1)，误差二次。每个固定对的无限制提升差具有整数主项。

- [**R2119-polynomial-root-discriminant-with-the-exact-local-degree-and-a-single-torsion-row**](results/R2119-polynomial-root-discriminant-with-the-exact-local-degree-and-a-single-torsion-row.md) 已证明。逐个深度保持预置次数精确最小，同时 log 根判别式至多为预置次数对数的四十倍。原类群基域及其整个非分歧扩张仅需 log rad 导子加 O_r(u+n log p)。首层有 O_r(p⁷) 次基域及删去 p 和真极点后 Ω_r(p) 秩。

- [**R2119-a-single-invariant-row-saves-two-powers-per-depth-and-is-optimal-among-mixed-intermediate-fields**](results/R2119-a-single-invariant-row-saves-two-powers-per-depth-and-is-optimal-among-mixed-intermediate-fields.md) 已证明。目标扭点改取一条原始不变行，深度 n 仅需 (p²−1)p^{2n−2} 次，保留每个原标记方向的一条循环因子。任意混合中间域中，经范数拉回仍满且来自该标记商时，最大因子数具有匹配的三次根上界。

## 当前缺口和工作文件

非整原点的负号极点只知 q≡−1 mod p。要同时删除这些位置并限制基域判别式。

低次数本身仍容许大类数，需要对原域的指定分裂条件作统一排除。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
