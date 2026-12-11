# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：4272abae154ba556d43af911714f607b1b177d9e。

## 近期已证明

- **R2119-every-ring-class-system-and-every-admissible-rotation-at-the-same-abundant-auxiliary-primes**（已证明）：[完整证明](results/R2119-every-ring-class-system-and-every-admissible-rotation-at-the-same-abundant-auxiliary-primes.md)。p≡3 mod4 有真极时，在同一大批满像 d 上同时指定任一 Gross 的 d 环类系统与任一允许原旋转，均有真实 U_d 非平凡秩。平方整除、Burgess 短平方与先选逆共轭的局部特征消去阶间互素条件。

- **R2119-simultaneous-nonvanishing-for-a-prescribed-quadratic-twist-on-one-auxiliary-isogeny-tree**（已证明）：[完整证明](results/R2119-simultaneous-nonvanishing-for-a-prescribed-quadratic-twist-on-one-auxiliary-isogeny-tree.md)。任意实际二标或其乘原 Cartan 号，指定高斯大角和 p 正规化子号。所有外歧素同时压回球面，仅在一个高斯惰性辅助素添层，取得 4ℓ^a p² 上三个指定扭中心非零和原点非零微分。±8 扭迫 a 奇。

- **R2119-prescribed-positive-central-zeros-from-the-two-opposite-ternary-directions-of-a-rational-cube**（已证明）：[完整证明](results/R2119-prescribed-positive-central-zeros-from-the-two-opposite-ternary-directions-of-a-rational-cube.md)。J=t³，K、M=Q(√−3)、三挠旋转域 K₃ 两两不同时，实际相对两条三同源方向在每个大阶主系列、原旋转组合给出正号四维诱导中心零。不要求有真极、二标独立或两标记场无交。

- **R2119-prescribed-split-parameters-and-excess-central-order-for-the-actual-binary-neighbours-of-every-original-point**（已证明）：[完整证明](results/R2119-prescribed-split-parameters-and-excess-central-order-for-the-actual-binary-neighbours-of-every-original-point.md)。不再要求真极。二标 S₃ 且符号域 D≠K 时，每个大阶分裂主系列与每个大阶原旋转组合都有精确 p² 本征形式超额零。D 虚则四维正号零，D 实则新四维正号或老负号超额。使用两个实际二邻点，其形式除子经两次校正保留 70 次项。

- **R2119-a-uniform-integral-relation-bound-on-arbitrary-projective-markings-by-two-unramified-hecke-correspondences**（已证明）：[完整证明](results/R2119-a-uniform-integral-relation-bound-on-arbitrary-projective-markings-by-two-unramified-hecke-correspondences.md)。任意有理非 CM 曲线，满射影标记及其正规商的逐分支零次挠关系，整数系数总长至少为几何指标的常数倍（固定两个层外素数）。依次用两次 Eichler–Shimura 消挠，最高同源次数项保证非零，不限制标记域或惯性。

- **R2119-excess-analytic-order-at-every-prescribed-regular-principal-form-using-the-actual-binary-neighbours-of-a-pole**（已证明）：[完整证明](results/R2119-excess-analytic-order-at-every-prescribed-regular-principal-form-using-the-actual-binary-neighbours-of-a-pole.md)。真极、二标 S₃ 且符号域与 K 不同。每个预先指定的高阶主系列 p² 新形式，至少 ≫√p 对旋转迫超额解析阶。二标虚时逐对四维正号至少二阶零；实号时或此或原负号至少三阶。无 J 立方或分裂域线性无交假设。

- **R2119-the-complete-wild-and-dyadic-corrections-for-every-ternary-rotation-in-the-independent-case**（已证明）：[完整证明](results/R2119-the-complete-wild-and-dyadic-corrections-for-every-ternary-rotation-in-the-independent-case.md)。K≠M、J 非立方，三标主系列去掉旋转洁净性限制。根号精确等于两项校正之积。3 处两野三次投影同核，2 处三惯且二标未歧。仅 ν 在 T[3] 非平凡时需要校正。

- **R2119-formal-immersion-and-uniqueness-in-each-matched-eisenstein-sign-disk**（已证明）：[完整证明](results/R2119-formal-immersion-and-uniqueness-in-each-matched-eisenstein-sign-disk.md)。Eisenstein Cartan 匹配的 j=0 sign 盘，q≥5 且 q∤p(p−(−1/p)) 时高斯平方商形式浸入；每个几何盘至多一个 Q(i) 点。用判别式三四元数序的邻点计数处理三阶稳定子。

## 当前缺口和工作文件

高维实际非可解方向的零与秩关系仍需另外分析。

比较所取同一主系统在整段辅助素的各层秩与函数方程符号。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
