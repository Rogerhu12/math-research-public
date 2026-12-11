# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：63d4cbd35550cf5efce7f041b72d041f1892f9b2。

## 近期已证明

- **R2119-the-single-discriminant-gross-factor-and-the-actual-auxiliary-steinberg-representation**（已证明）：[完整证明](results/R2119-the-single-discriminant-gross-factor-and-the-actual-auxiliary-steinberg-representation.md)。p≡3 mod4 单判别式 Gross 因子，任意正交角张量实际 d 邻点的增广表示后根号只乘 (−1/d) 的维数次方。满 d 且有大真极时取得真实新秩及单角 Fourier 限制。

- **R2119-four-actual-fixed-fields-for-either-full-auxiliary-quartic-type**（已证明）：[完整证明](results/R2119-four-actual-fixed-fields-for-either-full-auxiliary-quartic-type.md)。两类满像辅助四次型均为同一标记四个实际固定域的置换表示之有符号和，每项系数绝对值一。得到秩、Selmer 与局部因子的四域比较。

- **R2119-the-scalar-original-angle-detects-projective-wild-inertia-at-the-full-nonsplit-auxiliary-prime**（已证明）：[完整证明](results/R2119-the-scalar-original-angle-detects-projective-wild-inertia-at-the-full-nonsplit-auxiliary-prime.md)。p≡1、满像 d≡3 mod4 时，CM 形式与原一维权、辅助四次型的根号为正当且仅当 d 处射影野惯性平凡。逐个约化型化为原 J 判据。

- **R2119-even-central-zeros-selected-by-the-two-actual-quadratic-characters-on-the-binary-marking**（已证明）：[完整证明](results/R2119-even-central-zeros-selected-by-the-two-actual-quadratic-characters-on-the-binary-marking.md)。二标 δ 及其乘 Cartan 号 χ 的两个扭，每个匹配的高阶正则主系列都有中心零。根号只看 δ 的实号和所取扭的二部分歧。若两者恰一个在 2 歧，必有一整类逐型正号零。

- **R2119-positive-central-zeros-at-every-large-principal-series-and-every-clean-independent-rotation**（已证明）：[完整证明](results/R2119-positive-central-zeros-at-every-large-principal-series-and-every-clean-independent-rotation.md)。实际 K 不等于 Q(√−3) 且 J 非立方，层 9p² 及 36p² 各有 ≫p² 对指定主系列和实际旋转，逐对出现四维不可约 Artin 扭的正号中心零。含 2、3 处坏约化且 J 可在 3 处非立方。

- **R2119-every-prescribed-split-parameter-on-the-binary-marking-alone-and-almost-linearly-many-types-per-rotation**（已证明）：[完整证明](results/R2119-every-prescribed-split-parameter-on-the-binary-marking-alone-and-almost-linearly-many-types-per-rotation.md)。仅加二标，原旋转杀 T[3] 即够（2 惯性非三阶时无此限）。每个旋转或正规化子号命中近线性多个正规非 CM 型，逐个指定大阶分裂主系列和原点角，亦得精确层 4p 的 Steinberg。

- **R2119-the-binary-sign-forces-an-exact-level-four-times-p-squared-zero-at-every-original-point**（已证明）：[完整证明](results/R2119-the-binary-sign-forces-an-exact-level-four-times-p-squared-zero-at-every-original-point.md)。p≥53 时二标号 δ 在精确层 4p² 上有实际正秩和扭中心零。p>5500 可取正则主系列，根号等于 δ 的奇偶性乘以 2 处分歧校正，不限 δ 在 p 处分歧。

- **R2119-every-large-split-parameter-at-every-original-rotation-with-exact-reflection-and-cubic-choices**（已证明）：[完整证明](results/R2119-every-large-split-parameter-at-every-original-rotation-with-exact-reflection-and-cubic-choices.md)。分裂 Borel 与非分裂 Cartan 唯一分解，把左右整数筛分开。除有界小阶对，逐个指定主系列参数、原旋转、三标方向和可选二标均有非挠点。正规化子号仅须满足反射匹配。包括精确 9p 或 36p 的 Steinberg 支。

## 当前缺口和工作文件

同一辅助素的多层增长及无真极的统一控制尚需新的估计。

沿 d 的幂次邻域分离新表示并下推秩增长。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端仍离线，限流解除后使用远端稀疏检出恢复推送。
