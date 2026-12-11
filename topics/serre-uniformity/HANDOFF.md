# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：1f9379e58b42ee6c7e5269546ad287902bb82758。

## 近期已证明

- [**R2119-no-division-loss-at-any-sufficiently-high-auxiliary-level-on-the-same-fixed-elliptic-target**](results/R2119-no-division-loss-at-any-sufficiently-high-auxiliary-level-on-the-same-fixed-elliptic-target.md) 已证明。固定 17 或 19 层的椭圆商，同一原曲线的 r 进射影塔在所有充分高层的兄弟差增强标记均不被 p 整除。用有限截断提升图实现四元数范数一变换，在两种奇偶长度均强迫局部非整除。阈值只依 p,r。

- [**R2119-only-finitely-many-original-sibling-layers-are-needed-to-split-any-prescribed-finite-set-in-the-entire-remaining-class-tower**](results/R2119-only-finitely-many-original-sibling-layers-are-needed-to-split-any-prescribed-finite-set-in-the-entire-remaining-class-tower.md) 已证明。可只选原标记至多 25+2|Σ−{p}| 个层次的除点作为基域。其余每一层在去掉任意预定有限集 Σ 全部素理想后的普通类群商里同时保留完整 p^n 深度，Σ 可含全部真极。原射影塔在 p 的局部域次数至多 24。

- [**R2119-infinitely-many-simultaneous-ordinary-class-quotients-for-one-fixed-exceptional-prime-and-one-fixed-elliptic-target**](results/R2119-infinitely-many-simultaneous-ordinary-class-quotients-for-one-fixed-exceptional-prime-and-one-fixed-elliptic-target.md) 已证明。固定一个充分大的异常 p 和同一椭圆曲线 X₀(17) 或 X₀(19)，每层原 r 进射影线的兄弟差均非扭，联合平移给普通类群范数逆极限一个无穷直积商。已剔除 p 及全部真极，且 p 的门槛不随层数增加。

- [**R2119-full-descent-over-every-terminal-subfield-and-the-cost-outside-restricted-tate-shafarevich-classes**](results/R2119-full-descent-over-every-terminal-subfield-and-the-cost-outside-restricted-tate-shafarevich-classes.md) 已证明。对每个末层平面和每条直线同时给出外部秩或未从对应子域限制来的相对 Sha 类下界。第一上同调从整群满射到每个子群，使修正后仍可选整群固定代表，包含单个叶平移消失的例外平面。

- [**R2119-an-explicit-antiderivative-for-the-entire-inert-power-test**](results/R2119-an-explicit-antiderivative-for-the-entire-inert-power-test.md) 已证明。惰性 p=6k−1 的第一阶分点多项式分解中 c 恰为 A 最高系数的逆，B 恰为 −A/6 的零常数原函数。再保留一阶并作 p−2 次微分消去全部未知高次项。只需 O(p) 次素域运算即可在原超奇异值直接检验。

- [**R2119-simultaneous-ordinary-class-quotients-of-arbitrarily-large-prescribed-rank-on-the-entire-original-torsion-tower**](results/R2119-simultaneous-ordinary-class-quotients-of-arbitrarily-large-prescribed-rank-on-the-entire-original-torsion-tower.md) 已证明。预给任意有限批辅助素数 r≥17 后，充分大异常 p 强迫预置域和原分点塔上普通类群按范数的逆极限有秩 2∑r g(X₀(r)) 的指定商，已去掉 p 和全部真极类。可超过任意预定常数。

- [**R2119-uniform-complete-splitting-from-one-coefficient-prime-at-any-fixed-auxiliary-level**](results/R2119-uniform-complete-splitting-from-one-coefficient-prime-at-any-fixed-auxiliary-level.md) 已证明。对任意固定有限批素数层 r≥17 及其全部新形式商，只要原增强标记在 p 上某一个系数素位可除，就在 o(H) 以外真极同时强迫原射影域及该系数素位全部挠点完全分裂。几何常数与 p 无关。

- [**R2119-a-small-marked-lifting-space-and-the-required-unmarked-global-classes**](results/R2119-a-small-marked-lifting-space-and-the-required-unmarked-global-classes.md) 已证明。在非循环第三层以上，即使允许标记内任意加性修正，每重数至多 2p^{i−2}+1 维新的乘法行能在标记内完整提升，故未标记的乘法或加性全局空间须合计至少 (j+O(1))p^{i−2} 维。并精确确定新乘法深度条件的联合核。

## 当前缺口和工作文件

该图论证明只给出充分高层的非整除，类群增长的相应上界仍缺失。

比较低层和高层在局部点群的像，并研究能否只靠原分点域给出同样的普通类群限制。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
