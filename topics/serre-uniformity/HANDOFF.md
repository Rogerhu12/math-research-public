# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：067a1d9c9f6b71429f76f592370a6ad30e122f17。

## 近期已证明

- **R2119-every-large-split-parameter-at-every-original-rotation-with-exact-reflection-and-cubic-choices**（已证明）：[完整证明](results/R2119-every-large-split-parameter-at-every-original-rotation-with-exact-reflection-and-cubic-choices.md)。分裂 Borel 与非分裂 Cartan 唯一分解，把左右整数筛分开。除有界小阶对，逐个指定主系列参数、原旋转、三标方向和可选二标均有非挠点。正规化子号仅须满足反射匹配。包括精确 9p 或 36p 的 Steinberg 支。

- **R2119-almost-linearly-many-non-cm-types-at-every-prescribed-rotation-on-the-original-ternary-marking**（已证明）：[完整证明](results/R2119-almost-linearly-many-non-cm-types-at-every-prescribed-rotation-on-the-original-ternary-marking.md)。满射影 p 层加三配对标记，可再加二标。每个指定旋转权或正规化子一维号，与每个三标方向同时在至少 p^{1−o(1)} 个不同正规非 CM 局部型上有实际非挠点。短整数投影及有理分母计数给下界，T₅ 剔除剩余 CM。

- **R2119-a-fixed-cubic-decoration-forces-a-rankin-zero-at-every-rational-point-of-the-nonsplit-normalizer-curve**（已证明）：[完整证明](results/R2119-a-fixed-cubic-decoration-forces-a-rankin-zero-at-every-rational-point-of-the-nonsplit-normalizer-curve.md)。p>37 的每个非椭圆非尖有理点加三配对，在精确 9p² 有实际三次特征的非挠分量和中心零。3 处挠阶整除 18；正号恰为 J 在 3 处立方。

- **R2119-a-fourth-power-bound-for-the-exterior-conductor-of-the-actual-cartan-twist-when-cross-ramification-is-odd**（已证明）：[完整证明](results/R2119-a-fourth-power-bound-for-the-exterior-conductor-of-the-actual-cartan-twist-when-cross-ramification-is-odd.md)。同一原曲线平衡实达层积 D≡3 mod4，θ 为所有 (−2/l)=−1 的实际商域乘积。若其导子中属于 D 且为 3 mod4 的素数个数为奇，则剥掉全部层素后的导子 ≫D^{1/4−ε}。尤其可比的 p≡5、q≡3 mod8 实达时 K_p=Q√−q 被排除。

- **R2119-large-arithmetic-multiplicities-at-almost-every-auxiliary-prime-and-their-descent-to-small-marking-fields**（已证明）：[完整证明](results/R2119-large-arithmetic-multiplicities-at-almost-every-auxiliary-prime-and-their-descent-to-small-marking-fields.md)。除 p^{o(1)} 个 d，层 (pd)² 的 CM 因子在 L_p 加两个有序 d 方向上秩≥h(−pd)b_p。满像 d 时每个正号二维角与 V_d 的外张量均出现在实际点，且 d≡1 时只加 4(d+1) 次域就有两倍秩。

- **R2119-the-determinant-paired-original-angles-and-the-positive-sign-at-every-full-split-auxiliary-quartic-type**（已证明）：[完整证明](results/R2119-the-determinant-paired-original-angles-and-the-positive-sign-at-every-full-split-auxiliary-quartic-type.md)。满像辅助素 d、pd≡3 mod4。四次型 V_d 与原角、CM 形式的张量在 determinant 与 genus 扭下相同。p≡3 时任一原角均正号且整延拓；p≡1、d∤p+1 时每个二维原角均正号，已含 d 处分歧。

- **R2119-a-two-primary-hasse-principle-on-the-adjacent-isogenous-factor-for-all-the-moving-shift-and-integral-dyadic-families**（已证明）：[完整证明](results/R2119-a-two-primary-hasse-principle-on-the-adjacent-isogenous-factor-for-all-the-moving-shift-and-integral-dyadic-families.md)。带号相邻同源因子的二幂挠点，在 v₂d 偶、含惰性 3 mod4 歧素或无奇支撑时各层 H¹ 与 H² 满足 Hasse 原理。其余层至多一维，涵盖前述所有四降密度族的两侧。

- **R2119-simultaneous-cm-rotation-orders-on-every-balanced-set-of-exceptional-primes-and-a-rational-rank-obstruction**（已证明）：[完整证明](results/R2119-simultaneous-cm-rotation-orders-on-every-balanced-set-of-exceptional-primes-and-a-rational-rank-obstruction.md)。实达层积 D≡3 mod4 且最大素因数≤D^{1−δ} 时，Q√−D 的整轨同时实现所有允许的旋转阶元组，无辅助素数例外。所有平凡旋转线下降到真实扭 θ=∏_{(−2/ℓ)=−1}χ_{Kℓ}，强制有理秩至少 h(−D)。非单位 Fourier 指标用局部未歧扭的行列式计算。

## 当前缺口和工作文件

逐个局部型仍未指定型内的 Hecke 本征形式，四次参数另可能来自 CM。

把每个局部型内的原点投影同解析正号、独立非消失比较。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端仍离线，限流解除后使用远端稀疏检出恢复推送。
