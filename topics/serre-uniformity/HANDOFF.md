# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：ccd25f9207d7eefd35e2d7b9b088e58e339ba228。

## 近期已证明

- [**R2119-two-largest-prime-factors-of-the-actual-discriminant-and-the-quarter-power-bound**](results/R2119-two-largest-prime-factors-of-the-actual-discriminant-and-the-quarter-power-bound.md) 已证明。设实际虚二次域判别式绝对值 D 的最大和次大奇素因子指数极限为 λ₁、λ₂，b=min(1/4,max(λ₁/2,λ₂))。b>0 时实际增强乘积的指数严格小于 1/4+b/2，b=0 时至多 1/4+o(1)。给出允许差分次数增长的特征和界。无需对早期分裂素数作稀疏假设。

- [**R2119-exact-ordinary-swapped-valuation-away-from-complete-splitting**](results/R2119-exact-ordinary-swapped-valuation-away-from-complete-splitting.md) 已证明。对 q>7、q∤p 的普通潜在好处，若双切域分解群非平凡且自由交换比值赋值不为零，则必为三椭圆因子。精确绝对赋值为 16 min(v_q(L/2),u)，其中 u 为原椭圆 Serre–Tate 参数减一的赋值。此处所有非零比值都属于重复标签为 N 的同一行，同一方向的两个相等。即使提升任意接近典范提升，绝对赋值也至多 16 log_q p。

- [**R2119-two-theta-nulls-generate-the-mixed-product-ideal-at-a-triple**](results/R2119-two-theta-nulls-generate-the-mixed-product-ideal-at-a-triple.md) 已证明。三个椭圆因子的乘积处，取在第一、二因子奇、在第三因子偶的任意两个不同 theta 零值。取幂前，它们在标记形变环中恰生成 (s₁₂,s₁₃s₂₃)，s 为同时适配三个乘积分支的局部坐标。两个零值的最小赋值因而是两个单项式赋值的最小值。适用于所有奇特征。

- [**R2119-a-half-level-bound-at-every-supersingular-product-with-unequal-swapped-valuations**](results/R2119-a-half-level-bound-at-every-supersingular-product-with-unequal-swapped-valuations.md) 已证明。所有潜在好超奇异匹配的可分解纤维在 q>3 时都满足 q<p/2，允许非二次好约化扩张。任一 Frobenius 提升在几何纤维上给出平方为 −q 的自同态。正号下甚至无须不等赋值，只要可分解就有 q<2p。负号且三因子交换时，用两个法方向被同时交换排除大 q。

- [**R2119-flatness-at-the-cutoff-of-a-logarithmic-limit-with-a-prime-gap**](results/R2119-flatness-at-the-cutoff-of-a-logarithmic-limit-with-a-prime-gap.md) 已证明。若正卷积极限的素数密度在 2 右邻域消失，则光滑的初段理想密度在 1 处必须与常数 1 各阶相切。此结论允许素数支集趋近 0 且原子质量为零。原子质量正时仅需有界变差就有左极限为 1。因而解析初段不允许该空隙。

- [**R2119-unequal-swapped-theta-valuations-on-ordinary-products**](results/R2119-unequal-swapped-theta-valuations-on-ordinary-products.md) 已证明。在普通可分解好纤维上，自由标记若消失则恰有四个，判别式偶、阶指数奇，并由二挠幂零方向给出。交换比值赋值非零时，椭圆曲线乘不可分解曲面的情形必在双切域全分裂。三椭圆因子情形必有 2p=e²L+|Δ|k²，e,k 奇且 q 整除 L/2，故 q<p。

- [**R2119-residual-multiplicative-rank-of-the-swapped-theta-ratios**](results/R2119-residual-multiplicative-rank-of-the-swapped-theta-ratios.md) 已证明。若无穷处占固定正比例高度，或固定正比例分母高度落在 s 个极点，自由标记比值在次数至多十二的原双切域内模 p 次幂的秩（后一情形加 s）至少 p^{1/2−o(1)}。故原域 p 类群或赋值不被 p 整除的素数匹配至少有相应大小。纯交换存在时只需类群负部。

- [**R2119-frobenius-fixed-projections-and-the-supersingular-product-test**](results/R2119-frobenius-fixed-projections-and-the-supersingular-product-test.md) 已证明。q>3、q≠p 且原 E 或共同二次扭在 q 好超奇异时，若 q 在 K 分裂，主极化可分解有完全的二次阶表示判据，阶为 Frobenius 中心化子，特别 q≤p²/r。q 惰性时，要么 q<2p 且有独立投影行，要么有反交换 Frobenius 的带标记迹零自同态和相应四元数局部符号限制。后者也足以构造分解。

## 当前缺口和工作文件

判别式含一个或两个大素因子时，上界仍可能高于四分之一次方。即使增强乘积指数降到四分之一，也须对可变域得到独立于 D 的上界。

直接在两个接近平方根的尺度相减，尝试量化平滑判别式的分裂素数供应。同时排除可分解匹配的正号超奇异纤维。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
