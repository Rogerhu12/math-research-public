# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：ab6b4fcae6628fcca86c2c798e0eade9f6b5d5b5。

## 近期已证明

- **R2119-an-off-diagonal-weil-sum-forces-primitive-rotations-at-a-pole-with-only-a-divisor-count-cost**（已证明）：[完整证明](results/R2119-an-off-diagonal-weil-sum-forces-primitive-rotations-at-a-pole-with-only-a-divisor-count-cost.md)。缺本原阶或环类商本原阶时，(∑a) log den J /p² ≪1+ω(p+1)，∑a 为平方根固定区间不同原始范数之和。Weil 型取非对角值，消掉恒等项和共同 Gauss 分母，范数高度无需 log p。对每个指定三标号同时成立。

- **R2119-almost-linearly-many-octic-cm-zeros-and-the-exact-adverse-cube-classes-at-three**（已证明）：[完整证明](results/R2119-almost-linearly-many-octic-cm-zeros-and-the-exact-adverse-cube-classes-at-three.md)。p≡1 mod4、非立方 J、实际 K≠Q(√−3)。任意 J 均有近线性多个高阶旋转强制八次 CM 中心零点。负号恰须 p≡5 mod12、旋转在 T[3] 非平凡，且 J≡−81 mod243 或 v₃J≥6 为三倍数而三进单位部为 ±2 mod9。前两类三进情形之外有 p^{3/2−o(1)} 个偶号二重零指标。

- **R2119-almost-linear-rotation-support-at-any-pole-by-one-complementary-minor**（已证明）：[完整证明](results/R2119-almost-linear-rotation-support-at-any-pole-by-one-complementary-minor.md)。对任意非整或整 J，每一系、每一系数嵌入的旋转权数和最大出现阶均 ≥p^{1−o(1)}；三标可逐取向及对换符号计。使用出现空间的一个非零主子式，遗漏的首行在每个共轭上同时贡献赋值，范数高度只付出现维数。

- **R2119-many-rotations-with-each-prescribed-restriction-to-the-six-torsion-with-or-without-a-pole**（已证明）：[完整证明](results/R2119-many-rotations-with-each-prescribed-restriction-to-the-six-torsion-with-or-without-a-pole.md)。无高度条件下，每个六挠限制（包括环类商）分别强制 ≫p^{σ−ε} 个权，按 p mod12=1,5,7,11 有 σ=3/4,1/2,1/2,1/5。独立非立方情形因此无条件强制八次 CM 族至少 p^{σ+1/2−o(1)} 个指标的偶号二重零。

- **R2119-tensor-squaring-many-unipotent-lines-forces-three-quarter-power-rotation-support-at-any-true-pole**（已证明）：[完整证明](results/R2119-tensor-squaring-many-unipotent-lines-forces-three-quarter-power-rotation-support-at-any-true-pole.md)。对任何原 K、任何 J、每个指定 CM 系统，每个系数嵌入的旋转权数和某已见阶均 ≥p^{3/4−ε}，三标可逐取向及对换符号计。任一真极上类群首行同余给约 √p 条线；Weil 张量平方换元后以三角投影作特征无关的秩估计。

- **R2119-even-sign-octic-cm-zeros-from-every-large-clean-rotation-over-an-independent-ternary-field**（已证明）：[完整证明](results/R2119-even-sign-octic-cm-zeros-from-every-large-clean-rotation-over-an-independent-ternary-field.md)。p≡1 mod4、非立方 J、原 K≠Q(√−3)。每个杀 T[6] 的大阶角与两种三次取向，在八次 CM 域上同全部 h(−3p) 个类扭的根号恒正。实高度占比有正下界时（含整 J）中心阶均≥2。另算其余两支的精确符号。

- **R2119-simultaneous-ternary-labels-at-every-large-rotation-and-the-rank-in-each-large-ring-subextension**（已证明）：[完整证明](results/R2119-simultaneous-ternary-labels-at-every-large-rotation-and-the-rank-in-each-large-ring-subextension.md)。实高度占比有正下界时（含整 J），每个大旋转同时出现两种三次取向与对换符号，含 3|m。在每个 d|[L₀:K]、d≥p^{1/2+ε} 的环类子域上得近 d 倍维数的秩，三标域包含于 L 时无需另扩域，否则合成后双倍。

- **R2119-the-binary-root-number-is-determined-by-the-odd-true-poles-and-the-norm-p-class-survives-at-every-original-point**（已证明）：[完整证明](results/R2119-the-binary-root-number-is-determined-by-the-odd-true-poles-and-the-norm-p-class-survives-at-every-original-point.md)。p≡5 mod8，带号 4p 的实际扭根号恰为 −(−1/P)，P 为奇宽奇极乘积。原二降的范数 p 类总存在。R2097 已排除两种野型，先前两套矩阵仅计算辅助扭。全部整 J 为负号，正号必有奇数个 3 mod4 奇宽极且 Selmer 维数≥3。

## 当前缺口和工作文件

剩余极点必须有足够多不同阶因子或稀疏的分裂素。两者还可同时存在，亦须排除全支撑。

代入固定区间计数的稀疏例外定理。继续消去 ω(p+1) 与实际无界域的损失。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端恢复后再次离线，使用远端稀疏检出续推。
