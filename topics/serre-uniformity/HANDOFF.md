# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：330b3e593b81775f50288ec1b44dedb3ec6733c8。

## 近期已证明

- [**R2119-one-cubic-unit-line-and-a-linear-count-of-large-integral-invariants-at-a-single-prime**](results/R2119-one-cubic-unit-line-and-a-linear-count-of-large-integral-invariants-at-a-single-prime.md) 已证明。固定任意 p≡1 模三，所有非 CM 实际整 J 在 H≥Cp log p 时的三次消尖单位落在同一条对数格直线。全部 H≥T 的整 J 不超过 (p−1)/2+O(p² log p/T)，并且除 O(p² log p/Y) 个外高度集中在同一长 O(Y) 的区间，Cp log p≤Y≤T。无须固定旋转域或四标记。

- [**R2119-a-regular-source-for-the-full-residual-fine-selmer-group-and-a-sharper-bound-for-simultaneous-lifts**](results/R2119-a-regular-source-for-the-full-residual-fine-selmer-group-and-a-sharper-bound-for-simultaneous-lifts.md) 已证明。在原射影塔上，全剩余精细 Selmer 群有正则源，核余核均为 O(p^{2m−2})。若主秩为 r，则同一子空间任意高度提升的损失至多 r[K_m:K₁]+O_t(p^{2m−2})，并将秩与 Sha 的联合下界主系数提升至 k−4−r。

- [**R2119-a-square-root-lower-bound-for-the-binary-sign-discriminant-at-every-integral-four-marking**](results/R2119-a-square-root-lower-bound-for-the-binary-sign-discriminant-at-every-integral-four-marking.md) 已证明。对所有具有模四非分裂 Cartan 正规化子标记的整 J，二挠符号域为虚二次域，判别式绝对值 ≫√p/log⁶p。p≡3 模四时，由互补分歧与 4p 层单位把对数幂次改为五，且在 d<p 时 R_d√d≫√p/log⁴p。

- [**R2119-the-split-class-group-controls-nondivisibility-under-restriction-through-the-entire-projective-tower**](results/R2119-the-split-class-group-controls-nondivisibility-under-restriction-through-the-entire-projective-tower.md) 已证明。原射影塔中 p 位分裂类秩有整数主系数 f₀。对相对密度一的固定接收素数，限制到无穷塔后仍不可除的分裂类像维数为 f₀[K_m:K₁]+O_t(p^{2m−2})，其直接极限满射到 f₀ 份连续函数正则模。若 f₀=0，则任意高度提升的秩与 Sha 重数下界无条件成立。

- [**R2119-the-actual-rotation-field-determines-the-large-pell-invariant-and-has-a-quadratic-discriminant-lower-bound**](results/R2119-the-actual-rotation-field-determines-the-large-pell-invariant-and-has-a-quadratic-discriminant-lower-bound.md) 已证明。在七行中，充分大 |s| 时，实际旋转域 K 唯一确定 s 及 J，允许 p 改变，且 |disc K|≫H²/log²(2+H)。由 1728−J 得到的实二次域的一个显式单位即基本单位。一般 d 下还有 H≪R_F R_d log(2+R_d)。

- [**R2119-a-uniform-sieve-for-varying-pell-fields-and-varying-ramification**](results/R2119-a-uniform-sieve-for-varying-pell-fields-and-varying-ramification.md) 已证明。整立方且模四非分裂正规化子时，允许三域分歧差异素数积 V≤p^{3/200} 随 p 无界增长。在 P≤p<2P 内实际 (J,p) 对数 ≪ P^{99/100}。对 q−χ_d(q) 的大素因子作统一估计，并在分裂与惰性两种范数环面上同时筛指数。

- [**R2119-a-square-of-the-binary-unit-is-impossible-at-fixed-negative-binary-sign**](results/R2119-a-square-of-the-binary-unit-is-impossible-at-fixed-negative-binary-sign.md) 已证明。在 J=−64(a−3)(a+1)³、a 整且二挠符号域为虚二次域的分支，以单层 Siegel 单位和 CM 周期比较得 d |disc K|^{1+e} ≫ p/log^{12}p，d 为 1728−J 的无平方因子部分，e 在 p≡1、3 模四时分别为 0、1。故固定负符号平方类时排除二次幂。

- [**R2119-a-faithful-action-by-left-and-right-multiplication-and-simultaneous-escape-from-any-finite-number-of-laurent-terms**](results/R2119-a-faithful-action-by-left-and-right-multiplication-and-simultaneous-escape-from-any-finite-number-of-laurent-terms.md) 已证明。证明双边完备群代数对原投射塔的群代数忠实作用。任意固定非零行对的反对称 Haar 配对避开任意有限个局部 Laurent 级数空间之和的闭包。因此在好约化至扭曲时，每一预先指定的正则行对均有 (1−4/p−o(1))[K_m:K₁] 的秩下界。

## 当前缺口和工作文件

仍需排除这条直线上的单个点以及较低高度。

研究该直线和尖点首项的整除条件，比较其他分歧类型的单位格。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
