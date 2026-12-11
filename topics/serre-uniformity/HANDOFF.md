# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：201c7532976289cbde57a609a925406876cc0f5e。

## 近期已证明

- **R2119-simultaneous-scalar-reduction-at-every-ordinary-ramified-prime-of-the-aligned-cube**（已证明）：[完整证明](results/R2119-simultaneous-scalar-reduction-at-every-ordinary-ramified-prime-of-the-aligned-cube.md)。重合立方族中，K 的每一个分歧素数 r 都满足 r≡1 mod 3 和 (−p/r)=1。若 r≡1 mod 4，三层同时标量迫使 r=a²+(6pb)²≥36p²+1。分母为 p 次幂且素因子模 3p 只能为 ±1。

- **R2119-dyadic-depth-and-an-explicit-wild-test-for-the-common-eisenstein-field**（已证明）：[完整证明](results/R2119-dyadic-depth-and-an-explicit-wild-test-for-the-common-eisenstein-field.md)。重合 K=D=M 的非立方剩余族在 2 处必须 v₂(u)=3、v₂(J)≥12，且射影惯性平凡；三处 p 野核由 (u−24)/(u+24) 的立方类精确给出，写成有理局部筛。

- **R2119-many-distinct-hecke-systems-at-a-fixed-pair-and-power-growth-at-each-fixed-principal-parameter**（已证明）：[完整证明](results/R2119-many-distinct-hecke-systems-at-a-fixed-pair-and-power-growth-at-each-fixed-principal-parameter.md)。在固定的分裂参数与旋转角上强迫 ≫ log p/log log p 个不同复 Hecke 系统。固定分裂参数而让角在给定本原阶中变化则有 ≥√m p^{−o(1)} 个。适用于无极点的邻点及装饰，包括二次域重合分支的超额零。

- **R2119-excess-central-orders-at-all-original-points-outside-two-aligned-quadratic-families**（已证明）：[完整证明](results/R2119-excess-central-orders-at-all-original-points-outside-two-aligned-quadratic-families.md)。所有大 p 原点除两个明确的二次域重合族外，强迫 ≫p² 对不可约 Artin 扭曲与指定主系列在中心的解析阶超出符号最低阶。包括二分歧、三分歧和野惯性可消去的重合情形。

- **R2119-every-ring-class-system-and-every-admissible-rotation-at-the-same-abundant-auxiliary-primes**（已证明）：[完整证明](results/R2119-every-ring-class-system-and-every-admissible-rotation-at-the-same-abundant-auxiliary-primes.md)。p≡3 mod4 有真极时，在同一大批满像 d 上同时指定任一 Gross 的 d 环类系统与任一允许原旋转，均有真实 U_d 非平凡秩。平方整除、Burgess 短平方与先选逆共轭的局部特征消去阶间互素条件。

- **R2119-simultaneous-nonvanishing-for-a-prescribed-quadratic-twist-on-one-auxiliary-isogeny-tree**（已证明）：[完整证明](results/R2119-simultaneous-nonvanishing-for-a-prescribed-quadratic-twist-on-one-auxiliary-isogeny-tree.md)。任意实际二标或其乘原 Cartan 号，指定高斯大角和 p 正规化子号。所有外歧素同时压回球面，仅在一个高斯惰性辅助素添层，取得 4ℓ^a p² 上三个指定扭中心非零和原点非零微分。±8 扭迫 a 奇。

- **R2119-prescribed-positive-central-zeros-from-the-two-opposite-ternary-directions-of-a-rational-cube**（已证明）：[完整证明](results/R2119-prescribed-positive-central-zeros-from-the-two-opposite-ternary-directions-of-a-rational-cube.md)。J=t³，K、M=Q(√−3)、三挠旋转域 K₃ 两两不同时，实际相对两条三同源方向在每个大阶主系列、原旋转组合给出正号四维诱导中心零。不要求有真极、二标独立或两标记场无交。

- **R2119-prescribed-split-parameters-and-excess-central-order-for-the-actual-binary-neighbours-of-every-original-point**（已证明）：[完整证明](results/R2119-prescribed-split-parameters-and-excess-central-order-for-the-actual-binary-neighbours-of-every-original-point.md)。不再要求真极。二标 S₃ 且符号域 D≠K 时，每个大阶分裂主系列与每个大阶原旋转组合都有精确 p² 本征形式超额零。D 虚则四维正号零，D 实则新四维正号或老负号超额。使用两个实际二邻点，其形式除子经两次校正保留 70 次项。

## 当前缺口和工作文件

单凭固定有限素数的条件不能排空这个族。需要同时用全部变化的分歧条件。

研究随域变化的环类限制和未分歧二、三层的传递。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
