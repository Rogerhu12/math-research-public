# 当前剩余数学命题

任务未完成。须在同一张连通闭材料曲面上给出对时间在空间 $C^2$ 范数下连续的嵌入 $F_t$ 和一个固定度量 $g$。全时、全材料的三个 Gram 项要满足 $10^{-6}$，全时 reach 至少为真实初始整径 $D_0/10$，全欧氏群配准后材料位移须达到 $.2D_0$，并且确有像变。数值构造须固定原物理数据、度量与时段，加密至约 $10^{-11}$，提供可复算的不足 5 MB 网格，并说明与严格存在证明的差距。

## 固定 R2138 新初面的细层实物

**同一第三层球已通过整域度量、全时厚度、两种位移和网格交付。固定它的初面和度量，R2167 第四层连续选权的整域度量、厚度与两种位移也已通过。决定性缺口仍是第 5 条的整段固定输入精化。**

R2138 第一组取了新的初始物面；R2142 的三次整段精化都用该初面的拉回度量 $g_*$、同一材料球和同一时段。独立时空格上的谱误差依次为 $7.37379353\cdot 10^{-7}$、$5.937812\cdot10^{-9}$、$2.607810\cdot10^{-9}$。第三层的精确定义由 R2151 锁定：从公开包读取三组二进制基矩阵及系数，按实数取乘积，以储存节点和实际权重求两个有理时间插值，肩腰及接缝用六个端点条件的五次修正。今后的细层证书均以这个代表自己的 $F_0^*e$ 为准。R2205 在四个时刻另加局部物面修正，同一独立网格的最坏值由 $2.602071\cdot10^{-9}$ 经三层降到 $1.777855\cdot10^{-9}$。R2146 在同一初面试了第四个空间字典和 129 个时间结点，训练结点峰降到 $1.11425\cdot10^{-9}$，但对保存的系数作时间插值后，在独立格反升至 $1.1039860\cdot10^{-8}$。R2167 对这些已存第四层位置取连续时间权，另用错位材料网格和 263 钟核算，同格峰由 $2.609590\cdot10^{-9}$ 降到 $1.681571\cdot10^{-9}$。选权格的逐时非增有证明。R2150 已对未加此第四层校正的精确定义细球给出全时全材料相对谱上界，肩小于 $.38$ ppm、盘小于 $.03$ ppm；第四层同物的连续上界现由 R2171 封闭，约 $10^{-11}$ 的固定输入精化仍待付。[整域 Gram](results/R2150-uniform-gram-control-on-the-fine-physical-sphere.md) · [第四层的连续选权与独立审计](results/R2167-continuous-selection-restores-the-fourth-fixed-metric-refinement-on-a-separate-grid.md) · [整段三层](results/R2142-full-interval-refinement-on-one-curvature-controlled-initial-sphere.md) · [第四层结点间反升](results/R2146-a-time-interpolation-loss-after-a-fourth-spatial-refinement.md) · [三组锁定矩阵与实物](results/R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md) · [四相三层](results/R2205-three-curvature-guarded-spline-updates-on-the-fixed-redesigned-sphere.md)

对这张细层实物已经证明每时为 $C^2$ 嵌入，时间在空间 $C^2$ 中连续。$D'_0<3.30795,\ \delta_{\rm mat}>.6636545>.2D'_0,\ \delta_E>.0653545$。每时真实法向的加权支撑余量 $>.11476$；因而
$$
\min\{\operatorname{reach}(F_t),.3308\}=\min\{1/\max_{p,i}|\kappa_i(F_t,p)|,.3308\}.
$$
全材料两条切向的最小奇异值在肩 $>.22777$、在盘 $>.86250$，相应新初始度量的最小本征值分别 $>.05187$、$>.74390$。R2213 已在两极及四个腰轴标点将两主曲率的绝对值全时包在 3 以下，R2217 已把整个腰周、整段时间包在 3.022 以下。R2209 在 25,956 个固定材料标的全时数值包络，三段分别约为 3.0086700、2.9001095、3.0101458。R2229 已先封住三条完整环带。R2241 在全部 20,736 个根盒中封住 19,801 个，R2245 对余下 935 个联合精化后未留开放子盒，同一精确实物在全部时间和完整材料球上的两主曲率绝对值均小于 $3.0229$。由于 $.3308\times3.0229<1$，R2155 给出 $\inf_t\operatorname{reach}(F_t)\ge .3308>.1D'_0$。这张第三层球面的完成标准第 1、2、3、4、6、7 条已同时得到满足；剩余第 5 条要求在此初面、此度量和完整时段上把同一物理问题继续精化到约 $10^{-11}$ 或原求解容差。[三条完整环带](results/R2229-full-time-curvature-on-three-complete-annuli-of-the-fine-sphere.md) · [全域曲率及厚度](results/R2245-full-time-curvature-and-reach-of-the-fixed-fine-sphere.md) · [全时嵌入和法管恒等式](results/R2155-the-full-time-tangent-rank-and-focal-test-on-the-fine-physical-sphere.md) · [两个图册的奇异值](results/R2159-chartwise-coercivity-and-an-embedding-budget-for-refinements-of-the-fixed-fine-sphere.md) · [材料格上的全时曲率读数](results/R2209-numerical-whole-time-principal-curvature-envelopes-on-the-pinned-redesign.md) · [六标曲率](results/R2213-exact-whole-time-principal-curvatures-at-the-poles-and-four-waist-marks.md) · [整个腰周曲率](results/R2217-both-principal-curvatures-on-the-entire-waist-throughout-the-redesigned-motion.md)

R2225 在同一初面的二十个时刻作三层自适应样条，独立峰依次 $2.8810,1.9700,1.8027$（单位 $10^{-9}$）。R2233 把这些位置接成三条连续电影，516 个公共独立时相的峰依次 $2.84571,1.96940,2.11128$（同单位），中层优于细层。它们与 R2167 是不同的连续位置场，各自使用自己的几何与度量证据。[二十截面](results/R2225-three-adaptive-spline-fits-at-twenty-times-of-the-fixed-fine-sphere.md) · [三条连续样条电影](results/R2233-continuous-curvature-guarded-spline-motions-on-the-fixed-fine-sphere.md)

R2171 对零校正以及三个真实第四层修正的任意逐时非负凸权证明了完整相对谱界。三个时段在肩部的上界依次为 $.867778,.864212,.868855$ ppm，在盘上为 $.016873,.025108,.026323$ ppm。总计 1,788 个时间径向子段，141 个肩部子段换用局部加权框架直接验证两号完整 Gram。R2175 对同一组三个实场有 $\|DV\|<4\cdot10^{-5}$、$|V|<.00032$，所以每种连续凸权的精确嵌入电影均保有 $\delta_{\rm mat}>.6633345>.2D'_0$ 和 $\delta_E>.0650345$。R2253、R2257 在全部 20,736 个原曲率根盒检验了同一凸包，全部时间和材料上的双主曲率绝对值小于 $3.0229$；因而全时 $\mathrm{reach}\ge .3308>.1D'_0$。R2163 的五帧文件是第三层原物的网格。[连续完整 Gram](results/R2171-a-common-one-ppm-bound-for-all-convex-fourth-level-motions-on-the-fixed-sphere.md) · [第四层坐标导数](results/R2175-all-material-first-and-second-derivatives-of-the-fourth-level-convex-corrections.md) · [第四层整管](results/R2257-full-curvature-and-normal-tubes-for-the-fourth-level-convex-family.md)

R2179 在 $t=5/256$ 的三个固定材料切向给整个旧凸包的误差下界 $1.4720634\cdot10^{-9}$，其余两个时刻分别有 $1.0431597\cdot10^{-9}$ 和 $5.0323928\cdot10^{-10}$。仅重新选这三个修正的凸权不能完成第 5 条。R2261 把相同三个有向接触应用到额外的真实空间样条，粗层 17 结点电影在此证书上的价降到 $1.344851120\cdot10^{-9}$。这打开了旧凸包的限制，扩充后整片材料的最坏谱误差仍须独立核算。[旧库的严格下界](results/R2179-three-certified-material-contacts-bound-every-convex-fourth-level-correction-from-below.md) · [独立样条的接触检验](results/R2261-independent-spline-position-fields-lower-the-fourth-level-three-contact-price.md)

R2154 同样保持此初面和 $g_*$，加入径向分带的五次样条与角谐波，在早峰 $t=.015225383132953851$ 的四层独立材料网格上把残差依次降到 $.934235,.537720,.425157,.404471$（单位 $10^{-9}$）。另一时刻 $t=.51953125$ 的四值为 $.550939,.514083,.546031,.553609$，在两个最细层出现回升。这些是两个独立时间截面。若共享初值求解改动初始物面，先把选定初面的全部系数及基矩阵冻结，再用其实际诱导度量重验整段加密。新初面的数据不能计作旧 $g_*$ 的下一层。[径向分带两相审计](results/R2154-a-radially-banded-physical-fit-on-the-same-initial-sphere.md)

R2174 证明，若新初始像和 R2151 的 Hausdorff 距离不超过 .008 且本身达到法管要求，一次对全时段相同的材料重标就能把它写成固定横截方向上的单一标量图。R2166 已用完整接缝带宽同时设计六张不同初面，四至十四个正时间截面的独立格峰在 .43574 至 1.15676 ppb，须各自冻结再测新时刻。R2170 在原度量四时两格放开腰标，仅使独立谱峰变动不到 $4.2\cdot10^{-14}$，故继续保留腰标。[横截图](results/R2174-one-scalar-initial-field-for-every-thick-surface-in-the-fine-sphere-window.md) · [共用初面](results/R2166-joint-initial-designs-with-the-full-rim-product.md) · [腰标对照](results/R2170-an-unconstrained-waist-marker-on-the-same-four-physical-sections.md)

R2158 证明原径向法矩阵漏了接缝约束引起的第八条块对角带。R2162 在完整带结构中用独立材料网格测得：早钟 $t=.015225383132953851$ 的四个空间层依次为 $.903434,.376920,.363101,.343477$ ppb，中钟 $t=.51953125$ 依次为 $.547412,.432396,.387375,.384073$ ppb。中钟最坏点移至真极盘。R2265 在同一初面上，从 R2167 的连续四层选择开始，允许九个独立样条位置路径和两次保曲率的连续权重更新；519 个公共独立时刻的峰由 $1.679155$ 经 $1.608150$ 降至 $1.560152$ ppb。这个改善并未给新增样条库全时全点的法管或 $10^{-11}=.01$ ppb 的整个运动；两个单钟的改进也不能代替整段。决定性缺口仍是一项：对同一初面、同一完整度量和全部时段，构造可重复加密到求解容差的真实整身运动并保全已付几何余量。[完整带宽](results/R2158-rim-support-in-the-radial-normal-operator.md) · [两个物理截面](results/R2162-two-physical-sections-with-all-rim-couplings.md) · [519 钟的连续混合](results/R2265-two-guarded-material-mixes-improve-the-fifth-level-held-metric.md)

R2191 已把旧凸包的排除扩到初面及中间切片各自任意全局仿射变化：在 $t=5/256$ 仍对改变后的真实初始度量严格 $>.446658$ ppb；即使自由选择一个公共正定度量，两个已仿射改变的切片也需 $>.223328$ ppb。这个区间证明覆盖所有凸权，因而全局仿射换初面不足以完成第 5 条。R2183 在另一组 R2265 第五层真实样条切片上同调初面，于七个独立时刻的另一材料格仅将 $1.57032622$ 降至 $1.56887942$ ppb；该数属于浮点评价。任意重标及真正随材料点变化的位置校正仍开放。[两个全仿射像的严格下界](results/R2191-affine-changes-of-both-images-cannot-repair-the-fourth-level-convex-hull.md) · [第五层的七时刻](results/R2183-affine-initial-forms-on-seven-fifth-level-material-sections.md)

固定这一初面继续求解时，对新增的真实空间位置场 $V$ 若整段 $|V|\le .001$、两正则材料帧下 $\|DV\|_{\rm op}\le .008$ 且 $V_0=0$，则后续电影自动保留全时嵌入、两项宏观位移，以及上述将整管归约为双主曲率的恒等式。每次精化仍须在同一物面上同时核其真实曲率与三项度量误差。若要进一步断言存在一张恰好等距的 $C^2$ 时间族，还须统一的空间二阶及时间紧性，或另一严格存在证明。[固定初面时的校正余量](results/R2159-chartwise-coercivity-and-an-embedding-budget-for-refinements-of-the-fixed-fine-sphere.md)

关联的新机制题 R940 已在另一条实物上同时证明 $D_0<7.52214062$、全时 $\mathrm{reach}\ge .75221437$、端点 $\delta_{\rm mat}>2.26795014>.3D_0$、$\delta_E\ge .06145$，并保持面积和总平均曲率。它在独立 17 钟的完整张量对数谱峰为 .75417，后续在同一十二步实物证明：保原登记时任意共同正定度量都需相对误差 $>.52311$；允许任意材料重标，两时刻内禀面积协方差的严格分离仍迫使误差 $>.004$。因而该条具体厚大振幅物面若用于本题必须改变其空间像。[十二步物面的整管、位移及张量读数](../visible-flex-new-mechanism/results/R940-changing-both-ends-and-the-interior-of-a-direct-spherical-movie-reduces-the-complete-registered-metric-error.md) 该题另一对相同材料端点现有全域 $0.81$ ppm 共同张量、$D_0<2.98$、两端 reach 至少 $.299$ 以及配准后材料位移 $>.89981294492$。它仍缺使用该度量的中间时刻和固定输入加密。[两端整域张量](../visible-flex-new-mechanism/results/R940-enlarged-cartesian-fields-give-a-whole-sphere-0-81-ppm-tensor-window-on-the-two-marked-ends.md)

R2163 已从这张锁定的细层球面导出 $t=0,1/4,1/2,3/4,1$ 的五份真实同标 PLY。每份 915479 字节、18306 个顶点和 36608 个三角形；每个顶点对相应光滑材料点的位置误差小于 $10^{-13}$。五个分发文件均逐一通过闭合、外向和无自交检查。下载包含材料标签及验证，另有完整离线重建输入。第 7 条的网格已交付；从有限网格的误差下降走到严格存在仍需上述极限论证。[五帧网格及复算](results/R2163-five-downloadable-material-meshes-of-the-exact-fine-physical-sphere.md)

改用另一张初面时，R2187 将靠两个固定空间位移字段连接精确端点的方案归约为至多五个真实材料切向。任一固定位置仿射平面中，若有两个非全等的等距端点，则等距系数至多四个；连接两端的任何连续系数路径有可由三个系数圆估计的正误差底。在 R1808 平衡闭球，任意共同中面尺度和正负端点差的标量相位，即使加上任意不动两处腰切向的字段，全时误差仍严格大于 $3/28$。换用该初面的整域求解须实际改变这两个腰切向或离开所述位置表示；R1820 的活动腰符合这个必要条件。上述命题不限制 R2142 的多方向整球运动。[五个切向与平衡端点的实物检验](results/R2187-five-material-tangent-directions-control-every-two-dimensional-position-space.md)

## 同一物面上进一步加密

[R2297](results/R2297-full-strength-normal-tubes-for-all-twelve-fifth-level-position-directions.md) 已将原余下的 $3730$ 个曲率根全部封闭，R2265 的两个真实全幅第五层运动均全时保住 $\operatorname{reach}\ge .3308$ 和两项位移。[R2301](results/R2301-direct-continuous-time-selection-of-twelve-physical-directions.md) 在同度量的十二个物面方向上按当前时刻连续选择，$1734$ 个独立时刻的格点最大值从 $1.679177$ 降至 $1.474880$ ppb，第二次更新略升至 $1.474896$ ppb。该族已通过全域曲率检验。[R2305](results/R2305-signed-metric-tests-for-the-full-twelve-direction-sphere.md) 的全域 1 ppm 证书覆盖三谱足幅与九样条各取 $1/16$ 幅度的凸包，足幅十二方向第一轮通过 $13604/20736$ 根。足幅的区间包围和实际精化是两件事。

固定同一初面改用三维空间形变，[R2195](results/R2195-a-continuous-nonlinear-ambient-correction-on-the-fixed-fourth-level-sphere.md) 的 $263$ 钟独立读数从 $1.681712395$ 降到 $1.635641229$ ppb。[R2199](results/R2199-three-compact-cubic-position-corrections-on-the-fixed-material-sphere.md) 的三级局部三次场在 $38$ 钟降至 $1.539617288$ ppb，严格的整域上界仍为 $.980$ ppm。[R2203](results/R2203-a-material-tangent-net-permits-larger-whole-sphere-cubic-corrections.md) 把护栏放到 $.998$ ppm，独立 $84$ 钟上第三层 $1.501231329$、第四层 $1.502104998$ ppb。不同审计时刻的数值不能拼成一条严格递减序列。

[R2211](results/R2211-a-second-order-material-net-for-nonlinear-corrections-to-the-complete-fixed-sphere.md) 在同一 263 钟独立格依次由 $1.635578407$ 降到 $1.572715496,1.527682981,1.490169659,1.426946485$ ppb，连续混合给 $1.426946757$ ppb，所有运动全域 $<.998$ ppm 且保厚度和位移。仍要加密时间并把误差降到 $.01$ ppb。[R2227](results/R2227-angular-metric-control-and-true-reregistration-of-the-fixed-images.md) 证初面角导界，另在 48 钟重标 R2195 的像，最好只到 $1.633156613$ ppb。

[R2194](results/R2194-reach-transfer-from-length-distortion-and-a-short-chord-test.md) 在 R2151 上给出不限制切平面转角的短弦检验及全时连续缩放。对采用这种缩放的实际电影，要另验系数或误差，未缩放的读数不能直接移用。

## 另选初面和独立极帽的进度

[R2178](results/R2178-two-frozen-initial-surfaces-on-eight-unseen-time-sections.md) 说明四个正钟的联合优化可能在未见时刻留下 $34$ ppb 以上残差。[R2182](results/R2182-eliminating-all-time-sections-against-a-common-gram-field.md) 的共享 Gram 消元允许所有时刻用相同的径向空间，仍须用真实初始面的度量验收。[R2186](results/R2186-fitting-common-initial-directions-by-their-normal-content.md) 以初面法向成分选方向，六张新初面上各自最坏校准时刻都在 $t=1$。[R2190](results/R2190-redistributed-rim-knots-on-two-frozen-normal-designs.md) 对其中两张冻结初面各测九时刻，全部十八对照随端部结点加密而下降。第二张最坏 $0.314842$ ppb，末端曲率读数 $3.029789$ 又超过此前充分界。必须在同一锁定输入上处理未见时刻、连续极值、厚度及 $0.01$ ppb 目标。

[R2198](results/R2198-reprojecting-nonlinear-corrections-on-three-physical-predictors.md) 在三组已存物面的预测上再换初面，六个方案各验 16 到 22 个正时刻，最好为 $0.308245$ ppb。六组曲率最大值均出现在末端并超出 R2194 的换初面充分界。在同一原初面的十二方向凸包中，[R2317](results/R2317-a-contact-lower-bound-for-every-full-twelve-direction-sphere.md) 已对 $t=5/256$ 给出大于 $1.34485$ ppb 的严格下界，须补入这个凸包以外的场。

另一条 R1808 平衡面路线已严格核对 [R2080](results/R2080-exact-selection-of-the-repeated-repaired-midpoint-and-the-two-adjacent-cap-slabs.md) 的极帽修复输入，两张整盘精确实现并向外延伸统一正宽 [R2084](results/R2084-a-uniform-exact-cauchy-collar-outside-the-prescribed-repaired-cap.md)。[R2096](results/R2096-whole-disk-darboux-sandwiches-and-two-true-polar-load-intervals.md) 在两处时间包住真余法向高度导数。仍须接上完整肩面并全域保厚度。[R2092](results/R2092-optimizing-signed-annulus-capacity-on-the-two-exact-repaired-cap-rims.md) 的细格有向载荷比超过 1，属于给定入射条件和曲率限额下的数值障碍。

[R2112](results/R2112-a-strict-continuum-overload-for-the-frozen-waist-and-the-true-repaired-caps.md) 和 [R2116](results/R2116-a-certified-waist-only-obstruction-independent-of-every-polar-trace.md) 已把两个时刻的指定 R2016 傅里叶内迹在 $3.014$ 下的障碍证到整域，后者甚至允许任意外迹。推广到原始腰圈仍要验证真实传播，推广到题目的厚度尺度须在至少 $3.037901$ 的曲率上限下复核，不能据此否定全部运动。

## 原 R2118 闭球的连续度量与几何证书

R2118 固定 R2114 第一字生成的一张三段有理时间、分片五次径向的闭球电影，以这张电影自身的初始拉回度量为 $g_0$。整段、整个材料球上的相对谱误差至多 $0.99999$ ppm。对同一实体，$D_0<3.3068$、$\inf_t\operatorname{reach}(F_t)\ge .3308>.1D_0$、$\delta_{\rm mat}>.6649>.2D_0$ 且 $\delta_E>.0666$。三个 Gram 项、全程法管和两种位移在这里已经同时成立。R2083 已从这个有限状态导出五帧同材料三角网，每帧 18306 个顶点、36608 个三角形、915466 字节；五个分发文件的闭合、面朝向和无自交均已直接检验。R2114 第一字原解析场的 $.80218$ ppm 是稠格读数；R2118 的 $0.99999$ ppm 是新有限实物的连续上界。[五帧网格、下载及复算](results/R2083-five-downloadable-material-meshes-of-the-fixed-quintic-sphere.md) · [同一闭面上的全连续证书](results/R2118-one-ppm-on-a-single-thick-closed-motion.md) · [原节点的角径及时间数据](results/R2114-interpolate-the-curvature-constrained-nodes-with-the-same-initial-form.md)

尚待在这一初面和 $g_0$、同一材料域与固定完整时段上，通过真正校正的嵌入 $F^{(n)}_t$ 将三分量全域误差随精化降至约 $10^{-11}$，并控制所有校正在空间 $C^2$ 中的连续性、整管、宏标及像变，或直接构造达到诸门的精确等距族。固定一张有非零固有应变的有限电影，只加密其采样所得的是该应变的更精确数值。对这张实物可把余下条件写得更短。令 $r_*=.33074$，有 $.1D_0<.33068<r_*<.3308$。原法管映射 $(p,s)\mapsto F_t(p)+sN_t(p)$ 在 $|s|\le r_*$ 上是紧域的 $C^1$ 嵌入。嵌入在 $C^1$ 拓扑中开放，且原电影的时段紧；因而存在统一的空间 $C^2$ 邻域，其中每个新时刻的整管仍至少为 $r_*$。若初面固定并使全时位置变化小于 $.0035$，同一已证时刻的材料下界仍 $>.6614>.2D_0$，像距离仍 $>.0631$。所以只需把同一 $g_0$ 的几何校正留在这个固定邻域内，无须向原有非零残差的轨迹本身收敛。若能给一列如此校正的电影，Gram 误差一致趋零，且有限材料图册内二阶空间导数连同低阶导数具有统一的时空连续模，则 Arzelà–Ascoli 给出在 $C([0,1];C^2)$ 中收敛的子列。若所有近似落在上述开邻域的一个更小的闭邻域，极限保留几何门并严格等距。当前尚无这项有界校正或稳定收敛证据。

## 固定 R2118 初始度量后的全时校正

**已证明的进展。** 固定初始嵌入 $P_0$、$g_0=P_0^*e$、同一材料球和 $[0,1]$。R2121 给出全域位移、导数及主曲率的充分条件，可把后续校正留在保厚度、材料位移、像变的范围内。R2129 对 R2118 的真实全时空谱最大值证明了严格下降，并且可有限次重复。下降量可任意小，现有证明没有统一的下降率。已给出具体数值的全材料、全时认证上界仍是 R2118 的 $.99999$ ppm。[整管的定量条件](results/R2121-continuous-descent-on-one-metric-inside-the-thick-R2118-class.md) · [实际最大值的严格下降](results/R2129-strict-descent-of-the-full-spectral-maximum-on-the-fixed-sphere.md)

**空间加密的数值证据。** R2126 在六个固定时刻有五层下降，第五层独立网格峰值为 $.011987$ 至 $.088207$ ppm。在 $t=13/32$ 的常规图内，至少一个二阶导数场相对原场变化超过 $.44$，单凭位移小无法传递整管。R2133 在另一组空间中分别把 $t=13/32,1$ 的峰值降到 $.070086,.025691$ ppm。两组试验均沿用原 $g_0$；要取得整段收敛，还须控制空间网格间隙、时刻之间的误差及校正后的整管。[六时五层](results/R2126-two-more-fixed-metric-refinements-with-the-full-material-rim.md) · [两时的另一组五层](results/R2133-five-refinements-of-two-physical-slices-on-the-same-initial-metric.md)

**整段时间的数值证据。** R2087 对两个字典直接插值所得整段试验峰值为 $15.78569,18.25967$ ppm；R2149 对细层十五个已拟合场作运动标架传输，再投影为可积的位置场，在同一独立检查上使 $18.54778$ 降到 $1.78959$ ppm。[原时间插值](results/R2087-temporal-interpolation-of-whole-sphere-corrections-on-one-fixed-metric.md) · [运动标架投影](results/R2149-moving-frame-transfer-of-fifteen-fitted-angular-fields.md)

R2091 联立整段时间系数；原任务在各自独立时空网格上的峰值由 $.78425,.78050$ 降至 $.71407,.75793$ ppm。在与独立网格不同的两组空间点，连续时间浮点包络分别为 $.71337,.74988$ ppm。后来从粗档重取的系数文件与原任务记录有身份冲突，对重取数组独立回算的末相峰值为 $.74121$ ppm。接续以实际读取的数组和相应物理回算为据。R2095 的另两个全时有理投影用半步使 65 个时刻的最大 RMS 由 $.21576,.21777$ 降至 $.18861,.18365$ ppm，在另选的有限空间点得到全时数值包络 $.78836,.80594$ ppm。[两个联合时间轨迹及读回差异](results/R2091-one-piecewise-linear-time-field-selected-by-simultaneous-gram-constraints.md) · [有理时间场的梯度投影](results/R2095-a-whole-sphere-gradient-projection-with-exact-time-degree.md)

**剩余命题。** 求同一初面、度量、物理输入与时段的一列可复现的闭嵌入电影，保留 R2118 的严格几何余量，使
$$
 E_n=\sup_{t\in[0,1],\,p\in M}
 \big\|g_0^{-1/2}\big((F_t^{(n)})^*e-g_0\big)g_0^{-1/2}\big\|_{\rm op}
$$
随空间、角频及时间加密降至求解容差。数值完成需要全域上界及同一输入的实测精化趋势；若进一步声称存在精确 $C^2$ 极限，还须前述紧性或等价的存在论证。上述空间和时间试验缩小了已测残差，尚未得到满足该命题的一列整段电影。

## 先前整球与固定初值的精化

- R2074 在同一张强空间 $C^2$ 连续闭球上严格证得 $D_0<3.3055$、$\inf_t\operatorname{reach}(F_t)\ge .33055$、$\delta_{\rm mat}>.6649$、$\delta_E>.10725$，全时全点相对初始度量的谱误差至多 $22.75$ ppm。同一冻结控制在肩结点 116、材料角 $\pi/2$ 的首末平方径长相对比约为 $3.75627$ ppm。该有理见证排除了任何新公共度量达到 1 ppm 的可能。此支下一步要改变同一条空间运动的控制，再在新运动上重证误差、厚度和位移。[同物全域证书](results/R2074-a-uniform-operator-bound-on-the-thick-degree-twelve-closed-motion.md)
- R2082 固定 R2042 第三组的原解析初态、整个 $g_0$、时段与四相腰标，在四个独立空间阶数逐次细化。最高阶在 $t=.25,.50,.75,1$ 的独立稠格最大谱误差分别为 $2.893,2.273,.540,1.035$ ppm，峰值均在极盘。末相三个分量各低于 1 ppm 而谱误差仍为 $1.035$ ppm。还需要把这些相接成一条固定物理输入的连续解，作全域及中间时间验证，传递整管与位移证书，并在同一初态和度量上给出约 $10^{-11}$ 的加密证据。R2074 的有限五次径向元是另一条运动。[四次同初值加阶](results/R2082-four-successive-orders-at-one-initial-metric-and-fixed-marked-coordinates.md)
- R2031 从同一 R2042 原解析状态的真极点出发，以材料横向标量发展整个极盘和肩。各自度量的零校正检验均小于 $7.1\cdot10^{-15}$；冻结 $g_0$ 后上述四相独立格的盘/肩谱误差分别为 $80/251,71/261,65/552,132/877$ ppm。径向项小，角向误差主导，四组腰部切姿也有残差。此试验支持保留原位置作为基准，直接检验材料重标与真实法向位移在整个闭面上的作用。[完整极到腰返回](results/R2031-developing-the-whole-resonant-hemisphere-from-its-actual-pole-with-a-material-scalar.md)

- R2035 在这同一 R2042 原解析场上构造了全局球面微分同胚的连续重标，保留每时整张空间像。四个自由钟的独立材料谱误差为 $12.2706,15.6702,9.46384,14.7347$ ppm；时段内插后两个全电影网格的最坏值是 $27.0301,28.8264$ ppm。当前结果区分了全局重标的作用与必须改变的实体位置；尚不能据这批有限钟排除其他注册。[同像连续重标](results/R2035-a-global-material-clock-on-every-unchanged-resonant-image.md)

- R2039 已在同一 $g_0$ 上把四个高阶截面编织成一张强空间 $C^2$ 连续闭球。两个原预算独立加密时空网格的整段峰值为 $95.65$ 和 $45.6739$ ppm。R2043 同时校正可积的全球位置；十七结点在独立 69 时格上从同格种子 $45.7740$ 降至 $27.4383$ ppm，峰在 $t=15/68$。集中在少数时相的拟合与整段误差在这里已有分别读数。[四相编织](results/R2039-weaving-four-higher-order-resonant-sections-into-continuous-closed-motions.md) · [全球位置投影](results/R2043-a-simultaneous-position-projection-on-the-whole-resonant-sphere-and-a-uniform-curl-estimate.md)
- 对这张原解析初面，R2047 的两个独立极盘网格测得最小高斯曲率分别为 $-.03548265,-.03528298$，向上单位法向的最小竖分量均 $>.43$。旧物体的全帽正曲率 Dirichlet 论证在这项换初度量后须重新核实；此次两个原任务都在曲率门停止，尚无新高度解。Han–Khuri 在有限阶变号、零集满足其几何假设时给出局部嵌入。眼下的整帽边姿与全闭拼合仍须另解。[初盘曲率回执](results/R2047-gaussian-curvature-of-the-actual-initial-disk-on-the-higher-order-resonant-sphere.md) · [Han–Khuri 原文](https://arxiv.org/abs/1009.6214)
- 放开初面是另一条实算。R2086 三字各自更新初度量，最佳整时间余弦格峰值 $6.90292$ ppm。R2090 在一组可变初态上消去各时的独立块，最佳整段两时间格为 $7.42278/7.35542$ ppm。第三字末相 $1.0644$ ppm、整段却达 $10.0736$ ppm。两项的初面均有变化，不能作为 R2082 固定 $g_0$ 的空间或时间加密。[多时伴随](results/R2086-a-reused-adjoint-for-true-closed-sphere-corrections.md) · [共享初面及节点间余项](results/R2090-joint-initial-form-elimination-and-the-signed-time-defect.md)
- R2106 第三字保持新选取的同一组物面，在 $129+65$ 个径结点、每圈 $288$ 角、$673$ 时间格的独立整段检查中，相对该字初始度量的峰值为 $1.05892$ ppm，最坏点是末相极盘 $y=.997592,q=1.287180$；原文的几何诊断为初径 $3.3050361$、两端半弦 $1.37513239/.71013241$、最高绝对主曲率约 $3.015227$。R2063 的另一全格在 $y=.99696533866,q=1.29210665591$ 找到真实同材料切向，$t=1$ 与 $.40589607953$ 的两平方长给任何公共度量的浮点下界 $1.00501537$ ppm；更换公共度量在该冻结运动上已经遇到两时冲突。R2067 两种独立搜索在邻点将这个浮点下界提高至 $1.008128$ ppm。R2079 已用有向区间在上述原点、同一切向上包住两时平方长之比，严格得到所需相对谱半径 $>1.0010177$ ppm。故这条冻结 R2106 第三字轨迹在当前材料注册下对所有公共度量均已排除。此结论不涉及另换的 R2118 有限实物。[极盘同点的严格排除](results/R2079-one-enclosed-two-time-polar-tangent-rules-out-a-one-ppm-centre-for-the-original-resonant-film.md) · [不动原结点的整段校正](results/R2106-the-complete-prescribed-node-kernel-on-four-physical-films.md)
- R2051 在冻结的 R2082 初度量上允许真实极盘混合曲率，完整回算两种极缘高度并接回原肩。稠格最高谱误差分别为 $783.62$ 和 $257690.85$ ppm；自由边字极缘位置最大变化 $.049875$，无法由逐圈闭合直接代替径向拼接。R2055 用完整球面两角作全球重构，两字独立细读分别达 $23.3122/28.3653$ ppm；R2059 对同物校准总立体角并运输完整方向面积密度，细字全时采样峰值 $41.238$ ppm，其初时离散导数自身有 $39.083$ ppm 误差。后两证各自保的密度或角条件不足以确定原三行。[真实极缘](results/R2051-signed-height-recovery-and-physical-rim-drift-on-the-actual-resonant-disk.md) · [全球方向](results/R2055-global-angular-uniformization-and-physical-radius-on-the-higher-order-resonant-sphere.md) · [立体角](results/R2059-the-total-solid-angle-and-a-marked-direction-transport-on-the-resonant-sphere.md)

## 具完整厚度、两极盘与正宽腰的另一张闭球

- R1924 在固定 $b=.004,d_0=.0000029430145053315812$ 构形严格得到 $D_0<3.294$、全时整身 reach $\ge .331$、$\delta_{\rm mat}\ge .664$ 及首末像非全等。两张整极盘和正宽腰上的同材料三分量满足 $.487$ ppm。余下两条完整自由肩仍欠全部三分量；几何构造的末端体积微调只付非全等，任何后续等距求解均须在最后实物上重核像变。[同一闭球及整身法管](results/R1924-a-thick-closed-motion-containing-both-complete-polar-disks-and-the-original-metric-waist.md)
- R1928 对同一组几何像重新选取材料坐标，两个对角 Gram 项各在 1 ppm 内，混项的全域界仍未付。R1932 在同一族保住整球两对角、厚度与宏标，同时精确固定整球总面积。R1936 再用不同的材料重标固定逐点面积密度并保真腰标；该坐标的密度界不能与 R1932 的对角界拼成三分量。同一固定 $g$ 的近 $10^{-11}$ 精化仍欠。[两对角的材料注册](results/R1928-two-whole-diagonal-metric-entries-on-the-same-thick-closed-physical-motion.md) · [整球总面积](results/R1932-exact-total-area-on-the-thick-two-diagonal-motion.md) · [保腰标的面积密度](results/R1936-global-area-density-with-the-actual-marked-waist.md)

## 四转带闭球

- R2029 已在同一强 $C^2$ 闭球上保住整带、两条完整负曲率口领、从各平板穿口进入真帽的八条正宽条和两个活动帽的共同第一形式。前驱 R1997 已付 $D_0<9.98$、全时 reach $\ge .999$ 及同一开时段 $\delta_{\rm mat}>2$、$\delta_E>0$；R2029 按全时空间 $C^2$ 小改保留严格的直径、厚度与两项位移余量。剩下八个开块的每条边都有正宽共同度量邻域；所缺的是在这些二维块内部用同一材料度量填满，并让同物加密后的整个闭运动保留全部界。[相连的八条实带及全部硬边](results/R2029-reconnecting-all-eight-meridian-strips-through-the-two-complete-moving-collars.md)
- 在 R2029 的八个开口，R2061 各接入有限串可独立活动的同度量块和真正负曲率出领。R2065 又在八个高角各付一对相向活动斑，仍欠高角与主网的连接。R2069/R2073 还给出实质限制：若保留 R1997 指定的初始高角圆柱接球片，并要求倒向终臂及其法向，reach $\ge .95$ 时相对长度比 $1.0000012$ 已不可能，故此初角条件与所需 1 ppm 不相容；需要改变初角或真实端面条件。[八口活动块链](results/R2061-chains-of-independently-bending-cells-attached-to-all-eight-openings.md) · [高角相向两斑](results/R2065-two-active-faces-at-every-high-corner-with-a-negative-connection.md) · [定量高角排除](results/R2073-a-finite-length-ratio-test-from-signed-mean-curvature-on-nearly-spherical-disks.md)
- R1865 的真实整球已具有共同面积形式、两个活动鞍盘、整身厚度、材料与像变。但 R1873 在其初体上找到长 $<7.67$ 的真实材料路径，终带同标弦长 $8.885$，排除这张固定初度量。R1881 又允许平带的任意注册及任意终端自由形状，仍排除同一个 R1865 初体。[完整几何](results/R1865-a-thick-four-turn-sphere-with-a-fixed-area-form-and-two-active-caps.md) · [长度障碍](results/R1873-the-common-area-tower-has-an-intrinsic-length-distortion-above-fifteen-percent.md)
- R1915 的另一个厚初体把全域 Codazzi、总平均曲率及两肩 Gauss 积分同时锚定在真实初始第一、第二形式上。点态 Gauss 仍缺，且一条长 $<8.4$ 的初路短于终带同标弦 $8.62$。在这张初度量上单独改善张量求解不能通向所需末态。[初锚定与实短路](results/R1915-an-initially-realized-common-metric-with-moving-saddle-collars-and-exact-codazzi-and-integral-balances.md)
- R1919 换用真实偏航鞍盘和非凸初肩。此前那对标志的初始整闭内禀距离 $>9.05$，限制在上盘内则 $>9.90$；硬件并集 reach 至少为一，$D_0<9.96$，宏观材料与真像变已付。该定理只解决一对初始距离的必要下界。自由肩仍欠定量整管以及同一初始度量的全时延续。R1923 的三字实算核了两口真实二喷；固定初体最大实曲率已超 18，两个联合优化字均未把同一整面的三项 Gram 和管径降至目标。[整闭距离](results/R1919-a-long-initial-intrinsic-crossing-on-a-four-turn-sphere-with-moving-saddle-disks.md) · [三字逐项复核](results/R1923-three-two-jet-developments-on-the-long-crossing-saddle-sphere.md)
- R1911 的有界试探形算子不约束尚未满足 Gauss–Codazzi 的发展曲面实际曲率。后续四转带候选须从实际位置核初径、局部主曲率、整闭有序法弦、硬件接缝两喷和跨时材料最短路，再把三个 Gram 项放在同一材料坐标系下审计。[自由极盘姿态试验](results/R1911-bounded-moving-shape-operators-and-free-disk-poses-on-the-raised-saddle.md) · [初始转角与路径下界](results/R1869-the-cost-of-an-initial-path-with-small-intrinsic-turning-between-opposite-four-turn-mouths.md)

- R1927 的两组初肩逆半径控制均已保存。实际细格上的外在峰值曲率超过 2400 和 6400。R1939 在这同两组数据上又找到内禀高斯曲率约为 1623 和 2199 的独立点，按 Gauss 方程，即使重选等距实现，其管半径分别也只能至多约 .02483 和 .02133，而原硬点要求至少 .959。数值见证尚缺区间包围。五相的真实球方向反演也没有给出完整三行。[初肩控制](results/R1927-ordered-rolling-balls-in-the-inverse-radius-of-the-long-crossing-sphere.md) · [原控制五相复核](results/R1939-intrinsic-curvature-and-five-direction-reconstructions-on-the-original-two-controls.md)
- R1931 把四转带冻结在新的单倾角上。四分之一材料角平移和反向空间转动在一个真实闭参考体上给出 $D_0<9.84$、全时 reach $>.998$、全欧氏配准位移 $>2.07$ 和同一宏观时段里的真像变。要取得一个固定材料度量，仅剩构造一张静态肩，使其内禀圆作用与两个真实端口对齐，并在这张替代肩上复核整闭法管和初径。R1935 两个完整全肩预算的二喷误差 $<7\cdot10^{-13}$，但细格三行最坏约 .857 和 1.137，形算子亦超界。R1943 用调和测度和共轭角将静态圆作用化为一个完整标量的角不变性。两组形状与椭圆方程联合试验仍有格元翻转，没有得到全域注册。[冻结四转带](results/R1931-a-fixed-four-turn-belt-with-a-macroscopic-quarter-material-slide.md) · [全肩球方向试验](results/R1935-frozen-shoulder-direction-and-radius-on-two-physical-grids.md)

- R1947 在同一低位构形中严格保住半径 $2.30$ 的折叠欧氏盘和整身厚度，但保留半径 $1.25$ 时，真实初始短弦与四分之一相位的终弦已不相容。R1951 因此另取高度 $4.30$、半径 $2$ 的真实折盘。它与原带所有交叉弦均 $>2.18$；整闭几何实现仍有 $D_0<9.84$、材料位移 $>2.07$ 和同一宏段真像变。R1955 在这个新实体上证了所有硬部内单位球心的整条缩放线段避开硬部外单位球，故可选保两口的闭图使支撑任意接近一。自由肩局部实际主曲率和完整圆作用尚未在该图上同时获得。R1951 两个足额弧长钟试验在末阶段的独立三项最大误差约 $.24551$ 与 $.49333$，峰值实曲率约 $50.97$ 与 $56.07$。待验的是同一实体的双口角钟、全纬度量和自由肩定量法管。[低位短弦](results/R1947-a-folded-euclidean-disk-of-radius-two-point-three-in-the-thick-stationary-shell.md) · [高位真盘与两组返回](results/R1951-raised-folded-euclidean-disks-and-an-exact-closed-latitude-clock.md) · [整段硬球和支撑](results/R1955-a-unit-ball-in-the-star-kernel-of-a-shell-through-the-raised-folded-disks.md)

- R1959 的两端正交角钟和 R1963 的子午长度与全纬弧钟给出同一高盘上的精确坐标公式。四个实际末态的空间度量均未达标。R1967 转用 $C=P-.986N$；若在同一闭中心面上取得正支撑、半径 $<3.934$ 和 $\kappa_{\min}>-1/1.971$，其外平行面即可付 $.985$ 全管。R1971 已完成两口升钟和零裕量除法修复，原两字共 240 步全部返回；细格最小中心曲率为 $-15.76,-13.94$，外平行面均有反向格点。R1975 的两份跨硬件对偶支撑检测也未过，所测最优原点需 $\beta> .648$ 而目标 $\beta<1/1.971$。这些结果留下了一侧曲率法一般自由中心，仍欠实构与完整同度量肩。
- R1979 在另一真实椭圆柱上证得两条全周非平共同度量带，闭几何参考有 $D_0<5.52$、reach $\ge .58$、材料位移 $\ge1.15$ 和真实像变；剩余两冠需要内禀圆作用。R1983 的两项全肩拟合已收齐，末段三项最大误差分别约 $1.424$、$1.711$。原源漏加上肩整体高度 $.90$；平移不影响三项或局部曲率，但原支撑、半径和全闭接合不能说明真实闭面的几何，须从已返控制恢复核对。

## 单球的活动极帽与中环

- 在 R1808 的平衡端点输入上，R1878 得到了越过整个正曲率极区的同度量图形帽，R1890 将含真边整帽 reach 化为最大实际主曲率的倒数，R1898 给出可变的内部曲率估计。还要把南、北帽的有限边姿、材料钟和两喷同时接到同一整环，并在完整原物上付 all-pair 法管。独立给一个帽的 reach 或对每个端点分别配准都不足以解决整球问题。[极帽](results/R1878-true-complete-graph-caps-from-the-balanced-latitude-through-the-pole.md) · [含边 reach](results/R1890-the-actual-graph-cap-reach-is-its-minimum-principal-radius.md) · [内部估计](results/R1898-a-variable-interior-curvature-bound-for-the-whole-balanced-disk.md)
- R1894 的全帧反算在细网格真实世界坐标下仍有混合与角向误差，须继续完整中环开发。R1906 已在同一完整物面放开奇数角模并匹配中央反演的真实二阶位置接缝，四相仍超误差。R1958 在同一张 R1882 闭面上证明了两个完整活动极帽的厚度，以及它们与远处已证腰部三片联合的 $.33143$ 法球界。R1970 将真极帽向外共同等距延伸一段一致正宽环层，宽度还未量化。R1974 另给腰圈形算子残差的三个积分恒等式，取镜面对称后余一项。中心与两帽之间其余环带的共同度量、真实边姿和全闭法管仍须在同一连续电影中支付。[三片法管](results/R1958-the-complete-thick-caps-and-the-waist-in-one-closed-motion.md) · [真极帽延拓](results/R1970-uniform-analytic-continuation-of-the-actual-thick-disks.md) · [整环开发返回](results/R1894-joint-frame-and-free-height-solve-with-physical-position-readback.md)

- R1994 的 R1365 固定实物具全局 1 ppm 及真实像变，材料位移比同时满足 $.13209929<\delta_{\rm mat}/D_0<.155239$，故必须更换该实物才能达到 $.2$。R1998、R2018 的整面自由公共度量初算约 96 ppm，后续相应的全域证书与固定初值加阶分别在上面的 R2074 与 R2082。R1888 已锁定原 $d_*$ 的五个实际响应。[材料下界与真像变](results/R1994-positive-image-change-on-the-larger-certified-resonant-sphere.md)

## 其他入口及文献

R940/R1511 有定性的小参数闭弯，未兑现明确的厚度受控宏参数。R1678 在同一闭母上有真实无限多个首弯；R1680 的有限阶控制没有给出固定初度量上的全频收敛。R1537 的量化 S4 整球两帽仍欠共同度量，R1285 原圆管的光滑精确延拓已被 R1538 与 R1541 限制：该母的全角谱一阶核仅含刚体，且在 $C^3$ 拓扑中局部孤立。本题只要求空间 $C^2$，上述较强拓扑的孤立性尚未处理这一范围。各原预算及其修复义务仍保留在历史逐项清单和各结果的恢复资料中。[原逐项清单](https://github.com/Rogerhu12/math-research-public/blob/cb0d7132ca85ca7de84b0cfdfbf147cb6504f8da/topics/visible-flex-larger-amplitude/GAPS-Astra-larger-6b811939-20261207.md) · [当前进行中的数学](notes/active-session-mathematics.md) · [全部结果](results.md)

Hu 的作者稿给出平领非轴盘与固定接收体形成的真实光滑闭弯，目前未从作者构造取得与本题相同的 $.2D_0$、$.1D_0$ 联合下界。Ghomi、Qiu、Raffaelli、Zhang 构造高亏格紧曲面的非全等同度量嵌入，文中把其连续可弯性另列为问题。这两项分别提供小分支和端点的参考。[Hu 作者稿](https://hexagonmath.org/2611.00534v1) · [Ghomi 等作者稿](https://arxiv.org/abs/2611.17269)

截至 2026-12-11，已交叉核对四个姊妹课题的下列公开结果。保留 $10\%$ 题的 R300 在其固定度量上给出全域误差 $<10^{-11}$、$\operatorname{reach}/D$ 约 $.1022155$、$\delta_{\rm mat}/D\ge .10060355$ 以及严格正的像差；定义题 R9032 已证明两个完整 bf5e 族的全角材料上界 $<.171259$。R9036 的五时网格和固定 $g_\dagger$ 的后来加密，仍有相同的 $<.171259$ 上界。这三条具体运动均不能达到 $.2$。邻近精确题 R648 的变螺距负曲率带有真正闭合的截线，带自身仍有端。新机制题 R940 对真实非等温小片证明了任意有限组 Green 边迹的一阶满射与小数据局部控制，仍须付无穷角模和整面面积密度。定义题 R9038 以 $>.0084815$ 排除其第二个指定倾角度量，不影响该题原 R9036 家族。Hu 的定理 A 给出定性周期闭弯，Ghomi 等的高亏格结论给出不同体积的同度量嵌入；本轮原文检索仍未取得可直接兑现此题两项归一化阈值的定量连续延拓。[保留题 R300](../visible-flex-held-10pct/results/R300-the-fixed-height-lower-curvature-marker-variant.md) · [两原闭族的全角上界](../visible-flexible-closed-surface/results/R9032-bf5e-all-time-material-and-image-upper-bounds.md) · [后继深域加密的同一上界](../visible-flexible-closed-surface/results/R9036-a-complete-fixed-metric-numerical-family-with-free-deep-refinement.md) · [邻近题 R648](../visible-flex-exact-nearby/results/R648-embedded-helicoidal-bands-with-closed-geodesic-crosscuts-and-variable-pitch.md) · [新机制 R940](../visible-flex-new-mechanism/results/R940-an-explicit-nonisothermic-open-patch-makes-finite-Green-trace-controls-surjective-on-the-complete-thick-carrier.md) · [定义题 R9038](../visible-flexible-closed-surface/results/R9038-a-rigorous-error-floor-for-the-second-prescribed-angle-trial.md)

另一个有定量几何余量的实物来自新机制题。严格凸腰曲线在一个真实闭球上作有限变形；两条共同负曲率肩的材料宽各为 $.04$，整面 $D_0<7.879839$、全时 reach $\ge .82$、同一末相 $\delta_{\rm mat}>2.4443349>.3102011D_0$ 且 $\delta_E>0$。未取得同一材料度量的区域为两顶帽。该题的有符号高斯曲率测度公式又说明，对带半转的水平镜盘，统一腰长与已归一的保向等温坐标一旦付清，只需匹配一张完整曲率测度就能恢复整个度量；其有限矩控制仍有尾项。该可逆公式可用于比较新候选的帽，但这两个结论来自不同构造。[完整闭球和双负曲率肩](../visible-flex-new-mechanism/results/R940-two-whole-negative-curvature-annuli-in-a-strictly-curved-moving-sphere-have-one-exact-metric-with-the-tube-and-both-motions.md) · [同归一镜盘上的有符号曲率测度恢复](../visible-flex-new-mechanism/results/R940-one-signed-gaussian-measure-gives-uniform-whole-sphere-control-from-weak-moments-under-a-thickness-bound.md)

新机制题在另两张闭球端点上严格达到 $D_0<2.989$、两端 reach $\ge .299$、$\delta_{\rm mat}>.901894879$ 及正像差。共同度量是两端第一形式的算术平均，两端全域谱误差均 $<7.5$ ppm。该题另证，在特定半转与镜面对称条件下，只需对一个不变中心度量求解半条路径，另一半由对称确定，并有显式内时刻同时见证两种运动；还须在该对称类内求出整段半路径。此归约可用于另选构造时减少时间未知量；移用于 R2118 要先证明相应的材料和空间对称性。[双端全量证书](../visible-flex-new-mechanism/results/R940-two-higher-frequency-material-spheres-have-a-common-complete-gram-tensor-within-seven-and-a-half-ppm.md) · [具有内时刻见证的半路径归约](../visible-flex-new-mechanism/results/R940-an-involutive-half-path-with-one-center-metric-has-a-strict-interior-witness-for-both-required-motions.md)

Liang-Biao Chen 与 Peng-Fei Yao 的 *Strain Tensors and Matching Property on Surfaces with the Gaussian Curvature Having Mixed Signs*（2025，预印本定理 1.1、1.3）在有边界的周期环带上给出线性应变方程的带导数损失估计与任意指定有限阶的匹配。环带需有简单抛物分界线 $K=0$、$dK\ne0$，并满足负曲率侧至分界线的指定环向第二基本形式符号。用于本题须先辨认这样的光滑环带，并解其两边与其余闭面的边迹匹配；原文的有限阶小参数余项也未控制固定宏观运动。两位作者 2026 年的 *Rigidity of Strain Tensors for Surfaces With Mixed Type and Applications To Shell Theory* 进一步给出混合曲率壳的无穷小刚性估计和 Korn 不等式，其壳厚参数不能代替固定 $g_0$、固定时段的全域等距误差。[2025 期刊原文](https://doi.org/10.1007/s12220-025-02075-4) · [定理 1.1、1.3](https://arxiv.org/pdf/2111.15189) · [2026 作者稿](https://arxiv.org/abs/2606.15814)

- R2115 在原 R2118 实体上用三个独立 Gauss 阶数计算全域面积及总平均曲率。平行面和相似变换可在其两项全域系数已知且满足判别式、法管条件时，逐时将二者同时归回初值。该试验在 17 时刻的射线登记点上把最坏谱误差从 $.63035$ 提到 $.96713$ ppm；原实体首末的整球面积读数分别为 $29.693583368911547$ 与 $29.6935834349241$，是待有向围住的纯重标必要检验。[全域积分与射线实物](results/R2115-global-area-and-mean-curvature-on-the-certified-sphere.md)
- R2119 将同一非零公共位移加到 R2118 的初面，之后固定这个新初面、它的真实初始 $g_*$、输入字典和原时段。两层分担 21 和 41 个时间结点；粗字五种补偿都未改善其入场轨道，细字五次加二次 Gram 校正在独立整时空格将 $.750319$ 降至 $.388458$ ppm，另一组有限空间点的整时包络为 $.382002$ ppm。尚欠同一新物的全空间包围与全时几何、固定 $g_*$ 继续降至求解容差。这两层不属于 R2118 原 $g_0$ 的加密序列。[改造初面的两次演化](results/R2119-space-and-time-refinement-after-changing-the-physical-initial-sphere.md)
- R2123 在 R2118 的三个确定材料标点，把同一笛卡尔二阶导修正保持到每个时刻。六个标点/符号选择中五个严格达到所需非零法向二阶型及 $|\kappa_i|<3.0225$；另一符号在规定深度未决。还须在标点邻域及其余闭面上及全时间落实同一位移场与整管、全域固定度量。[五组全时二阶导证书](results/R2123-curvature-constrained-common-hessians-at-three-material-labels.md)

在 R2118 原初始度量 $g_0$ 上，R2161 的三个连续时变位置场使用同一原初面、材料域和完整时段，257 个相位在各层相应空间探针上的峰值为 $.806754,.750855,.736171$ ppm。权重和误差检验共用空间探针，各层探针亦不同。R2181 已对中、细层的完整校正及粗层的半步校正证明全材料全时星形嵌入，并在这些**同一电影**上保住 $\delta_{\rm mat}>.66451>.2D_0$ 与 $\delta_E>.06621$。因此这三张校正电影的嵌入与非平凡位移已经付清；仍欠各自全时 reach 与全域 Gram 误差，并需同一 $g_0$ 的进一步实物精化至求解容差。R2169、R2173 在所述有限角多项式样条及至多 18 阶附加谐波的类别内，把真实最大误差的活跃集限制到有限弧图（R2173 还要求系数在各矩形上为多项式），并给任意有限次类内严格下降。严格下降尚无统一速率，每个有限近似也不可能已经精确等距；更高次加密的极限仍然开放。[原度量的三张完整时间电影](results/R2161-a-continuous-blend-of-local-time-expansions-on-the-original-thick-sphere.md) · [三层整时嵌入与位移](results/R2181-whole-time-bounds-for-material-spline-positions-and-tangent-rows.md) · [全角行列式的零面积性质](results/R2169-four-unchanged-angular-coefficients-control-every-finite-additive-spline-correction.md) · [有限材料修正后的严格下降](results/R2173-strict-descent-after-arbitrary-finite-material-spline-corrections.md)

### 从 R2118 的实际腰长到单一曲率测度

**先把实际腰长精确归一。** 设 $L_t,A_t$ 为 R2118 物理腰圈长度及整球面积，$\eta=.99999\cdot10^{-6}$，以三镜面交点为中心置 $\widehat P_t=\lambda_tP_t$，$\lambda_t=L_0/L_t$。将 R2118 的全域二次型比较限制到同一材料腰圈的切向、开方并积分，得到 $(1+\eta)^{-1/2}\le\lambda_t\le(1-\eta)^{-1/2}$ 与 $\lambda_0=1$。新电影在空间 $C^2$ 中随时间连续，保持初面与 $g_0$。相似变换把 reach 乘以 $\lambda_t$，故全时 reach $>.33079>.1D_0$。正、负 $x$ 腰标的初末半弦之差 $>1.3751-.7102(1-\eta)^{-1/2}>.6648>.2D_0$。末径 $>3.44(1+\eta)^{-1/2}$，与初径 $D_0<3.3068$ 比较给 $\delta_E>.0665$。在原材料坐标中，新电影的相对谱误差上界为 $(1+\eta)/(1-\eta)-1$。原 $.99999$ ppm 证书仍属于原电影。[R2118 的三项几何界及原张量比较](results/R2118-one-ppm-on-a-single-thick-closed-motion.md)

R2118 的两竖直镜面给出物理半转，腰面反射把闭球分成两盘。其材料位移下界来自正、负 $x$ 轴上的腰标，其像差下界来自初末直径。若缩放后各时刻的上盘有连续依赖于时间的正则空间 $C^2$ 保向等温图，以 $z=1$ 标定正 $x$ 轴腰标、以 $z\mapsto-z$ 登记半转，则这对标点在时变重标后仍有原来的弦长差。将各图同初图复合回原材料球，初始材料映射与 $g_0$ 保持固定。这次重标还逐时保持所登记物理像的整管、直径及像差。R2118 对原注册的 $.99999$ ppm 上界仍属原注册。[对称性及两种位移见证](results/R2118-one-ppm-on-a-single-thick-closed-motion.md)

相似变换保持归一等温坐标及物理 $K\,dA$；在具上述正则参数图时，精确同度量就等价于单一整盘有符号曲率测度相同。逐相缩放后，显式必要量
$$
 I_t=\frac{A_t/L_t^2}{A_0/L_0^2}
$$
正是缩放后当前整球与初始整球的面积比，任意注册均保持它。相对谱误差至多 $\varepsilon$ 就有 $|I_t-1|\le\varepsilon$，因为两维面积密度比是两个相对特征值乘积的平方根。因此可先比较这个不依赖等温图的实物量；超过目标容差时，须进一步改变物理形状。

在归一盘上写物理测度 $\nu_t=X_t^*(K\,dA)$，令 $\Phi_{\nu_t}$ 为姊妹题公式 (1) 的双对数势。由相等腰长和公式 (2)，新注册在整个闭球的相对谱误差至多
$$
\exp\!\left(2\sup_{t\in[0,1]}\operatorname{osc}_{\overline{\mathbb D}}
(\Phi_{\nu_t}-\Phi_{\nu_0})\right)-1.
$$
[曲率测度、归一公式及整球误差界](../visible-flex-new-mechanism/results/R940-one-signed-gaussian-measure-gives-uniform-whole-sphere-control-from-weak-moments-under-a-thickness-bound.md)

逐相归一图有可检验的正则性充分条件。Christian El Emam、Nathaniel Sagman 在 *Holomorphic dependence for the Beltrami equation in Sobolev spaces*（2025 修订稿，定理 A）证明了归一 Beltrami 解对系数的连续依赖。若在球面两极图中证明 $t\mapsto\mu_t^{\rm Bel}$ 在 $W^{2,\infty}_{\rm loc}$ 连续，且 $\sup_t\|\mu_t^{\rm Bel}\|_{\infty}<1$，可取 $p>2$ 得局部 $W^{3,p}$ 连续，进而得空间 $C^2$ 连续。选北极、南极及正 $x$ 腰标分别作 $0,\infty,1$ 后，保向半转在归一球面上是 $z\mapsto-z$，腰镜面是 $z\mapsto1/\bar z$。有限 Hermite 拼缝与极点的二阶喷条件需在同一固定光滑材料图册中检验；求弱矩及全域误差仍属物理求解。[定理 A](https://arxiv.org/html/2410.06175v2)

还可把精确存在性表为固定紧集上的有限条件。取一类已归一的闭嵌入电影 $\mathcal K$，在 $C([0,1];C^2)$ 中紧，固定初面、全部物理参数及腰长，且每个成员都满足所需几何门。枚举一列稠密时间及归一盘上的单项式 $x^ay^b$（含常数）。若对每个 $n$ 都能在同一 $\mathcal K$ 内找到一整条电影，在前 $n$ 个时刻将前 $n$ 个曲率矩与初值之差全部降至 $1/n$，则取收敛子列即可。固定时刻的曲率矩在正则图的 $C^2$ 收敛下连续，固定一个被枚举的时刻和多项式后让 $n\to\infty$，再用时间连续性和多项式稠密性可得整段腰长、全曲率测度与初值相同。由上述归一公式，极限电影对同一 $g_0$ 严格等距。这给出存在论的替代命题；它仍要求真正的共同紧集及每个有限问题在全幅运动上的可解性。来自互不相容的截面、或随阶放松二阶控制的有限矩求解，均未满足这一假设。

R2127 对原 R2118 物理像取得注册范围明确的障碍。在保持两条轴镜弧对应的任意重标下，即使每相统一缩放，末相对原初度量的相对谱误差也严格 $>3.3906338\cdot10^{-8}$；允许任择共同度量，首末两相最坏误差仍 $>1.6953169\cdot10^{-8}$。在完全自由重标下，若原像能逐层趋于零误差，则每个面积归一的物理像都必须与初像真正内在等距。三镜有限群在初度量紧 Lie 等距群中只有有限多种共轭表示，各类固定的有限镜弧图只能给有限多种弧长比，故连续变化的两个镜弧的长度比必须恒定；计算严格否定此结论。于是任意重标与相似变换亦有正的全时误差底，但其量值尚未围出。真正改变材料位置所对应的物理像是仍开放的精化方向。[两镜弧的严格证书及任意重标的定性结论](results/R2127-two-mirror-arc-lengths-obstruct-refinement-of-the-unchanged-images.md)

这类真实物理校正已有两个不同层次的进展。R2177 在同一初始 $g_0$、同一时段对原球作依位置而变的径向校正，三个层次的同一 $3/4$ 步长都保持整时 reach $>.3307$、$\delta_{\rm mat}>.66489$、$\delta_E>.06659$；在共用的独立空间网格及 513 时相，峰值从原 $.803292$ 变为 $.789579,.784233,.774687$ ppm。R2185 对另一组 R2161 时间展开场分别在 $2^{-18},2^{-16},2^{-14}$ 步长证明了整时 reach $\ge .33069$ 及两种位移，在更小的 $2^{-34},2^{-32},2^{-30}$ 步长还证明全时全域一 ppm。两者都仍欠整段全域误差随固定输入加密至约 $10^{-11}$；R2181 全步嵌入与 R2185 小步整管的步长不能混用。[保持厚度的三层实际径向校正](results/R2177-a-controlled-position-dependent-change-of-radius-on-the-original-material-movie.md) · [三个方向的定量整管步长](results/R2185-certified-curvature-and-normal-tubes-for-damped-local-time-expansions.md)

R2130 的同初面、同度量有理时间运动，三层加密后独立网格最大值为 .5660643、.2096763、.1305493 ppm。R2134 的 .01877 ppm 是新初面上有限时刻的读数，曲率超过厚度允许的值。R2131 的真实三轴变形使三条弧长全时精确相等，保住厚度和位移。完整度量与固定输入收敛尚未解决。
