# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：052176e3c13d8a82424a8b84be1ff98934c4699e。

## 近期已证明

- **R2119-three-nonzero-central-values-on-the-original-normalizer-quotient-from-gaussian-weight-one**（已证明）：[完整证明](results/R2119-three-nonzero-central-values-on-the-original-normalizer-quotient-from-gaussian-weight-one.md)。原图的高斯权一系统和对偶相乘，强迫 N 不变、原点微分非零且三个中心非零。p 惰性时奇部精确 p²；两共轭输入在两类 p 均给精确奇部与两个大角中心。

- **R2119-the-exact-adjacent-hasse-defect-and-a-nonzero-wild-case-at-every-level-from-four-onward**（已证明）：[完整证明](results/R2119-the-exact-adjacent-hasse-defect-and-a-nonzero-wild-case-at-every-level-from-four-onward.md)。相邻同源格模 2^n 的一二次 Hasse 核有精确 0 或 C₂ 判据，举出与实际野分支局部条件相容且每层非零的扭。

- **R2119-the-exact-signed-two-adic-index-and-an-explicit-mod-four-character-on-the-adjacent-lattice**（已证明）：[完整证明](results/R2119-the-exact-signed-two-adic-index-and-an-explicit-mod-four-character-on-the-adjacent-lattice.md)。p≡5 mod8 的符号系统在指定格上，扭 D 在 −1、2、p 生成的平方类群中时 2 进像指数 12，否则为 6。邻格给出显式模四特征。

- **R2119-positive-signs-and-genuine-mordell-weil-growth-in-every-deep-auxiliary-neighbor-layer**（已证明）：[完整证明](results/R2119-positive-signs-and-genuine-mordell-weil-growth-in-every-deep-auxiliary-neighbor-layer.md)。同一原曲线的深层 d 邻点表示对所有正交角均给正号。满像 d 且 d^b<q−1、有真极 q 时，每层 Gross 实际新秩至少 2h 乘新增方向数，含 PSL 交域。

- **R2119-the-single-discriminant-gross-factor-and-the-actual-auxiliary-steinberg-representation**（已证明）：[完整证明](results/R2119-the-single-discriminant-gross-factor-and-the-actual-auxiliary-steinberg-representation.md)。p≡3 mod4 单判别式 Gross 因子，任意正交角张量实际 d 邻点的增广表示后根号只乘 (−1/d) 的维数次方。满 d 且有大真极时取得真实新秩及单角 Fourier 限制。

- **R2119-four-actual-fixed-fields-for-either-full-auxiliary-quartic-type**（已证明）：[完整证明](results/R2119-four-actual-fixed-fields-for-either-full-auxiliary-quartic-type.md)。两类满像辅助四次型均为同一标记四个实际固定域的置换表示之有符号和，每项系数绝对值一。得到秩、Selmer 与局部因子的四域比较。

- **R2119-the-scalar-original-angle-detects-projective-wild-inertia-at-the-full-nonsplit-auxiliary-prime**（已证明）：[完整证明](results/R2119-the-scalar-original-angle-detects-projective-wild-inertia-at-the-full-nonsplit-auxiliary-prime.md)。p≡1、满像 d≡3 mod4 时，CM 形式与原一维权、辅助四次型的根号为正当且仅当 d 处射影野惯性平凡。逐个约化型化为原 J 判据。

- **R2119-even-central-zeros-selected-by-the-two-actual-quadratic-characters-on-the-binary-marking**（已证明）：[完整证明](results/R2119-even-central-zeros-selected-by-the-two-actual-quadratic-characters-on-the-binary-marking.md)。二标 δ 及其乘 Cartan 号 χ 的两个扭，每个匹配的高阶正则主系列都有中心零。根号只看 δ 的实号和所取扭的二部分歧。若两者恰一个在 2 歧，必有一整类逐型正号零。

## 当前缺口和工作文件

二部水平和原二标曲线不一定匹配，三中心还未控制实际二次域。

分离正规化子反射负号以及原二标的精确局部型。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端仍离线，限流解除后使用远端稀疏检出恢复推送。
