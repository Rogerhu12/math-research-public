# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：b75eb2808aaf45fa76ef917f55b4cfab87c38ce9。

## 近期已证明

- [**R2119-a-half-level-bound-at-every-supersingular-product-with-unequal-swapped-valuations**](results/R2119-a-half-level-bound-at-every-supersingular-product-with-unequal-swapped-valuations.md) 已证明。所有潜在好超奇异匹配的可分解纤维在 q>3 时都满足 q<p/2，允许非二次好约化扩张。任一 Frobenius 提升在几何纤维上给出平方为 −q 的自同态。正号下甚至无须不等赋值，只要可分解就有 q<2p。负号且三因子交换时，用两个法方向被同时交换排除大 q。

- [**R2119-flatness-at-the-cutoff-of-a-logarithmic-limit-with-a-prime-gap**](results/R2119-flatness-at-the-cutoff-of-a-logarithmic-limit-with-a-prime-gap.md) 已证明。若正卷积极限的素数密度在 2 右邻域消失，则光滑的初段理想密度在 1 处必须与常数 1 各阶相切。此结论允许素数支集趋近 0 且原子质量为零。原子质量正时仅需有界变差就有左极限为 1。因而解析初段不允许该空隙。

- [**R2119-unequal-swapped-theta-valuations-on-ordinary-products**](results/R2119-unequal-swapped-theta-valuations-on-ordinary-products.md) 已证明。在普通可分解好纤维上，自由标记若消失则恰有四个，判别式偶、阶指数奇，并由二挠幂零方向给出。交换比值赋值非零时，椭圆曲线乘不可分解曲面的情形必在双切域全分裂。三椭圆因子情形必有 2p=e²L+|Δ|k²，e,k 奇且 q 整除 L/2，故 q<p。

- [**R2119-residual-multiplicative-rank-of-the-swapped-theta-ratios**](results/R2119-residual-multiplicative-rank-of-the-swapped-theta-ratios.md) 已证明。若无穷处占固定正比例高度，或固定正比例分母高度落在 s 个极点，自由标记比值在次数至多十二的原双切域内模 p 次幂的秩（后一情形加 s）至少 p^{1/2−o(1)}。故原域 p 类群或赋值不被 p 整除的素数匹配至少有相应大小。纯交换存在时只需类群负部。

- [**R2119-frobenius-fixed-projections-and-the-supersingular-product-test**](results/R2119-frobenius-fixed-projections-and-the-supersingular-product-test.md) 已证明。q>3、q≠p 且原 E 或共同二次扭在 q 好超奇异时，若 q 在 K 分裂，主极化可分解有完全的二次阶表示判据，阶为 Frobenius 中心化子，特别 q≤p²/r。q 惰性时，要么 q<2p 且有独立投影行，要么有反交换 Frobenius 的带标记迹零自同态和相应四元数局部符号限制。后者也足以构造分解。

- [**R2119-an-exact-criterion-for-every-ordinary-product-in-the-marked-threefold**](results/R2119-an-exact-criterion-for-every-ordinary-product-in-the-marked-threefold.md) 已证明。任意普通潜在好约化 q∤2p，极化可分解当且仅当 CM 阶模 p 等于实际标记 Cartan 代数，且有原始表示 L 和正奇数 d 满足 d(2p−dL)=|Δ|t²。CM 共轭与第三坐标变号合成的对合保持整端环并固定至少一个椭圆因子，消去独立行例外。无二挠 Frobenius 条件。

- [**R2119-a-dependent-elliptic-projection-at-any-good-fibre-and-the-odd-degree-condition**](results/R2119-a-dependent-elliptic-projection-at-any-good-fibre-and-the-odd-degree-condition.md) 已证明。在任意几何潜在好纤维 q∤2p，只要主极化椭圆投影的前两映射有理相关，其原始公因子次数 d 必为奇数，且存在迹零自同态 β，β²=−dm，m=2p−dL。其二进合同迫使判别式恰为 −dm 的阶嵌入原纤维，dm≤p²/r，模 p 作用给出实际 Cartan。反过来这样的带标记迹零自同态足以构造投影。无需普通或 Frobenius 假设。

- [**R2119-a-half-power-matching-of-distinct-primes-on-the-free-theta-orbit-at-every-actual-curve**](results/R2119-a-half-power-matching-of-distinct-primes-on-the-free-theta-orbit-at-every-actual-curve.md) 已证明。任意整或非整 j 原异常曲线，在同一个次数 ≤12 的双切域中，自由轨道上指定交换比值的乘法秩至少 p^{1/2−o(1)}。存在这么多两两不同的潜在好素数 q 不整除 2p，与同样多不同的极化一一配对。每对要么几何可分解，要么 q 在整个双切域全分裂且超椭圆。允许事先指定任意幂规模极化子族并保留其指数。

## 当前缺口和工作文件

由此 q>p 的所有匹配在整个双切域全分裂。尚不能从匹配规模本身断定有这样的素数。小 q 仍有普通三因子和超奇异分解可能。

进一步用短阶的判别式及形变的第二个法方向，约束普通三因子能贡献的赋值差与小素数总量。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
