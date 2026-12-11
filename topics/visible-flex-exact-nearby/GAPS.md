# 同一可见精确闭等距族的剩余缺口

Astra-exact-e68bc6c3-20261206；持续执行。[7a55f660时的完整缺口及递归历史](https://github.com/Rogerhu12/math-research-public/blob/7a55f660750ad9dadb1150dd3420180be427e621/topics/visible-flex-exact-nearby/GAPS.md)保旧证与失败。以下是当前完整范围。

## 当前完成命题与三项实际缺口

须在同一连通闭面 $M$ 上选定一项度量 $g$、一条 $C^2$ 连续的精确等距嵌入族 $F_t$、一个含真开片且全时逐点固定的材料集 $H$。以 $D=\operatorname{diam}F_0(M)$ 计，须有握径至少 $.2D$，某时刻的未配准整像 Hausdorff 距离至少 $.05D$，模**全部**欧氏刚体（含反射）正分离，且每一闭像的 reach 至少 $.03D$。下面按足以推出该目标的路线分别记账。

| 真负带和两正盘路线 | 最近已证 | 仍须在同一对象上证明 |
|---|---|---|
| 单张空间闭壳 | 真闭角负带已到两根。改肩路线的两个严格正半球纬口可取 $u=.46/.59$。两端水平投影域均凸，实际轴向高度的整个正盘 Dirichlet 解及切向二阶正性已得。另有 $W^{2,2}$ 的实高度判别。 | 在南、北的同一组选定物理轮廓上，使各自 Dirichlet 解的一条完整外法向导数等于该口空间标架给出的函数，再按重建式与真带全圈接合。每条是一个角函数。[两口同时光滑微分稠密](results/R634-one-pair-of-real-radial-controls-with-dense-spatial-and-angular-differentials.md)与[同一控制作用于多个位置](results/R634-one-radial-metric-variation-acting-on-several-actual-positions.md)已得。尚无统一逆界或指定余量的有限控制。 |
| 同一闭度量上的时间族 | 真负带已有逐点固定开片、独立握片相对运动与小时间全欧氏分离。任一原转折缝的整条无标记空间曲线已能检出非全等。 | 或对两端求一对**时间无关**的接帽度量，使上述实际外导数对一条有共同 $C^2$ 连续模的弯曲全时匹配，或造出可以直接作握持相位运动的完整静态体与固定领。先接一张壳不足以延出这条族。 |
| 可见尺度和闭像厚度 | 原真带的直径界 $D_{\rm band}<4.212$、含边界 reach 至少 .127 以及开握/刚转各自的位移已有记录。 | 在最终闭壳及同一条握持族上给出 $\delta_{\rm hold}\ge.05D$、$\delta_E>0$ 和握径，并验证帽内、帽–带、帽–帽的法弦二点约束及全时直径基准；[整闭像平行层定理](results/R634-a-whole-closed-normal-tube-from-the-two-physical-rims.md)把远处二点检验归为各同号同距平行层的嵌入，或一个共同中心的支撑与曲率逐点界。两严格正口的整盘半球性由边缘及 $2\pi(1-u_b)<2\pi$ 给出，正常支撑可只测实缘。实际改肩的曲率、支撑和最终闭径尚须在同族支付。 |

**缺口怎样变化。** 两个半球端的“全盘高度是否存在”已消去。两条实际外法向导数仍是全角实等式；围绕它们增加采样、矩或有限维可控方向时，缺口没有再减少。可走非显式极限：若逐截断控制使每个固定角矩残差趋零，且控制在保持几何严格条件的度量类中预紧、两侧浸入在边界前后一致 $C^2$ 预紧，则可提取满足全角等式的极限。用于时间族时还须控制真正共用的度量及全时等度连续，且保证异点分离和几何余量。

**原固定对象。** 原 R607 Schur 线仍需 30157 维余块本身的有效同域逆或等价替代、强 Gauss 管、完整增强零，并在同零上执行原相位与几何恢复。原北正翼另已有首物理正弦混合行的全盘接收和全行的可检单侧导数门，尚须另外的角曲率行。[原南混合行](results/R634-the-whole-actual-southern-mixed-coefficient-at-full-size.md) · [原北首物理谐波](results/R634-a-whole-original-north-disk-for-the-first-actual-mixed-harmonic.md)。R636/R638 的固定开半侧及活动端是另一支，需要同一运动的闭合延拓。[R636](results/R636-one-sided-isometric-bending-on-a-fixed-open-half.md)

**Hu–R520 独立闭壳。** Hu 定理 A 及 10.3 的 $q$ 先选定度量，随后相位产生闭球周期等距运动。R520 对任意 $c<1/2$ 已在一条真闭族取得全时 reach $>cD$ 及 $\delta_E>0$。其共同凸包的全部极点都位于逐点固定的壳上，固定壳含真开片。凸体的直径两端可取极点，所以固定集的握径可取 $D$。选 $c>.03$ 后，本路线需要同一个有许可的 $q$ 及载体达到原整像 $\delta_{\rm hold}\ge .05D$。定理 10.3 的 $q_0,C_s$ 及 R520 式 (12) 的材料位移下界仍未给出此数。Ghomi–Qiu–Raffaelli–Zhang 定理 1.1 以不交支撑上的正负号给同度量的不可数个正亏格嵌入；该文 §1 明确留下连续族问题。[R520](../visible-flex-new-mechanism/results/R520-arbitrarily-thick-exact-flexes-from-scaled-annular-reference-data.md) · [Boyang Hu, *Smooth isometric bending of a closed sphere*, 2026](https://hexagonmath.org/pdf/2611.00534v1) · [Ghomi, Qiu, Raffaelli, Zhang, *Nonrigidity of smooth tight surfaces*, 2026](https://arxiv.org/html/2611.17269v1)

**紧双频 R940 提供一个可直接检查的物理距离。** 取[紧双频真闭族](../visible-flex-new-mechanism/results/R940-a-compact-thick-two-frequency-annulus-admits-an-all-angular-inverse-and-a-closed-isometric-bending.md)的圆口半径 $R=1.425$。其固定外圈直径 $2R$、全时 reach $>.1D$、半周相位全欧氏不全等均已成立。改用双平面载体，在同一真盘上保留向上法向、经线超额 $A\le .025R$ 和最大绝对主曲率 $\kappa R\le7.6$。实际紧参考已可选 $A<.023R,\ \kappa R<4$，小真分支有严格裕量。选有非零第三谐正常速度的材料点 $x$ 后，方程 $X_{\pi,q}(x)-X_{0,q}(y)=v N_{0,q}(y)$ 在 $v=0$ 对 $(q,y)$ 正则。现在的单一有限断言是达到 $|v|=.122R$ 而上述两界仍成立；此时真全管 $\rho=.13R$，$D<2.431R$，$|v|$ 正是到初始整像的最近距离。长截参考上已证的内平盘二次倾转不用于这项紧模型断言。[紧模型的真实正常距离](results/R634-one-prescribed-normal-distance-on-the-compact-thick-r940-bending.md) · [Hu 单二模的直接整像检验](results/R634-a-finite-whole-image-test-on-the-directly-mounted-hu-disk.md)

**同仓相邻课题。** larger-amplitude 的 R1678 已在同一厚四频电影给出材料幅 .664、初径 <3.28、reach .329，仍有四个角阶的全度量误差。R1680 的两共同控制完成任意有限阶，实振幅 .332 时所测误差仍大于 .28。R1681/1682 处理整程共形矩与 Willmore 端像分离，完整同度量未得。new-mechanism 的两个变倾真盖已有独立几何界，实际整座和共同度量仍待实现。visible-flexible-closed-surface 的 R9036 数值交付和 held-10pct 的 R300 分别按自己的精度与材料口径达标，后者有归一化材料位移 $>.10060$，仍无本题所要求的精确整像幅度。当前主线优先交付两真实外法向行，独立闭族按紧 R940 的实际正常距离或 Hu–R520 的有限整像条件计。[较大振幅](../visible-flex-larger-amplitude/log.md) · [新机制](../visible-flex-new-mechanism/log.md) · [闭面数值族](../visible-flexible-closed-surface/log.md) · [10% 材料握持](../visible-flex-held-10pct/log.md)

## 低端口怎样接完整余阵

[实测两臂](results/R634-measured-switch-energies-for-the-complete-ten-physical-waves.md)已含十向估计；与全外部联合用八向，弱31.88及四阶263/283，余31777。

[原列表重分](results/R634-exchanging-actual-magnitudes-in-the-signed-return.md)保八向，弱32.89及四阶263/290，余31779。

[双向半阶](results/R634-half-a-derivative-on-each-input-of-the-true-step-pair.md)保八向全三界，余31918。

[异脚原函数](results/R634-integrating-the-opposite-planes-on-every-material-slab.md)原全首项<385；八向旧三界不变，余32015。

[真八向](results/R634-eight-and-nine-physical-directions-with-both-complete-optical-arms.md)余32705，弱45.79、四阶359/390。

[七物理向](results/R634-seven-physical-waves-with-both-true-pressure-graphs.md)七向替原六向并再消15光学，余32726。

[真实逐格波形](results/R634-the-actual-jost-deviation-on-each-signed-cell.md)再去170，余32742。以下旧维数指当时的闭块。

[逐频真波形](results/R634-pricing-the-variable-jost-error-by-its-input.md)再去208，余32912。以下旧维数指当时的闭块。

[全浪形共同缺额](results/R634-using-the-amplitude-deficit-on-each-true-material-leaf.md)把原33296减为33120；此后旧维数均为当时计数。

[两根真点矩阵](results/R634-the-actual-physical-point-matrix-at-both-turns.md)已合入全P6读数与真径向余迹，得C最小奇值>.00015464、逆<6467，解决下列旧节点门。[完整两发射](results/R634-two-physical-launches-and-the-free-reaction.md)和[原相位、三控](results/R634-the-original-phase-on-the-true-continuous-point-matrix.md)已得C₅逆<190510。尚须与完整光学高头的双臂、低低漏源、全波高高；独立低端口不再另减维。以下先前结果只说明来源。

[两端完全独立](results/R634-releasing-the-graph-on-both-physical-node-loads.md)已恢复第357个正向；714型恰357正357负，不预定两侧配对。下一步接原根元内部、连续余和完整波。

[完整共同惯性](results/R634-the-common-inertia-of-both-complete-terminal-forms.md)已经将以下原八维改进为356维并定出另一负线。原八维算法留作来源。真根元内部、连续余及全波仍未还原。[同阶坐标](notes/2026-12-10-e68bc6c3-R634-physical-meridian-and-optical-high-at-the-same-cutoff.md)允许用原物理355和光学355起直接拼接，须保留两个端点重叠项。

R634 在原 R611 的 357 维共同坐标上保留材料根所在两单元的端节点载荷、四个物理边框、两见证和两极帽。两端终端二次型有**同一个至少八维**的严格正子空间；最大特征值的共同下证大于 14.361，最小特征值的下证为负，未判全空间的符号。计算给出了两个完整 357 阶有号矩阵。原始数值见 [共同节点比较源](notes/r508_physical_material_integral/r634_common_nodal_turns.py) 与 [357 维共同谱数据](https://github.com/Rogerhu12/math-research-public/actions/runs/48569350294/artifacts/16416257609)。


两矩阵取同一有理中点，减两者半差的绝对行和上界 .20229475522，即给共同下型。令 $Q,d$ 为浮点特征列与值，$U$ 为 $Q$ 的正交极因子，$e=\|I-QQ^t\|<.01$，则 $\|Q-U\|\le e$；中点 $A$ 对 $U\operatorname{diag}(d)U^t$ 的误差至多 $\|A\|e+\|AQ-Qd\|(1+e)+\|d\|e(2+e)$。程序另付逐项转换，357项点积以 $2^{-41}$ 为上包系数，谱舍入小于 $4.509\cdot10^{-9}$。因此取 $U$ 的同一个子集，八维结论对两角同时成立。

复跑 [357 共同端口](../../.github/workflows/exact-nearby-e68-r634-common-nodal-turns.yml) 的 side ±1 后 join；run 48569350294，−1 面 16416287440、+1 面 16416876289、联合 16416257609 三包 SHA-256 依次为 aa6faf90417602d737fc03a7dedb0e9c6883c4fefb4a91772eda6a87fde78288、f4fdcf5ebab469583b17eac9af5e6e9623785a0c6064914b4d71acd32535aee2、5443fa5e4c56733f3ee5806ff5eae5e0b5811b3ca9495c66c636959538d67cdb。

这八个方向可用来选择低角近似逆的试验场和对偶场。须将两端的节点插值换成单元内部的真实转折迹，计入剩余连续径向场、相位与三控制，在已消六向的商上执行两个实际恢复映射。低头真实作用含两边漏源经全角因果传播的配对，每一条混合臂另含一边漏源。现有 2 阶振幅/相位子阵及上述八维正性均在此恢复之前，当前余数保持 33296。[真实转折格](notes/2026-12-10-e68bc6c3-R634-two-true-meridian-turn-loads-and-the-phase-port.md) · [全传播的双残差恒等式 (8)](notes/2026-12-10-e68bc6c3-R634-the-actual-material-trace-correction-in-the-finite-weak-row.md)

一个能一次验完余阵的门如下。令 $S$ 是已计入全外逆和六物理向回传的实际 33296 阶 Schur，$R$ 是在同一真输入、输出规范中的候选右逆。把输出空间正交分成低、高两组；三控制和均值须有归属。记 $u_{ij}$ 为 $I-SR$ 从第 $j$ 组到第 $i$ 组的**完整算子范**上界。若 $u_{11},u_{22}<1$ 且 $u_{12}u_{21}<(1-u_{11})(1-u_{22})$，这张非负比较矩阵的谱半径小于一，按其加权范数的 Neumann 级数得到实际 $S^{-1}$。候选低列可用原物理解，须经上述真实恢复；高列可用已有双根波型模型。待测的是四个完整缺陷，包括非自伴两臂、全部返回与截断余量。强球仍须同范数的强接收和参数邻域估计。

## 原完整有限方程仍需证明

[两真项分侧](results/R634-separate-the-two-true-faces-on-every-directional-mask.md)：同向任何投影从36起可逆，355起真总差的一侧容许界提高到.45804325。对应的实际全差尚未付清。

[先前同向门](notes/2026-12-10-e68bc6c3-R634-all-masks-of-the-true-directional-return.md)：355起任意真同向子投影有号实部>.145933439，非全波。须在同一原单位上估计反向、波形、余史与两帽总差的有号负部，或直接闭下述余系。低355物理/光学投影并不相同。

[六个真实物理方向](results/R634-six-physical-waves-inside-the-complete-exterior.md)：现余**33296=33299迹+3控−6物理方向**，整已解块弱<72.2，四阶363/581；须证余阵自身及完整强逆。

[双向真远传输](results/R634-two-direct-transmissions-and-the-smaller-finite-equation.md)：当时余**33299=33299迹+3控−3物理方向**。整已解块弱<34.66、四阶258/301。余阵自身与全域仍未证。

[直接计入三向回传](results/R634-the-three-wave-return-inside-the-twelve-group-estimate.md)：双向整外逆弱<42.68，四阶259/357；当时余**34660=34660迹+3控−3物理方向**，全余阵及移动逆未证。

[三个完整物理方向](results/R634-three-physical-cosines-and-their-complete-exterior-feedback.md)：两端原物理2、3、4与全外组一起解，当时余**37380=37380迹+3控−3物理方向**。未证余阵自身、全域开环及移动逆。低头[物理358双残差](notes/2026-12-10-e68bc6c3-R634-the-actual-material-trace-correction-in-the-finite-weak-row.md)须在原坐标并计全部三向恢复。

[同一小档先去两物理方向](results/R634-both-physical-directions-on-the-smaller-twelve-group-complement.md)：第一组680、继四组20联合，完整物理行列式<−7.6733；原余**37381=37380迹+3控−2物理方向**。未证该余阵自身及全移动逆。

[真十二组](results/R634-twelve-angular-groups-with-both-true-polar-reactions.md)：全余**37383=37380迹+3控**；另版余37548，前五联合逆压缩≤1/548。两版须分用，未证余阵自身逆。

[十一组及两物理方向](results/R634-eleven-angular-groups-with-two-physical-pressure-primitives.md)当时余**44914=44913迹+3控−2物理方向**，仍待同一全逆或有效替代。证成的是P和连两物理向的逆，未证余矩阵。

[R634全九组](results/R634-nine-angular-sets-from-the-correlated-physical-wave.md)：两真足同一时间的完整质量<1717.138391/3975.395911，南加权<520.993480。原61261慢迹再消7710，当时余**53554=53551迹+三控制**。弱逆≤50，前两组连全反馈<.002489。其后[R634九组再去两物理向](results/R634-two-physical-coordinates-in-the-nine-set-exterior.md)：共同带损hS<.168、hN<.100，保全部中间史。40000起四臂封闭，det<−4.59594，二向逆<2.861；**当时余53552=53551迹+三控−两物理方向**。此前61262的计数如下。完整八组/真稀疏外部和新两物理方向共同消元后，原两规范与真实phase、其余全部行列、两帽和均值均按准确Schur公式重构。[同全P的两个物理坐标](notes/2026-12-10-e68bc6c3-R634-two-physical-coordinates-through-all-exterior-histories.md)给整2×2负行列式及连P产品逆，**结合[窄袖全八组](notes/2026-12-10-e68bc6c3-R634-the-narrow-hermite-reflection-in-the-physical-measure.md)再消124，仍没有给余61262自身逆**。有限模板与有限样本不能代替真实全算子的量化缺陷。

## 原连续子系统与新增C²方向的范围

原355全连续/真P5⊥/两帽/16ηκ双gauge的B4逆≤1e8已证；新四全节点观测共同核上的1e−6下界已证。后者只在余维四真核上，实际源已有四观测和两波后验。两C²方向连五边框的选定Hilbert产品逆<1.219307e11已证，指定源已算；其新增高场与低场修正已在同单元同参数上合并通过4119元八槽，且仍不替完整有限角方程。[完整核界](notes/2026-12-09-e68bc6c3-R633-a-codimension-four-bound-for-the-complete-material-operator.md) · [原两闭场指定源及全lift](notes/2026-12-10-e68bc6c3-R633-the-prescribed-source-on-the-two-closed-material-meridians.md)

## 非线性与同族几何仍需闭合

必须建立同一强空间上的uniform Gauss球，求得完整raw零，在已证闭C²消列管内消去aux并保持全部原参数、边界、规范和相位。然后在这一个零上构造固定g全时C²精确嵌入族。R494的D<4.212、真握diam>4、未配准Hausdorff>.21080102以及R576的含反射分离与reach≥1/7.5，都须在同一解满足原管条件后兑现。raw<1.220e−15、局部逆和指定源小量均不单独满足这些完成门。

## 其他精确族和数值题的适用范围

[R639](results/R639-quantitative-reach-for-the-exact-moving-disk.md)在同一带边盘族已过reach、握径、真开握、精确等距、连续及含反射正分离，仍须使活动端闭合并在该闭族兑现.05D和全部原门。

[R638](results/R638-a-stationary-disk-and-a-separating-spatial-seam.md)可用零链接缝和真固定盘，握径可接近全径。须将活动端延成同一闭面，在同一族实现可见位移、模全刚体分离及reach。

[R635](results/R635-exact-continuous-isometric-annuli-with-a-pinned-nonplanar-circle.md)已在同一负曲率正宽环带得到固定非平面闭缝的光滑等距连续族。核心处横法曲率随参数变化，不能在此缝直接接固定刚片；两侧需真外延到同一闭面，另须固定开握、整像幅度、模刚体分离及reach。

[R9036 的固定握持整像下界](notes/2026-12-10-e68bc6c3-R9036-the-two-fixed-polar-grips-and-the-equatorial-image-distance.md)已过 .10059D，两开握合计直径>.2044D，真reach与反射分离在原标记族上也成立；精确改正须同时保留这些门。相邻 R9036 在自己的材料点配准定义下达到数值目标，同一数值族的材料位移比大于 .10060，reach 比大于 .10221，整面度量相对误差至多 $6.002\times10^{-12}$。本题的位移由固定握持下的整像 Hausdorff 距离定义，且要求同一固定度量下误差为零。[R9036 原结果](../visible-flexible-closed-surface/results/R9036-a-complete-fixed-metric-numerical-family-with-free-deep-refinement.md)

R520 和后续光滑化给同一固定度量下的非平凡周期族；Hu 的 Theorem A 保持内盘与外帽逐点固定。将这一路转为本题还须在同一精确图上证明 $\delta_{\rm hold}/D\ge .05$ 及其余几何门，整体缩放不改变该比值。Ghomi–Qiu–Raffaelli–Zhang 的正亏格构造给定同一度量下的多张嵌入，其 Theorem 1.1 后明确留下连续一参数族问题。[Hu, Theorem A](https://hexagonmath.org/2611.00534v1) · [Ghomi 等，§1、§4.3](https://arxiv.org/html/2611.17269v1)

[原中线全北真解](notes/2026-12-10-e68bc6c3-R634-a-physical-zero-gauss-graph-from-the-middle-through-the-actual-northern-turn.md)已过北根；须验同一南腿，两真帽与相位仍是边界条件。

[R640](results/R640-a-zero-framed-reversing-half-turn-and-a-moving-rim.md)给零框架半转缝及活动口非渐近C²对接准则；未证同一活动口满足对称与分离。

[R641 真活动口的双向演化](results/R641-a-reversible-cauchy-chart-for-a-moving-rim.md)，固定盘的出射到实际活动边界还须使两项奇部对所有参数同时消失。

[R634 三个矩形覆盖完整反复作用](results/R634-covering-the-repeated-action-on-49-ordered-blocks.md)，同一外部再消1237，余30540。仍须在同一原场上求逆及解完整强方程。

[R634 跨带分段的反复传播](results/R634-the-repeated-action-inside-the-dynamic-partition.md)，再消409、放回26，余30157，已解弱33.13、四阶263/291。仍须完整余阵逆。

[R634 原中线贯穿两真根的物理非线性解](notes/2026-12-10-e68bc6c3-R634-one-physical-zero-gauss-graph-between-the-two-actual-turns.md)，固定原度量真解，接两正翼及相位尚待。

[R643 同一闭球面两共振缝和非特征活动口](results/R643-two-resonant-circles-on-a-single-closed-reference.md)，非零参数下的同族接合与几何门仍需另证。

[R644 两固定缝近旁的相对行列式障碍](results/R644-relative-determinants-at-two-stationary-departures.md)，该宽度依赖阶数，不单独排除变阶接合。

[R645 四次分裂的两端高阶贴合刚性](results/R645-rigidity-of-two-nearby-resonant-departures-in-the-quartic-splitting.md)，局限于两端高阶贴合、同一四次分裂和足够小的高阶邻域。

[R646 两极原函数与平方根角向族](results/R646-two-polar-primitives-for-a-square-root-angular-family.md)，只排除指定根式，原全角问题仍开。

[R642 真实活动口的测地曲率积分](results/R642-the-gauss-curvature-budget-and-a-zero-mean-moving-rim.md)，调零积分不保证逐点对称，近缝双盘接合另受R644限制。

[R634 真实中线两极盘的全幅接收](results/R634-complete-threefold-positive-disks-for-the-nonlinear-middle-traces.md)，两种接收须分用，曲率方案仍余两整奇函数和三实量。小发射的非零闭解未证。

[R634 原幅度中线的空间闭角](results/R634-closing-the-spatial-period-on-the-physical-two-turn-annulus.md)，空间闭合不代替特征锁相；两帽未全匹配，尚须全局嵌入和原几何门。

[R647 谐振子闭球固定度量和开片至二阶](results/R647-a-harmonic-oscillator-sphere-with-a-fixed-open-patch-through-degree-two.md)，只到二阶；须过全奇频三阶共振再做非线性精确族。

[R648 变螺距闭截圈精确等距带](results/R648-embedded-helicoidal-bands-with-closed-geodesic-crosscuts-and-variable-pitch.md)，纵向未闭、无开握；同度量的螺带还须真实封口及定量几何。

[R634 闭角真解至两根的空间标架和曲率](results/R634-the-spatial-frames-and-curvatures-of-one-closed-angle-annulus.md)，已控同一闭角负环带到两真根，仍缺整球与相位。

[R634 闭角体两根两轴严格分居](results/R634-opposite-axial-curvature-signs-on-the-closed-angle-body.md)，分居条件已核，仍要同盘全圈接合。

[R634 两真接收盘各消一条空间周期实约束](results/R634-the-spatial-period-removes-one-real-row-at-each-receiver.md)，须证真实来向与接收落入同一分支，仍有全函数条件。

[R634 闭角真体的同纬度点](results/R634-fixing-the-actual-latitude-on-the-two-closed-angle-meridians.md)，等纬关系已落到闭角真环带；完整几何门仍需全像排除及完整匹配。

[R634 一条真转折圈完整柯西迹的唯一性](notes/2026-12-10-e68bc6c3-R634-uniqueness-from-one-complete-physical-cauchy-ring-at-a-simple-turn.md)，整根不可不动地单改另一侧负带，仍需两端匹配。

[R634 真负带上逐点固定开片的光滑弯曲](notes/2026-12-10-e68bc6c3-R634-a-smooth-pinned-family-on-the-original-complete-negative-annulus.md)，固定片和双边界均已实现，未接全正帽；近旋转族无可见量保证。

[R634 两条实柯西腿的有号线性化余项](notes/2026-12-10-e68bc6c3-R634-the-signed-newton-remainder-of-the-two-physical-cauchy-legs.md)，是指定原中线的真实源界，仍缺两帽的完整边界方程。

[R647 实际谐振子全幅倒坐标解的两条误差](notes/2026-12-10-e68bc6c3-R647-a-reciprocal-finite-amplitude-profile-on-the-actual-oscillator.md)，仍缺两条精确Codazzi和宏观量，不能由形场断言闭面弯曲。

[R634 闭角真实双根环带含边界的完整最近点管](results/R634-all-proximal-normals-of-the-physical-two-turn-annulus.md)，两端边界都已计入，仍须在同一闭面族得到全局值。

[R634 真实环带完整像的可见位移](results/R634-visible-rotation-of-the-actual-closed-angle-band.md)，刚体旋转只验证指定未配准整像位移，尚须接握且闭面可弯。

[R634 同一闭角真体在原标量的完整负带几何管内](notes/2026-12-10-e68bc6c3-R634-a-bare-reference-comparison-for-the-closed-physical-middle.md)，负带过管，正翼原标量比较只对试场，真盘仍须全匹配。

[R634 两真实正翼的全相对谱与全部轴点](results/R634-the-full-relative-spectrum-and-all-axial-tensors-on-both-real-wings.md)，两张同谱盘各余一条整圈相对相位，两者同时为零才接全闭面。

[R634 两真接收盘的单一有号线性观测](results/R634-one-signed-linear-boundary-test-for-both-complete-positive-receivers.md)，单一线性观测的真实上界未证，有限点插值不消该量。

[R634 两真正帽任意有限点全张量同时插值](results/R634-exact-simultaneous-tensor-interpolation-on-both-true-receiving-rims.md)，紧内域收敛不保证边界方向一致；须消去两条全相位。

[R634 两真同谱帽的径向控制稠密性](results/R634-the-complete-rim-variations-of-the-actual-relative-spectrum-disks.md)，径向调节改变小极段的度量，稠密性本身不保证无穷行可达或射击相位误差落在可解半径。

[R634 实际接收盘非零临界误差下界](results/R634-a-uniform-quantitative-alternative-at-a-stationary-receiving-disk.md)，驻点替代还须有同一类中驻点或受控无限步极限；未实测当前初差。

[R634 实际两根相对张量的正向三重绕数](results/R634-three-turns-of-the-true-relative-tensor-at-both-ends.md)，转数门在原闭角体两头均已验证，还须全量相等。

[R634 两真实正翼的全方向接收与单侧谱接触](results/R634-a-complete-signed-cap-phase-and-one-sided-spectral-contact.md)，同谱盘与同相盘不同，单侧失配仍须消去。

[R634 两整盘至真抛物圈的一致曲率界](results/R634-uniform-curvature-of-both-whole-receiving-disks-at-the-parabolic-limit.md)，极限C¹及内域光滑，尚非跨根C²等距拼接。

[R634 一个空间与特征同时锁相的真实双根体](results/R634-the-prescribed-characteristic-rotation-on-a-spatially-closed-true-body.md)，新度量真体与原锁试场不同；标签宽度未计，两盘与固定开片全族仍须求解。

[R634 空间与特征同锁真体的整像与双边界管](results/R634-complete-geometric-bounds-on-the-simultaneously-locked-body.md)，改度量所得一个真双锁体；刚体旋转仍未配固定开握。

[R634 实际双根真环带上独立指定多块空间运动](results/R634-independent-rigid-motions-on-open-patches-of-the-true-two-turn-annulus.md)，定量开握和全时reach都属同一真环带小运动，仍缺闭面与该族.05D。

[R634 任一真转折缝的空间曲线均检出弯曲](results/R634-each-turning-rim-detects-noncongruence-of-a-nearby-smooth-band.md)，刚帽不能配任一侧，双活动端仍须全时真接。

[R634 两个实际活动端的同度量平坦外领](results/R634-common-flat-continuations-of-both-moving-rims-of-the-smooth-pinned-annuli.md)，仍须接正曲率外盖，纯平盘不够；末端位移.05D未取得。

[R634 同谱与同向两帽在一个真实极点一阶系数上的严格次序](results/R634-ordered-receivers-are-strictly-separated-by-one-real-pole-jet.md)，两个非负极点差尚未证零；这是全盘测试，非任意独立的两个低模式。

[R634 真实两正翼在一致谱逼近下的强迹紧性](results/R634-strong-material-trace-compactness-for-uniformly-convergent-receiver-spectra.md)，须固定切口与正谱，仅插值或角集稠密不足。

[R634 两真实正帽所有边界矩的共同非负源](results/R634-one-positive-source-for-all-angular-moments-on-both-true-wings.md)，共源判据是凸放宽，仍须恢复逐点非线性并检验具体来向。

[R634 原闭角体两正翼的完整法向与平行切标架](results/R634-the-true-normal-and-parallel-tangent-frames-fill-both-entire-caps.md)，每盘一个紧支标量旋度未消，尚非全局等距浸入。

[四个实际空间轴点和真实倾角](notes/2026-12-10-e68bc6c3-R634-four-axial-spatial-positions-and-the-weak-height-test.md)尚须使真实整盘达到两轴角与中间全部相位。

[真负带法向投影的单叶性与双折缝间距](results/R634-one-gauss-sheet-between-the-two-actual-folds.md)两条正分支须在各自真实折口共用位置和标架。

[真负带每条纬圈的法向经度图](results/R634-every-material-parallel-is-a-longitude-graph-of-the-normal.md)正盘仍需全角对应和无挠条件。

[两真开领与原极片同在的径向单叶闭嵌入](results/R634-two-embedded-convex-crowns-with-the-actual-collars-and-the-original-curvature-form.md)两肩的第一基本形式仍须校正，还缺同度量开握族与全时几何界。

[两翼所有真实反射经线共用实际空间极点](results/R634-common-spatial-poles-for-all-reflection-meridians-of-the-two-true-fillings.md)六线与领上已有空间二阶数据，扇区内部仍须点态无挠。

[贯穿两真根与原正翼的单一生成函数](results/R634-a-single-generating-chart-through-the-two-real-folds.md)保留整个旋转极盘会有唯一延拓限制，解标量方程时须允许改变内部。

[两真折缝的法向高度各恰有六个横穿](results/R634-exactly-six-normal-height-crossings-at-either-physical-turn.md)边界变号需传到整盘极点及全迹控制。

[两完整正翼全角正性与整纬对称插值](results/R634-positive-angular-curvature-over-the-entire-actual-gauss-fillings.md)全盘尚余两条有共同标量源的 Codazzi 误差。

[两真实翼的整经线与任意小面积例外集](results/R634-ellipticity-on-all-meridians-and-outside-arbitrarily-small-physical-area.md)缺例外区域导数控制，不能据此断言旋度消失。

[原领固定的迹变分和完整伴随条件](results/R634-the-area-preserving-variation-of-the-two-actual-closed-collars.md)固定整领要求全部伴随矩，未证存在驻点。

[两整盘规定真实法向区域的延拓](results/R634-continuation-of-the-prescribed-normal-regions-of-both-physical-disks.md)需控制两个边界速度，并在终点恢复来向对应。

[真实法向域分支在第二基本形式坐标的光滑紧性](results/R634-what-can-degenerate-on-the-actual-normal-domain-branches.md)两种边界退化尚须排除或修复。

[投影失速处继续解两张联合盘](results/R634-continuation-of-the-joint-disks-through-projection-loss.md)联合延拓可能改变投影方向，尚须两张真实正盘。

[远离退化处的一小段调整同时修复全部投影失速](results/R634-removing-all-projection-losses-from-one-disjoint-arc.md)改变了目标法向圈，真实环带还须相容。

[真实六次横穿强制两极三次项非零](results/R634-six-boundary-signs-control-the-pole-on-the-normal-domain-branches.md)下界尚非数值控制，须作用到边界失速及整圈对应。

[固定全部目标法向圈的极区径向修复](results/R634-preserving-the-entire-normal-curve-at-every-projection-loss.md)尚须到达原目标并实现原环带的整圈对应，极区度量随调整改变。

[在真实南帽上以角向量投影作固定全局坐标](results/R634-a-fixed-plane-domain-for-the-actual-southern-height.md)还需存在性与空间恢复。

[从南帽高度恢复整个空间盘](results/R634-reconstruction-from-the-southern-height-including-common-zeros.md)凸解存在、非负积分消失和符号检验仍待落实。

[南帽选根的实绕数与唯一可能障碍](results/R634-three-double-zeros-or-six-simple-branches-in-the-southern-height.md)还须实际凸解及通量为零，并排除六个分支点。

[两张形算子球面映射与实际南帽的额外覆盖](results/R634-two-spherical-maps-and-the-forced-extra-southern-sheets.md)度数约束仍需转成完整边界匹配。

[常系数负带的两球曲线与正盘全纯二次曲面](results/R634-two-spherical-curves-and-a-holomorphic-quadric.md)常系数模型须补跨变号的过渡并接成真闭面。

[两真盘混合曲率的标量 Dirichlet 方程](results/R634-a-scalar-dirichlet-potential-and-rim-barriers-for-the-actual-mixed-data.md)原北盘须付大斜率屏障，另有一整条接缝迹。

[原锁度量南盘的混合曲率屏障实价](results/R634-the-whole-actual-southern-mixed-coefficient-at-full-size.md)尚须同一盘的角向曲率逐点吻合。

[北真根外的快速正弯和球盘全幅接收](results/R634-crossing-the-meridian-maximum-outside-the-actual-northern-turn.md)新口角曲率还须相等，薄领无统一 reach。

[原 R607 全角弱力在任意物理经线上的有符号原函数](results/R634-the-full-weak-gauss-force-has-small-primitives-on-every-meridian.md)单经线原函数仍需转成空间闭合和首形式控制。

[原 R607 两极到真根的完整空间展开](results/R634-an-actual-spatial-development-of-the-two-r607-positive-wings.md)尚须接成一个闭面，保正与全等距。

[同时保留两块原极盘的整张近等距空间闭球](results/R634-two-actual-polar-developments-give-one-closed-spatial-near-isometry.md)首形式仍有误差，且原弱中段须接真闭角体。

[真实负带、实际正领和原极片同在的物质近等距闭嵌入](results/R634-an-entire-near-isometric-spatial-sphere-retaining-the-exact-middle-and-both-poles.md)两肩首形式尚未精确，曲率面积式也未锁。

[真北外延上的法向纬圆与完整正盘](results/R634-a-round-normal-cut-and-a-whole-receiver-beyond-the-northern-turn.md)同一法向圆的角对应尚须吻合，窄层仍须验 reach。

[真外延两条固定材料纬圈同时进开半球](results/R634-two-actual-parallel-cuts-with-hemispherical-normal-data.md)球冠空间匹配与短层 reach 尚待。

[两真实纬口的单侧弱 Darboux 接合判据](results/R634-a-one-sided-weak-darboux-test-on-both-actual-parallels.md)所需的同一试高度和单侧边界界仍待构造。

[两圈真实高度在完整球冠度量上精确实现](results/R634-both-real-height-traces-on-embedded-round-metric-disks.md)须使同一两盘的外径向导数等于真实入射，才能接成完整空间球。

[整盘角能量的边缘精确表达](results/R634-an-exact-angular-energy-from-the-measured-spatial-rim.md)能量余量须转为同一圈的逐点导数相等。

[真实接缝余量的任意多点导数同时可控](results/R634-independent-jets-of-the-full-remaining-height-derivative.md)还需有统一代价的全圈精确控制与实际零点。

[半球正平行口的角周期强制完整全迹](results/R634-the-angular-period-forces-the-full-trace-on-a-hemispherical-parallel.md)需在满足轴向正性及投影正性的真实切口取得单侧界。

[全角接合的单侧弱不等式判别](results/R634-a-one-sided-viscosity-test-for-the-entire-projected-cap.md)弱试函数仍须存在，严格松弛的下屏障不能满足全部真迹。

[两实际接收盘的整圈有界逆及唯一极点条件](results/R634-a-whole-angle-inverse-with-one-pole-condition-at-both-actual-height-disks.md)须由共用度量实现所需的控制方向及有限改变量。

[任一真实转折圈出发的双向解析稳定性](results/R634-two-way-analytic-stability-from-either-physical-turn.md)另一端输出由传播决定，仍须联立接盘。

[同一真实环带两入射口的整圈副法向逆](results/R634-simultaneous-binormal-inverses-at-both-genuine-incoming-curves.md)仍需真实共用度量实现控制并跨过全部有限失配。

[同一环带同一对正肩上的全阶有限可控性](results/R634-one-physical-body-and-one-pair-of-radial-layers-for-all-finite-angular-tests.md)任意阶的局部满射仍需统一估价及同一整圈零，薄肩的法管也未验收。

[一个真实正肩的径向变化恢复全部常斜率括号](results/R634-recovering-an-entire-family-of-radial-variations-from-one-physical-profile.md)仍须证明这些方向在全角拓扑中充分。

[真实径向度量变化对整条空间圈的稠密性](results/R634-density-of-physical-radial-controls-on-a-whole-spatial-circle.md)需在同一双端实物上兑现几何假设并接两盘反应。

[同一对真实正肩的全部空间圈与接盘余量同时稠密](results/R634-one-pair-of-real-radial-controls-with-dense-spatial-and-angular-differentials.md)需定量实现真实余量的有限改变量、同一握持运动和全时厚度。

[光滑正肩的全角微分稠密性](results/R634-smooth-positive-collars-with-the-same-full-differential-density.md)全角稠密没有提供目标的有限精确控制或全族法管。

[同一对径向调节同时作用于多个真实位置](results/R634-one-radial-metric-variation-acting-on-several-actual-positions.md)未保开握，也没有关于全部时间的统一收敛及同一精确零。

[Hu 闭球族的整像一阶系数与直径握持](results/R634-the-whole-image-first-variation-on-the-hu-r520-sphere.md)此支还须在许可的同一参数达到整像 .05D，不能以小振幅代替。

[从两端实缘控制整张闭面的正常管](results/R634-a-whole-closed-normal-tube-from-the-two-physical-rims.md)需在接合的同一闭面上验证支撑和全局曲率。

[Hu 真圆盘直接安装的有限振幅充分判据](results/R634-a-finite-whole-image-test-on-the-directly-mounted-hu-disk.md)还未给出同一许可参数满足五项。

[两实平肩的整圈直母线及共同曲率作用](results/R634-common-curvature-and-the-whole-circle-rulings-at-the-two-material-ends.md)须把共同线矩、固定开握和两端实际接合联立。

[一份共同静态源的三线矩全频率判据](results/R634-a-radial-moment-test-for-one-common-source-on-the-real-rulings.md)真余量尚需满足全矩和两端的非线性限制。

[真南外延圆法向截口及两端整高度判据](results/R634-the-southern-round-cut-and-the-spatial-height-of-both-circular-receivers.md)整圈高度相等和有限肩法管待证。

[固定整盘度量的两镜轴高度调节](results/R634-fixed-metric-spatial-trace-variations-before-the-two-spherical-mouths.md)需控制全函数的有限修正和曲率。

[两实际近乎平芯接收盘的全圈高度与方向误差](results/R634-marked-heights-at-two-actual-nearly-flat-receivers.md)要更换轮廓消去非零失配。

[两原极盘出发的严格正曲率空间发展](results/R634-strict-positive-spatial-disks-at-both-original-turns-with-small-metric-error.md)空间发展边缘尚未与负带全迹相接。

[两极到转折圈的精确标记曲率面积与简单退化](results/R634-exact-marked-curvature-area-and-simple-terminal-degeneracy-on-both-pole-developments.md)全第一形式及负带的同标记接合仍缺。

[真闭体与两个定量极法向域共存](results/R634-two-macroscopic-registered-polar-normal-domains-on-the-same-exact-curvature-sphere.md)须补两个极区同真领间的度量。

[同一曲率面积闭球两翼的全域径向界](results/R634-one-exact-curvature-sphere-with-two-entire-quantitative-radial-shells.md)径向接近不控制完整材料剪切。

[原曲率面积标记中的角列与横列实价](results/R634-quantitative-angular-and-transverse-metrics-in-the-exact-curvature-area-marking.md)剪切和外肩仍须逐点匹配。

[完整极纬带上的精确正交标记](results/R634-exactly-orthogonal-curvature-area-coordinates-on-complete-polar-latitude-bands.md)仍需合同两列长度及带间度量。

[全部极圈周长及任意有限组整圈第一形式精确](results/R634-exact-circumference-at-every-polar-latitude-and-complete-metric-interpolation.md)选取的圈间及其余整肩未闭。

[同一真实闭球上的非旋转等距极盘](results/R634-actual-nonrotational-isometric-polar-cores-of-prescribed-meridional-radii.md)独立极盘与外领间仍有自由肩。

[原非线性极盘与独立宏观等距环并存](results/R634-two-original-isometric-pole-disks-and-larger-independent-isometric-annuli.md)两个短间隙与两外肩还需等距。

[两个原极盘的真实定量外延](results/R634-quantitative-outward-isometric-continuation-of-the-original-two-pole-disks.md)外延未达独立宏观环。

[南 .435 整盘与北最大周长圈之前的非旋整盘](results/R634-a-southern-isometric-disk-of-radius-435-and-northern-disks-before-maximum-circumference.md)高抬支撑没有支付经长和实接。

[跨越北最大周长圈的非圆平面赤道真环](results/R634-a-noncircular-exact-equatorial-annulus-across-the-northern-maximum-circumference.md)非圆平面赤道与原极点之间尚有间隙。

[单一正规非旋北盘跨过实际最大纬圈](results/R634-one-complete-nonrotational-isometric-northern-disk-through-maximum-circumference.md)支撑所用抬高还须满足原经长窗。

[正规北盘的全赤道支撑精确调平](results/R634-an-exact-complete-equatorial-support-trace-from-a-regular-northern-isometric-disk.md)须在原经长允许的有限高度达到全空间实接。

[紧厚双频闭球的真实法向距离参数](results/R634-one-prescribed-normal-distance-on-the-compact-thick-r940-bending.md)需在同一许可分支保持经长和曲率预算并达到法向距离 .122R。

[真固定开握和指定转折圈全部直母线的横截变化](results/R634-an-open-stationary-grip-and-transverse-rulings-on-a-true-root.md)两端指定的横截尚需在同一运动态实现。还须接共同双盘并达到整像及法管门。
