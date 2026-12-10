# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：da07c12b1041a41057e7b27bf7313f1032c7fc13。

## 近期已证明

- **R2119-a-quarter-size-denominator-bound-from-the-actual-cubic-cm-row-for-arbitrary-rotation-field**（已证明）：[完整证明](results/R2119-a-quarter-size-denominator-bound-from-the-actual-cubic-cm-row-for-arbitrary-rotation-field.md)。任意实际 K、任意 p±1 分解，正号且 p>cη(1+R_J)^{1+η} 时，4 log den J ≤ p(p−1)log[p(p+1)/(p−1)]。非整时极点阶公因子不含 p²，其余 >37 异常素都小于 p/4。U,V 各自给二分之一界。

- **R2119-the-split-reference-cubic-support-bound-at-every-original-pole**（已证明）：[完整证明](results/R2119-the-split-reference-cubic-support-bound-at-every-original-pole.md)。p≡1 mod 3，m=(p−1)/2，L=2^{1+ω(m)} 且 √p>2^L(L+2) 时，任意旋转域、任一真极点均给原 1/J 的正号支撑界；k₂=M 时另含 1/U,1/V。二次剩余筛隔离唯一非零项，允许 ω(m) 随 p 增长。

- **R2119-a-cubic-support-bound-at-one-actual-pole-without-an-archimedean-threshold**（已证明）：[完整证明](results/R2119-a-cubic-support-bound-at-one-actual-pole-without-an-archimedean-threshold.md)。任意 K、有任一极点、p≡2 mod 3 且 ω(p+1)≤3 时，正号原 J（k₂=M 时另含 U,V）均迫 p ≪η (1+R_x)^{1+η}，无实值或额外深度门槛。真环面首项分解为范数圆 Fourier 和的平方，五的例外以 n/5 轨消除。

- **R2119-a-cubic-support-bound-for-the-actual-invariant-independent-of-the-rotation-field**（已证明）：[完整证明](results/R2119-a-cubic-support-bound-for-the-actual-invariant-independent-of-the-rotation-field.md)。任意实际 K，大实尖时原 J^{−ε} 的正号迫 p ≪η (1+R_J)^{1+η}；k₂=M 的 U,V 也各自成立。分裂 p 只平均单位直线，保留真实二、三处和指定半轨。

- **R2119-removing-the-actual-rotation-field-from-the-large-cusp-cm-comparison**（已证明）：[完整证明](results/R2119-removing-the-actual-rotation-field-from-the-large-cusp-cm-comparison.md)。任意实际 K、p 在固定 M=Q(√−3) 分裂或惰性，大实尖均迫 x=J^{−ε} 的整个指定 CM 半轨非零；k₂=M 时另得 U^{−ε},V^{−ε}。点域只需 A[6p],E[6]，不含原 p 标记要求。

- **R2119-both-original-integral-cardano-sides-have-positive-rational-rank**（已证明）：[完整证明](results/R2119-both-original-integral-cardano-sides-have-positive-rational-rank.md)。K=k₂=Q(√−3) 的任意原整点、所有充分大异常 p，两侧 A_{b/U} 与 A_{b/V} 的有理秩都正。最后 (2,9) 对由 U/b=3 立方类上的有界导子正号轨完全排除。四个原支撑分别获得独立近线性导子条件。

- **R2119-four-actual-cm-character-spaces-from-one-archimedean-cusp**（已证明）：[完整证明](results/R2119-four-actual-cm-character-spaces-from-one-archimedean-cusp.md)。K=k₂=Q(√−3) 原整点强制四个实际 CM 特征空间均非零：x=U,V 配 Ξθ，x=U/b,V/b 配 Ξθ⁻¹，指定本原半轨内每一 θ 均成立。通过同一有理同源种子、真实标记方向和共同周期链；非整大实尖亦给原标记公式。

- **R2119-the-two-true-torus-lines-and-a-uniform-cuspidal-first-coefficient**（已证明）：[完整证明](results/R2119-the-two-true-torus-lines-and-a-uniform-cuspidal-first-coefficient.md)。真实非分裂环面相对尖点任意。超尖类型中平凡及 ±2 倍环面权对固定非零加性线的投影，在指定本原半轨上平均为 (1+o(1))/(p+1)；给两种低三方向所需的多项式首项。

- **R2119-a-simultaneous-integral-period-lattice-for-the-full-level-cm-theta-rows**（已证明）：[完整证明](results/R2119-a-simultaneous-integral-period-lattice-for-the-full-level-cm-theta-rows.md)。对原 6p 层所需的 Eisenstein 二元 CM theta 行，给出同一 Manin 链的逐共轭公式与整周期多项式分母。若实际商给出共同链，所有共轭的指数小尖积分迫零；此步不预设原商与首项已取得。

- **R2119-positive-projective-zeros-including-cubes-with-ramified-common-rotation-field**（已证明）：[完整证明](results/R2119-positive-projective-zeros-including-cubes-with-ramified-common-rotation-field.md)。K≠Q(√−3) 时，每个杀 3 处野惯性的充分高阶射影特征都迫某个平凡中心 9p 新系统中心零。非立方为不可约正号；有理立方且 3 在 K 分歧时，两因子均正，含 K=K₃；3 不分歧的立方仍是两负号。

- **R2119-all-but-boundedly-many-full-weights-and-the-entire-projective-rotation**（已证明）：[完整证明](results/R2119-all-but-boundedly-many-full-weights-and-the-entire-projective-rotation.md)。完整 Cartan 群的每个阶超过绝对常数的权标，均在同一原标记某个 9p 超尖系统上给出非零对数，包括任意充分高阶的射影旋转。中心阶非二时还能取非 CM；不要求极点。

## 当前缺口和工作文件

在 Gaussian 实际旋转域处理四层的真实有号标记，分开原 J−1728 的两个方向；继续对同目标负号轨取得第二个独立点。

类数 2、3、4 已排除；类数一和至少五未全清。非挠投影及中心乘积零仍需在实际激活的同一系统上给出足够的消失或非零定理。极点同余尚不能排除全部分母。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)，证明路径如上。
