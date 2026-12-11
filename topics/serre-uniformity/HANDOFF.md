# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：7d7dc05661dd77b582325000077838008c28a850。

## 近期已证明

- [**R2119-one-bounded-preselection-for-all-high-line-levels-with-class-rank-at-least-a-constant-times-the-cube-root-of-the-degree**](results/R2119-one-bounded-preselection-for-all-high-line-levels-with-class-rank-at-least-a-constant-times-the-cube-root-of-the-degree.md) 已证明。在原曲线给定前只依 p,r 作一次有界次数可解预选，即可在所有高层同时得到去掉 p 和真极后的全深度类群商。固定 n 时 p^n 阶以上循环因子的个数至少为域次数立方根量级。

- [**R2119-any-one-sufficiently-high-sibling-layer-supplies-the-entire-local-input-for-all-the-other-high-layers**](results/R2119-any-one-sufficiently-high-sibling-layer-supplies-the-entire-local-input-for-all-the-other-high-layers.md) 已证明。固定异常 p 与 r=17 或 19，在 p 进局部完备群里，任一充分高单层的未除增强标记生成整塔全部末边点。所选单层除点可使其余所有高层同时在 p 及全部真极分裂，普通类群商保留每层完整深度。反向边的 Atkin–Lehner 关系消去奇偶限制。

- [**R2119-no-division-loss-at-any-sufficiently-high-auxiliary-level-on-the-same-fixed-elliptic-target**](results/R2119-no-division-loss-at-any-sufficiently-high-auxiliary-level-on-the-same-fixed-elliptic-target.md) 已证明。固定 17 或 19 层的椭圆商，同一原曲线的 r 进射影塔在所有充分高层的兄弟差增强标记均不被 p 整除。用有限截断提升图实现四元数范数一变换，在两种奇偶长度均强迫局部非整除。阈值只依 p,r。

- [**R2119-only-finitely-many-original-sibling-layers-are-needed-to-split-any-prescribed-finite-set-in-the-entire-remaining-class-tower**](results/R2119-only-finitely-many-original-sibling-layers-are-needed-to-split-any-prescribed-finite-set-in-the-entire-remaining-class-tower.md) 已证明。可只选原标记至多 25+2|Σ−{p}| 个层次的除点作为基域。其余每一层在去掉任意预定有限集 Σ 全部素理想后的普通类群商里同时保留完整 p^n 深度，Σ 可含全部真极。原射影塔在 p 的局部域次数至多 24。

- [**R2119-infinitely-many-simultaneous-ordinary-class-quotients-for-one-fixed-exceptional-prime-and-one-fixed-elliptic-target**](results/R2119-infinitely-many-simultaneous-ordinary-class-quotients-for-one-fixed-exceptional-prime-and-one-fixed-elliptic-target.md) 已证明。固定一个充分大的异常 p 和同一椭圆曲线 X₀(17) 或 X₀(19)，每层原 r 进射影线的兄弟差均非扭，联合平移给普通类群范数逆极限一个无穷直积商。已剔除 p 及全部真极，且 p 的门槛不随层数增加。

- [**R2119-full-descent-over-every-terminal-subfield-and-the-cost-outside-restricted-tate-shafarevich-classes**](results/R2119-full-descent-over-every-terminal-subfield-and-the-cost-outside-restricted-tate-shafarevich-classes.md) 已证明。对每个末层平面和每条直线同时给出外部秩或未从对应子域限制来的相对 Sha 类下界。第一上同调从整群满射到每个子群，使修正后仍可选整群固定代表，包含单个叶平移消失的例外平面。

- [**R2119-an-explicit-antiderivative-for-the-entire-inert-power-test**](results/R2119-an-explicit-antiderivative-for-the-entire-inert-power-test.md) 已证明。惰性 p=6k−1 的第一阶分点多项式分解中 c 恰为 A 最高系数的逆，B 恰为 −A/6 的零常数原函数。再保留一阶并作 p−2 次微分消去全部未知高次项。只需 O(p) 次素域运算即可在原超奇异值直接检验。

- [**R2119-simultaneous-ordinary-class-quotients-of-arbitrarily-large-prescribed-rank-on-the-entire-original-torsion-tower**](results/R2119-simultaneous-ordinary-class-quotients-of-arbitrarily-large-prescribed-rank-on-the-entire-original-torsion-tower.md) 已证明。预给任意有限批辅助素数 r≥17 后，充分大异常 p 强迫预置域和原分点塔上普通类群按范数的逆极限有秩 2∑r g(X₀(r)) 的指定商，已去掉 p 和全部真极类。可超过任意预定常数。

## 当前缺口和工作文件

现有下界沿固定基域上的非交换 r 进塔增长，未能与一致的上界冲突。

在该塔的非正规子域和子群不变量上计算类群商的增长，比较域次数与各跳层的贡献。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
