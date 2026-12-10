# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：524720596c216a3b689d85f8604dfa8712a69173。

## 近期已证明

- **R2119-tensor-squaring-many-unipotent-lines-forces-three-quarter-power-rotation-support-at-any-true-pole**（已证明）：[完整证明](results/R2119-tensor-squaring-many-unipotent-lines-forces-three-quarter-power-rotation-support-at-any-true-pole.md)。对任何原 K、任何 J、每个指定 CM 系统，每个系数嵌入的旋转权数和某已见阶均 ≥p^{3/4−ε}，三标可逐取向及对换符号计。任一真极上类群首行同余给约 √p 条线；Weil 张量平方换元后以三角投影作特征无关的秩估计。

- **R2119-even-sign-octic-cm-zeros-from-every-large-clean-rotation-over-an-independent-ternary-field**（已证明）：[完整证明](results/R2119-even-sign-octic-cm-zeros-from-every-large-clean-rotation-over-an-independent-ternary-field.md)。p≡1 mod4、非立方 J、原 K≠Q(√−3)。每个杀 T[6] 的大阶角与两种三次取向，在八次 CM 域上同全部 h(−3p) 个类扭的根号恒正。实高度占比有正下界时（含整 J）中心阶均≥2。另算其余两支的精确符号。

- **R2119-simultaneous-ternary-labels-at-every-large-rotation-and-the-rank-in-each-large-ring-subextension**（已证明）：[完整证明](results/R2119-simultaneous-ternary-labels-at-every-large-rotation-and-the-rank-in-each-large-ring-subextension.md)。实高度占比有正下界时（含整 J），每个大旋转同时出现两种三次取向与对换符号，含 3|m。在每个 d|[L₀:K]、d≥p^{1/2+ε} 的环类子域上得近 d 倍维数的秩，三标域包含于 L 时无需另扩域，否则合成后双倍。

- **R2119-the-binary-root-number-is-determined-by-the-odd-true-poles-and-the-norm-p-class-survives-at-every-original-point**（已证明）：[完整证明](results/R2119-the-binary-root-number-is-determined-by-the-odd-true-poles-and-the-norm-p-class-survives-at-every-original-point.md)。p≡5 mod8，带号 4p 的实际扭根号恰为 −(−1/P)，P 为奇宽奇极乘积。原二降的范数 p 类总存在。R2097 已排除两种野型，先前两套矩阵仅计算辅助扭。全部整 J 为负号，正号必有奇数个 3 mod4 奇宽极且 Selmer 维数≥3。

- **R2119-the-actual-binary-sign-in-a-third-power-conductor-window-at-the-conductor-two-gross-factor**（已证明）：[完整证明](results/R2119-the-actual-binary-sign-in-a-third-power-conductor-window-at-the-conductor-two-gross-factor.md)。p≡3 mod8，θ 为原二标号去掉 p 的因子。若 θ(−1)=(−1)^b₂θ，则 cond θ≫p^{1/3−ε}，无实际商域、分母或支撑限制。进程均方经 Poisson 化为已证明的 Type I 估计。

- **R2119-a-type-i-bound-for-the-fourier-transform-of-the-split-quadratic-character**（已证明）：[完整证明](results/R2119-a-type-i-bound-for-the-fourier-transform-of-the-split-quadratic-character.md)。完成二标 Gross 平均需要的双线性估计。对 K 为 χ(x(x+1)) 归一傅里叶变换，在 MN²≥p^{1+δ} 的指定 Type I 范围有幂次节省。通过两族整数方程和所有扩域矩直接证明分层。

- **R2119-a-necessary-singular-residue-matrix-on-the-shifted-primes-of-a-positive-sign-integral-point**（已证明）：[完整证明](results/R2119-a-necessary-singular-residue-matrix-on-the-shifted-primes-of-a-positive-sign-integral-point.md)。辅助二扭 d=−8RU 在无奇宽极的候选参数上的对称剩余矩阵及 Selmer 判据。真实原点已由 R2097 的二进条件全部排除此支，见实际根号公式。

- **R2119-an-absolute-wild-cassels-matrix-and-simultaneous-quartic-exclusion-for-any-even-number-of-true-poles**（已证明）：[完整证明](results/R2119-an-absolute-wild-cassels-matrix-and-simultaneous-quartic-exclusion-for-any-even-number-of-true-poles.md)。辅助二扭 d=−8∏qᵢ 在正偶数个 3 mod4 极参数下的全交替矩阵和 Selmer 维数。真实原点已由 R2097 的二进条件全部排除此支，见实际根号公式。

## 当前缺口和工作文件

非整点大阶支撑不再依赖极点深度及 p+1 的因子数。仍未证明所有真极都迫使本原阶，也未排除这些高阶中心零。

用真极上分取向的强制大阶，在原八次 CM 系统中追踪所有外分歧型的根号。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端恢复后再次离线，使用远端稀疏检出续推。
