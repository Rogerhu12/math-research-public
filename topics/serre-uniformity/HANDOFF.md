# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：2252911e4458501fe3ba5ea03f83bb19ed02896f。

## 近期已证明

- [**R2119-a-positive-density-family-of-real-quadratic-twists-from-one-binary-slope**](results/R2119-a-positive-density-family-of-real-quadratic-twists-from-one-binary-slope.md) 已证明。若共同斜率 h 不在 2R 中，每个 ℓ≡3 mod8 且 aℓ 是二进单位的好素数都给出 +2ℓ 扭曲上的显式无限阶点。素数密度为 (1−1/N)/4，N 为 p+1 的奇部。h 是单位时点在系数位本原，p 不除对应实二次域类数时该扭曲秩恰一。

- [**R2119-the-entire-upper-ramification-filtration-above-every-noncyclic-second-projective-level**](results/R2119-the-entire-upper-ramification-filtration-above-every-noncyclic-second-projective-level.md) 已证明。设第二射影层非循环且横向上跳为 j。每个 i≥2 的横平面和轴在驯基域上的上跳分别是 (i−2)n+j、(i−1)n。第三级在轴子域与横向子域各用一次单位过滤，排除中跳和小跳的另一个候选，以上各层由对数递推。三种坏约化深度全部适用。

- [**R2119-positive-reciprocal-mass-of-simultaneous-primes-in-a-strictly-shorter-interior-interval**](results/R2119-positive-reciprocal-mass-of-simultaneous-primes-in-a-strictly-shorter-interior-interval.md) 已证明。对任意 H≥20+RT，允许三次与二次导子有公因子。对充分大 H，在 H^η 和 H^(1/2−η) 之间两个特征同时非平凡的分裂素数倒数和至少为绝对正数 η。删去乘积不超过 exp(H^η) 的任意额外支撑仍保留至少一半。证明用对数差的正性取代小素数处逐项相等。

- [**R2119-at-most-four-parameters-per-direction-at-the-frobenius-marking-in-a-totally-ramified-cubic-disc**](results/R2119-at-most-four-parameters-per-direction-at-the-frobenius-marking-in-a-totally-ramified-cubic-disc.md) 已证明。在 Frobenius 自身的粗标记处，只要 h/2、A∞ 至少一个赋值小于一，每个固定方向在全分歧三次圆盘中至多有四个参数。若二者之和赋值等于较小值，至多两个。这包含例外诱导剩余系统上 h 不被四整除的全部情形。

- [**R2119-a-common-slope-for-the-ramification-orbit-and-the-second-quadratic-cm-lift**](results/R2119-a-common-slope-for-the-ramification-orbit-and-the-second-quadratic-cm-lift.md) 已证明。p 在 Q(√−2) 惰性时，Frobenius 自身给出的非分裂标记有粗环域 U，二进对合为 U↦4/U。其斜率 h 乘以相应射线特征之和，模 2 给出所有 Frobenius 固定标记的细斜率。第二个实二次 CM 点同时约束周期和首项 A∞，在例外剩余系统有 A∞≡h。

- [**R2119-at-most-two-parameters-per-direction-at-any-frobenius-fixed-marking-on-the-deep-cubic-shells**](results/R2119-at-most-two-parameters-per-direction-at-any-frobenius-fixed-marking-on-the-deep-cubic-shells.md) 已证明。若 k=v₂(J)>12 且 3 整除 k，对于任意 Frobenius 固定标记，只要细环域的斜率 M、首项 A 至少一个不在 2R 中，给定二进方向至多对应两个 J。若 v(A)<v(M) 或等深且比值剩余非一，至多一个。v(A)<1 时还强迫方向斜率 d 满足 v(d−2)≥2−v(A)。

- [**R2119-two-real-quadratic-cm-twists-and-a-local-plane-test-on-the-untwisted-factor**](results/R2119-two-real-quadratic-cm-twists-and-a-local-plane-test-on-the-untwisted-factor.md) 已证明。在分裂基本商的指定半周期为零且三处特征值为二进单位时，用两个实二次域上的 CM 点构造原商的两个 Sha[2] 类。由周期平方类和第五个环域系数给出局部行列式 D，D 是单位时取满二处环面 Kummer 空间，并给出一般非零时的长度下界。

- [**R2119-all-auxiliary-primes-and-depths-for-additive-differences-over-an-initial-line**](results/R2119-all-auxiliary-primes-and-depths-for-additive-differences-over-an-initial-line.md) 已证明。对任意实际异常对、每个许可辅助素数、每层 m≥2，同一初始线上的加法末导数之差均在 p 外满足 Kummer 条件。普通辅助约化用连通与 étale 两支的分量，超奇异约化由尖点单位直接计算。第二层 Selmer 和横平面二择一的额外 Frobenius 假设全部消去。

## 当前缺口和工作文件

构造用指定基本商的共同斜率。还须处理该斜率很深的情形，并比较实际原点与变化三次域上的点。

以这些实二次扭曲的局部周期投影作对偶检验，去除第五项计算对三处特征值的限制。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
