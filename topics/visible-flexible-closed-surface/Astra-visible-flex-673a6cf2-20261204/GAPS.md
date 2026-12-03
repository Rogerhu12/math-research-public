# 全局缺口与可转用的闭族

2026-12-04（Asia/Taipei）。按[本题 README](../README.md)使用同一初始整面直径 $D$ 和包含反射的欧氏运动群。已知结果分布在不同的度量、曲面和参数族上，以下各比例均注明对象。

## 一、同一固定度量的数值完成与交付

本题 [R9036](../results/R9036-a-complete-fixed-metric-numerical-family-with-free-deep-refinement.md) 给出固定标记度量 $g_\dagger$ 的闭球面数值解。材料球、原度量、参数与整个时间段在精化中固定。所有时刻均为嵌入且族在 $C^2$ 中连续。下表给同一个实际交付场的全域界。

| 量 | 已证区间或界 |
| --- | --- |
| 初始整面直径 $D$ | $2.979727555618641508958025\le D\le2.979727742894692521814109$ |
| 全时间 reach | 每时准确为 $100000/328327$，与 $D$ 之比至少 $0.102215514046308176264829$ |
| 材料位移 | $0.100603553966637590582565\le\delta_{\rm mat}/D<0.171259$ |
| 图像位移 | $0<\delta_{\rm E}/D<1.363\times10^{-76}$ |
| 完整度量误差 | $\sup_{M\times[0,1]}\|F_t^*e-g_\dagger\|_{g_\dagger}\le6.00171258471\times10^{-12}$，预设求解容差为 $10^{-11}$ |

[R298 §10、§13](../../visible-flex-held-10pct/results/R298-the-complete-bf5e-marked-closed-family.md) 的实际径网为 706、814、1321 节点，终层用 626 径格的帽、高度角频 192 和动力角模 224 的领等新函数表示。旧层[R225](../../visible-flex-held-10pct/results/R225-strict-whole-disk-refinement-at-the-same-analytic-cone.md)有实点误差下界 $1.5294526383394505\times10^{-8}$，大于终层全域上界的 2500 倍。[R300 §4](../../visible-flex-held-10pct/results/R300-the-fixed-height-lower-curvature-marker-variant.md)将每个旧未标记层 $Y_n$ 都安装同一组标记，各层的全域误差对每个实数时刻恰等于 $\|Y_n^*e-g\|_{L^\infty(g)}$。任意时间划分都给同一个误差。原 1152 深层、59 个窗口、四标及时间范围逐层固定。原 R300 对照层的五个时刻 PLY 各小于 2.40 MB，均有 SHA-256。[生成器与输入](../../visible-flex-held-10pct/results/R294-registered-full-time-family-and-material-mesh-generator.md) · [五个 PLY 的交付记录](https://github.com/Rogerhu12/math-research-public/actions/runs/47092546465/artifacts/15712980003)

[R9033](../results/R9033-independent-deep-refinement-of-the-complete-fixed-metric-family.md) 在原59窗的外16格独立求解三个位置分量。真旧点误差 $>1.23334730\times10^{-14}$，细层全深域上界 $8.166582\times10^{-15}$。[R9036](../results/R9036-a-complete-fixed-metric-numerical-family-with-free-deep-refinement.md) 再用两个可加密的重叠补片覆盖全部活动1152微层、59窗及 $H$ 过渡，增量层用207和564个自由系数。原微层、过渡段及外段共六个固定真点均两次严格下降，细层新内块整域上界 $7.392819\times10^{-20}$、主曲率 $<3.214301$；粗、细两层的保守上界之间未宣称有整个内域的严格下降。故原限制性深模板已真正释放，公共切口不永久冻结。原宏、肩和公共界面的两阶迹亦可重算。相同的时间角作用使每个实数时刻的误差恰为该层整面空间误差，完整链已至预设 $10^{-11}$ 容差。

原[R229](../../visible-flex-held-10pct/results/R229-four-cartesian-levels-on-the-original-fixed-polar-disk-through-018.md) 宏高度4、6、8、10次及水平5、7、9、11次有三次严格进步；$.018$ 处两阶迹是输出。在实际最终六极输入上，[R9035](../results/R9035-the-actual-bf5e-polar-core-and-two-higher-closed-sphere-orders.md) 从高度12次、水平13次恢复准确终层词，以同一递推实际升至14/15及16/17次，原宏盘整域上界依次 $6.29620\times10^{-21},9.52671\times10^{-23},1.26774\times10^{-24}$。两个较高阶还安装在各自的 R9033 闭面内部环带；此处报告的主解是 R9036 本身的全深细场与其原宏阶。

**README 七项数值完成标准全部达到。** 公开 Actions 在提交 `ada3ae3181ad6d49a66c7fdd1e6c43969816d715` 重新生成四份实际系数、六点证及五份完整网格，逐字复现。工件 15758605251 共 3,107,051 字节，SHA-256 为 `2f070f9429dd7402a9df9493bf0bad22142be636961e52e0332c29227cf357a5`。本次数值交付无待办。严格精确存在及两个强比例仍各有下述数学缺口。[实际运行](https://github.com/Rogerhu12/math-research-public/actions/runs/47168737766/job/144475972326) · [下载五时刻网格及证明](https://github.com/Rogerhu12/math-research-public/actions/runs/47168737766/artifacts/15758605251) · [完整复算脚本](delivery/reproduce_fixed_deep.py)

## 二、精确固定度量的剩余命题

一个充分命题是找到固定的未标记 $g$ 的静态精确 $C^2$ 闭嵌入 $Y$，满足 R300 配方的平领、端点轴差、全局支撑和曲率余量。R212/R300 的角作用与固定标记随后直接给出精确的完整时间族。另一充分条件是一列同 $g$ 的静态自由嵌入，度量误差趋零，模去刚体运动后在 $C^2$ 中相对紧，且极限保留这些几何条件。只知道度量误差上界与主曲率上界不足以保证二阶导数等度连续。达到本题5%材料量化阈值的全域精确等距存在仍未证明。

[R293 §5](../../visible-flex-held-10pct/results/R293-the-complete-bf5e-cap-below-the-original-tolerance.md) 在深极部用原旋转图加 $H(r)P(x,y)$，其中 $P$ 来自宏盘表示，$H=1$ 于 $r>r_fe^6$。**受限的唯一性事实。** 若不停用这一补丁且宏盘位置本身有一张跨入深域的实解析极限 $X$，则无法由它延拓一个精确且高度非径向的宏盘。事实上，设 $Z=X+\Delta z(r)e_3$ 为 $H=1$ 段的深图，$\Delta z'$ 是真深坡与宏旋转坡之有号差。在宏开段，准确解有 $X_r\cdot X_\theta=0$，解析性给此式在延拓段亦成立。在深段，$Z_r\cdot Z_\theta=X_r\cdot X_\theta+\Delta z'(X_3)_\theta$。两处目标混合项都是零。[R229](../../visible-flex-held-10pct/results/R229-four-cartesian-levels-on-the-original-fixed-polar-disk-through-018.md) 给宏坡 $w/r=\kappa(1-2r^2/(3R^2)+r^4/(5R^4))$。[深格的原输入与读法](../../visible-flex-held-10pct/scripts/resume_980f70e5/fixed_cuff_modes.py)在 $x=\log(r/r_i)$ 的每个格上用有限 Bernstein 多项式表示 $w/r$。宏坡的两个非零指数项不可能在开格上与多项式恒等。因 $r_fe^6<10^{-5}$，两类坡在上述深段某个开子区间不同，迫 $(X_3)_\theta=0$，再由解析性伸至宏段。对于固定宽度的 Hermite 桥，补偿的一、二阶范数则由原端点差及其角导数线性控制；真实两侧迹若趋合，固定桥宽不妨碍误差趋零。这个深域论证不排独立拟合的深场、非解析的 $C^2$ 极限或一般 $g_\dagger$ 的精确嵌入，也不给自由系数类的数值误差底。R9033/R9036已经向真深度量加入独立的空间修正，同时保留真实接口与平领；该限制性公式障碍已从数值交付表示中解除。

相邻精确题 [R343](../../visible-flex-exact-nearby/results/R343-fixed-logarithmic-bf5e-cap-has-no-common-phase-metric.md) 由原 $H$ 过渡的非零角向第四模直接排除 R293 冻结公式的共同相位度量；R9036 在该整个开域独立修正三个坐标，故这个已知正缺陷不否决本次数值接受。[R344](../../visible-flex-exact-nearby/results/R344-exact-gripped-polar-disk-with-a-full-nonradial-outer-rim.md) 则在另一个可设计的旋转度量上给到任意预定外半径、有真平内盘及非径外端迹的精确嵌入盘，仍缺一条满足整圈反射闭合条件的外边界及宏观振幅下界。

正支撑球面还有一个全域等价表述。对未标记 $g$ 求 $w=|Y|^2/2$，置 $s^2=2w-|dw|_g^2>0$、$A=g-\nabla_g^2w$。方程 $\det(g^{-1}A)-K_g s^2=0$ 在整个固定球面求解，原领和材料见证由相应位置条件保留。精确解在一个正交变换之下唯一恢复闭嵌入，$s>\rho$ 及 $\|g^{-1}A\|_{\rm op}<s/\rho$ 保证全管半径至少 $\rho$。在近似解上，$C^0$ 度量误差不控制这一含二阶导数的标量残差；须用同一个 $g$ 独立计算。[完整全局恢复与固定度量线性化](../../visible-flex-new-mechanism/results/an-intrinsic-squared-radius-Darboux-equation-with-convex-thickness-bounds-and-a-registered-cap-correction.md) · [有效统一化与近似位置重建](../../visible-flex-new-mechanism/results/effective-uniformization-of-the-squared-radius-metric-restores-a-closed-thick-material-sphere.md) · [Tichy、McDonald、Miller (2014)，式(4)、(5)、(26)](https://arxiv.org/pdf/1411.0975)

[R9030](../results/R9030-original-metric-central-annulus-in-a-thick-closed-body.md) 将原冻结 $g$ 的一条正宽精确环带置入一族已具足够厚度和材料变化的闭面，余下整外域；[R9031](../results/R9031-two-moving-cylinders-exact-common-cauchy-collars.md) 对另一固定 $g$ 付清两座整柱和四个正宽精确邻领，余下两柱间的曲面。R9009、R9011、R9015、R9018、R9022、R9024、R9028 已付若干各自的全管；R9006、R9012、R9017、R9019、R9021 分别排除特定导数、分支、有限时间次数、实际焦点或保曲线类。增加这类固定对象上的分情形不会补足整外域。R9025、R9029 在本次所见正式结果目录缺号，未作已刊结论。

## 三、更强比例与模型选择

求一个闭族使 $\delta_{\rm mat}\ge.2D$，或使 $\delta_{\rm E}\ge.05D$，并保留完成标准其余条件。本题 [R9032](../results/R9032-bf5e-all-time-material-and-image-upper-bounds.md) 已对两个固定的 bf5e 族证明全相位 $\delta_{\rm mat}/D<.171259$，并把 R300 整像上界锐化为 $\delta_{\rm E}/D<1.363\times10^{-76}$。因此这两个固定族都达不到上述任一强比例，即使让同一物理动作遍历全部角度。该结果经由[邻题的十一条实际纬圈](../../visible-flex-new-mechanism/notes/bf5e-all-material-labels-and-all-phases-are-strictly-below-thirty-percent.md)恢复全域，而数值完成门的下界仍有效。另题厚壳和宏幅周期带的结论各自拘于其自由帽闭返。[相邻题交接](../../visible-flex-new-mechanism/HANDOFF.md)

[R9001](../results/R9001-exact-closed-flex-with-near-half-reach-ratio.md) 以 Hu 的解析环带定理取得一个精确闭族，任意预给 $\eta>0$ 可使全时 reach/$D>1/2-\eta$，但材料只证严格正。Hu 的 Proposition 2.3、Theorem 2.5 在外平领给 $P=\mathrm{id}$，内盘给 $P=R_\gamma$；半周对称强制同中心。故 $R_{-\theta}PR_\theta=P$，给内盘加杠杆仍逐材料点静止。若仅取消半周条件而保持正定水平发展，则内盘至多有 $P(x)=b+R_\gamma x$，相对运动是平移 $(R_{-\theta}-I)b$，幅度不超过 $2|b|$。反向手性不与该取向保持的发展相容。不同轴向的宏幅双领另有下述小倾角起点。[Boyang Hu, *Smooth isometric bending of a closed sphere* (2026), §§2.3、2.5、3.2](https://hexagonmath.org/pdf/2611.00534v1) · [本题 R470 的偏心领条件构造](../results/R470-eccentric-cuff-exact-closure-and-reach.md)

相邻题 [R1025](../../visible-flex-larger-amplitude/results/R1025-two-height-axes-yield-a-nonlinear-static-annulus-with-a-genuinely-tilted-planar-disk.md) 换用两种高度轴，已得到固定外平领和真实倾斜内平盘。其非零倾角尚无满足本题比例的有效下界。[R1303](../../visible-flex-larger-amplitude/results/R1303-finite-angle-transmission-has-a-full-all-mode-inverse-outside-a-discrete-exceptional-set.md) 在包含半弧度至四分之三弧度的区间，证明两张真实半曲面的全角模传输线性化除有限例外可逆；有限倾角下的非线性匹配残差仍待解。[R1252](../../visible-flex-larger-amplitude/results/R1252-a-true-small-isometric-branch-on-a-thick-closed-sphere-containing-the-macro-spindle-disk.md) 把小活动盘放进厚宏观载体，宏观材料核在该支上逐点固定。可考查一个实际倾角，在同一个带的两侧共同改变高度、度量设计参数和注册量以求传输方程的零点；一个未匹配点上有逆本身不能保证零点存在。

本题 [R9034](../results/R9034-an-all-mode-transmission-inverse-with-the-physical-angle-prescribed.md) 将振幅也作未知，给上述真实两半在预先固定物理配准角时的增广全模线性化：$[-1,1]$ 中除了有限个角可逆。该角是拼接要求，固定的两半在此角尚未接成面。对于平领唯一性，Ghomi–Spruck 第5.1定理要求相合曲线段本身位于 $K>0$，不能从共同平领 $K=0$ 直接传播旋转对称。[Ghomi、Spruck，*Rigidity of nonnegatively curved surfaces relative to a curve*，§5](https://ghomi.math.gatech.edu/Papers/rigidity.pdf)

对材料强目标，邻题[平台腰闭壳](../../visible-flex-new-mechanism/results/the-plateau-waist-realizes-a-thick-closed-marked-family-with-the-entire-polar-bridge-free-of-prescribed-rotation-rings.md)已有 $D<2.98$、全时 reach $\ge.30$、四个真实腰部标签给 $\delta_{\rm mat}>.942$。达到 $.2D$ 留有余量；主要未知是同一个 $g$ 上整片自由极帽的近似等距解。仅需保留四个腰标签及一块标记盘扫过的原位姿，便可让其余位置参与全域修正。[四点及一个扫过的开片](../../visible-flex-new-mechanism/results/four-axial-witnesses-and-one-transported-waist-patch-suffice-for-the-marked-radius-sphere.md) 对图像强目标，若在两个真实时刻取得整面直径差 $>.10D$，则由 Hausdorff 距离支配直径差一半直接达到 $.05D$。另有[明确 U 形闭壳](../../visible-flex-new-mechanism/results/R938-a-smooth-closed-turned-strip-with-uniform-reach-and-large-material-and-image-displacements.md)已给直径差及全部厚度、位移，但固定度量单点相对误差 $>1.1$，仍须改变嵌入机制。

Ghomi、Qiu、Raffaelli、Zhang 的定理给同一个度量的不可数个非全等紧曲面嵌入；其 §4.3 的局部构件以 $X\pm\varepsilon Y$ 配对，$ (X+sY)^*e=X^*e+s^2dY\cdot dY$。改变 $s$ 的绝对值会改变度量，因此这一构件没有提供本题需要的路径。[作者预印本，*Nonrigidity of smooth tight surfaces* (2026)](https://arxiv.org/abs/2611.17269)
