# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：08ff591db8e2fc1ab53122baf29e85ac1ac6626d。

## 近期已证明

- **R2119-every-nontrivial-cm-angle-of-the-original-eisenstein-rotation-at-finite-and-infinite-cusps**（已证明）：[完整证明](results/R2119-every-nontrivial-cm-angle-of-the-original-eisenstein-rotation-at-finite-and-infinite-cusps.md)。实际 K=M=Q(√−3) 时任有理 J：每个 d=1,…,p 和每个可用 z=J,U,V 都强制 κ_{z b^{1−d}}Ξ^{−d} 点空间非零，无符号、导子、因数个数条件。随 d 同步变换来源和物理权，有限尖只需 6 或 12 条 Weyl 位移；推出五个实际有理 Mordell 秩条件。

- **R2119-the-exact-half-binomial-obstruction-to-an-original-positive-cubic-coefficient-prime-contact**（已证明）：[完整证明](results/R2119-the-exact-half-binomial-obstruction-to-an-original-positive-cubic-coefficient-prime-contact.md)。p=3n+2 时，原正号小支撑点若 p|J，则半段和 Σ_{j=0}^n binom(n+j,j)^3 必为零 mod p。由 Hesse 坐标、Katz 求导与两次 Vandermonde 化简；若为零，伴随形式在 X(3) 的 j=0 处恰消失三阶。

- **R2119-nonvanishing-of-the-simultaneous-first-jet-scalar-on-the-true-cubic-quotient**（已证明）：[完整证明](results/R2119-nonvanishing-of-the-simultaneous-first-jet-scalar-on-the-true-cubic-quotient.md)。公共三次商首项比例 λ 必非零。纯 Cartan 半稳定模型的两侧次数界把首个非零指数压至 p−2，Hasse 提升及 Hecke 递推排除 2 至 p−2 全段。正号小支撑的 p|J 原点现在必须使权 p−1 伴随形式在 j=0 消失。

- **R2119-the-simultaneous-first-jet-on-the-original-supersingular-disks-is-a-single-companion-value**（已证明）：[完整证明](results/R2119-the-simultaneous-first-jet-on-the-original-supersingular-disks-is-a-single-companion-value.md)。正号公共零纤维的 p 进局部判据：所有超奇异中心盘的一次微分系数 c 同时满足 B^{p−1}c^p=λ·AI(ψ^{p−2})(u/3)。若某处 c 非零且伴随形式在 j=0 非零，则原 p|J 整盘被排除，包括 v_pJ=3；三级对称消去积分的第 p 项。

- **R2119-the-full-height-from-three-cm-sources-on-a-single-actual-eisenstein-character**（已证明）：[完整证明](results/R2119-the-full-height-from-three-cm-sources-on-a-single-actual-eisenstein-character.md)。三源重数≤1 的全高 h(J)≪p²log(2p)，不限制分母及浅极。原旋转域 M 的非整点在各自行的小导子窗中深度≤2；若深度二，极个数、各极宽 d_q/p² 及其余所有实际层的乘积均绝对有界，实高≪log²p。

- **R2119-polynomial-indices-in-both-signs-of-the-actual-cubic-support-families**（已证明）：[完整证明](results/R2119-polynomial-indices-in-both-signs-of-the-actual-cubic-support-families.md)。任意固定 η>0，原正号秩零与负号秩一轨道都容许 6b≤p^δ，δ=min(1/100,η/(16+16η))/200。正号极点检验可删任意总乘积≤p^δ/6 的≥5完整素幂；仅对剩下的素数取差分。

- **R2119-simultaneous-separation-of-small-discriminant-cm-fibers-for-the-actual-positive-cubic-point**（已证明）：[完整证明](results/R2119-simultaneous-separation-of-small-discriminant-cm-fibers-for-the-actual-positive-cubic-point.md)。正号公共零纤维同时避开 (D,3p)=1、p>cη(1+3|D|)^{1+η} 的全部极大阶 CM 纤维，覆盖所有理想类、项链及三根。原 J=A/B 满足 B^{h_D}H_D(A/B) 整除非零结式；好位还有真实非挠 Heegner 点的约化深度界。

- **R2119-the-actual-signed-four-marking-retains-the-negative-sign-in-the-four-fixed-comparisons**（已证明）：[完整证明](results/R2119-the-actual-signed-four-marking-retains-the-negative-sign-in-the-four-fixed-comparisons.md)。四个固定 CM 同余的真实 E[4] 不必与参考四挠同构。判别式额外平方因子在二处只置换两条局部特征，在 p 处消失；实际有符号四级 Gaussian 混合因子仍为负号，不能靠改四级标记取得非零中心值。

- **R2119-removing-short-split-prime-directions-in-growing-original-coefficient-orbits**（已证明）：[完整证明](results/R2119-removing-short-split-prime-directions-in-growing-original-coefficient-orbits.md)。同一真实正号中心值、负号导数与正号极点检验的可删完整素幂乘积窗扩大到 6D≤exp((log p)^β)，任意固定 β<1。有限 Euler 乘积先消去小分裂素轴；负号新增单轴项在平移陪集上一致为 o(log p)。

- **R2119-three-cm-sources-for-a-single-actual-eisenstein-character-and-the-height-at-infinity**（已证明）：[完整证明](results/R2119-three-cm-sources-for-a-single-actual-eisenstein-character-and-the-height-at-infinity.md)。原旋转域 M=Q(√−3)、任意二挠域：对 J、J/b 及二挠符号域也为 M 时四个 Cardano 行各自，任一指定特征重数≤1 即 log⁺|J|≪p²log(2p(1+h(J)))。两种符号的小导子窗均适用；整点真深度只能一，另一个同域层 Q≪√log p。

- **R2119-the-coefficient-prime-disk-removes-the-last-two-torsion-in-the-fixed-cubic-fiber**（已证明）：[完整证明](results/R2119-the-coefficient-prime-disk-removes-the-last-two-torsion-in-the-fixed-cubic-fiber.md)。共同 Y_p 零纤维的最后二挠例外完全消去。任意实际 K 且 p|J 时，原点与 B₀ 在同一携带真实项链的 p 进形变盘内；对任何潜在好约化阿贝尔靶，二者差的素于 p 挠性即相等。

## 当前缺口和工作文件

对 M 的全角点空间同时作正负号及三个原支集限制；研究半段和的实际消失与 j=0 全项链的分子约束。

类数 2、3、4 已排除；类数一和至少五未全清。非挠投影及中心乘积零仍需在实际激活的同一系统上给出足够的消失或非零定理。极点同余尚不能排除全部分母。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)，证明路径如上。
