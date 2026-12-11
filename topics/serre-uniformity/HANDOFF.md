# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：25d9b802cb4e3f2692fced4f3218d095ee8bc2ae。

## 近期已证明

- [**R2119-superlinear-dispersion-at-both-elliptic-fibers-including-the-phase-classes**](results/R2119-superlinear-dispersion-at-both-elliptic-fibers-including-the-phase-classes.md) 已证明。双零分支对 A、T 在 6p 外按整条射影剩余向量求和也有 Oδ(H/p^(1+δ))，一般可分别取 δ<1/6、1/8，p≡2 模 3 时可取 δ<1/3、1/4。A 主质量进一步全在 q≡1 模 3p 且二三挠全分裂处。分母的改进估计也适用于整条向量。

- [**R2119-beyond-linear-dispersion-of-true-poles-from-the-two-small-levels-alone**](results/R2119-beyond-linear-dispersion-of-true-poles-from-the-two-small-levels-alone.md) 已证明。双零分支仅用二、三挠层，在总质量 O(H/p) 的例外外，每个真极点的质量至多为 Oδ(H/p^(1+δ))，其中任意固定 δ<1/4，p≡2 模 3 时可取 δ<1/3。所有单个极点都满足 O(H/p)。因而 H 至少是 p^(2+δ)log p 的常数倍，且有至少常数倍 p^(1+δ) 个不同的全分裂正号极点。

- [**R2119-simultaneous-visible-sha-and-rank-exclusion-over-many-preselected-fields**](results/R2119-simultaneous-visible-sha-and-rank-exclusion-over-many-preselected-fields.md) 已证明。给定任意 k 和误差 ε，预先取有限多对辅助素数及其分点合成域。每个充分大最大异常原点在允许的接收素数中，相对密度至少 1−ε 的 t 同时有至少 k 个不同的实际标准张量，每个在该固定合成域上无有理点分量，却有非 p 倍的可见类。可独立增加不同的张量数。

- [**R2119-uniform-alternating-lift-matrices-and-visible-nondivisible-sha-in-a-fixed-field**](results/R2119-uniform-alternating-lift-matrices-and-visible-nondivisible-sha-in-a-fixed-field.md) 已证明。对预选 r,s 的最大异常原点，在同一固定域 H 上改变接收素数 t，共同实际 Selmer 空间的二阶提升交替矩阵严格均匀分布。在明确正密度的 t 上，该标准张量的 Mordell–Weil 重数为零，但整个非零 Selmer 空间给出在混合层可见的 Tate–Shafarevich 分量，且其中任何非零类都不能被 p 除。

- [**R2119-comparing-alternating-second-lift-obstructions-on-a-fixed-field**](results/R2119-comparing-alternating-second-lift-obstructions-on-a-fixed-field.md) 已证明。在同一标准张量的共同 Selmer 空间上，接收层 t 的模 p² 提升障碍给交替型，根恰为可提升子空间。固定 p 处二阶数据后，两个型之差只由两个接收素数处的 Frobenius 值与下三角 Kummer 类配对给出。

- [**R2119-a-fixed-frobenius-test-for-the-local-second-layer-at-every-auxiliary-level**](results/R2119-a-fixed-frobenius-test-for-the-local-second-layer-at-every-auxiliary-level.md) 已证明。固定一个仅在 p 分歧的有限扩张，接收素数 t,u 在其中的 Frobenius 共轭类相同，就有两份模 p² 基本型表示在 p 处严格同构，因而局部 Kummer 条件一致。证明结合有限平坦 Baer 差的分歧上界及一个提升 [p] 的固定全局类。

- [**R2119-parity-and-a-second-independent-copy-in-the-common-actual-selmer-space**](results/R2119-parity-and-a-second-independent-copy-in-the-common-actual-selmer-space.md) 已证明。固定两素数混合域，p 外只取不分歧局部条件。标准张量 W 的重数 D 与 (rs+1)/2 同奇偶。可对所有最大异常原点预选 r,s 使 D 为正偶数，因而在原来的实际 Kummer 类外至少有第二份独立的 W。

- [**R2119-unshifted-thirds-and-a-nonprincipal-dyadic-prime-at-every-positive-b2-depth**](results/R2119-unshifted-thirds-and-a-nonprincipal-dyadic-prime-at-every-positive-b2-depth.md) 已证明。整 B2、3 恰整除 p+1 且 v₃u=1 的全部正深度 t 中，两条实际指定三分之一点都无需挠点平移，原来的三分域已在相应基域上处处不分歧。至少一个是真正的 Heisenberg 扩张，且至少一个指定纯三次域的唯一二进素理想有精确三阶，甚至不在理想类群的三倍中。

## 当前缺口和工作文件

这些限制要求三个整数在同一原点同时出现大量不同的素因子和向量，尚未界住全部向量的总质量。

在 1728 处使用三个对数都是奇级数的性质来缩短所需的平移。接着检查向量交叠和在检测非零分支上实际点的下降障碍。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
