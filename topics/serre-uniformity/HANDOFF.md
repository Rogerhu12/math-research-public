# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：070e33b7380a1f2e6920314b6e53a7a159e31874。

## 近期已证明

- [**R2119-drinfeld-angular-traces-and-the-derivative-cost-of-compact-height-collisions**](results/R2119-drinfeld-angular-traces-and-the-derivative-cost-of-compact-height-collisions.md) 已证明。p≡3 mod4 时 Drinfeld 部分迹等于按除环剩余角加权的自同源和。非特殊有理分量相对高斯靶的秩缺 k，强迫每个本原惯性标号至少 k/2 个导数消失，共至少 (p+1)k/8 个。任意碰撞使每个本原标号和至少半数奇标号有三阶以上中心零。

- [**R2119-one-cm-trace-with-large-common-support-for-every-rational-source**](results/R2119-one-cm-trace-with-large-common-support-for-every-rational-source.md) 已证明。每个充分大 p 可先固定一个奇类数惰性域，使其 CM 迹与任意原有理点共同支撑至少 h(−4p)/6 个环面单零系统（p≡1 mod4）；p≡3 mod4 除约化 1728 外共同支撑至少 (4/27)h(−4p)·2^{v₂(p+1)−2} 个二幂型单零系统。两者在每个共同因子上张同一系数域直线。

- [**R2119-three-simultaneous-toric-multiplicities-for-a-height-collision**](results/R2119-three-simultaneous-toric-multiplicities-for-a-height-collision.md) 已证明。p≡1 mod4 时若两个坏靶相同，每个能区分其奇类群坐标逆序对的剩余二面体系上至少有 5n 个环面系统。F 正号内坐标相等与相反的单零各至少 n 个，导数为零也至少 n 个，n 是 h(−4p) 的二部。另给出全部碰撞的幂零阶版本。

- [**R2119-hu-wang-rigidity-for-the-first-lift-systems-on-the-entire-lift-set**](results/R2119-hu-wang-rigidity-for-the-first-lift-systems-on-the-entire-lift-set.md) 已证明。无须仿射假设，权 p−1 扭转系统在全部模 p² 超奇异提升函数中的共同本征空间恰是显式的两个一阶方向，Frobenius 固定仅一条。用标架提升的四元数解释和 Hu–Wang 的分次定理排除混合首项。

- [**R2119-simultaneous-rational-drinfeld-projections-and-a-strict-gaussian-height-test**](results/R2119-simultaneous-rational-drinfeld-projections-and-a-strict-gaussian-height-test.md) 已证明。p≡3 mod4 时，CM 迹支撑在二幂惯性部分的 Tate 格同时满射到各有理非 1728 的 Drinfeld 尾格。充分大 p 有一个实际 Heegner 高度方向在全部这些顶点严格小于 1728 的值，故高斯靶为暴露点。

- [**R2119-all-rational-supersingular-differences-in-the-simple-zero-toric-lattice**](results/R2119-all-rational-supersingular-differences-in-the-simple-zero-toric-lattice.md) 已证明。p≡1 mod4 时 Heegner 商的 Frobenius 固定环路整格模二满射到全部有理超奇异点的增广核。删任一有理坐标后其余坐标在 Z₂ 上任意指定，故该符号的环面单零系统至少 h(−4p)/2−1 个。

- [**R2119-the-integral-hecke-action-on-the-two-centre-graph-by-moving-target-divisors**](results/R2119-the-integral-hecke-action-on-the-two-centre-graph-by-moving-target-divisors.md) 已证明。对所有 p≡1 mod4，在两中心半稳定图上用 Weil 配对和普通 étale 商定向，沿超奇异路径移动整条 Hecke 除子，得到图循环格上的整数等式 T_l=(l/p)B_l，确定全部符号和单条路径坐标。

- [**R2119-rank-zero-for-joint-dihedral-markings-by-real-quadratic-base-change**](results/R2119-rank-zero-for-joint-dihedral-markings-by-real-quadratic-base-change.md) 已证明。对两个不同虚二次域的实际二面体标记，用实二次基变换及 Nekovář 定理证明四维张量的中心非零推出相应 Mordell–Weil 重数为零，允许共同分歧和非平凡中心。两个权一 theta 形式的乘积给充分检验。

## 当前缺口和工作文件

实际坏靶未分离将迫使在整批惯性标号上有高阶中心零；尚无能排除这种同时消失的上界。全谱的分离并不保证 Heegner 商分离。

核对有图环路时的 Drinfeld 对角，再将每个惯性标号的遗漏量同环面同余联立。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
