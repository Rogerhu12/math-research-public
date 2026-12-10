# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：c9dd2aca20042b14c31013c4b84642a33a843320。

## 近期已证明

- **R2119-an-independent-fourth-descent-sign-with-any-odd-number-of-pole-primes-and-a-prescribed-nonsingular-complementary-matrix**（已证明）：[完整证明](results/R2119-an-independent-fourth-descent-sign-with-any-odd-number-of-pole-primes-and-a-prescribed-nonsingular-complementary-matrix.md)。p≡5 mod8，固定 K、任奇数 m≥3 个真极参数。固定非退化余块可独立变动四次号，失败族的两侧 Sha 二主部精确，成功且原点存在时相邻有限商强制维数 m−1。

- **R2119-a-quartic-local-symbol-test-on-the-explicit-selmer-class-at-a-single-genuine-pole**（已证明）：[完整证明](results/R2119-a-quartic-local-symbol-test-on-the-explicit-selmer-class-at-a-single-genuine-pole.md)。p≡5 mod8、d=qR 的单奇宽极行，实际范数 p 类通过四降的必要条件化为实循环四次域上一条范数方程及 q 处两个 Hilbert 符号。直接在实际 K=Q√−R 上检验。

- **R2119-cubic-cross-ratios-and-forced-reduction-divisors-for-the-original-cartan-polarisations**（已证明）：[完整证明](results/R2119-cubic-cross-ratios-and-forced-reduction-divisors-for-the-original-cartan-polarisations.md)。每个原点在 ≫log p 个不同 q∤2p、v_q(J)≥0 处必须与不同 CM 序判别式及不同图极化的标记相撞，−p²<D<0，(D/p)=−1。三次域交比的单位秩和水平除子分解消去全部真极，并给原点的高斯权一值约束。

- **R2119-a-subpolynomial-exceptional-set-for-the-reciprocal-sum-of-distinct-primitive-quadratic-ideal-norms**（已证明）：[完整证明](results/R2119-a-subpolynomial-exceptional-set-for-the-reciprocal-sum-of-distinct-primitive-quadratic-ideal-norms.md)。固定辅助层上，任意 J 的本原阶及环类商本原阶同时出现。对任意 A>1/2，在 ω(p+1)≤c√log p/(loglog p)^A 时只余 O_{A,ε}(P^ε) 个可能例外素数 p∈[P,2P]。用抽稀筛和二次大筛估计不同原始范数。

- **R2119-a-single-original-prime-forces-full-rotation-support-at-almost-every-small-auxiliary-cm-level**（已证明）：[完整证明](results/R2119-a-single-original-prime-forces-full-rotation-support-at-almost-every-small-auxiliary-cm-level.md)。任意实际 p、J、K，取 d≤p^{1/3} 素数且 pd≡3 mod4。除 p^{o(1)} 个 d，层 (pd)²、域 Q√−pd 的整个类扭轨同时出现每个允许 p 旋转。共同范数中 a/d 的标签跨不同域也不重复，适用于整 J。

- **R2119-an-off-diagonal-weil-sum-forces-primitive-rotations-at-a-pole-with-only-a-divisor-count-cost**（已证明）：[完整证明](results/R2119-an-off-diagonal-weil-sum-forces-primitive-rotations-at-a-pole-with-only-a-divisor-count-cost.md)。缺本原阶或环类商本原阶时，(∑a) log den J /p² ≪1+ω(p+1)，∑a 为平方根固定区间不同原始范数之和。Weil 型取非对角值，消掉恒等项和共同 Gauss 分母，范数高度无需 log p。对每个指定三标号同时成立。

- **R2119-almost-linearly-many-octic-cm-zeros-and-the-exact-adverse-cube-classes-at-three**（已证明）：[完整证明](results/R2119-almost-linearly-many-octic-cm-zeros-and-the-exact-adverse-cube-classes-at-three.md)。p≡1 mod4、非立方 J、实际 K≠Q(√−3)。任意 J 均有近线性多个高阶旋转强制八次 CM 中心零点。负号恰须 p≡5 mod12、旋转在 T[3] 非平凡，且 J≡−81 mod243 或 v₃J≥6 为三倍数而三进单位部为 ±2 mod9。前两类三进情形之外有 p^{3/2−o(1)} 个偶号二重零指标。

- **R2119-almost-linear-rotation-support-at-any-pole-by-one-complementary-minor**（已证明）：[完整证明](results/R2119-almost-linear-rotation-support-at-any-pole-by-one-complementary-minor.md)。对任意非整或整 J，每一系、每一系数嵌入的旋转权数和最大出现阶均 ≥p^{1−o(1)}；三标可逐取向及对换符号计。使用出现空间的一个非零主子式，遗漏的首行在每个共轭上同时贡献赋值，范数高度只付出现维数。

## 当前缺口和工作文件

通过四次检验仅保证配对退化。全模扭正秩仍是必要条件。

把变极的四次号改写为变 K 时共同的 Frobenius 检验。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端恢复后再次离线，使用远端稀疏检出续推。
