# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：43d2e2641afac4557f5b78503717c2a665cf2bcf。

## 近期已证明

- **R2119-gaussian-eisenstein-depths-and-all-other-attained-normalizer-quotients**（已证明）：[完整证明](results/R2119-gaussian-eisenstein-depths-and-all-other-attained-normalizer-quotients.md)。同曲线上有一个足够大的高斯或 Eisenstein 层时，所有不同实际商域的层合积 Q 有效 ≪V^{1/2+ε}。高斯主积 P 时，删掉全部所选商域的系数素，外部根积仍 ≫(PQ)^{1/5−ε}；活跃时有更强幂界。

- **R2119-centered-ideal-character-sums-in-quartic-cm-fields-with-an-imaginary-quadratic-subfield**（已证明）：[完整证明](results/R2119-centered-ideal-character-sums-in-quartic-cm-fields-with-an-imaginary-quadratic-subfield.md)。含虚二次子域的固定四次 CM 域，除固定有界部分外无平方因子的真实理想导子 Q，任意有限阶非主角色在 X≥Q^{1/4+ε} 的光滑理想和有有效幂消去。允许分裂上一侧，给定相对判别式上界时一致。

- **R2119-centered-gaussian-character-sums-and-the-full-external-contact-radical**（已证明）：[完整证明](results/R2119-centered-gaussian-character-sums-and-the-full-external-contact-radical.md)。高斯实际层积 P、U>1 时有效 UV≫P^{exp(2/3)+√e−ε}，每种情形删尽所选系数素的外部根积均有效 ≫P²。另证固定虚二次域上按实际理想导子衡量的四分之一次短和界。

- **R2119-balanced-norm-ideals-at-the-imaginary-dyadic-cubic**（已证明）：[完整证明](results/R2119-balanced-norm-ideals-at-the-imaginary-dyadic-cubic.md)。高斯实际层积 P、U=1 时，二标符号判别式 D 有效 ≫P² exp(c log log P log log log P)，c<1/log 2。至多一个可能的虚二次域外有效 ≫P³。移除所有所选系数素后仍有效 ≫P²。

- **R2119-every-fixed-rotation-subgroup-character-at-one-cusp-heading-in-every-principal-series**（已证明）：[完整证明](results/R2119-every-fixed-rotation-subgroup-character-at-one-cusp-heading-in-every-principal-series.md)。对每个固定 h 和充分大的 p，在真极点，任意指定主系列或 Steinberg 型对 T[h] 每个指定角色均有支撑，诱导角色的阶完全不限。界原则上有效。T[6] 的平凡角色可同时消去外部二、三旋转惯性。

- **R2119-a-gaussian-contact-forces-a-steinberg-system-of-exact-level-9p**（已证明）：[完整证明](results/R2119-a-gaussian-contact-forces-a-steinberg-system-of-exact-level-9p.md)。p≡3 mod 4 且 K 在某 q≥5 歧。三配对点强制精确 9p 层、模二半单平凡的 Steinberg 系统。非立方 J 时实际三次诱导中心零的正号等价于 J 在 Q₃ 为立方。立方 J 时有正有理秩，正号等价于 3|D_K。

- **R2119-a-binary-cusp-or-gaussian-specialization-forces-a-steinberg-system-of-level-4p**（已证明）：[完整证明](results/R2119-a-binary-cusp-or-gaussian-specialization-forces-a-steinberg-system-of-level-4p.md)。p≡1 mod 4，真极点或实际 K 在某 q≥5 分歧。二标符号点强制精确 4p 层 Steinberg 系统，模二半单平凡，δκ_p 扭有正有理秩。p≡5 mod 8 时 a_p=−1 且确定四元数特征函数每个超奇异类皆为二进单位。

- **R2119-positive-powers-for-both-the-moving-field-and-the-missing-rotation-index**（已证明）：[完整证明](results/R2119-positive-powers-for-both-the-moving-field-and-the-missing-rotation-index.md)。在惰二三惯、δ 二处未歧、p≡3 mod 8 下，实际 |D_K|≤p^{1/1000}、(p+1)/m≤p^{3/100} 且满三部时外导子范数必大于 p^{1/32}，若还满二部则 U_{≠p} S_odd ≫p^{1/64}。逐幂正乘积和变域理想短和给出统一正幂范围。

- **R2119-a-moving-rotation-field-and-exact-cancellation-of-positive-odd-shifted-contacts**（已证明）：[完整证明](results/R2119-a-moving-rotation-field-and-exact-cancellation-of-positive-odd-shifted-contacts.md)。前述非消失允许任意实际惰二 K 及角指数 ≤exp(A log p/(loglog p)²)。二处三惯、δ 未歧、p≡3 mod 8，已见满二三部角时，外正非三支撑与奇极根积 ≫p^{1/64}。全部正奇阶 1728 接触恰抵消。有真极且 ω(p+1) 有界时自动有该角。

- **R2119-nonvanishing-on-the-gross-class-and-rotation-family-and-the-actual-conductor**（已证明）：[完整证明](results/R2119-nonvanishing-on-the-gross-class-and-rotation-family-and-the-actual-conductor.md)。p≡3 mod 8，固定类数一、惰二的原 K。二处三惯、δ 未歧且已见有界指数满三部角时，典范环类与原旋转的正号双平均非零，强制二标乘积特征的 2p 外导子范数 >p^{1/32}。有真极且 ω(p+1) 有界时，正三接触与奇移位外根积 ≫p^{1/64}。

## 当前缺口和工作文件

转向单个变化商域，在实际曲线上寻求与其外部接触增长不相容的上界。

类数 2、3、4 已排除；类数一和至少五未全清。非挠投影及中心乘积零仍需在实际激活的同一系统上给出足够的消失或非零定理。极点同余尚不能排除全部分母。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)，证明路径如上。
