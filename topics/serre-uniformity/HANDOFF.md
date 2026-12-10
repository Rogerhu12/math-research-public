# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：b37ad3ce226096597615e23630574bc237293887。

## 近期已证明

- **R2119-a-fourth-power-radical-for-a-rational-cube-with-an-independent-actual-cartan-field**（已证明）：[完整证明](results/R2119-a-fourth-power-radical-for-a-rational-cube-with-an-independent-actual-cartan-field.md)。若 J=t³，三挠四线的实际二次域 L 与原 K 不同，则不计类数，rad(6D_K D_L)≫P^{4−ε}，P 可取同一 K 全部深度积。K 为 Eisenstein 域时更有 |D_L|≫P^{8−ε}。

- **R2119-a-weight-one-toric-zero-count-at-the-exceptional-twelfth-order**（已证明）：[完整证明](results/R2119-a-weight-one-toric-zero-count-at-the-exceptional-twelfth-order.md)。p≡3 mod 4 且原 p 惯性在旋转群中指数三时，十二阶以 D₈ 降为权一扭的类群族，p 处均未歧。以全部 CM 标记的零点数强制 |D_K|U₀V_C^{[p≡3 mod 8]}≫p^{1/4−ε}。不限制任何极点。另给带二标的互补范围。

- **R2119-the-original-cubic-partition-character-and-the-fourth-power-of-every-noneisenstein-same-field-level**（已证明）：[完整证明](results/R2119-the-original-cubic-partition-character-and-the-fourth-power-of-every-noneisenstein-same-field-level.md)。任意类数、K 非 Eisenstein 且 J 非有理立方，同域全层积 P 必有 |D_K|∏_{q≥5,3∤v_qJ}q≫P^{4−ε}。删尽所选系数素后的正接触与分母总根积 ≫P^{3−ε}。不限制极点数或判别式。

- **R2119-an-absolute-two-selmer-matrix-in-the-real-two-division-field-for-any-number-of-pole-primes**（已证明）：[完整证明](results/R2119-an-absolute-two-selmer-matrix-in-the-real-two-division-field-for-any-number-of-pole-primes.md)。带号 4p 投影在任意奇数个指定真极的整个二次 Cassels 矩阵，由 Q(√p) 中的单位、理想生成元及剩余符号绝对给出，无需参考二扭或未知模形式系数。非奇异即排除原点。

- **R2119-variation-of-the-entire-binary-cassels-matrix-at-a-fixed-set-of-true-pole-candidates**（已证明）：[完整证明](results/R2119-variation-of-the-entire-binary-cassels-matrix-at-a-fixed-set-of-true-pole-candidates.md)。固定任意奇数个候选真极，带号 4p 的整个二次 Cassels 矩阵随正接触集的变化由二次剩余符号显式给出。非奇异即排除原点；任意交替矩阵均可由二扭实现。

- **R2119-two-euler-factors-and-a-binary-mismatch-on-a-common-actual-eisenstein-companion**（已证明）：[完整证明](results/R2119-two-euler-factors-and-a-binary-mismatch-on-a-common-actual-eisenstein-companion.md)。Eisenstein 真实共同伴侣且 V=1，伴侣二挠三次角色非平凡。若原二标域 F 不等于有理域或 M，得 UD≫P^{4−ε}；若 F=M 且两个非平凡二挠三次域不同，推广 R2114 到 U≫P^{4−ε}。

- **R2119-the-pole-columns-of-the-distinguished-cassels-row-and-the-exact-one-pole-two-selmer-group**（已证明）：[完整证明](results/R2119-the-pole-columns-of-the-distinguished-cassels-row-and-the-exact-one-pole-two-selmer-group.md)。带号 Steinberg 降层的同源 Selmer 群上，对任意奇数个指定真极，Cassels 配对的 p 行在 q_j 列的符号为 −(q_j/p)₄(−1)^{s_j}。一极时全二 Selmer 维数精确为 1 或 3。

- **R2119-the-dyadic-condition-removes-the-residue-modulo-eight-of-the-true-odd-pole**（已证明）：[完整证明](results/R2119-the-dyadic-condition-removes-the-residue-modulo-eight-of-the-true-odd-pole.md)。二处未分歧 Kummer 提升排掉有理因子 2，判别式排掉四次域的 χ_{−8} 分量。原真极 r₀≡7 mod 8 的二降判别推广至所有 r₀≡3 mod 4，两种模 p 极型均适用。

## 当前缺口和工作文件

仅余两域相同及外支撑无界。非立方 J 的对应目标是 K 为 Eisenstein 域。

把二、三挠的实际支撑比较用于同一外导子的非消失。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端恢复后再次离线，使用远端稀疏检出续推。
