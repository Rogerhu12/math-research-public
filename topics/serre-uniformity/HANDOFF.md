# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：ea00eaae6b09a62fdbb04041565fee833410bfaf。

## 近期已证明

- **R2119-a-polynomial-coprime-central-witness-and-the-fifth-target-without-any-base-rank-hypothesis**（已证明）：[完整证明](results/R2119-a-polynomial-coprime-central-witness-and-the-fifth-target-without-any-base-rank-hypothesis.md)。实际 K=M，任意变化 [zb]=x：去掉基曲线 Sel₂ 有界或中心非零的假设。第五靶解析秩一即有整点 rad(6x)≫p^δ 与任意分母调节子界，含坏二、任意类群。固定同余类的二扭一次矩给与 6x 互素、大小 S^{O(1)} 的中心非零辅助扭。

- **R2119-a-polynomial-lower-bound-for-the-varying-cubic-support-at-a-rank-one-fifth-eisenstein-target**（已证明）：[完整证明](results/R2119-a-polynomial-lower-bound-for-the-varying-cubic-support-at-a-rank-one-fifth-eisenstein-target.md)。实际 K=M，任意变动 x=[zb]，S=rad(6x)。整 J 时第五靶二进好且 Sel₂ 维一即有绝对 S≫p^δ。更一般基曲线二下降有界或中心值非零时，原解析秩一扭的 Reg≪S^A p^{7/8+ε}（p>S^A）。用全层周期、整环面求和与未分歧亏格特征控制变化的基曲线。

- **R2119-every-principal-series-lift-of-a-nonselfdual-residual-cusp-character-on-the-original-three-pairings**（已证明）：[完整证明](results/R2119-every-principal-series-lift-of-a-nonselfdual-residual-cusp-character-on-the-original-three-pairings.md)。任意实际 K、非整 J、n=pʰ：每个模三非自逆尖角色的全部 3^{v₃(p−1)} 个主系列提升，各有一个真实正秩新形式 f，层恰 9p^{2a}，a 为该角色导子指数。其原三标 Rankin 中心值消失；J 在 Q₃ 是立方时至少二阶。仅四阶剩余有 CM 可能。

- **R2119-fixed-heegner-curves-and-two-fixed-selmer-structures-for-every-original-eisenstein-cube-class**（已证明）：[完整证明](results/R2119-fixed-heegner-curves-and-two-fixed-selmer-structures-for-every-original-eisenstein-cube-class.md)。实际 K=M，任一固定 [zb]=x 的第五靶若解析秩一则 X≪ₓ,εp^{15/8+ε}log(2p(1+H))，故大整点必中心值与导数同零。二进好时两套固定 Selmer 结构和一个 Frobenius 行给精确二下降，含整点排除 [12]；[2] 则会迫使每个好 λ≥5 的 Sha 有可除余秩至少二。

- **R2119-the-original-three-pairings-on-linear-rank-hecke-components-at-a-pole-or-gaussian-ramification-prime**（已证明）：[完整证明](results/R2119-the-original-three-pairings-on-linear-rank-hecke-components-at-a-pole-or-gaussian-ramification-prime.md)。任意已达 n=pʰ，原三标配对的增广表示 V_J：真极点迫使定模曲线的三次新部分分别含至少 ⌊φ(n)/4⌋ 份 V_J 和 ⌈φ(n)/4⌉ 份 V_J⊗ε；原 K 在 q≥5 分歧则有 p^{h−1}(p−χ₄(p))/4 份 V_J⊗δ 及同数 V_J⊗ε。含立方 J，并指定全裂 Hecke 算子上的剩余系统。

- **R2119-two-selmer-residue-matrices-at-the-original-even-poles-of-a-signed-neighbor**（已证明）：[完整证明](results/R2119-two-selmer-residue-matrices-at-the-original-even-poles-of-a-signed-neighbor.md)。任意原旋转域、p≡5 mod 12：移去任意组非三倍偶阶真极，对初始两侧三同源 Selmer 群只做一次局部矩阵，必有 2(r₁+r₂)≤s₁+s₂+o₁+o₂−1。无极间立方假设；满秩方阵同时出现即矛盾。另给原 Frobenius 允许下可同时满秩的条件。

- **R2119-full-height-and-simultaneous-depth-from-any-one-bounded-gaussian-multiplicity**（已证明）：[完整证明](results/R2119-full-height-and-simultaneous-depth-from-any-one-bounded-gaussian-multiplicity.md)。实际 K=Q(i) 时任一非零偶角的重数 ≤R 即有全高 h(J)≪ᵣp²log(2p)，含三条有理靶和立方时另三条。保留双 diamond 符号、全部有限极；同一 p 深度恰一，同域另一素数幂 Q≪ᵣ√p log^{3/4}(2p)，全极阶含 p² 或整 J 时更强。

- **R2119-the-mod-two-hecke-algebra-supported-by-the-original-discriminant-twist-at-ramification-and-poles**（已证明）：[完整证明](results/R2119-the-mod-two-hecke-algebra-supported-by-the-original-discriminant-twist-at-ramification-and-poles.md)。任意实际 K 与全部已达层：在原判别式扭曲，真分歧与极点的分支点差由同一个 Hecke 理想消灭，给线性秩和每个指定奇阶模二剩余系统的正秩升举。单素层若两轨兼有，原点的 Hecke 秩至少 (p−1)/2 或 (p−3)/2，并同时约束旋转扭及两号乘积扭。

- **R2119-one-odd-congruence-determines-the-entire-cm-level-in-the-five-fields**（已证明）：[完整证明](results/R2119-one-odd-congruence-determines-the-entire-cm-level-in-the-five-fields.md)。五个固定奇 CM 域仅一条 E[p]≅B[p] 即迫有真极；不预设共同二标也有 E[m]≅B[m] 当且仅当 m∣N（全部极阶 gcd），原大异常素和深度恰为 N 的大素因子及其指数。若 J=t³ 则 d=11 全排，其余四域 t²+12t+144=3dz²，负号奇阶极另受模 12 限制。

- **R2119-an-actual-gaussian-half-contact-from-the-integral-analytic-derivative-of-a-congruent-number-curve**（已证明）：[完整证明](results/R2119-an-actual-gaussian-half-contact-from-the-integral-analytic-derivative-of-a-congruent-number-curve.md)。实际 K=Q(i)，平方分母、指定高斯侧二进指数为 2。若该侧 R 的素因子均 1 mod 8、pR 的二次非剩余图有奇数棵生成树，则整点有 R≫εp^{1/7−ε}，尤其排除 R=1。用同余数曲线的解析导数整性消去调节子；任意解析秩一的相应目标也有实尖估计。

- **R2119-the-fixed-fermat-quadratic-twist-excludes-the-cube-class-four-at-the-actual-integral-eisenstein-point**（已证明）：[完整证明](results/R2119-the-fixed-fermat-quadratic-twist-excludes-the-cube-class-four-at-the-actual-integral-eisenstein-point.md)。整 J、实际 K=M 时 [zb]=[4] 这一整支绝对排除，适用于 z=J 及可用的 U,V，无须 9∣p+1。第五有理靶为固定 Fermat 曲线的 p* 二扭；二下降与 CM 逆定理给解析秩一，辅助扭控制归一导数分母，得到 Reg≪εp^{7/8+ε} 和任意分母 X≪εp^{15/8+ε}log(2p(1+H))。

## 当前缺口和工作文件

在可变支撑的原五靶间联合二、三下降并利用同时的中心值及导数约束；检验能否从非整原三标强化各惯性型上指定系统的正号零值。

类数 2、3、4 已排除；类数一和至少五未全清。非挠投影及中心乘积零仍需在实际激活的同一系统上给出足够的消失或非零定理。极点同余尚不能排除全部分母。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)，证明路径如上。
