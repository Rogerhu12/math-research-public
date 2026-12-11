# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：ee487f37439a9f9dbbc71cab9baa4715aedf83ad。

## 近期已证明

- [**R2119-a-multiscale-taylor-argument-for-all-three-fibers-on-the-double-zero-branch**](results/R2119-a-multiscale-taylor-argument-for-all-three-fibers-on-the-double-zero-branch.md) 已证明。双零分支按射影剩余向量的总质量估计 Oδ(H/p^(1+δ)) 对所有大 p 统一提高到分母及 T 的 δ<1/3 和 A 的 δ<3/7。特别 H 至少为 p^(7/3−ε)log p 的常数倍，不再区分 p 模 3。

- [**R2119-all-finite-lists-of-second-hecke-digits-jointly-with-the-actual-alternating-obstructions**](results/R2119-all-finite-lists-of-second-hecke-digits-jointly-with-the-actual-alternating-obstructions.md) 已证明。固定接收条件时，任意有限批非标量剩余 Frobenius 处的第二个 Hecke 数字相互独立均匀，也与所有实际交替提升矩阵独立，标量处该数字恒零。放开 p 处仿射坐标还给出一个独立的局部迹参数。

- [**R2119-superlinear-dispersion-at-both-elliptic-fibers-including-the-phase-classes**](results/R2119-superlinear-dispersion-at-both-elliptic-fibers-including-the-phase-classes.md) 已证明。双零分支对 A、T 在 6p 外按整条射影剩余向量求和也有 Oδ(H/p^(1+δ))，一般可分别取 δ<1/6、1/8，p≡2 模 3 时可取 δ<1/3、1/4。A 主质量进一步全在 q≡1 模 3p 且二三挠全分裂处。分母的改进估计也适用于整条向量。

- [**R2119-beyond-linear-dispersion-of-true-poles-from-the-two-small-levels-alone**](results/R2119-beyond-linear-dispersion-of-true-poles-from-the-two-small-levels-alone.md) 已证明。双零分支仅用二、三挠层，在总质量 O(H/p) 的例外外，每个真极点的质量至多为 Oδ(H/p^(1+δ))，其中任意固定 δ<1/4，p≡2 模 3 时可取 δ<1/3。所有单个极点都满足 O(H/p)。因而 H 至少是 p^(2+δ)log p 的常数倍，且有至少常数倍 p^(1+δ) 个不同的全分裂正号极点。

- [**R2119-simultaneous-visible-sha-and-rank-exclusion-over-many-preselected-fields**](results/R2119-simultaneous-visible-sha-and-rank-exclusion-over-many-preselected-fields.md) 已证明。给定任意 k 和误差 ε，预先取有限多对辅助素数及其分点合成域。每个充分大最大异常原点在允许的接收素数中，相对密度至少 1−ε 的 t 同时有至少 k 个不同的实际标准张量，每个在该固定合成域上无有理点分量，却有非 p 倍的可见类。可独立增加不同的张量数。

- [**R2119-uniform-alternating-lift-matrices-and-visible-nondivisible-sha-in-a-fixed-field**](results/R2119-uniform-alternating-lift-matrices-and-visible-nondivisible-sha-in-a-fixed-field.md) 已证明。对预选 r,s 的最大异常原点，在同一固定域 H 上改变接收素数 t，共同实际 Selmer 空间的二阶提升交替矩阵严格均匀分布。在明确正密度的 t 上，该标准张量的 Mordell–Weil 重数为零，但整个非零 Selmer 空间给出在混合层可见的 Tate–Shafarevich 分量，且其中任何非零类都不能被 p 除。

- [**R2119-comparing-alternating-second-lift-obstructions-on-a-fixed-field**](results/R2119-comparing-alternating-second-lift-obstructions-on-a-fixed-field.md) 已证明。在同一标准张量的共同 Selmer 空间上，接收层 t 的模 p² 提升障碍给交替型，根恰为可提升子空间。固定 p 处二阶数据后，两个型之差只由两个接收素数处的 Frobenius 值与下三角 Kummer 类配对给出。

- [**R2119-a-fixed-frobenius-test-for-the-local-second-layer-at-every-auxiliary-level**](results/R2119-a-fixed-frobenius-test-for-the-local-second-layer-at-every-auxiliary-level.md) 已证明。固定一个仅在 p 分歧的有限扩张，接收素数 t,u 在其中的 Frobenius 共轭类相同，就有两份模 p² 基本型表示在 p 处严格同构，因而局部 Kummer 条件一致。证明结合有限平坦 Baer 差的分歧上界及一个提升 [p] 的固定全局类。

## 当前缺口和工作文件

仍须排除同一原点同时实现大量不同向量，或给出相反方向的绝对高度约束。提高固定向量的指数未消除这一缺口。

逐层按对数系数分组，改变参数尺度后利用整格饱和保留低阶多项式，再用有限和集覆盖所有初始阶。另行核对重复二阶系数时的三次项。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
