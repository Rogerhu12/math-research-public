# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：21a3360551028a0e585902662d5acab31d3da3be。

## 近期已证明

- **R2119-exact-conductor-four-p-squared-and-three-nonzero-centers-on-the-original-sign-marking**（已证明）：[完整证明](results/R2119-exact-conductor-four-p-squared-and-three-nonzero-centers-on-the-original-sign-marking.md)。取两个奇 theta 特征，精确层 4p² 的二标 sign、N 不变商在实际点有非零微分及三个中心非零。角阶二时有四个标准中心；另有换成原 δ 的局部根号检验。

- **R2119-removing-the-dyadic-conductor-of-the-original-reflected-period-on-the-three-isogeny-tree**（已证明）：[完整证明](results/R2119-removing-the-dyadic-conductor-of-the-original-reflected-period-on-the-three-isogeny-tree.md)。沿三同源树可消去全部 2 部。两个正规化子号分别得到精确 3^a p²、a 为正奇数、三个中心非零且原标记微分非零。

- **R2119-opposite-normalizer-signs-and-two-large-angular-rankin-centers-on-the-original-negative-line**（已证明）：[完整证明](results/R2119-opposite-normalizer-signs-and-two-large-angular-rankin-centers-on-the-original-negative-line.md)。原点高斯权一系统可以取相反正规化子号，同一中心特征。负号线有精确奇部 p² 的原点非零微分和两个高阶角中心非零。

- **R2119-three-nonzero-central-values-on-the-original-normalizer-quotient-from-gaussian-weight-one**（已证明）：[完整证明](results/R2119-three-nonzero-central-values-on-the-original-normalizer-quotient-from-gaussian-weight-one.md)。原图的高斯权一系统和对偶相乘，强迫 N 不变、原点微分非零且三个中心非零。p 惰性时奇部精确 p²；两共轭输入在两类 p 均给精确奇部与两个大角中心。

- **R2119-the-exact-adjacent-hasse-defect-and-a-nonzero-wild-case-at-every-level-from-four-onward**（已证明）：[完整证明](results/R2119-the-exact-adjacent-hasse-defect-and-a-nonzero-wild-case-at-every-level-from-four-onward.md)。相邻同源格模 2^n 的一二次 Hasse 核有精确 0 或 C₂ 判据，举出与实际野分支局部条件相容且每层非零的扭。

- **R2119-the-exact-signed-two-adic-index-and-an-explicit-mod-four-character-on-the-adjacent-lattice**（已证明）：[完整证明](results/R2119-the-exact-signed-two-adic-index-and-an-explicit-mod-four-character-on-the-adjacent-lattice.md)。p≡5 mod8 的符号系统在指定格上，扭 D 在 −1、2、p 生成的平方类群中时 2 进像指数 12，否则为 6。邻格给出显式模四特征。

- **R2119-positive-signs-and-genuine-mordell-weil-growth-in-every-deep-auxiliary-neighbor-layer**（已证明）：[完整证明](results/R2119-positive-signs-and-genuine-mordell-weil-growth-in-every-deep-auxiliary-neighbor-layer.md)。同一原曲线的深层 d 邻点表示对所有正交角均给正号。满像 d 且 d^b<q−1、有真极 q 时，每层 Gross 实际新秩至少 2h 乘新增方向数，含 PSL 交域。

- **R2119-the-single-discriminant-gross-factor-and-the-actual-auxiliary-steinberg-representation**（已证明）：[完整证明](results/R2119-the-single-discriminant-gross-factor-and-the-actual-auxiliary-steinberg-representation.md)。p≡3 mod4 单判别式 Gross 因子，任意正交角张量实际 d 邻点的增广表示后根号只乘 (−1/d) 的维数次方。满 d 且有大真极时取得真实新秩及单角 Fourier 限制。

## 当前缺口和工作文件

微分在复数上非零还不说明在原点的任一指定约化处是单位。

把高斯乘积放进饱和的整微分格，应用形式浸入。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端仍离线，限流解除后使用远端稀疏检出恢复推送。
