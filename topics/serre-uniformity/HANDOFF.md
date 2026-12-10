# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：6f7d32ba286db9fa89ebfd11e790f678e1a78654。

## 近期已证明

- **R2119-a-reciprocal-cardano-character-with-the-quadratic-twist-by-minus-one-at-an-original-eisenstein-prime**（已证明）：[完整证明](results/R2119-a-reciprocal-cardano-character-with-the-quadratic-twist-by-minus-one-at-an-original-eisenstein-prime.md)。实际 K=k₂=M、整 J，取 Z=U,V 及 x=Zb^h（h=0,±1）。存在统一分配 {r_U,r_V}={0,2}；除 e₃(A_x) 奇、W₃(A_x)(−3/R_x)=+ 且 v₂(4^{1−h}x)≡2r_Z 三者同时成立，皆有 p≪η(1+R_x)^{1+η}。v₂b≢2 时每侧至少两行。

- **R2119-reciprocal-cubic-splitting-on-the-two-actual-supports-and-the-two-rational-mordell-targets**（已证明）：[完整证明](results/R2119-reciprocal-cubic-splitting-on-the-two-actual-supports-and-the-two-rational-mordell-targets.md)。原 K=k₂=M 整 J：D=Jb/4 与 L=4ⁿp·(J/(4b))^{−n} 在对侧支撑逐素为立方，n=(p+1)/3。9∣p+1 时所有反向 U 素数使 −p 成六次幂；D 非立方则两个实际靶 F=Dp^{±1} 的三同源 Selmer 同含平面 ⟨D,p⟩。

- **R2119-the-two-cardano-sides-and-the-true-symplectic-sign-without-a-common-two-division-module**（已证明）：[完整证明](results/R2119-the-two-cardano-sides-and-the-true-symplectic-sign-without-a-common-two-division-module.md)。实际 K=k₂=M、整 J，无须同二挠：在三处定出同一个全局辛乘子。按 Δ=−3s²、[s]=1 或 −3 定序 U、V。R_{Jb} 中来自 U 的素数全裂于 Q(√−p)，来自 V 的全有 (q/p)=1；在 M 分裂者 4q≥p²。p≡5(12) 时 R_{J/b} 的 U 侧全为 1(4)。 即使三倍赋值，任意 q≡7(12) 整除 U 也有 4q≥p²；同向分裂素还强制 Jb/4 局部立方。

- **R2119-a-true-fourth-level-quadratic-twist-of-the-eisenstein-invariant-rows-at-a-bad-dyadic-target**（已证明）：[完整证明](results/R2119-a-true-fourth-level-quadratic-twist-of-the-eisenstein-invariant-rows-at-a-bad-dyadic-target.md)。实际 K=k₂=M、整 J，三个 x=J,J/b,Jb 分别在原两奇偶检验外，若 A_{4^k x} 在二处坏也有 p≪η(1+R_x)^{1+η}。取真实四级二扭，p≡5(12) 允许无界二幂阶行列式特征。v₂b≢2(3) 时三行至少两行无条件通过。

- **R2119-every-nontrivial-projective-gaussian-target-at-an-original-finite-or-infinite-cusp**（已证明）：[完整证明](results/R2119-every-nontrivial-projective-gaussian-target-at-an-original-finite-or-infinite-cusp.md)。实际 K=Q(i) 且 J 任有理数：在 S 的全部非零偶次 d 强制 κ_{b^{d−1}/Δ}Ξ^{−d} 点空间非零，J=t³ 另有乘 (t−12)² 的一套。统一有限、无限尖并以真实 diamond 定向；给三条原有理四次扭曲的正秩，原近线性条件扩至任意分母。

- **R2119-the-two-wild-primes-in-the-equianharmonic-numerator**（已证明）：[完整证明](results/R2119-the-two-wild-primes-in-the-equianharmonic-numerator.md)。2、3 的深接触同样有对齐估计 v_qJ≪log p。2 处 J 非立方、3 处 −16J 非立方即自动对齐。故正号公共零纤维的原分子中，所有非三倍赋值的完整素幂之积 ≤p^C，含野素数。 余下错位立方根 U 与分母 B 有 max(log U,log B)≫p；q∣U 分裂于 M 且 q≥5 须 4q≥p²。

- **R2119-a-polynomial-bound-for-the-aligned-equianharmonic-part-of-the-original-numerator**（已证明）：[完整证明](results/R2119-a-polynomial-bound-for-the-aligned-equianharmonic-part-of-the-original-numerator.md)。正号公共三次零纤维：原分子里 p 部分与所有 q∤6p 的等谐对齐部分之积 ≤p^C，含所有这些 q 的非三倍赋值，特别 v_pJ 绝对有界。用两权中心值证特征零导数非零，整化后对同一代数整数取范数。

- **R2119-the-equianharmonic-fiber-and-the-actual-positive-cubic-numerator**（已证明）：[完整证明](results/R2119-the-equianharmonic-fiber-and-the-actual-positive-cubic-numerator.md)。公共三次商在 j=0 的全部几何点中，只有 B₀ 映到挠点，且像为零。错位项链的环面矩阵系数估计同时选中两种所需阶数。正号小支撑原 J 的整个 6p 外分子整除 B₀ 首系数与其余非挠 Heegner 值所得固定整数。

- **R2119-both-parity-orbits-and-all-three-cubic-targets-at-every-original-eisenstein-prime**（已证明）：[完整证明](results/R2119-both-parity-orbits-and-all-three-cubic-targets-at-every-original-eisenstein-prime.md)。原 K=M 的任意有理 J，对每个可用 z=J,U,V 独立检验 (k,x)=(1,z),(−1,z/b),(3,zb)。若 e₃(A_x) 偶或 W₂(A_{4^k x})W₃(A_x)(−3/R_x)=+1，即有 p≪η(1+R_x)^{1+η}，无素因子数、整性或实高限制。

- **R2119-the-equianharmonic-companion-can-vanish-at-the-coefficient-prime**（已证明）：[完整证明](results/R2119-the-equianharmonic-companion-can-vanish-at-the-coefficient-prime.md)。已用有限精确递推证明 p=1187、n=395 时半段和为零；伴随形式在三级曲线等谐点恰消失三阶。故不能对所有 p 直接断言该特定微分的一次项非零。

- **R2119-every-nontrivial-cm-angle-of-the-original-eisenstein-rotation-at-finite-and-infinite-cusps**（已证明）：[完整证明](results/R2119-every-nontrivial-cm-angle-of-the-original-eisenstein-rotation-at-finite-and-infinite-cusps.md)。实际 K=M=Q(√−3) 时任有理 J：每个 d=1,…,p 和每个可用 z=J,U,V 都强制 κ_{z b^{1−d}}Ξ^{−d} 点空间非零，无符号、导子、因数个数条件。随 d 同步变换来源和物理权，有限尖只需 6 或 12 条 Weyl 位移；推出五个实际有理 Mordell 秩条件。

## 当前缺口和工作文件

处理 D=Jb/4 为有理立方时两侧的导子和三次局部类；继续消费 Gaussian 实际二次特征和四次秩。

类数 2、3、4 已排除；类数一和至少五未全清。非挠投影及中心乘积零仍需在实际激活的同一系统上给出足够的消失或非零定理。极点同余尚不能排除全部分母。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)，证明路径如上。
