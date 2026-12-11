# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：1e96593f692b8f3819174044205827daeab1d8e2。

## 近期已证明

- [**R2119-a-shared-fundamental-eisenstein-factor-for-the-original-binary-detection-and-every-real-quadratic-unit**](results/R2119-a-shared-fundamental-eisenstein-factor-for-the-original-binary-detection-and-every-real-quadratic-unit.md) 已证明。对任意仅一个二进位、p 不分歧的实二次域 F，用固定 Q(√−3) 的范数拉回构造实际 CM 除子，模单位值为基本单位的 ±8ew_ch_F 次方（相差符号，p 不除 ew_c）。若 p 不除类数，它和任一非零原二挠标准检测有共同基本 Eisenstein 商，在 F 上秩恰一。若 2 在 p 非 Wieferich，该商对所有 F 与原曲线相同。

- [**R2119-unconditional-rank-on-the-split-binary-quotient-for-real-twists-by-squarefree-products**](results/R2119-unconditional-rank-on-the-split-binary-quotient-for-real-twists-by-squarefree-products.md) 已证明。当 p≡2 mod3 且在 Q(√−2) 惰性时，整个二进分裂新商在正密度的 +2ℓ 扭曲及相应任意多素因子 +2L 扭曲上有显式点，有理秩至少 φ(p+1)/2。直接用分歧轨道证明整余切对偶格中模 2 不消失，无单一形式的斜率或 Eisenstein 同余假设。

- [**R2119-the-fifth-binary-coefficient-when-the-trace-at-three-may-be-a-nonunit**](results/R2119-the-fifth-binary-coefficient-when-the-trace-at-three-may-be-a-nonunit.md) 已证明。共同斜率 h 为二进单位时，无需三处特征值是单位即得 c₅²=mA+h² mod2。若三处射线特征和不是单位，则原斜率 m 不是单位，而首项 A 和第五项 c₅ 均为单位、剩余相同。证明改用实二次素数扭曲族和全局互反。

- [**R2119-a-positive-density-family-of-real-quadratic-twists-from-one-binary-slope**](results/R2119-a-positive-density-family-of-real-quadratic-twists-from-one-binary-slope.md) 已证明。若共同斜率 h 不在 2R 中，每个 ℓ≡3 mod8 且 aℓ 是二进单位的好素数都给出 +2ℓ 扭曲上的显式无限阶点。素数密度为 (1−1/N)/4，N 为 p+1 的奇部。h 是单位时点在系数位本原，p 不除对应实二次域类数时该扭曲秩恰一。

- [**R2119-the-entire-upper-ramification-filtration-above-every-noncyclic-second-projective-level**](results/R2119-the-entire-upper-ramification-filtration-above-every-noncyclic-second-projective-level.md) 已证明。设第二射影层非循环且横向上跳为 j。每个 i≥2 的横平面和轴在驯基域上的上跳分别是 (i−2)n+j、(i−1)n。第三级在轴子域与横向子域各用一次单位过滤，排除中跳和小跳的另一个候选，以上各层由对数递推。三种坏约化深度全部适用。

- [**R2119-positive-reciprocal-mass-of-simultaneous-primes-in-a-strictly-shorter-interior-interval**](results/R2119-positive-reciprocal-mass-of-simultaneous-primes-in-a-strictly-shorter-interior-interval.md) 已证明。对任意 H≥20+RT，允许三次与二次导子有公因子。对充分大 H，在 H^η 和 H^(1/2−η) 之间两个特征同时非平凡的分裂素数倒数和至少为绝对正数 η。删去乘积不超过 exp(H^η) 的任意额外支撑仍保留至少一半。证明用对数差的正性取代小素数处逐项相等。

- [**R2119-at-most-four-parameters-per-direction-at-the-frobenius-marking-in-a-totally-ramified-cubic-disc**](results/R2119-at-most-four-parameters-per-direction-at-the-frobenius-marking-in-a-totally-ramified-cubic-disc.md) 已证明。在 Frobenius 自身的粗标记处，只要 h/2、A∞ 至少一个赋值小于一，每个固定方向在全分歧三次圆盘中至多有四个参数。若二者之和赋值等于较小值，至多两个。这包含例外诱导剩余系统上 h 不被四整除的全部情形。

- [**R2119-a-common-slope-for-the-ramification-orbit-and-the-second-quadratic-cm-lift**](results/R2119-a-common-slope-for-the-ramification-orbit-and-the-second-quadratic-cm-lift.md) 已证明。p 在 Q(√−2) 惰性时，Frobenius 自身给出的非分裂标记有粗环域 U，二进对合为 U↦4/U。其斜率 h 乘以相应射线特征之和，模 2 给出所有 Frobenius 固定标记的细斜率。第二个实二次 CM 点同时约束周期和首项 A∞，在例外剩余系统有 A∞≡h。

## 当前缺口和工作文件

一般仍只有两两共同支撑。实二次反不变点与原三次域的标准点由不同表示承载，秩一不直接给出两点比例。

考查相应的实二次扭曲解析秩，并寻找在同一分量上约束实际原点的局部比较。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
