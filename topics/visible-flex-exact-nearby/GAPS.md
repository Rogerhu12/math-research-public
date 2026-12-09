# 同一可见精确闭等距族的剩余缺口

**截至 2026-12-09 05:47 UTC，原题尚未完成。** R607 给出一个两极及接缝均为真、旋数精确、原 Gauss 余源很小的显式标量。还没有取得位于可见几何管内并同时植入两个真开握的原方程闭零。原题只要求存在一个最终度量。可以在求解中选择这个度量，但它必须对随后整条弯曲族保持固定。[原题](README.md) · [前版缺口及旧锚点索引](https://github.com/Rogerhu12/math-research-public/blob/930dc0cbdebb0a64810f5fd3e2648a9ff4f17345/topics/visible-flex-exact-nearby/GAPS.md)

| 原题验收 | 同一对象上仍须证明的命题 |
|---|---|
| 1. 闭面、精确等距、全时嵌入与空间 $C^2$ 连续 | 求得一张完整、正则、三重对称的静态原 Gauss 零面，具有同一径向度量、同时植入的两个水平开圆盘及两边的完整 Cauchy 拼接。在这张面上一次选定共同的空间和材料相位，才能构造所有 $t$ 的等距嵌入。 |
| 2. 真握、可见位移与全刚体分离 | 在这张面上执行 R473 的握持相位构造，在共同静止的开片内安装 R576 的三个不等标记。须同时兑现 $\operatorname{diam}F_0(H)\ge .2D$、固定握持状态下的整像 Hausdorff 位移 $\delta_{\rm hold}\ge .05D$，以及允许反射的全欧氏配准量 $\delta_E>0$。 |
| 3. 全时 reach | 将静态解放入 R494 的加权一阶两项各 $\le2.5\,10^{-5}$ 及 Hessian 误差 $\le.23$ 的管内，并满足两端捐献领、曲率和支撑条件。已有证明据此给全时法向层和 reach。 |

## 1. 完整线性匹配和有限部分

R607 的标量是 $v_b+\xi d_1A_3+t-s+L$。两极真帽匹配至二阶，$|\xi|<1.699863\,10^{-7}$，旋数恰为 $\alpha=(-1114+3\sqrt3)/1693$，原 Gauss 余源的物质 $H^1$ 对偶范数小于 $1.220\,10^{-15}$。同场两逆标签的公共带宽大于 .000865，$b\in(.69447969872,.70523388664)$，对全部正整数的缩放主弦下界为 .5714555。[R607](results/R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md) · [R609](results/R609-analytic-characteristic-labels-at-the-explicit-physical-rotation-lock.md) · [四步共轭与真端口](notes/2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports.md) · [R612](results/R612-the-signed-phase-and-both-turning-symbols-at-the-explicit-rotation-lock.md)

R608、R618 已解物质角 $0\le j\le354$ 上的全部连续经向自由度、两帽、两规范、原 $16\eta,\kappa,\xi$ 列和相位行。四弧给 $|S|>.0047141229$、增广逆 $<1.228\,10^{10}$。R614、R616 控制正域及两原极口。R619 将 R618 与其指定的光学无穷投影 $P$ 双向相接，所得高 Schur 逆小于 8.760919。另一套经验证的光学投影有四种选择，其有限补的非负频率数和投影逆上界分别为 **94546 / 13.387163、95143 / 9.833352、95556 / 8.694200、93965 / 38.618949**。这四张名单各有自己的算术例外和端口。R619 在其原投影上的混合估计仍须对选定的新投影重价。[R618](results/R618-the-complete-original-control-meridional-phase-system-at-the-explicit-rotation-lock.md) · [R619](results/R619-a-phase-bordered-material-inverse-coupled-to-the-canonical-optical-exterior.md) · [四套投影及数值](notes/2026-12-08-e68bc6c3-R617-measured-complex-jost-bands.md)

**待证。** 在一套固定投影上给出双侧边值问题的实际有限 Schur 补及可用于真实余源的逆界。低物质角和光学角用各自的真实坐标与权。三组补空间未知量、两真转向点各自独立的高度和共法、$Q\Lambda P$ 和其反向帽项、两规范、三参数、相位以及 710 项经向历史的完整解与测试空间都须入式。因果初值解和有限正惯量可以作输入。它们尚未给出该边值算子的谱隙。[R615 的连续解与测试空间](results/R615-complete-trace-coordinates-and-the-inhomogeneous-material-comparison.md) · [R619 的端口及补空间](results/R619-a-phase-bordered-material-inverse-coupled-to-the-canonical-optical-exterior.md)

本轮在同一个有限问题上取得两种有号输入。R623 的两条真试场在完整闭形上的 Gram 最小特征值大于 .00013970611；加入双规范与真相位切向校正后大于 .00013970610。减去已回代的参考低块后，一个特征值大于 .00020786223、一个小于 −.00145434077。还须将这一参考低块换成同场真实低算子并支付全部误差。五个与原物质低测试的有号交叉已隔开零，两整列弱载和原三参数在两正翼的费用已有证明。光学方面，94546 名单的一次真 Jost 字典测量覆盖 41006836 个上三角频率配对，正反探针相对差 $<1.98\,10^{-15}$。在 $|j|\ge170000$，材料输入本身的每足误差仍有 2.626，超过约 .30 的可用预算。新北根 .0003 领内的有号密度为正，保留两端指定核后 $2^{26}$ 起同足首阶的剩余误差小于 .201396。纯常数场在两原规范核内的物理相位位于 (−.484447,−.4665974)，相应相位标量的材料右逆范数小于 7.4148。[两试场真实能量及相位读取](notes/2026-12-09-e68bc6c3-R623-original-probe-actions-and-two-measured-positive-energies.md) · [两规范与真实相位切向](notes/2026-12-09-e68bc6c3-R623-constant-scalar-phase-and-two-physical-tangent-directions.md) · [两参考回代及连续 turn 修正](notes/2026-12-09-e68bc6c3-R623-two-unshifted-meridian-responses-and-continuous-turn-corrections.md)

R624、R625 分别给两端参考密度 $p'_0(s_e)=C(u)s_e^{-2/3}$ 的真实 Jost 修正定号，使用两侧 $|j|^{1/6}$ 权和完整带符号角谱。北端在 $|j|\ge355$、$0<s_e\le.0000038249$ 的负号余量大于 .159833。南端在 $|j|\ge16384$、$0<s_e\le.0000115$ 的负号余量大于 .0714。全势与这两项的差、跨足及多次传播仍须付清。R627 的双侧耦合恒等保留中间所有低角历史；其零始同时间符号正则块的 .000420 门仍以两侧实际加权母算子有界为前提。[R627](https://github.com/Rogerhu12/math-research-public/commit/2e57e1a72a620074654aebbf9cbf168127d54bba) · [R624](results/R624-signed-root-resolvents-and-the-true-jost-core.md) · [R625](results/R625-the-signed-turning-profiles-and-both-finite-core-corrections.md)

以上进展确定了有限矩中的一些行与核，整张补矩和跨足、全历史反馈仍在待证项内。[R623 正二阶块与 34 行](notes/2026-12-08-e68bc6c3-R623-seventeen-neighbouring-polar-tests-and-a-positive-two-dimensional-material-form.md) · [五个真正低角交叉](notes/2026-12-09-e68bc6c3-R623-five-signed-couplings-to-original-gauge-free-material-fields.md) · [原正翼约束](notes/2026-12-09-e68bc6c3-R623-original-observations-on-each-complete-positive-wing.md) · [实测完整字典](notes/2026-12-09-e68bc6c3-R617-cutoff-for-the-true-equal-foot-insertion.md) · [有号转向密度](notes/2026-12-09-e68bc6c3-R617-signed-turning-density.md)

## 2. 一个响应的强界和非线性整邻域

对 R618 的**指定真实线性源**，连续经向补残差 $<8.84\,10^{-16}$，增广弱响应 $<3.07071\,10^{-8}$，场 $H^1$ 范数 $<1.07888\,10^{-8}$。两原 cut 的八物理槽均通过。第五、六层及北极口变系数 Robin 界将正式通过数提高到 **3679/4119**（包括单独证明的 2032 元）。北 4117 已通过，八槽最大值小于 .000857219。4116 的现有上界 .001114960 仍超门；连同其他元，**99 元已有上界仍超门，341 元尚无双图**。负带 1944 元的实二阶经向和 .0009 复带七槽均已覆盖，加入原控制和换钟后中部七槽 $<.000894$、三个根肩 $<.000297$，两腿任意子轨位移 $<.0000755190$。这个特定响应的负带覆盖已经完成。每元的统计继续细分同一个线性对象。[连续径向补源](notes/2026-12-08-e68bc6c3-R618-complete-continuous-source-complement.md) · [原控制响应](notes/2026-12-08-e68bc6c3-R618-material-field-height-angle-and-metric-observations.md) · [真实两 cut](notes/2026-12-09-e68bc6c3-R618-two-physical-cut-energy-budgets.md) · [已发表元及负带移动域](notes/2026-12-09-e68bc6c3-R618-real-material-jets-on-118-elements.md) · [第五层 255 个新元](https://github.com/Rogerhu12/math-research-public/actions/runs/48232380813)

**待证。** 取得完整解算子后，将其作用于原体源、两极、相位和握持领的允许源，证明闭强球上的修正大小和迭代费用。需控制八物理喷射、度量、根的移动和脚传输、复带累计损失、弱输出变化、两 Cauchy 回落和原式与型别修正的一阶差。R619 已在原投影上给平移四导权逆和齐次强恢复；其普通四导等价常数 $1.910\,10^{125}$ 与正翼至极点的粗 $H^4\to C^2$ 费用 $8\,10^{172}$ 尚不能证明球自映。R620 的五个参考响应有包括两极与全部接缝的显式 $C^2$ 候选；还要产生原非线性解，并在相应设计中用 Kazdan–Warner 恒等式去掉辅助列。[强权逆](notes/2026-12-08-e68bc6c3-R619-shifted-four-derivative-matching.md) · [R620](results/R620-a-closed-c2-reconstruction-of-the-complete-five-reference-responses.md) · [原式与型别输出](notes/2026-12-08-e68bc6c3-R607-complete-raw-type-source.md)

R626 在 R609 的原型别修正特征脚上采用胡博扬 §7.5 的偶残差。物理常数 $v+a$ 对原 Gauss 的精确改动只有径向项 $-2Ka$。离开真零时，原式主符号的行列式 $KW+F$ 和型别修正的 $KW$ 仍须比较。取 $2\pi$ 周期奇标签，$2T=2\pi\alpha\bmod 2\pi$；令 $\tilde h_N=R_{-T}h_S f_-^{-1}$，$h_N=\operatorname{Odd}\tilde h_N$，以 $\epsilon=\operatorname{Even}(\tilde h_N)\circ h_N^{-1}$ 为附加偶残差。返回图取 $F=f_-^{-1}f_+$ 时，R607 处有 $\delta\langle\epsilon\rangle=\pi\,\delta\operatorname{rot}(F)$，其中旋数以圈计，反向返回图则变号。南侧奇标签改变的第 $j$ 模乘 $\sin(jT)$。可在现成真足图上直接读取指定场修正所生的全部非零偶 Fourier 矩及复带尾，核对除以 $|\sin(jT)|$ 后的标签幅、导数及带宽。中间修正后的真 $b$、两端和完整边值逆、二阶余量，还须在同一邻域统一控制。型别相位的常数模在全部容许实状态对 $a$ 严格单调；一个共同负子区间的标量正密度积分，乘 $\langle\sqrt{1-(\epsilon')^2}\rangle^2$，即可给出对整邻域有效的斜率下界；式中导数在北侧奇标签坐标取。对完整返回图，南短领给两侧真实常数的逐点括号；在 R607 的同一实角，减小返回位移的导数严格大于 .1804 弧度每物理常数单位。若邻域中量得相应实括号，即可选出真正的目标旋数；共同复带上的非零偶谱另按式 (9) 核验以收敛到两张奇标签。[R626](results/R626-the-constant-field-and-the-even-phase-of-the-type-fixed-characteristics.md) 该路线把固定非零余源所需的强解半径与取得真零后可任取小半径的双握移植分开。[修正特征脚原文 §7.5](https://hexagonmath.org/pdf/2611.00534v1)

## 3. 两个真正握得住的开片和同一度量

**待证。** 对同一固定角带上的全部允许双领源，解正则极帽及完整外部方程，使两端真正的捐献领在同一张闭零面上同时匹配。要取得统一几何控制和弱连续性，或在所有领源上一致排除边界零、取得非零 Brouwer 度和强紧性，从而选出同一最终度量及两块开握。[固定角带的双握接口](notes/2026-12-08-e68bc6c3-R473-fixed-angular-strip-grip-forcing.md) · [非零度与同时植握](notes/2026-12-08-e68bc6c3-R473-simultaneous-grips-from-a-finite-matching-degree.md)

在该闭零上，两个固定开片的并集直径 $>4$、$D<4.212$、未标记整像位移 $>.21080102$。R576 的三个不等标记可全部放入一个开平盘；位移 $<.00009572$ 且 $C^2$ 扰动充分小，固定度量、$\delta_{\rm hold}\ge.05D$、$\delta_E>0$（含反射）和全时 reach $\ge1/7.5>.03D$ 同时成立。[静态双握零到整族](notes/2026-12-08-e68bc6c3-R473-the-closed-gripped-phase-and-geometric-margins.md) · [单盘内的三个标记](results/R576-three-fixed-planar-grip-markers-exclude-every-euclidean-registration.md)

[握持区的原定义](https://github.com/Rogerhu12/math-research-public/blob/09faf47d11ebbe12b7ff71d14f89cc4fcd972176/topics/visible-flexible-closed-surface/README.md)允许不连通闭集；在旋转相位族中，单个真正南开盘和北极孤立点可在字面上组成直径 $>4$ 的闭集。南侧整个极盘的经线长 $<.01834$，所以该盘本身直径 $<.03668$，而 $.2D>.8$。北轴上一点的固定也不给出非空北开握。实质握持仍采用上述两个有内点的相隔部分；北端原离轴角项不能凭三重对称忽略。[原极盘的真实几何范围](results/R494-complete-geometry-transfer-to-the-final-phase-corrected-threefold-scalar.md)

## 4. 可更换的存在性命题

R621 允许释放两数值规范并在南极及北根附近选择真正径向度量控制。它证明 R607 处的完整增广**线性**射击系统满射，并给任一完整增广零点的辅助消去。要用这条路，须验证径向控制对实际余源覆盖的强半径，或证明上述统一有限度。另可构造任意高角截断的真连续经向解列，以统一的实角 $W^{3,\infty}$、度量紧性、两真帽迹和握持管取得极限。单次很小的残差和单点定性满射均尚未提供这样的解列。原题容许改换度量和数值母面；换母面要在该母面重新落实可见几何及正则性。[R621](results/R621-free-radial-metric-controls-at-the-explicit-rotation-lock.md) · [投影耗尽的强紧性](notes/2026-12-08-e68bc6c3-R621-compactness-of-the-physical-meridional-primitive.md)

04:39 核对其他路线。胡博扬《Smooth isometric bending of a closed sphere》(2026) 的定理 A 给光滑精确周期族及两片真握，未给本题要求的 .05D 位移和 .03D reach 联合估计。相关课题 R9036 的同度量数值族把全时相对谱误差压至 $6.001713\,10^{-12}$，其 .1006D 是材料点位移。另一个课题 R940 在一张厚 Airy 球上已证双镜对称子空间仅留 $n=2$ 非刚核并构造同度量四阶路径，仍缺可见幅度下的非线性零点及真握。以上结果尚未替代本页任何一项。 [胡博扬原文](https://hexagonmath.org/2611.00534v1) · [R9036 的数值族与指标](../visible-flexible-closed-surface/results/R9036-a-complete-fixed-metric-numerical-family-with-free-deep-refinement.md) · [R940 全偶角闭球反射谱](../visible-flex-new-mechanism/results/R940-a-piecewise-Airy-meridian-gives-an-all-angular-bound-for-the-complete-linear-reflection-problem.md)
