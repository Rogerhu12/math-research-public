# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：c9fea0bd652859bb2f1becaec17d887621906edf。

## 近期已证明

- [**R2119-the-same-main-term-for-each-asymmetric-cm-annihilator-on-all-three-original-fibers**](results/R2119-the-same-main-term-for-each-asymmetric-cm-annihilator-on-all-three-original-fibers.md) 已证明。原点可被分裂异常素数 p 的 t 次幂整除时，对每个 0≤b<a≤t 的非对称复乘零化理想，A、A−1728B、B 三处对应部分的对数均为 12φ(p^a)φ(p^b) 乘除点典范高度，绝对误差 O((a−b+1)log p)。至少强迫 3t(t+1)/2 个相异素数。

- [**R2119-local-norms-and-the-surviving-endpoint-obstruction-for-full-lifts**](results/R2119-local-norms-and-the-surviving-endpoint-obstruction-for-full-lifts.md) 已证明。在 p 外可同时提升的各层，完整 Selmer 提升障碍只检测 p 处乘法类，按位置消去全部真子域有限像。第三层起剩余商的末层群环作用经九维商，二次关系为迹零幂零锥方程。

- [**R2119-a-large-common-division-of-the-ternary-augmentation-forces-complete-splitting-on-the-pole-mass**](results/R2119-a-large-common-division-of-the-ternary-augmentation-forces-complete-splitting-on-the-pole-mass.md) 已证明。对任一 3p² 混合真新商，三条独立标记的交替配对同时检测惯性和 Frobenius。公共饱和范数充分大时除去任意小高度比例的极质量，原射影三分点域完全分裂，且商上近乎全部饱和理想的挠点也分裂。

- [**R2119-full-lifts-finite-away-from-the-exceptional-prime-at-all-sufficiently-high-depths**](results/R2119-full-lifts-finite-away-from-the-exceptional-prime-at-all-sufficiently-high-depths.md) 已证明。非循环第二层时，除去真极首个非零惯性层和辅助素数首个非零 Frobenius 层，乘法有限类在原层有同一完整提升满足 p 外所有局部条件，在后一层满足全部条件。例外层数对固定曲线与辅助素数有限。

- [**R2119-all-short-additive-tests-of-the-two-binary-residue-rows**](results/R2119-all-short-additive-tests-of-the-two-binary-residue-rows.md) 已证明。两行二挠标记在任意饱和因子上的配对给出加性特征。任意随点变化的大阶类，其配对在承载固定高度比例的极上几乎处处保留近全阶。包括剩余次数大于一时的单个加性方向。

- [**R2119-a-quadratic-lower-bound-up-to-logarithms-on-the-split-part-of-the-odd-cubic-unit-line**](results/R2119-a-quadratic-lower-bound-up-to-logarithms-on-the-split-part-of-the-odd-cubic-unit-line.md) 已证明。在整数 c 的原纯三次单位线上，单独取 c²+c+1 中指数非三倍的非三素数，乘积至少为 p²/log³p 量级。证明由显式循环三次单位和格的旋转给出，对 p+1 的三进深度无限制。

- [**R2119-simultaneous-full-cm-order-at-all-three-fibers-with-an-absolute-loss-for-arbitrary-original-twists**](results/R2119-simultaneous-full-cm-order-at-all-three-fibers-with-an-absolute-loss-for-arbitrary-original-twists.md) 已证明。若原 Mordell 点在有理群可被 p^t 整除，则在 A、A−1728B、B 三纤维同时除去总质量 O(H/p^f+log p) 后，同一除点的六倍在约化上生成完整 CM p^t 挠群，q≡χ_{−3}(q) 模 p^t，且在 A 与 B 上实际 Cartan 符号也相同。f 为一或二，常数绝对。

- [**R2119-a-dihedral-vanishing-theorem-for-the-full-selmer-lifting-obstruction**](results/R2119-a-dihedral-vanishing-theorem-for-the-full-selmer-lifting-obstruction.md) 已证明。非循环第二层起，完整 Selmer 提升障碍的交替配对在整块有限乘法标记空间上恒零，含野分歧全部高度。每个未提升类须由标记外的乘法 Selmer 商对偶承载；又给出标记内提升障碍和相隔两层的秩与相对 Sha 下界。

## 当前缺口和工作文件

对角零化理想仍须控制实处，原点本身也可能在 p 处不可除。

研究三个非对称部分的精确比值和对角部分的局部限制，另从固定非复乘辅助曲线检验不可除分支。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
