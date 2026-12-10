# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：4cc29d9c11310b2cf111bca2dd1575bb1b1d0aee。

## 近期已证明

- **R2119-a-true-fourth-level-quadratic-twist-of-the-eisenstein-invariant-rows-at-a-bad-dyadic-target**（已证明）：[完整证明](results/R2119-a-true-fourth-level-quadratic-twist-of-the-eisenstein-invariant-rows-at-a-bad-dyadic-target.md)。实际 K=k₂=M、整 J，三个 x=J,J/b,Jb 分别在原两奇偶检验外，若 A_{4^k x} 在二处坏也有 p≪η(1+R_x)^{1+η}。取真实四级二扭，p≡5(12) 允许无界二幂阶行列式特征。v₂b≢2(3) 时三行至少两行无条件通过。

- **R2119-every-nontrivial-projective-gaussian-target-at-an-original-finite-or-infinite-cusp**（已证明）：[完整证明](results/R2119-every-nontrivial-projective-gaussian-target-at-an-original-finite-or-infinite-cusp.md)。实际 K=Q(i) 且 J 任有理数：在 S 的全部非零偶次 d 强制 κ_{b^{d−1}/Δ}Ξ^{−d} 点空间非零，J=t³ 另有乘 (t−12)² 的一套。统一有限、无限尖并以真实 diamond 定向；给三条原有理四次扭曲的正秩，原近线性条件扩至任意分母。

- **R2119-the-two-wild-primes-in-the-equianharmonic-numerator**（已证明）：[完整证明](results/R2119-the-two-wild-primes-in-the-equianharmonic-numerator.md)。2、3 的深接触同样有对齐估计 v_qJ≪log p。2 处 J 非立方、3 处 −16J 非立方即自动对齐。故正号公共零纤维的原分子中，所有非三倍赋值的完整素幂之积 ≤p^C，含野素数。 余下错位立方根 U 与分母 B 有 max(log U,log B)≫p；q∣U 分裂于 M 且 q≥5 须 4q≥p²。

- **R2119-a-polynomial-bound-for-the-aligned-equianharmonic-part-of-the-original-numerator**（已证明）：[完整证明](results/R2119-a-polynomial-bound-for-the-aligned-equianharmonic-part-of-the-original-numerator.md)。正号公共三次零纤维：原分子里 p 部分与所有 q∤6p 的等谐对齐部分之积 ≤p^C，含所有这些 q 的非三倍赋值，特别 v_pJ 绝对有界。用两权中心值证特征零导数非零，整化后对同一代数整数取范数。

- **R2119-the-equianharmonic-fiber-and-the-actual-positive-cubic-numerator**（已证明）：[完整证明](results/R2119-the-equianharmonic-fiber-and-the-actual-positive-cubic-numerator.md)。公共三次商在 j=0 的全部几何点中，只有 B₀ 映到挠点，且像为零。错位项链的环面矩阵系数估计同时选中两种所需阶数。正号小支撑原 J 的整个 6p 外分子整除 B₀ 首系数与其余非挠 Heegner 值所得固定整数。

- **R2119-both-parity-orbits-and-all-three-cubic-targets-at-every-original-eisenstein-prime**（已证明）：[完整证明](results/R2119-both-parity-orbits-and-all-three-cubic-targets-at-every-original-eisenstein-prime.md)。原 K=M 的任意有理 J，对每个可用 z=J,U,V 独立检验 (k,x)=(1,z),(−1,z/b),(3,zb)。若 e₃(A_x) 偶或 W₂(A_{4^k x})W₃(A_x)(−3/R_x)=+1，即有 p≪η(1+R_x)^{1+η}，无素因子数、整性或实高限制。

- **R2119-the-equianharmonic-companion-can-vanish-at-the-coefficient-prime**（已证明）：[完整证明](results/R2119-the-equianharmonic-companion-can-vanish-at-the-coefficient-prime.md)。已用有限精确递推证明 p=1187、n=395 时半段和为零；伴随形式在三级曲线等谐点恰消失三阶。故不能对所有 p 直接断言该特定微分的一次项非零。

- **R2119-every-nontrivial-cm-angle-of-the-original-eisenstein-rotation-at-finite-and-infinite-cusps**（已证明）：[完整证明](results/R2119-every-nontrivial-cm-angle-of-the-original-eisenstein-rotation-at-finite-and-infinite-cusps.md)。实际 K=M=Q(√−3) 时任有理 J：每个 d=1,…,p 和每个可用 z=J,U,V 都强制 κ_{z b^{1−d}}Ξ^{−d} 点空间非零，无符号、导子、因数个数条件。随 d 同步变换来源和物理权，有限尖只需 6 或 12 条 Weyl 位移；推出五个实际有理 Mordell 秩条件。

- **R2119-the-exact-half-binomial-obstruction-to-an-original-positive-cubic-coefficient-prime-contact**（已证明）：[完整证明](results/R2119-the-exact-half-binomial-obstruction-to-an-original-positive-cubic-coefficient-prime-contact.md)。p=3n+2 时，原正号小支撑点若 p|J，则半段和 Σ_{j=0}^n binom(n+j,j)^3 必为零 mod p。由 Hesse 坐标、Katz 求导与两次 Vandermonde 化简；若为零，伴随形式在 X(3) 的 j=0 处恰消失三阶。

- **R2119-nonvanishing-of-the-simultaneous-first-jet-scalar-on-the-true-cubic-quotient**（已证明）：[完整证明](results/R2119-nonvanishing-of-the-simultaneous-first-jet-scalar-on-the-true-cubic-quotient.md)。公共三次商首项比例 λ 必非零。纯 Cartan 半稳定模型的两侧次数界把首个非零指数压至 p−2，Hasse 提升及 Hecke 递推排除 2 至 p−2 全段。正号小支撑的 p|J 原点现在必须使权 p−1 伴随形式在 j=0 消失。

- **R2119-the-simultaneous-first-jet-on-the-original-supersingular-disks-is-a-single-companion-value**（已证明）：[完整证明](results/R2119-the-simultaneous-first-jet-on-the-original-supersingular-disks-is-a-single-companion-value.md)。正号公共零纤维的 p 进局部判据：所有超奇异中心盘的一次微分系数 c 同时满足 B^{p−1}c^p=λ·AI(ψ^{p−2})(u/3)。若某处 c 非零且伴随形式在 j=0 非零，则原 p|J 整盘被排除，包括 v_pJ=3；三级对称消去积分的第 p 项。

## 当前缺口和工作文件

将原 K=k₂=M 的真四级二扭同两侧 Cardano 接触和真实辛乘子合用；约束异向支撑。

类数 2、3、4 已排除；类数一和至少五未全清。非挠投影及中心乘积零仍需在实际激活的同一系统上给出足够的消失或非零定理。极点同余尚不能排除全部分母。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)，证明路径如上。
