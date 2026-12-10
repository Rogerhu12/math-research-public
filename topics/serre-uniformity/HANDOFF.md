# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：709f6e7d8e18a4674c1958384e9131c67882fea2。

## 近期已证明

- **R2119-one-untwisted-zero-fiber-for-the-actual-positive-cubic-orbit**（已证明）：[完整证明](results/R2119-one-untwisted-zero-fiber-for-the-actual-positive-cubic-orbit.md)。p≡2 mod 3 正号小 R_J 的任意原实际 K、任意高度统一到仅依 p 的 Y_p:T³=j 上同一 CM 商零纤维。原点次数≤3。非整皆严格为零；仅整且 p+1=3·2^a、[J]=[2p^r] 的指定 r 允许非零二挠。

- **R2119-two-different-cusp-orders-force-rank-at-least-two-on-the-same-gaussian-target**（已证明）：[完整证明](results/R2119-two-different-cusp-orders-force-rank-at-least-two-on-the-same-gaussian-target.md)。K=Q(i)、原 J=t³ 且 t−12 为正负平方时，整 J 或指定大实尖上，两侧真实 Gaussian 目标的每个指定特征均有至少二维取值。正负根数都推出 p ≪η (1+R_m)^{1+η}，包括此前的偶二导子负号。

- **R2119-a-short-integral-relation-for-the-actual-cm-evaluations-at-full-level**（已证明）：[完整证明](results/R2119-a-short-integral-relation-for-the-actual-cm-evaluations-at-full-level.md)。原 Gaussian 异常层 12p：若真实取值维数至多为 CM 映射空间的一半，则有非零实际整映射，尖点全送零，原点送有界挠且所有边周期受 (p(1+h(J)))^C 控制。从周期格体积、映射次数及同一原点的点高推出。

- **R2119-actual-cubic-cm-points-on-a-pole-for-both-splittings-via-quadratic-convolution**（已证明）：[完整证明](results/R2119-actual-cubic-cm-points-on-a-pole-for-both-splittings-via-quadratic-convolution.md)。任意 K、任一极点，两种分解均得全半轨实际点非零，不限符号。惰性用二次卷积变成可筛的平方条件。若 p 超过支撑窗，正号排除、负号实际点张成一维空间。数值条件遗漏 O(X/log^{1+1/500} X) 个素数层。

- **R2119-the-signed-four-level-mark-and-both-parts-of-the-original-gaussian-contact**（已证明）：[完整证明](results/R2119-the-signed-four-level-mark-and-both-parts-of-the-original-gaussian-contact.md)。K=Q(i) 的原整点或大实尖，以真实四层有号标记分开 J−1728 奇接触两侧。每侧正号或二导子指数奇都迫该侧 R ≫η p^{1−η}。有理立方 J 再经原三标记交换 t−12 的接触，给四个支撑测试。

- **R2119-a-quarter-size-denominator-bound-from-the-actual-cubic-cm-row-for-arbitrary-rotation-field**（已证明）：[完整证明](results/R2119-a-quarter-size-denominator-bound-from-the-actual-cubic-cm-row-for-arbitrary-rotation-field.md)。任意实际 K、任意 p±1 分解，正号且 p>cη(1+R_J)^{1+η} 时，4 log den J ≤ p(p−1)log[p(p+1)/(p−1)]。非整时极点阶公因子不含 p²，其余 >37 异常素都小于 p/4。U,V 各自给二分之一界。

- **R2119-the-split-reference-cubic-support-bound-at-every-original-pole**（已证明）：[完整证明](results/R2119-the-split-reference-cubic-support-bound-at-every-original-pole.md)。p≡1 mod 3，m=(p−1)/2，L=2^{1+ω(m)} 且 √p>2^L(L+2) 时，任意旋转域、任一真极点均给原 1/J 的正号支撑界；k₂=M 时另含 1/U,1/V。二次剩余筛隔离唯一非零项，允许 ω(m) 随 p 增长。

- **R2119-a-cubic-support-bound-at-one-actual-pole-without-an-archimedean-threshold**（已证明）：[完整证明](results/R2119-a-cubic-support-bound-at-one-actual-pole-without-an-archimedean-threshold.md)。任意 K、有任一极点、p≡2 mod 3 且 ω(p+1)≤3 时，正号原 J（k₂=M 时另含 U,V）均迫 p ≪η (1+R_x)^{1+η}，无实值或额外深度门槛。真环面首项分解为范数圆 Fourier 和的平方，五的例外以 n/5 轨消除。

- **R2119-a-cubic-support-bound-for-the-actual-invariant-independent-of-the-rotation-field**（已证明）：[完整证明](results/R2119-a-cubic-support-bound-for-the-actual-invariant-independent-of-the-rotation-field.md)。任意实际 K，大实尖时原 J^{−ε} 的正号迫 p ≪η (1+R_J)^{1+η}；k₂=M 的 U,V 也各自成立。分裂 p 只平均单位直线，保留真实二、三处和指定半轨。

- **R2119-removing-the-actual-rotation-field-from-the-large-cusp-cm-comparison**（已证明）：[完整证明](results/R2119-removing-the-actual-rotation-field-from-the-large-cusp-cm-comparison.md)。任意实际 K、p 在固定 M=Q(√−3) 分裂或惰性，大实尖均迫 x=J^{−ε} 的整个指定 CM 半轨非零；k₂=M 时另得 U^{−ε},V^{−ε}。点域只需 A[6p],E[6]，不含原 p 标记要求。

- **R2119-both-original-integral-cardano-sides-have-positive-rational-rank**（已证明）：[完整证明](results/R2119-both-original-integral-cardano-sides-have-positive-rational-rank.md)。K=k₂=Q(√−3) 的任意原整点、所有充分大异常 p，两侧 A_{b/U} 与 A_{b/V} 的有理秩都正。最后 (2,9) 对由 U/b=3 立方类上的有界导子正号轨完全排除。四个原支撑分别获得独立近线性导子条件。

## 当前缺口和工作文件

对同一 Y_p 零纤维，分析原 q|R_J 正接触处与唯一 j=0 点对齐时的形式浸入及 CM 值；继续处理负号不同 p 型首项。

类数 2、3、4 已排除；类数一和至少五未全清。非挠投影及中心乘积零仍需在实际激活的同一系统上给出足够的消失或非零定理。极点同余尚不能排除全部分母。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)，证明路径如上。
