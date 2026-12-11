# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：88ae06c0447aaebdc367d90f0a335e0883872114。

## 近期已证明

- [**R2119-a-growing-cyclic-subgroup-forces-either-large-tate-shafarevich-exponent-or-many-specified-mordell-weil-characters**](results/R2119-a-growing-cyclic-subgroup-forces-either-large-tate-shafarevich-exponent-or-many-specified-mordell-weil-characters.md) 已证明。对高层不变循环项，若其 Tate–Shafarevich 像阶 p^d，置 b=⌊m/2⌋−1−d，则温和旋转固定的点空间必有 b 种阶 p^{k_j}，且 k_j≥2j+1。用半深主群轨道又得高层新秩显式下界。

- [**R2119-every-selmer-height-at-each-sufficiently-high-good-projective-level**](results/R2119-every-selmer-height-at-each-sufficiently-high-good-projective-level.md) 已证明。好约化至扭曲情形，m≥max(2,h,e+1) 时一次算出所有系数高度 l 及无穷高度的 Selmer 不变群。无穷高度的增长循环项恰有阶 p^{⌊m/2⌋−1}，来自同一条有理可除直线。

- [**R2119-the-exact-norm-ideal-of-the-receiving-formal-group-along-the-good-projective-tower**](results/R2119-the-exact-norm-ideal-of-the-receiving-formal-group-along-the-good-projective-tower.md) 已证明。好约化至扭曲时，原射影局部塔上接收形式群范数在自由部分的像恰为 p^{max(0,⌊m/2⌋−1)} 倍。第二、三层的像是同一无挠补，此后恰为全群相应倍数。奇数层的统一元给出达到下界的点。

- [**R2119-the-exact-three-rank-of-the-binary-cubic-and-a-test-for-lifting-its-source-character-to-order-nine**](results/R2119-the-exact-three-rank-of-the-binary-cubic-and-a-test-for-lifting-its-source-character-to-order-nine.md) 已证明。整 B2 奇参数分支上，用分歧素数的三次剩余矩阵算出纯三次域类群的精确三秩及分裂域类数关系。导子一时，源特征能否提升为九阶普通特征等价于同一矩阵的像条件。

- [**R2119-the-cubic-source-character-and-the-sixth-roots-of-the-binary-units-on-the-odd-line**](results/R2119-the-cubic-source-character-and-the-sixth-roots-of-the-binary-units-on-the-odd-line.md) 已证明。在 3∥p+1 的整 B2 奇参数直线上，实根纯三次域类数被六整除。二分分裂域有两个独立的六次方向，在二及 p 完全分裂，逐类算出三进导子，含导子一情形。

- [**R2119-an-oriented-cyclotomic-factor-of-positive-height-forced-into-a-cm-order-at-the-eight-marking**](results/R2119-an-oriented-cyclotomic-factor-of-positive-height-forced-into-a-cm-order-at-the-eight-marking.md) 已证明。在八级整点且 K=D 时，补齐 67、163 两个剩余同余条件。由每行实际 Pell 指数构造只含分裂素数的定向 CM 整数，其范数对数为 (d−1)H/(32d)+O(1)，除 O((H+log p)/p) 外的全部质量落在导子 p 的 CM 阶的主素理想。

- [**R2119-two-simultaneous-fundamental-units-determined-by-an-integral-nonsplit-marking-at-eight**](results/R2119-two-simultaneous-fundamental-units-determined-by-an-integral-nonsplit-marking-at-eight.md) 已证明。八级标记的两条 Pell 列同时给出实二次域 d 与 2d 的基本单位。用细参数线性对数界压住指数，再对有限个奇素次覆盖算亏格。大点的二分符号域唯一确定 J，且 d≫H²/log²(2+H)。

- [**R2119-a-common-order-bound-for-groups-of-oriented-pole-classes-in-real-cyclotomic-ray-fields**](results/R2119-a-common-order-bound-for-groups-of-oriented-pole-classes-in-real-cyclotomic-ray-fields.md) 已证明。对任意充分大 p 和非整单点，在实圆分域中每个极点选一素位。任意子集的分母共轭理想比在其余位置给出的射线类群中，模去必要的 p 素位类后整个生成子群的阶整除同一个显式 Dedekind ζ 值给出的整数。二次符号相同的比无需模去 p 素位。

## 当前缺口和工作文件

尚需排除所需秩与固定部分指数同时增长。

检查大量中间域上的同一有理直线及独立的原始特征。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
