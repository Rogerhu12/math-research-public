# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：b19a67a3137b0e797e743c2690825b6fa7c0fe63。

## 近期已证明

- **R2119-positive-central-zeros-at-every-large-principal-series-and-every-clean-independent-rotation**（已证明）：[完整证明](results/R2119-positive-central-zeros-at-every-large-principal-series-and-every-clean-independent-rotation.md)。实际 K 不等于 Q(√−3) 且 J 非立方，层 9p² 及 36p² 各有 ≫p² 对指定主系列和实际旋转，逐对出现四维不可约 Artin 扭的正号中心零。含 2、3 处坏约化且 J 可在 3 处非立方。

- **R2119-every-prescribed-split-parameter-on-the-binary-marking-alone-and-almost-linearly-many-types-per-rotation**（已证明）：[完整证明](results/R2119-every-prescribed-split-parameter-on-the-binary-marking-alone-and-almost-linearly-many-types-per-rotation.md)。仅加二标，原旋转杀 T[3] 即够（2 惯性非三阶时无此限）。每个旋转或正规化子号命中近线性多个正规非 CM 型，逐个指定大阶分裂主系列和原点角，亦得精确层 4p 的 Steinberg。

- **R2119-the-binary-sign-forces-an-exact-level-four-times-p-squared-zero-at-every-original-point**（已证明）：[完整证明](results/R2119-the-binary-sign-forces-an-exact-level-four-times-p-squared-zero-at-every-original-point.md)。p≥53 时二标号 δ 在精确层 4p² 上有实际正秩和扭中心零。p>5500 可取正则主系列，根号等于 δ 的奇偶性乘以 2 处分歧校正，不限 δ 在 p 处分歧。

- **R2119-every-large-split-parameter-at-every-original-rotation-with-exact-reflection-and-cubic-choices**（已证明）：[完整证明](results/R2119-every-large-split-parameter-at-every-original-rotation-with-exact-reflection-and-cubic-choices.md)。分裂 Borel 与非分裂 Cartan 唯一分解，把左右整数筛分开。除有界小阶对，逐个指定主系列参数、原旋转、三标方向和可选二标均有非挠点。正规化子号仅须满足反射匹配。包括精确 9p 或 36p 的 Steinberg 支。

- **R2119-almost-linearly-many-non-cm-types-at-every-prescribed-rotation-on-the-original-ternary-marking**（已证明）：[完整证明](results/R2119-almost-linearly-many-non-cm-types-at-every-prescribed-rotation-on-the-original-ternary-marking.md)。满射影 p 层加三配对标记，可再加二标。每个指定旋转权或正规化子一维号，与每个三标方向同时在至少 p^{1−o(1)} 个不同正规非 CM 局部型上有实际非挠点。短整数投影及有理分母计数给下界，T₅ 剔除剩余 CM。

- **R2119-a-fixed-cubic-decoration-forces-a-rankin-zero-at-every-rational-point-of-the-nonsplit-normalizer-curve**（已证明）：[完整证明](results/R2119-a-fixed-cubic-decoration-forces-a-rankin-zero-at-every-rational-point-of-the-nonsplit-normalizer-curve.md)。p>37 的每个非椭圆非尖有理点加三配对，在精确 9p² 有实际三次特征的非挠分量和中心零。3 处挠阶整除 18；正号恰为 J 在 3 处立方。

- **R2119-a-fourth-power-bound-for-the-exterior-conductor-of-the-actual-cartan-twist-when-cross-ramification-is-odd**（已证明）：[完整证明](results/R2119-a-fourth-power-bound-for-the-exterior-conductor-of-the-actual-cartan-twist-when-cross-ramification-is-odd.md)。同一原曲线平衡实达层积 D≡3 mod4，θ 为所有 (−2/l)=−1 的实际商域乘积。若其导子中属于 D 且为 3 mod4 的素数个数为奇，则剥掉全部层素后的导子 ≫D^{1/4−ε}。尤其可比的 p≡5、q≡3 mod8 实达时 K_p=Q√−q 被排除。

- **R2119-large-arithmetic-multiplicities-at-almost-every-auxiliary-prime-and-their-descent-to-small-marking-fields**（已证明）：[完整证明](results/R2119-large-arithmetic-multiplicities-at-almost-every-auxiliary-prime-and-their-descent-to-small-marking-fields.md)。除 p^{o(1)} 个 d，层 (pd)² 的 CM 因子在 L_p 加两个有序 d 方向上秩≥h(−pd)b_p。满像 d 时每个正号二维角与 V_d 的外张量均出现在实际点，且 d≡1 时只加 4(d+1) 次域就有两倍秩。

## 当前缺口和工作文件

计数按局部型和旋转角，型内本征形式仍可能随旋转而变。

探索同一型内跨 Hecke 轨道的强制命中，另核对 Cartan 域与三标二次域重合时的单角。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端仍离线，限流解除后使用远端稀疏检出恢复推送。
