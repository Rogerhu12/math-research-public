# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：45b99795e06b444b105b9c40a5cb92bf87633388。

## 近期已证明

- [**R2119-unconditional-local-detection-at-all-large-cyclic-degrees-in-every-supersingular-disc**](results/R2119-unconditional-local-detection-at-all-large-cyclic-degrees-in-every-supersingular-disc.md) 已证明。对 p 处任意潜在超奇曲线，任意素数 r≠p 及 r^n≥p⁸，必有两个实际循环 r^n 核的判别式单位之比在 p 处非 p 次幂。无需 Wieferich 条件、辅助满像或高度界，亦覆盖全部一般超奇剩余圆盘。证明比较同源图上的两个模 p² 标记并计算微分。

- [**R2119-auxiliary-logarithmic-moments-and-uniform-detection-in-both-elliptic-residue-discs**](results/R2119-auxiliary-logarithmic-moments-and-uniform-detection-in-both-elliptic-residue-discs.md) 已证明。任意 r≠0,±1 模 p 的辅助层，同源单位对数微分的二次和与三次和精确给出 E4、E6。非椭圆剩余 j 圆盘中全体比为局部 p 次幂至多允许一个模 p² 的提升。在 0、1728 两特殊圆盘中，任何分裂且非 Wieferich 的 r 都必检测到非零实际比，无高度或 r 大小限制。

- [**R2119-almost-linear-pole-dispersion-from-an-undetected-full-auxiliary-level**](results/R2119-almost-linear-pole-dispersion-from-an-undetected-full-auxiliary-level.md) 已证明。若满像辅助层 r 的全部实际比为 p 次幂，除 O(r³H/p) 的极点质量外 q≡1 模 pr，且 q 在射影 r 分点域全分裂。每个极点单独至多 O(r⁵(pr)^{1/(r−1)}H/p)。若所有固定辅助层最终均未检测，双零分支必须有至少 p^{1−o(1)} 个不同真极点。

- [**R2119-split-poles-and-the-absence-of-short-joint-binary-ternary-phase-relations**](results/R2119-split-poles-and-the-absence-of-short-joint-binary-ternary-phase-relations.md) 已证明。三挠检测为零时，除至多 12H/p+O(1) 的真极点质量外，q≡1 模 3p 且在 Cartan 二次域及三挠射影域全分裂。双零时至多 14H/p+O(1) 外二挠域也全分裂。主质量上两个三挠相位与二挠相位没有短整数关系。 逐极点质量为 O(H/√p)，双零时为 O(H/p^{2/3})。

- [**R2119-cm-calibration-and-the-exact-vanishing-of-one-actual-b2-correction**](results/R2119-cm-calibration-and-the-exact-vanishing-of-one-actual-b2-correction.md) 已证明。证明 G(p)=m+α、D(p)=−mG(p)²，等价于在固定曲线 y²=x³+9 上计算 m(3,−6) 的三挠坐标。每个适用的整 B2 原点至少有一条未平移的三分之一点在三处的第三分点域完全分裂。两条都分裂当且仅当 G=0。

- [**R2119-a-reciprocity-law-for-the-formal-thirds-on-the-two-variable-cubic-twists-of-nine**](results/R2119-a-reciprocity-law-for-the-formal-thirds-on-the-two-variable-cubic-twists-of-nine.md) 已证明。在 ξ=9p 或 9/p 的两族上，每个三进形式有理点的挠修正精确等于 x(−1+σm+mα)。这里 x 为其二进下降指数，α 来自固定曲线 y²=x³+9 的点 (−2,1) 在 p 处的约化。证明用交替中心坐标和两次全局 Weil 配对，保留了自配对修正。

- [**R2119-both-individual-b2-torsion-corrections-from-the-prime-and-the-local-binary-orientation**](results/R2119-both-individual-b2-torsion-corrections-from-the-prime-and-the-local-binary-orientation.md) 已证明。整 B2、三不除 u 且三恰除 p+1 时，两条实际三分之一点的挠修正各自由 p、原 3Y 剩余值及局部定向决定。差值由范数 p 的四元数和一个三次剩余筛给出。权函数仍只需模 18 的固定陪集。

- [**R2119-a-fixed-quaternion-theta-coefficient-for-the-actual-b2-torsion-corrections**](results/R2119-a-fixed-quaternion-theta-coefficient-for-the-actual-b2-torsion-corrections.md) 已证明。整 B2、三不除 u 且三恰除 p+1 时，实际两条有理三分之一点的挠修正之和除以原 3Y 的剩余值，等于固定四元数陪集 theta 级数第 p 项先在整数中除 12 再模三。证明消去三种细块标号及全部变化的原曲线参数。

## 当前缺口和工作文件

大循环次数检测尚不能自动下降到第一个 r 层。须单独证明每个足够深层中同一前缀的两个末边就能检测，并控制对应的全局点。

继续推进末边比较及固定素数塔上的实际 Mordell–Weil 支撑，同时保留一般小层提升问题。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
