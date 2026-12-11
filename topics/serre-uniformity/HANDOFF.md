# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：721754a89671c262cd2ed2d8fe5e1aa4dfbed04f。

## 近期已证明

- [**R2119-simultaneous-splitting-of-the-main-pole-and-both-elliptic-contact-divisors**](results/R2119-simultaneous-splitting-of-the-main-pole-and-both-elliptic-contact-divisors.md) 已证明。双零原点的 A、B、A−1728B 三项中，各自除 o(H) 外的质量都在实际射影 p 分点域全分裂。A 的主质量还满足 q≡1 模 3 且 q³≡1 模 p，A−1728B 的主质量满足 q≡1 模 12 且 q≡±1 模 p。每个真极点有 2、3 两个局部 p 次幂条件。

- [**R2119-a-saturated-actual-eisenstein-submodule-at-every-deep-line-conductor**](results/R2119-a-saturated-actual-eisenstein-submodule-at-every-deep-line-conductor.md) 已证明。固定满像的 r>37 后，在所有 r^{n−2}≥p⁵ 的层，实际末边除子的整个新置换分量同时注入 p 处的局部单位模 p 次幂，并在同一个 Y_r 雅可比的 Eisenstein 自由格中生成 p 饱和子格。对固定 r 和充分大异常 p 同时覆盖整、非整原点。

- [**R2119-local-detection-between-two-last-edges-in-every-deep-auxiliary-layer**](results/R2119-local-detection-between-two-last-edges-in-every-deep-auxiliary-layer.md) 已证明。任意 p 处潜在超奇曲线、任意 r≠0,±1 模 p 和 r^{n−2}≥p⁵，在同一个长度 n−1 的实际循环同源链后必能找到两条不回头的 r 末边，使其单位比在 p 处非 p 次幂。这排除了浅层继承的解释，无需满像或非 Wieferich。

- [**R2119-unconditional-local-detection-at-all-large-cyclic-degrees-in-every-supersingular-disc**](results/R2119-unconditional-local-detection-at-all-large-cyclic-degrees-in-every-supersingular-disc.md) 已证明。对 p 处任意潜在超奇曲线，任意素数 r≠p 及 r^n≥p⁸，必有两个实际循环 r^n 核的判别式单位之比在 p 处非 p 次幂。无需 Wieferich 条件、辅助满像或高度界，亦覆盖全部一般超奇剩余圆盘。证明比较同源图上的两个模 p² 标记并计算微分。

- [**R2119-auxiliary-logarithmic-moments-and-uniform-detection-in-both-elliptic-residue-discs**](results/R2119-auxiliary-logarithmic-moments-and-uniform-detection-in-both-elliptic-residue-discs.md) 已证明。任意 r≠0,±1 模 p 的辅助层，同源单位对数微分的二次和与三次和精确给出 E4、E6。非椭圆剩余 j 圆盘中全体比为局部 p 次幂至多允许一个模 p² 的提升。在 0、1728 两特殊圆盘中，任何分裂且非 Wieferich 的 r 都必检测到非零实际比，无高度或 r 大小限制。

- [**R2119-almost-linear-pole-dispersion-from-an-undetected-full-auxiliary-level**](results/R2119-almost-linear-pole-dispersion-from-an-undetected-full-auxiliary-level.md) 已证明。若满像辅助层 r 的全部实际比为 p 次幂，除 O(r³H/p) 的极点质量外 q≡1 模 pr，且 q 在射影 r 分点域全分裂。每个极点单独至多 O(r⁵(pr)^{1/(r−1)}H/p)。若所有固定辅助层最终均未检测，双零分支必须有至少 p^{1−o(1)} 个不同真极点。

- [**R2119-split-poles-and-the-absence-of-short-joint-binary-ternary-phase-relations**](results/R2119-split-poles-and-the-absence-of-short-joint-binary-ternary-phase-relations.md) 已证明。三挠检测为零时，除至多 12H/p+O(1) 的真极点质量外，q≡1 模 3p 且在 Cartan 二次域及三挠射影域全分裂。双零时至多 14H/p+O(1) 外二挠域也全分裂。主质量上两个三挠相位与二挠相位没有短整数关系。 逐极点质量为 O(H/√p)，双零时为 O(H/p^{2/3})。

- [**R2119-cm-calibration-and-the-exact-vanishing-of-one-actual-b2-correction**](results/R2119-cm-calibration-and-the-exact-vanishing-of-one-actual-b2-correction.md) 已证明。证明 G(p)=m+α、D(p)=−mG(p)²，等价于在固定曲线 y²=x³+9 上计算 m(3,−6) 的三挠坐标。每个适用的整 B2 原点至少有一条未平移的三分之一点在三处的第三分点域完全分裂。两条都分裂当且仅当 G=0。

## 当前缺口和工作文件

分裂结论控制的是同一原点的三个除子。仍须限制这些素数上的合计深度，不能由它们在固定 p 下的密度直接推出质量上界。

继续比较三个除子的剩余符号和分歧缺陷，并检验所有主质量均分裂时的整体限制。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
