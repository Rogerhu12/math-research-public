# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：cdd7d7514fe313b73cdfd56dbcb043b4d9f2a208。

## 近期已证明

- **R2119-three-cm-sources-for-a-single-actual-eisenstein-character-and-the-height-at-infinity**（已证明）：[完整证明](results/R2119-three-cm-sources-for-a-single-actual-eisenstein-character-and-the-height-at-infinity.md)。原旋转域 M=Q(√−3)、任意二挠域：对 J、J/b 及二挠符号域也为 M 时四个 Cardano 行各自，任一指定特征重数≤1 即 log⁺|J|≪p²log(2p(1+h(J)))。两种符号的小导子窗均适用；整点真深度只能一，另一个同域层 Q≪√log p。

- **R2119-the-coefficient-prime-disk-removes-the-last-two-torsion-in-the-fixed-cubic-fiber**（已证明）：[完整证明](results/R2119-the-coefficient-prime-disk-removes-the-last-two-torsion-in-the-fixed-cubic-fiber.md)。共同 Y_p 零纤维的最后二挠例外完全消去。任意实际 K 且 p|J 时，原点与 B₀ 在同一携带真实项链的 p 进形变盘内；对任何潜在好约化阿贝尔靶，二者差的素于 p 挠性即相等。

- **R2119-short-split-ideal-directions-in-growing-kernels-of-the-original-coefficient-orbits**（已证明）：[完整证明](results/R2119-short-split-ideal-directions-in-growing-kernels-of-the-original-coefficient-orbits.md)。两种分解的正号中心值和负号导数均扩至增长核 6b≤exp(y·log(3y)^{3/2})，y=loglog(3p)。短分裂素方向用低秩格上的 Poisson 核保正，原极点筛可删掉此窗内任意多完整的≥5素幂。

- **R2119-one-untwisted-zero-fiber-for-the-actual-positive-cubic-orbit**（已证明）：[完整证明](results/R2119-one-untwisted-zero-fiber-for-the-actual-positive-cubic-orbit.md)。p≡2 mod 3 正号小 R_J 的任意原实际 K、任意高度统一到仅依 p 的 Y_p:T³=j 上同一 CM 商零纤维。原点次数≤3。非整皆严格为零；仅整且 p+1=3·2^a、[J]=[2p^r] 的指定 r 允许非零二挠。

- **R2119-two-different-cusp-orders-force-rank-at-least-two-on-the-same-gaussian-target**（已证明）：[完整证明](results/R2119-two-different-cusp-orders-force-rank-at-least-two-on-the-same-gaussian-target.md)。K=Q(i)、原 J=t³ 且 t−12 为正负平方时，整 J 或指定大实尖上，两侧真实 Gaussian 目标的每个指定特征均有至少二维取值。正负根数都推出 p ≪η (1+R_m)^{1+η}，包括此前的偶二导子负号。

- **R2119-a-short-integral-relation-for-the-actual-cm-evaluations-at-full-level**（已证明）：[完整证明](results/R2119-a-short-integral-relation-for-the-actual-cm-evaluations-at-full-level.md)。原 Gaussian 异常层 12p：若真实取值维数至多为 CM 映射空间的一半，则有非零实际整映射，尖点全送零，原点送有界挠且所有边周期受 (p(1+h(J)))^C 控制。从周期格体积、映射次数及同一原点的点高推出。

- **R2119-actual-cubic-cm-points-on-a-pole-for-both-splittings-via-quadratic-convolution**（已证明）：[完整证明](results/R2119-actual-cubic-cm-points-on-a-pole-for-both-splittings-via-quadratic-convolution.md)。任意 K、任一极点，两种分解均得全半轨实际点非零，不限符号。惰性用二次卷积变成可筛的平方条件。若 p 超过支撑窗，正号排除、负号实际点张成一维空间。数值条件遗漏 O(X/log^{1+1/500} X) 个素数层。

- **R2119-the-signed-four-level-mark-and-both-parts-of-the-original-gaussian-contact**（已证明）：[完整证明](results/R2119-the-signed-four-level-mark-and-both-parts-of-the-original-gaussian-contact.md)。K=Q(i) 的原整点或大实尖，以真实四层有号标记分开 J−1728 奇接触两侧。每侧正号或二导子指数奇都迫该侧 R ≫η p^{1−η}。有理立方 J 再经原三标记交换 t−12 的接触，给四个支撑测试。

- **R2119-a-quarter-size-denominator-bound-from-the-actual-cubic-cm-row-for-arbitrary-rotation-field**（已证明）：[完整证明](results/R2119-a-quarter-size-denominator-bound-from-the-actual-cubic-cm-row-for-arbitrary-rotation-field.md)。任意实际 K、任意 p±1 分解，正号且 p>cη(1+R_J)^{1+η} 时，4 log den J ≤ p(p−1)log[p(p+1)/(p−1)]。非整时极点阶公因子不含 p²，其余 >37 异常素都小于 p/4。U,V 各自给二分之一界。

- **R2119-the-split-reference-cubic-support-bound-at-every-original-pole**（已证明）：[完整证明](results/R2119-the-split-reference-cubic-support-bound-at-every-original-pole.md)。p≡1 mod 3，m=(p−1)/2，L=2^{1+ω(m)} 且 √p>2^L(L+2) 时，任意旋转域、任一真极点均给原 1/J 的正号支撑界；k₂=M 时另含 1/U,1/V。二次剩余筛隔离唯一非零项，允许 ω(m) 随 p 增长。

- **R2119-a-cubic-support-bound-at-one-actual-pole-without-an-archimedean-threshold**（已证明）：[完整证明](results/R2119-a-cubic-support-bound-at-one-actual-pole-without-an-archimedean-threshold.md)。任意 K、有任一极点、p≡2 mod 3 且 ω(p+1)≤3 时，正号原 J（k₂=M 时另含 U,V）均迫 p ≪η (1+R_x)^{1+η}，无实值或额外深度门槛。真环面首项分解为范数圆 Fourier 和的平方，五的例外以 n/5 轨消除。

## 当前缺口和工作文件

消去三源二次关系在固定尖点取范数的最后 log p 损失；同时研究与实际域无关的 Y_p 零纤维能否在 CM 接触盘中分离原点。

类数 2、3、4 已排除；类数一和至少五未全清。非挠投影及中心乘积零仍需在实际激活的同一系统上给出足够的消失或非零定理。极点同余尚不能排除全部分母。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)，证明路径如上。
