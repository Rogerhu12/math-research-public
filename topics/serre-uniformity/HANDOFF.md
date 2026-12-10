# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：b2adc5b5795a33bc2f9f0c6dd9c86ed9b9f0b075。

## 近期已证明

- **R2119-exact-fourth-descent-densities-on-the-genuine-wild-binary-twists-with-all-positive-sign-dyadic-types-in-one-argument**（已证明）：[完整证明](results/R2119-exact-fourth-descent-densities-on-the-genuine-wild-binary-twists-with-all-positive-sign-dyadic-types-in-one-argument.md)。d=−4QR、−8QR 的真实野二型与正奇型共用范数方余补，变一个移位歧素时全四次矩阵等分布。可另带固定惰性移位素。

- **R2119-an-exact-fourth-descent-density-for-every-fixed-list-of-signed-true-poles-with-one-moving-cartan-ramification-prime**（已证明）：[完整证明](results/R2119-an-exact-fourth-descent-density-for-every-fixed-list-of-signed-true-poles-with-one-moving-cartan-ramification-prime.md)。固定任意奇数个 3 mod4 真实极号候选，K=Q√−r 仅移动一个歧素。全部四下降交替矩阵在相容 r 中等分布，单极时四次检验正好排一半，可同时固定未歧辅助 Frobenius 条件。

- **R2119-uniform-level-eight-openness-and-a-hasse-principle-at-every-two-power-level-of-the-actual-signed-twist**（已证明）：[完整证明](results/R2119-uniform-level-eight-openness-and-a-hasse-principle-at-every-two-power-level-of-the-actual-signed-twist.md)。真实带号二扭的二进像包含模八主同余子群，指数 6 或 12。每个二幂层 H¹、H² 满足 Hasse 原理，Sha 类在全局 Weil–Châtelet 群逐层可除。

- **R2119-a-hasse-principle-for-the-full-four-torsion-module-of-every-signed-quadratic-twist**（已证明）：[完整证明](results/R2119-a-hasse-principle-for-the-full-four-torsion-module-of-every-signed-quadratic-twist.md)。带号 4p 系统的任意二扭四挠域次数 16，全局到全体局部在一、二次上同调中单射。四降类可再提升两层，暂不加局部 Kummer 条件。

- **R2119-an-independent-fourth-descent-sign-with-any-odd-number-of-pole-primes-and-a-prescribed-nonsingular-complementary-matrix**（已证明）：[完整证明](results/R2119-an-independent-fourth-descent-sign-with-any-odd-number-of-pole-primes-and-a-prescribed-nonsingular-complementary-matrix.md)。p≡5 mod8，固定 K、任奇数 m≥3 个真极参数。固定非退化余块可独立变动四次号，失败族的两侧 Sha 二主部精确，成功且原点存在时相邻有限商强制维数 m−1。

- **R2119-a-quartic-local-symbol-test-on-the-explicit-selmer-class-at-a-single-genuine-pole**（已证明）：[完整证明](results/R2119-a-quartic-local-symbol-test-on-the-explicit-selmer-class-at-a-single-genuine-pole.md)。p≡5 mod8、d=qR 的单奇宽极行，实际范数 p 类通过四降的必要条件化为实循环四次域上一条范数方程及 q 处两个 Hilbert 符号。直接在实际 K=Q√−R 上检验。

- **R2119-cubic-cross-ratios-and-forced-reduction-divisors-for-the-original-cartan-polarisations**（已证明）：[完整证明](results/R2119-cubic-cross-ratios-and-forced-reduction-divisors-for-the-original-cartan-polarisations.md)。每个原点在 ≫log p 个不同 q∤2p、v_q(J)≥0 处必须与不同 CM 序判别式及不同图极化的标记相撞，−p²<D<0，(D/p)=−1。三次域交比的单位秩和水平除子分解消去全部真极，并给原点的高斯权一值约束。

- **R2119-a-subpolynomial-exceptional-set-for-the-reciprocal-sum-of-distinct-primitive-quadratic-ideal-norms**（已证明）：[完整证明](results/R2119-a-subpolynomial-exceptional-set-for-the-reciprocal-sum-of-distinct-primitive-quadratic-ideal-norms.md)。固定辅助层上，任意 J 的本原阶及环类商本原阶同时出现。对任意 A>1/2，在 ω(p+1)≤c√log p/(loglog p)^A 时只余 O_{A,ε}(P^ε) 个可能例外素数 p∈[P,2P]。用抽稀筛和二次大筛估计不同原始范数。

## 当前缺口和工作文件

真实野型也留下四次退化的正密度参数。仍须由原点强迫更多局部独立条件。

研究不同实达层上相同极号所给的独立约束。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端恢复后再次离线，使用远端稀疏检出续推。
