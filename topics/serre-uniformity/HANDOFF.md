# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：aad17eec2e9ee7b9351f0b5fb1048bd2f01a7255。

## 近期已证明

- **R2119-an-octahedral-positive-series-charges-all-actual-quotients-at-once-for-every-noncube**（已证明）：[完整证明](results/R2119-an-octahedral-positive-series-charges-all-actual-quotients-at-once-for-every-noncube.md)。J 非有理立方时任意选取全部实际商域和层深，合积 P 迫正奇 1728 接触与非三倍零极的总根积 ≫P^{2−ε}；删尽所选系数素后仍 ≫P^{1−ε}。S₄ 的三维单项表示配平凡表示，复共轭使所有层同时付给同一整数。

- **R2119-simultaneous-depth-all-cm-rotations-and-one-curve-relative-rank-including-integral-invariants**（已证明）：[完整证明](results/R2119-simultaneous-depth-all-cm-rotations-and-one-curve-relative-rank-including-integral-invariants.md)。任意实达 p 若一个指定 CM 系统缺允许阶，则所有奇非裂深度合积 Λ 满足 Λ/p≪p^ε，包括整 J。每条曲线至多一个充分大 p 可缺阶。满支撑时剔去 T[6] 得只在 p 处分歧的 K 上循环商，类群导子 p，秩下界线性于其次数及 CM 维数之积。

- **R2119-the-original-binary-sign-alone-in-a-quarter-power-window-with-no-restriction-on-the-cartan-field**（已证明）：[完整证明](results/R2119-the-original-binary-sign-alone-in-a-quarter-power-window-with-no-restriction-on-the-cartan-field.md)。p≡3 mod 8，θ 为二标号 δ 去掉可能的 χ_{−p} 因子。若 θ(−1)=(−1)^{b₂(θ)}，必有 cond θ≫p^{1/4−ε}。使用二次多项式在外导子上的均方、模 p 平移及四次矩，无预设 K、极点、整性或角阶条件。

- **R2119-both-isogeny-selmer-groups-and-a-rank-zero-test-with-arbitrary-split-binary-support**（已证明）：[完整证明](results/R2119-both-isogeny-selmer-groups-and-a-rank-zero-test-with-arbitrary-split-binary-support.md)。在带号 Steinberg 真极二降中纳入任意多个 ℓ≡1 mod 4 且 (ℓ/p)=1 的二标分裂素，显式确定两侧同源 Selmer 群和 p 行。一极时给出直接可判的秩零排除。

- **R2119-a-fourth-power-radical-for-a-rational-cube-with-an-independent-actual-cartan-field**（已证明）：[完整证明](results/R2119-a-fourth-power-radical-for-a-rational-cube-with-an-independent-actual-cartan-field.md)。若 J=t³，三挠四线的实际二次域 L 与原 K 不同，则不计类数，rad(6D_K D_L)≫P^{4−ε}，P 可取同一 K 全部深度积。K 为 Eisenstein 域时更有 |D_L|≫P^{8−ε}。

- **R2119-a-weight-one-toric-zero-count-at-the-exceptional-twelfth-order**（已证明）：[完整证明](results/R2119-a-weight-one-toric-zero-count-at-the-exceptional-twelfth-order.md)。p≡3 mod 4 且原 p 惯性在旋转群中指数三时，十二阶以 D₈ 降为权一扭的类群族，p 处均未歧。以全部 CM 标记的零点数强制 |D_K|U₀V_C^{[p≡3 mod 8]}≫p^{1/4−ε}。不限制任何极点。另给带二标的互补范围。

- **R2119-the-original-cubic-partition-character-and-the-fourth-power-of-every-noneisenstein-same-field-level**（已证明）：[完整证明](results/R2119-the-original-cubic-partition-character-and-the-fourth-power-of-every-noneisenstein-same-field-level.md)。任意类数、K 非 Eisenstein 且 J 非有理立方，同域全层积 P 必有 |D_K|∏_{q≥5,3∤v_qJ}q≫P^{4−ε}。删尽所选系数素后的正接触与分母总根积 ≫P^{3−ε}。不限制极点数或判别式。

- **R2119-an-absolute-two-selmer-matrix-in-the-real-two-division-field-for-any-number-of-pole-primes**（已证明）：[完整证明](results/R2119-an-absolute-two-selmer-matrix-in-the-real-two-division-field-for-any-number-of-pole-primes.md)。带号 4p 投影在任意奇数个指定真极的整个二次 Cassels 矩阵，由 Q(√p) 中的单位、理想生成元及剩余符号绝对给出，无需参考二扭或未知模形式系数。非奇异即排除原点。

## 当前缺口和工作文件

已把任意 K、任意多不同商域和 Eisenstein 同域纳入共同约束。尚无原外支撑的无条件上界。

分离统一平方界中由正接触和非三宽极分别支付的部分，结合高度比较。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端恢复后再次离线，使用远端稀疏检出续推。
