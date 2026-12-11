# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：1ce6e05f1cb6d212048a136f69a24ff8f641ff2b。

## 近期已证明

- **R2119-the-totally-real-cubic-neighbour-and-an-excess-order-alternative-for-positive-rational-cubes**（已证明）：[完整证明](results/R2119-the-totally-real-cubic-neighbour-and-an-excess-order-alternative-for-positive-rational-cubes.md)。正实 J>1728 为有理立方且二标 S₃ 时，用全实三次基变换比较实际秩。新四维正号中心至少二阶零，或老二面中心超出符号的最小阶；3 在 K 未歧时后者至少三阶。

- **R2119-all-cusps-of-the-binary-sign-curve-are-detected-by-the-gaussian-rank-zero-quotient**（已证明）：[完整证明](results/R2119-all-cusps-of-the-binary-sign-curve-are-detected-by-the-gaussian-rank-zero-quotient.md)。高斯秩零商在全部二标尖点形式浸入。若 J−1728 是正负有理平方则 J 必为整数。一般真极强迫同一个 4p² 新形式的标准和 −4 扭中心均非零、实际二标扭正秩且中心零。

- **R2119-positive-sign-irreducible-rankin-zeros-from-the-three-actual-two-isogeny-neighbours-of-a-cube**（已证明）：[完整证明](results/R2119-positive-sign-irreducible-rankin-zeros-from-the-three-actual-two-isogeny-neighbours-of-a-cube.md)。p>3000、J 立方、二分裂域 S₃ 且其二次域与 K 为不同虚二次域时，三个实际 2 邻点给出 9p² 非 CM 主系列扭四维不可约 Artin 表示的正号中心零。

- **R2119-integral-gaussian-squares-and-formal-immersion-at-the-original-matched-1728-disk**（已证明）：[完整证明](results/R2119-integral-gaussian-squares-and-formal-immersion-at-the-original-matched-1728-disk.md)。高斯权一整分离与自对偶平方给出 Q(i) 上秩零商的形式浸入。若原二标平方类 ±1，则排除 q≥5 且 q∤p(p+1) 的 Gaussian Cartan 匹配 1728 约化，含超奇异。

- **R2119-exact-conductor-four-p-squared-and-three-nonzero-centers-on-the-original-sign-marking**（已证明）：[完整证明](results/R2119-exact-conductor-four-p-squared-and-three-nonzero-centers-on-the-original-sign-marking.md)。取两个奇 theta 特征，精确层 4p² 的二标 sign、N 不变商在实际点有非零微分及三个中心非零。角阶二时有四个标准中心；另有换成原 δ 的局部根号检验。

- **R2119-removing-the-dyadic-conductor-of-the-original-reflected-period-on-the-three-isogeny-tree**（已证明）：[完整证明](results/R2119-removing-the-dyadic-conductor-of-the-original-reflected-period-on-the-three-isogeny-tree.md)。沿三同源树可消去全部 2 部。两个正规化子号分别得到精确 3^a p²、a 为正奇数、三个中心非零且原标记微分非零。

- **R2119-opposite-normalizer-signs-and-two-large-angular-rankin-centers-on-the-original-negative-line**（已证明）：[完整证明](results/R2119-opposite-normalizer-signs-and-two-large-angular-rankin-centers-on-the-original-negative-line.md)。原点高斯权一系统可以取相反正规化子号，同一中心特征。负号线有精确奇部 p² 的原点非零微分和两个高阶角中心非零。

- **R2119-three-nonzero-central-values-on-the-original-normalizer-quotient-from-gaussian-weight-one**（已证明）：[完整证明](results/R2119-three-nonzero-central-values-on-the-original-normalizer-quotient-from-gaussian-weight-one.md)。原图的高斯权一系统和对偶相乘，强迫 N 不变、原点微分非零且三个中心非零。p 惰性时奇部精确 p²；两共轭输入在两类 p 均给精确奇部与两个大角中心。

## 当前缺口和工作文件

秩比较只强迫一支超额零，尚未排除这两种可能。R2065 已排大 p 的二标 ±1，尖点新限制须使用一般 δ 的同因子结论。

转向一般 δ，比较同一因子上多种二次中心及其共轭轨道。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
