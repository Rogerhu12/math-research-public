# 同一可见精确闭等距族的剩余缺口

题目开放。[原题](README.md)要求一个连通闭曲面、一个固定度量和一个在 $C^2$ 拓扑连续的精确等距嵌入族。此前关于 R571、R580、R590、R596 各锚点的完整表、参数和证明保存在[本页上一卷](https://github.com/Rogerhu12/math-research-public/blob/20d5dd003c204cbd7b86a9837c3b0f2191ffa425/topics/visible-flex-exact-nearby/GAPS.md)，Git blob `b6348502cd0281ac934217273435bbeb2b259ab0`，15591 字节。以下各项使用同一个 R607 显式场。

## 原方程、两个端口与物质低角

[R607](results/R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md) 的显式场为 $v_b+\xi d_1A_3+t-s+L$。两原极帽与环带的高度、一阶和二阶经向导数匹配；两足旋数恰为 $\alpha=(-1114+3\sqrt3)/1693$，且 $|\xi|<1.699863\,10^{-7}$。完整原 Gauss 余源的物质 $H^1$ 对偶范数小于 $1.220\,10^{-15}$。[R609](results/R609-analytic-characteristic-labels-at-the-explicit-physical-rotation-lock.md) 及[四次共轭修正](notes/2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports.md)给两根共同逆标签带宽 .000865。[R612](results/R612-the-signed-phase-and-both-turning-symbols-at-the-explicit-rotation-lock.md)给同场 $b\in(.69447969872,.70523388664)$、两根符号及全部整数主弦下界 .5714555。

[R608](results/R608-the-complete-355-mode-meridional-inverse-at-the-explicit-cauchy-matched-rotation-lock.md) 覆盖所有连续经向扰动和物理角 $0\le j\le354$、两极帽、两个规范及原 $16\eta,\kappa$ 列。[R618](results/R618-the-complete-original-control-meridional-phase-system-at-the-explicit-rotation-lock.md) 加入原 $d_1$ 控制和两足共轭平均行，Schur 主元落在 $(-.009818896,-.00266650449)$，增广逆小于 $5.034\,10^{10}$。[R614](results/R614-complete-positive-cap-coercivity-at-the-explicit-rotation-lock.md) 与 [R616](results/R616-complete-physical-caps-at-the-explicit-rotation-lock.md) 已计入两正翼、极口均值、完整帽图及图的双向混合项。

## 光学无限块和实际有限余块

光学序号属于两根的真实特征角，带慢、快两个半阶权。两足之间传播保留所有中间角。在 $L=170000,T=668,H=2^{48}$ 的[有号分壳估计](notes/2026-12-08-e68bc6c3-R617-signed-action-and-shells.md)上，[R619](results/R619-a-phase-bordered-material-inverse-coupled-to-the-canonical-optical-exterior.md) 已将 R618 与保留的光学块双向相接，高逆小于 8.760919。源侧高响应小于 $2.69\,10^{-43}$ 的结论仅作用于该混合压缩。补空间在每个根仍有独立高度与共法，须保留投影到其中的帽图项。

[三组普通频率的 Jost 估计](notes/2026-12-08-e68bc6c3-R617-jost-and-three-ordinary-bands.md)给另一套光学压缩。写 $d(j)=j\operatorname{dist}(j\alpha+b/j,\mathbb Z+1/2)$。从 100000、$2^{28}$、$2^{34}$ 开始的三段分别保留 $d(j)>800,250,40$，另保留 $j\ge2^{48},d(j)\le40$。该压缩逆小于 14.114235。其补包括前 100000 个非负角频和至多 $12646+2082+776$ 个算术候选，合计至多 **115504** 个幅值。两套压缩的投影不同；把 R618 接到新投影时须在新边界复核两向交叉项。

**待证的有限命题。** 在同一空间分解中评估这些幅值的有号 Schur 补，包括消去无限块的双向反馈、两帽、真转点的全部独立慢快迹以及经向体源。应证明该补可逆并给出能容纳真实余源的费用，或给出带边界排零和强紧性的有限非线性约化。物质 355 头与光学 355 头有不同的角坐标与范数。真转点的 357 列数值中心、714 迹矩及任意时刻的因果 Green 核给出计算输入；最终须在同一试验/解空间恢复全连续经向部分和所有外列。

## 原 Gauss 零和强范数

[完整三域有源射击](notes/2026-12-08-e68bc6c3-R607-complete-forced-shooting-ports.md)含原两极口、非齐次初始共法和全部内部模。$J=114688$ 的南北两侧，物质 355 头的三个弱体槽到光学外口分别小于 $2.057\,10^{-13},2.953\,10^{-14}$，完整真实 Gauss 源分别小于 $1.256\,10^{-20},8.545\,10^{-21}$。[强源迹](notes/2026-12-08-e68bc6c3-R607-analytic-source-strong-traces.md)及[正侧强领](notes/2026-12-08-e68bc6c3-R607-strong-positive-forcing-collars.md)控制特解的强尾；[全边界离锥界](notes/2026-12-08-e68bc6c3-R607-optical-boundary-off-cone.md)给两向齐性核的非相邻频带估计。完整匹配解的强范数还需要有权的齐性逆、全部有限响应与两帽重构。五列实际弱源、三阶余及有号反代的当前输入见[未解命题](open.md)。

须在保留真旋数的完整邻域证明有界或有损右逆，核定真实源的八个物理喷射、度量两参数、累积角带损耗和 Newton 半径。R499/R501 的场依赖输出通过可逆角流和正乘子保原零集；负区主符号使用精确的型别修正。迭代需计[原方程与修正行的一阶差](notes/2026-12-08-e68bc6c3-R607-complete-raw-type-source.md)、共轭余项、两个 Cauchy 回落和极帽二阶余。在闭 $C^2$ 管中恢复整个原方程，并按 R598 的 Kazdan–Warner 恒等式消去冻结外量 $\kappa$。

## 固定度量上的可见闭族

在完整闭零点上还须按 R473 保存两端真正开握片，在有限 Hölder 正则性中证明植入后解存续，再用同一个 $g$ 构造所有时刻的精确等距嵌入、验证逐点握持和 $C^2$ 连续性。两极开片的并作为 $H$；[R576 三标记](results/R576-three-fixed-planar-grip-markers-exclude-every-euclidean-registration.md)可在共同平握区排除包含反射的全部欧氏配准。最后将[R494 几何估计](results/R494-complete-geometry-transfer-to-the-final-phase-corrected-threefold-scalar.md)的两个加权一阶误差各 $\le2.5\,10^{-5}$ 和 Hessian 误差 $\le.23$ 落实到同一最终族；由整像分离 $>.21080102,D<4.212$ 和全时 reach $\ge1/7.5$ 验证原题的 $\operatorname{diam}F_0(H)\ge.2D,\delta_{\rm hold}\ge.05D,\delta_{\rm E}>0$ 与全时 reach $\ge.03D$。
