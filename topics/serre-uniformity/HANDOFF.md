# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：4e3936cde9a8b7bc0067a7cf627600c9bcefcd57。

## 近期已证明

- **R2119-one-unpolarized-surface-all-its-principal-polarizations-and-the-rational-isogeny-distances**（已证明）：[完整证明](results/R2119-one-unpolarized-surface-all-its-principal-polarizations-and-the-rational-isogeny-distances.md)。将 R1863 的对角族补为全部在实际 K 上同构的有理形式，共 p−1 个。另一半来自交换两因子的整对合。算出其有理极化的奇偶限制、跨族同态与两个模型族间的四次同源。

- **R2119-non-cm-spectra-in-the-single-quartic-type-without-a-pole-by-the-two-unipotent-classes**（已证明）：[完整证明](results/R2119-non-cm-spectra-in-the-single-quartic-type-without-a-pole-by-the-two-unipotent-classes.md)。任意非 CM 原点、无极点假设，p≡3 mod 4 时用两个幺幂类之差单独选出四次离散型。取本原旋转角的并集可强迫 ≥p^{1/2−o(1)} 个不同非 CM 复本征系统；固定一个本原角也有对数下界。p≡1 的四次主系列同样成立。

- **R2119-simultaneous-scalar-reduction-at-every-ordinary-ramified-prime-of-the-aligned-cube**（已证明）：[完整证明](results/R2119-simultaneous-scalar-reduction-at-every-ordinary-ramified-prime-of-the-aligned-cube.md)。重合立方族中，K 的每一个分歧素数 r 都满足 r≡1 mod 3 和 (−p/r)=1。若 r≡1 mod 4，三层同时标量迫使 r=a²+(6pb)²≥36p²+1。分母为 p 次幂且素因子模 3p 只能为 ±1。

- **R2119-dyadic-depth-and-an-explicit-wild-test-for-the-common-eisenstein-field**（已证明）：[完整证明](results/R2119-dyadic-depth-and-an-explicit-wild-test-for-the-common-eisenstein-field.md)。重合 K=D=M 的非立方剩余族在 2 处必须 v₂(u)=3、v₂(J)≥12，且射影惯性平凡；三处 p 野核由 (u−24)/(u+24) 的立方类精确给出，写成有理局部筛。

- **R2119-many-distinct-hecke-systems-at-a-fixed-pair-and-power-growth-at-each-fixed-principal-parameter**（已证明）：[完整证明](results/R2119-many-distinct-hecke-systems-at-a-fixed-pair-and-power-growth-at-each-fixed-principal-parameter.md)。在固定的分裂参数与旋转角上强迫 ≫ log p/log log p 个不同复 Hecke 系统。固定分裂参数而让角在给定本原阶中变化则有 ≥√m p^{−o(1)} 个。适用于无极点的邻点及装饰，包括二次域重合分支的超额零。

- **R2119-excess-central-orders-at-all-original-points-outside-two-aligned-quadratic-families**（已证明）：[完整证明](results/R2119-excess-central-orders-at-all-original-points-outside-two-aligned-quadratic-families.md)。所有大 p 原点除两个明确的二次域重合族外，强迫 ≫p² 对不可约 Artin 扭曲与指定主系列在中心的解析阶超出符号最低阶。包括二分歧、三分歧和野惯性可消去的重合情形。

- **R2119-every-ring-class-system-and-every-admissible-rotation-at-the-same-abundant-auxiliary-primes**（已证明）：[完整证明](results/R2119-every-ring-class-system-and-every-admissible-rotation-at-the-same-abundant-auxiliary-primes.md)。p≡3 mod4 有真极时，在同一大批满像 d 上同时指定任一 Gross 的 d 环类系统与任一允许原旋转，均有真实 U_d 非平凡秩。平方整除、Burgess 短平方与先选逆共轭的局部特征消去阶间互素条件。

- **R2119-simultaneous-nonvanishing-for-a-prescribed-quadratic-twist-on-one-auxiliary-isogeny-tree**（已证明）：[完整证明](results/R2119-simultaneous-nonvanishing-for-a-prescribed-quadratic-twist-on-one-auxiliary-isogeny-tree.md)。任意实际二标或其乘原 Cartan 号，指定高斯大角和 p 正规化子号。所有外歧素同时压回球面，仅在一个高斯惰性辅助素添层，取得 4ℓ^a p² 上三个指定扭中心非零和原点非零微分。±8 扭迫 a 奇。

## 当前缺口和工作文件

同一 K 上的有理形式分类还没有给出其数量的绝对上界。R1884 的更大分裂域形式未计入这个集合。

研究跨族最小有理同源次数的分布和同一主极化族的深约化。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
