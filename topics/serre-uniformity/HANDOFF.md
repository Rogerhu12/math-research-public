# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：79db9fb6d35d864d73463e4c8d4c8013be659784。

## 近期已证明

- **R2119-a-fourth-power-bound-for-the-exterior-conductor-of-the-actual-cartan-twist-when-cross-ramification-is-odd**（已证明）：[完整证明](results/R2119-a-fourth-power-bound-for-the-exterior-conductor-of-the-actual-cartan-twist-when-cross-ramification-is-odd.md)。同一原曲线平衡实达层积 D≡3 mod4，θ 为所有 (−2/l)=−1 的实际商域乘积。若其导子中属于 D 且为 3 mod4 的素数个数为奇，则剥掉全部层素后的导子 ≫D^{1/4−ε}。尤其可比的 p≡5、q≡3 mod8 实达时 K_p=Q√−q 被排除。

- **R2119-large-arithmetic-multiplicities-at-almost-every-auxiliary-prime-and-their-descent-to-small-marking-fields**（已证明）：[完整证明](results/R2119-large-arithmetic-multiplicities-at-almost-every-auxiliary-prime-and-their-descent-to-small-marking-fields.md)。除 p^{o(1)} 个 d，层 (pd)² 的 CM 因子在 L_p 加两个有序 d 方向上秩≥h(−pd)b_p。满像 d 时每个正号二维角与 V_d 的外张量均出现在实际点，且 d≡1 时只加 4(d+1) 次域就有两倍秩。

- **R2119-the-determinant-paired-original-angles-and-the-positive-sign-at-every-full-split-auxiliary-quartic-type**（已证明）：[完整证明](results/R2119-the-determinant-paired-original-angles-and-the-positive-sign-at-every-full-split-auxiliary-quartic-type.md)。满像辅助素 d、pd≡3 mod4。四次型 V_d 与原角、CM 形式的张量在 determinant 与 genus 扭下相同。p≡3 时任一原角均正号且整延拓；p≡1、d∤p+1 时每个二维原角均正号，已含 d 处分歧。

- **R2119-a-two-primary-hasse-principle-on-the-adjacent-isogenous-factor-for-all-the-moving-shift-and-integral-dyadic-families**（已证明）：[完整证明](results/R2119-a-two-primary-hasse-principle-on-the-adjacent-isogenous-factor-for-all-the-moving-shift-and-integral-dyadic-families.md)。带号相邻同源因子的二幂挠点，在 v₂d 偶、含惰性 3 mod4 歧素或无奇支撑时各层 H¹ 与 H² 满足 Hasse 原理。其余层至多一维，涵盖前述所有四降密度族的两侧。

- **R2119-simultaneous-cm-rotation-orders-on-every-balanced-set-of-exceptional-primes-and-a-rational-rank-obstruction**（已证明）：[完整证明](results/R2119-simultaneous-cm-rotation-orders-on-every-balanced-set-of-exceptional-primes-and-a-rational-rank-obstruction.md)。实达层积 D≡3 mod4 且最大素因数≤D^{1−δ} 时，Q√−D 的整轨同时实现所有允许的旋转阶元组，无辅助素数例外。所有平凡旋转线下降到真实扭 θ=∏_{(−2/ℓ)=−1}χ_{Kℓ}，强制有理秩至少 h(−D)。非单位 Fourier 指标用局部未歧扭的行列式计算。

- **R2119-exact-odd-conductor-and-a-quadratic-logarithmic-count-of-original-marked-gaussian-weight-one-values**（已证明）：[完整证明](results/R2119-exact-odd-conductor-and-a-quadratic-logarithmic-count-of-original-marked-gaussian-weight-one-values.md)。每个原图极化的高斯权一本原系角阶计数给同一标记下 ≫(log p)²/loglog p 个非零值。行列式扭使两同余类的奇导子均精确 p²，保留实际标记向量。

- **R2119-removing-the-own-prime-inertness-hypothesis-from-uniform-level-eight-openness-and-the-entire-two-power-hasse-principle**（已证明）：[完整证明](results/R2119-removing-the-own-prime-inertness-hypothesis-from-uniform-level-eight-openness-and-the-entire-two-power-hasse-principle.md)。带号 4p 系统的全部有理二扭均有模八开像与整座二幂挠点 H¹、H² 的 Hasse 原理，不再要求 p 惰。

- **R2119-full-original-rotation-support-at-almost-every-squarefree-auxiliary-level-below-the-original-prime**（已证明）：[完整证明](results/R2119-full-original-rotation-support-at-almost-every-squarefree-auxiliary-level-below-the-original-prime.md)。对任意固定 δ>0，所有 d≤p^{1−δ} 的奇无平方辅助层，(d,p+1)=1、pd≡3 mod4。除 p^{o(1)} 个 d，Q√−pd 上导子 √−pd 的全部类扭同时有每个允许的 p 旋转。分母有公因子时仍能控制首项标签相撞。

## 当前缺口和工作文件

负号及任意大外部导子尚开，单个孤立异常素数不能从多层平衡获得排除。

寻求单层上有内在正号的同类原点值投影，避免依赖第二个异常素。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端仍离线，限流解除后使用远端稀疏检出恢复推送。
