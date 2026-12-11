# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：409dd3c516d654daef20403827201eeb619d8afa。

## 近期已证明

- [**R2119-a-global-power-equation-and-a-small-polynomial-test-at-the-split-exceptional-prime-for-every-rational-division-step**](results/R2119-a-global-power-equation-and-a-small-polynomial-test-at-the-split-exceptional-prime-for-every-rational-division-step.md) 已证明。分裂异常素数的每个原 Mordell 除点满足显式 Eisenstein 域 p 次幂方程，整链只需同一组二三进修正指数。由真实极点符号另得模 p² 的范数限制。对固定修正数据，每个除点的立方横坐标模 p 都落在同一 (p−1)/6 次非零多项式的根中。

- [**R2119-ordinary-class-quotients-of-dimensions-34-and-38-over-a-preselected-extension-when-fixed-non-cm-division-fails**](results/R2119-ordinary-class-quotients-of-dimensions-34-and-38-over-a-preselected-extension-when-fixed-non-cm-division-fails.md) 已证明。固定 17 或 19 的椭圆商标记不可被 p 除时，预先只依 r,p 选定一个次数为 p 的多项式量级上界的域，与原 r 射影域合成后，普通类群即便去掉 p 和所有真极仍有维数 34 或 38 的指定模 p 商。不需 p 处接触假设。

- [**R2119-uniform-complete-splitting-from-division-on-the-two-fixed-non-cm-elliptic-modular-curves**](results/R2119-uniform-complete-splitting-from-division-on-the-two-fixed-non-cm-elliptic-modular-curves.md) 已证明。固定取 17、19 的 X₀(r) 非复乘椭圆曲线。若原来的增强标记在自身射影分点域上可被 p 除，除去 o(H) 的真极质量，原 r 射影域与固定曲线的 p 分点域同时完全分裂。两商都可除时这些极中 q<p⁴/16 还强迫两条曲线迹相同。

- [**R2119-two-prescribed-cubic-nonresidues-on-the-direct-part-of-the-odd-unit-line**](results/R2119-two-prescribed-cubic-nonresidues-on-the-direct-part-of-the-odd-unit-line.md) 已证明。在奇纯三次单位线浅层，直接支撑中整除 c²+c+1 的素数对 2 与 p 的加权立方剩余和精确为 a 与 ma。除 c≡1 模九外二者都在此支撑非立方。全部该类素数对 3 的加权和也有显式公式。

- [**R2119-the-same-main-term-for-each-asymmetric-cm-annihilator-on-all-three-original-fibers**](results/R2119-the-same-main-term-for-each-asymmetric-cm-annihilator-on-all-three-original-fibers.md) 已证明。原点可被分裂异常素数 p 的 t 次幂整除时，对每个 0≤b<a≤t 的非对称复乘零化理想，A、A−1728B、B 三处对应部分的对数均为 12φ(p^a)φ(p^b) 乘除点典范高度，绝对误差 O((a−b+1)log p)。至少强迫 3t(t+1)/2 个相异素数。

- [**R2119-local-norms-and-the-surviving-endpoint-obstruction-for-full-lifts**](results/R2119-local-norms-and-the-surviving-endpoint-obstruction-for-full-lifts.md) 已证明。在 p 外可同时提升的各层，完整 Selmer 提升障碍只检测 p 处乘法类，按位置消去全部真子域有限像。第三层起剩余商的末层群环作用经九维商，二次关系为迹零幂零锥方程。

- [**R2119-a-large-common-division-of-the-ternary-augmentation-forces-complete-splitting-on-the-pole-mass**](results/R2119-a-large-common-division-of-the-ternary-augmentation-forces-complete-splitting-on-the-pole-mass.md) 已证明。对任一 3p² 混合真新商，三条独立标记的交替配对同时检测惯性和 Frobenius。公共饱和范数充分大时除去任意小高度比例的极质量，原射影三分点域完全分裂，且商上近乎全部饱和理想的挠点也分裂。

- [**R2119-full-lifts-finite-away-from-the-exceptional-prime-at-all-sufficiently-high-depths**](results/R2119-full-lifts-finite-away-from-the-exceptional-prime-at-all-sufficiently-high-depths.md) 已证明。非循环第二层时，除去真极首个非零惯性层和辅助素数首个非零 Frobenius 层，乘法有限类在原层有同一完整提升满足 p 外所有局部条件，在后一层满足全部条件。例外层数对固定曲线与辅助素数有限。

## 当前缺口和工作文件

这些同余尚未与原曲线在 p 处的超奇异条件同时排除，且不可除分支仍须处理。

比较两条模 p 多项式与原超奇异多项式，考察连续除点受到的共同限制。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
