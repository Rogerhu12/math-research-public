# OPEN：完整固定度量闭族仍未完成

整题仍未完成。[全局缺口](GAPS.md)区分四条输入。142段十一补实物对一共同光滑靶已过74.75 ppm，并保全时管与同刻两种位移；五个独立姿态及其六个连续段已有同靶全材1 ppm证书。第9小幅静态已达固定输入的求解容差，幅度与真实换像仍缺。各条都尚未给出满足全部要求的同一固定g闭族。
## 最终要交付的同一对象

连通闭材料面M、固定g、空间C²连续的C²嵌入族F_t。全M×[0,1]相对Gram谱误≤1e−6，并在g、全部参数与时段固定后继续精化至solver／机器容差；全t reach≥.1D(F0)，同一t有δmat≥.3D(F0)且δE>0；完整可复现脚本及若干<5MB真网格。初g、初形、补帽、genus自由；只用初D0量规，不另锁全部Dt。有限失败不是全类否证；纯重标的恒像δE=0。

## A root　完整闭球与固定度量运动

[直接位置静态分支](notes/R940-fixed-radius-continuation-after-actual-curvature-room-recovery.md)：.107重塑焦.900006/误.464056ppm，固定R再续未过；冻结.103全q/Q停.017014ppm；旧四参数小弦已过5e−12求解门。尚无宏幅真换像。

[C3静态分支](notes/R940-a-third-angular-mode-and-a-small-flat-inner-marker.md)：真弦.072/.495165ppm；下一实际.073/1.57435ppm，仍缺宏幅、同g收敛与真换像。

[宏幅首姿旋转靶实际修形](notes/R940-a-macro-initial-sphere-and-its-actual-orbits-for-a-rotational-metric.md)：固定弦 .896484761，5850 真位置系数经新主曲率方向交换使独立误差 1.06845→.796575、总位移 .010013；焦到 .99995 硬门后步被压零。接续严内侧线性曲率门。误差非ppm、q/Q自由，未给固定g或换像族。

[固定真实均值与宏幅首姿](notes/R940-fixed-physical-mean-metrics-and-the-actual-macro-initial-sphere.md)：570姿非线性中心因径缝K跳排除作 C² 靶；改固定等权真实Gram均值，7423位置系数独网峰114.440→最低112.628→末143.222 ppm，RMS下降不能算max改善。新谱球可行性步保同g，只接受独立max下降；两轴标、实际曲率/支撑/半径门不变。

[三GC缺陷到实际度量与曲率](results/R940-three-gauss-codazzi-defects-control-the-actual-polar-metric-and-curvature.md)：正则极点带权双积分无指数损失，含全部Codazzi、Gauss及实际腰修正；须包全域残差和角一导，尚无候选严界。

[均面积142段全管](results/R940-all-142-pieces-have-area-growth-below-five-and-a-half-ppm-and-the-normalized-tube-exceeds-029877217.md) 已保全时真面积、reach>.29877217与同终双位移，但仍缺全谱1 ppm及冻结精化。其余早期共同度量与改形试算见[原位记录](notes/2026-12-14-0147-open-numerical-continuations.md)及[本次收拢条目](notes/2026-12-14-open-before-the-frozen-seventh-and-new-ninth-inputs.md)。

## B　已付两宏的完整上盘

[142段双心闭球](./results/R940-two-certified-star-centers-and-one-isometric-waist-on-the-complete-macroscopic-142-link-motion.md)全时两心支撑>.31，归正腰后管>.29871、材>.30017D₀兼像正。整条正宽平柱精确同g，腰固定弧长和真二喷。只余一个完整上盘的实际三项Gram及固定输入精化，也可用[全盘径向标量恢复](./results/R940-the-true-negative-support-and-a-round-cap-completion-of-the-142-link-radius-equation.md)与真实管价。另有[全纬动盘、两独动帽及双负桥](results/R940-two-independently-moving-support-caps-and-their-full-saddle-bridges-belong-to-one-exact-metric-disk.md)的单余盘输入。详见[全局缺口](GAPS.md)。

## C　五姿的连续区间和整时连接

[十六区再补两对格，整球全时75.75 ppm](results/R940-sixteen-disjoint-physical-fields-on-the-entire-thick-motion.md#compact-changes-on-just-the-two-exceptional-cell-pairs)。管≥.298749、材>.30018D且像正。
[285个四次控制位置，整球全时76.5 ppm](results/R940-free-quartic-control-of-every-link-in-the-thick-mirror-motion.md)。管≥.298672、材>.300161D且像正。
[新285四次位置，整球全时75.25 ppm](results/R940-an-all-time-interval-bound-for-the-two-grid-quartic-position-field.md)。管≥.298672、材>.300157D且同刻像正。
[新四次260对整支撑换入，整球全时75 ppm](results/R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md)。管≥.298672、材>.300157D且同刻像正。
[新四次480对整支撑换入，整球全时74.75 ppm](results/R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#the-motion-with-eleven-disjoint-changes)。管≥.298672、材>.300184D且同刻像正。[十一处改动的任靶下界与第十二处实际修正](results/R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#two-actual-times-nearly-attain-the-bound-before-a-twelfth-change)，原任靶>74.74843790，新40对<74.25。[570姿靶的三处真K跳](results/R940-the-intrinsic-curvature-of-the-fixed-quarter-clock-comparison-jumps-at-three-material-seams.md)。该靶无精确C²浸入。[全时凸平均下界](results/R940-fifteen-physical-directions-separate-the-full-continuous-convex-hull-of-pose-metrics.md)>93.0721 ppm。[固定靶实位](notes/R940-physical-refinements-against-fixed-continuum-metrics-of-the-quartic-motion.md)同12权72姿工作76.17，复网97.22焦越门，需联动非结点。[整时四次矩阵门](results/R940-exact-time-blocks-and-finite-spectral-witnesses-for-physical-quartic-updates.md)可同时改真实靶姿并复验。
[真初径<2.986446，材>.300184D](results/R940-tight-initial-diameter-and-a-wider-tube-test-for-the-complete-quartic-motion.md)；后续位移窗.0002175、可验管.298645。

[三区双向改动后整球全时低于77 ppm](results/R940-three-disjoint-physical-patches-lower-the-uniform-price-of-the-entire-142-link-motion.md)。保管≥.298749、材>.30018D且像正，续低峰。

[实改第45姿后全闭球全时低于77.64 ppm](results/R940-a-single-physical-vertex-change-beats-the-four-direction-obstruction-on-the-entire-thick-motion.md)。保管≥.298749、材>.30018D且像正，低于原物任靶下界77.64180913。

[固定像下的正局部极小须有连通峰](results/R940-a-positive-local-optimum-under-material-changes-needs-a-connected-set-of-expensive-labels.md)。充分小的分离峰域可保真管和有限钉标严格下降。[峰集成网必含整条共测地极值边](results/R940-a-graph-of-peak-labels-requires-a-whole-common-geodesic-at-the-sharp-length-ratio.md)。79 ppm物三镜弧价<66.4，镜网单独不能阻止严格下降。[真物局部最优的峰网必含平衡直杆](results/R940-a-graph-of-peak-costs-on-a-locally-optimal-physical-motion-must-support-balanced-straight-bars.md)，其极顶至少三处不共线且二型为零。 续[79 ppm峰域与实改](notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md)。[十六段全端实改](notes/R940-moving-the-thirty-three-physical-nodes-and-recovering-the-common-comparison-on-the-entire-sphere.md)独检约242 ppm，焦超限。

[第十一端对](results/R940-an-exact-large-isometric-noncongruent-pair-on-a-single-thick-sphere-motion.md)实际管>.21245、终材>.6383、同g非全等，正片反号。[切向峰也排除](results/R940-the-focal-bound-closes-the-tangential-exception-for-all-single-rotation-modes.md)旋转中面任单模相反端有初焦界及正片不反号则材幅<.298D。二六混模仍翻号。[六整短段共靶全材1 ppm](results/R940-six-true-moving-intervals-at-all-five-spheres-share-one-ppm-and-the-entire-tube.md)。原十六层五姿各自仿射段（中央两支）|s|≤1/2同时管≥.298654，末段非中每时材>.89644773兼像正，尚缺跨段与冻结精化。[五姿不等速单四次](results/R940-a-single-quartic-for-unequal-end-speeds-on-every-corrected-waist-and-the-same-metric.md)。零至末三次不行。[四个空档各单四次](results/R940-a-direct-quartic-in-each-gap-retains-the-true-equatorial-tube-and-one-comparison-for-all-six-intervals.md)。同六段一张g，整腰开领<1 ppm且法管.298653，余两盘。[逐点短转动不可积](results/R940-a-short-rotation-of-every-oriented-tangent-frame-integrates-on-a-closed-surface-only-for-a-rigid-motion.md)。紧闭面等距端逐点短旋转全可积必同刚，指定四次因子也同。[整腰四次锐界](results/R940-the-sharp-angle-of-a-polynomial-material-tangent-and-a-single-quartic-on-the-actual-waist.md)及[固定度量收敛](results/R940-the-single-quartic-waist-is-strictly-convex-and-refines-at-fixed-metric-to-the-exact-angle-interpolation.md)只及腰。[两同向或四交向](results/R940-two-matching-directions-or-four-crossing-directions-determine-the-optimal-common-metric.md)给最优共同度量相对误差和形变导数，续真实联动。

[原十七姿及十六段四次连接](notes/R940-paired-and-crossing-material-directions-on-the-seventeen-physical-positions.md)旧中靶实端41.30 ppm、焦.99903。[整十六段实靶360 ppm](results/R940-a-single-explicit-central-metric-on-the-entire-corrected-motion-of-embedded-spheres.md)。同一五档实改运动全域对原中央第一式误<360 ppm。[真轴距](results/R940-the-two-actual-intercepts-separate-every-positive-time-on-the-sixteen-piece-quartic-chain.md)及[全初径](results/R940-the-true-initial-diameter-and-the-third-axis-on-all-sixteen-physical-quartic-pieces.md)末段去心1/1024材>.30012268D，嵌入时像正。[十六整段全时嵌入](results/R940-the-sixteen-whole-quartic-pieces-form-an-embedded-motion-with-a-uniform-first-derivative-margin.md)。全域八个圆柱坐标量各容.010误差，原运动全时C²嵌入，末侧去心1/1024同刻材>.30012268D且像正。缺足量管和共同靶。[过时间折点的配准](results/R940-registered-image-distance-through-corners-of-the-physical-time-chain.md)。同网对齐矩阵分母后控制焦第7段.999921为峰。[十六段整管及原靶360 ppm](results/R940-six-cardinal-corrections-give-the-whole-tenth-diameter-tube-and-preserve-the-central-metric-on-the-physical-quartics.md)。五档实改再加六解析场，全域管≥.298699>.1D，末段去心1/1024材>.30012268D兼像正。余1 ppm与精化。[硬盘两正支撑互近>.852](results/R940-two-positive-support-patches-of-any-spindle-completion-must-approach-by-more-than-eight-tenths.md)排除单刚补盖与全非正余域。[整斜口的第二纺锤盖](results/R940-the-entire-inclined-hard-disk-cannot-close-against-a-single-second-spindle-through-a-nonpositive-region.md)及[任凸子午廓换角速](results/R940-no-single-strictly-convex-meridian-profile-can-close-the-enlarged-spindle-by-changing-its-angular-speed.md)亦不通。[旧接缝、触链和时间试验索引](notes/2026-12-14-index-to-material-contact-bridges-and-the-earlier-time-searches.md)。

## D cap　真位置改形与同一共同度量

[短弦增长与大位窗](results/R940-a-short-chord-growth-bound-and-a-425-millionths-position-window-through-the-whole-motion.md)。整时距106基面≤.001764、曲率半径≥b即真管≥b（.298645≤b≤.30）。保三镜，若b=.29866、初≤.000080且末≤.000425则两宏量同刻。

[冻结极喷的定靶障碍](results/R940-the-polar-jet-of-one-frozen-tensor-rules-out-even-uniform-refinement-with-reach.md)。三姿 Hermite 靶的两条实角有极限ρK<−1.781及>3.128；仅全域谱收敛与管≥.1D已矛盾。须固定更换靶，未排1 ppm有限近似。

[法线四维图与双压力线界](results/R940-a-normal-line-chart-bounds-both-reach-pressures-and-determines-their-tangents-on-curves.md)。两压力及同号球心像的球质量≤Cr；完整线图典型投影绝对连续。有限长部分可整且两心切速平方恰为两号占比的四倍，未排弥散部。

[同坐标两号压力](results/R940-a-convex-potential-and-a-product-bound-for-the-two-reach-pressures-near-a-force-set.md)。无空球弧及直径时，正面积力相几乎每点有负压放大极限，过原点。简单饱和时为饱和轴整线长测度乘横测度，双饱和时每圆支撑凸包含原点。未推回未放大真弧。

[极限上伸长与管压力](results/R940-a-closed-pressure-curve-on-a-smooth-reach-limit-must-meet-the-upper-strain-in-positive-length.md)。无空球弧时C⁵同支撑圈若无直径力，上谱同位正长。两心单射时压力只落两侧局部管半径均不可增处，法向可微足两主率同时饱和；力与压力尚需分开。

[两号临界曲率压力](results/R940-the-two-signs-of-limiting-curvature-pressure-have-the-same-support-unless-there-is-a-circular-arc.md)。无空球弧则缩弦两号同支撑。若支撑邻域C⁵则是闭圈，各圈相对任心法向支持值跨±R。一般C¹¹与直径弦仍待排。

[三高区与管分离](results/R940-the-three-measurement-regions-at-75-4-ppm-are-separated-from-all-sharp-reach-events.md)。75.4真物三高对全时焦半径≥.300，另一点.29912134以下，双端法弦在三高区均离整时极值有正隙。近焦标签两姿已迫任靶>72.9366ppm。全12240对证任一真最险标签冻结一喷必>50ppm。另一80对实改保管.29866，全时两近焦对过71 ppm。

[近极限管接触须有正一维测度](results/R940-the-reach-obstruction-for-a-fixed-metric-carries-positive-one-dimensional-measure.md)。同一初球若无任意精度，则给管余线性价格后某极限姿自身饱和集有正一维测度，含短弦退化情形。

[管与上伸长同地](results/R940-highest-stretch-and-an-almost-active-normal-chord-must-meet-on-a-large-displacement-sphere.md)。固定初姿类几乎每个弦阈若有正底，某趋优列最高谱点与近饱和法弦端点同姿同地逼近。

[固定真初姿仅余管](results/R940-one-fixed-initial-sphere-and-a-reach-only-alternative-for-whole-motion-approximation.md)。固定有理初球及度量，三半转、面积元不减、末轴弦差≥.3001D。若正底，所有趋优列均在末姿或趋峰姿逼到管门；零误差列保统一正像差。未得管余列与精确极限。

[面积约束定中球](results/R940-a-fixed-middle-problem-whose-only-remaining-obstruction-to-arbitrarily-small-strain-is-loss-of-geometric-slack.md)。有宏厚多项式起点，固定此中球及度量、全时面积元不减的多项式类若误差下确界正，则每条趋优列的几何最小余量趋零。未证趋优列可保统一余量。

[保面积下界及上谱的同一热流](results/R940-a-single-tensor-heat-flow-preserves-the-area-floor-and-upper-speed-up-to-linear-time.md)。两项损失均为时间一阶，平面放大极限只要末片有面积下触和最高上伸长即全局仿射，允许两触异地。

[小尺度双向压缩](results/R940-a-positive-floor-with-geometric-slack-forces-full-planar-lower-similarities-at-every-selected-scale.md)。去三镜定中球正底若几何余量统一，则各选定尺度必见原姿全平面最小相似，局部一致且导数强L²收敛。随机条带线平均无需形算子连续模。

[整球分级](results/R940-lower-material-errors-on-every-pair-of-the-142-link-motion-by-opening-the-exterior-regions.md)。全12240对、142链接共一光滑靶严格75 ppm，27区762对改后11876对<74.75。全时管≥.299、初径<2.98646040、同刻材>.30018D且像正。续[余364对所在969对大区](scripts/r940_separate_real_times_and_refit_all_contacts_in_the_515_pairs_above_74_75.py)。

[短测地逆图贯通整链接](results/R940-four-polynomial-tests-for-an-entire-time-link-between-two-registered-physical-positions.md)。两端真导数作四个六次双谱检验，整管由曲率多项式和全程增量转移。物理仿射、材短距≤.0001、|K|≤11.21、导差≤.001时端.72 ppm足保全时1 ppm，尚缺实端。连续靶可改用归一球面弦的4/8次检验，同接均方斜率门。同八分片分母平方≥1/2，六个导数界可给保端消差的双号逐系数检验。

[三镜四量联校](results/R940-opening-the-three-mirrors-with-four-quadratic-physical-corrections-and-the-entire-thickness-budget.md)。首末70μ、内时120μ、峰斜.0095及面弧均方根.0015，四个零一变允许动镜、轴和窄条。终焦半径≥.298684即整管并同刻材>.300075D、像正。未证全盘谱。

[61线四向必付75.5333296 ppm](results/R940-four-directions-on-the-material-line-61-forced-the-joined-update-and-a-second-contact-remains-at-71.md)。整块跨界实改已穿过，现71边仍须75.2754578，49边须74.4570804。

[实方向联压后的同一整球](results/R940-simultaneous-physical-corrections-from-the-matched-material-directions-on-the-sixteen-region-sphere.md)。改两端且联动逐结二喷。整球同一靶仍过75.75 ppm，合55和66后共689对过75.5，其中687对过75.4，595对过75。另开71边的725对版同过75.5，跨71整12对同过75.25。

[旧端微分必付76.0248496 ppm](results/R940-a-two-endpoint-bound-at-76-0248496-ppm-and-a-physical-update-below-it-on-the-entire-support.md)。97格单方向只用首末。端位移小于10⁻⁷的新17项在54格全时低于75.9，未作全球75.9主张。 续真实材料与物理位置联算。

[两处真实位置联动后全球全时<76.1 ppm](results/R940-two-disjoint-position-fits-give-a-76-1-ppm-comparison-throughout-the-thick-sphere-motion.md)。保首末全位置，逐结二喷50个位置记录，管≥.298749、材>.30018D且像正。 同文另证窄角领与97双侧共15记录亦保两端及76.1。 续真实材料与物理位置联算。

[定靶物理高度和材料配准的精确平方](results/R940-an-exact-height-and-registration-square-at-a-fixed-metric-on-the-physical-142-link-motion.md)。真四十区间两心在1 ppm两号的系数均大于.309²，逐点只需圆盘二次极值，未解全局高度。 续真实材料与物理位置联算。

[真实三应变拟合的有限位移步](results/R940-a-physical-displacement-fitted-to-all-three-strains-on-the-high-rectangle.md)。五项二次喷共45变量，步长.002改三姿，旧标>76.3652913→全时<76.3 ppm，双管及两标俱保。 另95..97双侧12个实位置记录，54格<76.1。 续真实材料与物理位置联算。

[实像全保仅角改标后真全时<76.3 ppm](results/R940-one-angular-coordinate-change-keeps-every-image-and-beats-the-76-36529-material-bound.md)。16831d1旧材价>76.3652913，首半35、36同一角移，保达距≥.298749及两标。 续真实材料与物理位置联算。

[实物76.3高区任意应变可由真位置一变逼近](results/R940-every-first-order-metric-change-on-the-remaining-76-3-region-is-available-by-physical-perturbation.md)。七改角径版整峰二矩形、142链接皆非特征，故最优价可保首姿严格下降，未定步长。 原四十区间版同证，78.13867 ppm上仅110格内三小方。 续真实材料与物理位置联算。

[两组真实接触下界](results/R940-two-real-contact-witnesses-above-78-13867-and-76-36529-ppm-before-and-after-the-physical-changes.md)。四十原标>78.1386733 ppm，七改角径版同射线>76.3652913 ppm。 续真实材料与物理位置联算。

[支撑正局部极小的内时须有面积驻片](results/R940-interior-times-need-stationary-area-on-an-open-patch-to-support-a-positive-physical-optimum.md)。同下空间假设，内时面积元导数无整片零则可全删；若只剩两解析球姿，可保首姿严格下降。 续真实材料与物理位置联算。

[正物理局部极小须有整片峰值](results/R940-a-locally-optimal-physical-motion-needs-an-open-set-of-peak-labels.md)。各姿分片光滑、零曲率有限阶且无直线段时，无内点峰集可保首姿严格降价，含解析闭球。 续真实材料与物理位置联算。

[保弧和面积的盘内真变形](results/R940-a-quadratic-area-correction-for-interior-changes-with-the-entire-thick-sphere-budget.md)。四标定实物可再改位70μ、导.0015，面积一变≤4.5μ及分区局部焦门即保同面积、三镜全张量、管>.1D和同刻两标；一变零时末校≤1.412倍导变平方。 续严格剪切与实高联算。

[原四十真物纯径改标过77.25 ppm](results/R940-the-original-forty-span-images-below-77-25-ppm-by-moving-only-the-radial-material-coordinate.md)。物理像、全镜和端点不动，仅3个时角条目的局部径向改标，真全时谱突破原标任靶>77.64180913；保管≥.298749、材>.30018D及像正。 续全空间位移和标量联算。

[全域等面积且三镜同张量真闭球](results/R940-a-whole-sphere-with-exact-area-everywhere-and-the-entire-metric-on-three-closed-mirrors.md)。同一光滑靶全时面积元处处相同、镜网上全谱零，D<2.986623、管≥.298686>.100007D、同刻材>.30014D及像正。余盘剪切未过。 续盘内实校。

[逆材料指数映射四角实检](results/R940-four-inverse-material-jacobians-for-both-metric-signs-and-a-common-target.md)。共靶只测原标G和四个二阶矩阵即包实际改标两号；|K|≤11.21、材偏≤.0001、协变导≤.010、靶同参考时，原标.886 ppm足精确谱1 ppm。 续全时材料响应。

[一标量十次几何的整球坐标](results/R940-a-single-transverse-scalar-with-degree-ten-geometry-for-the-entire-nearby-thick-sphere.md)。母物沿 LX 直伸，图域全包 .002076 管，带各向支撑的邻姿均唯一成图。两阶喷十次矩阵给真整管，逆材料标签测全部谱。 续整域真两号与改标。

[真法图和双材料改标整球检验](results/R940-normal-height-and-material-diffeomorphism-tests-on-the-actual-thick-forty-span-motion.md)。四十区间母物可开法高.0049、斜率.010、端高.000155，给两号焦门和同g严谱则可磨光到真整管>.100002D、材>.30004D及像正。固定改标后有凸充分式。 续法图及双切向实校。

[方形联合密度精配面积及三镜](results/R940-a-positive-density-on-the-unit-square-for-the-whole-area-and-the-three-exact-mirrors.md)。单位行列积分和四边正迹可显式同取，真极点正则且C²精配可C¹任逼。 续实际盘检验。

[三轴后整时面积范围](results/R940-all-physical-areas-after-exact-mirror-calibration-from-one-integrated-form-per-cell.md)。所有真面积跨度<.000732，到极值中点改量<.000366。 续四标容限及剪切。

[球面中点保面积内盘修正](results/R940-exact-spherical-midpoint-corrections-are-dense-with-the-whole-mirror-jet-fixed.md)。保镜网一喷的连续等面积改标可用有理多项式有限复合在C¹任逼，严格剪切门等价。 续实剪切。

[三轴校准后的真实面积门](results/R940-the-real-area-obstruction-after-three-exact-physical-mirror-lengths-even-with-unrestricted-registration.md)。四十区间支仅校三弧，任意材料改标仍>7.287 ppm，须续改世界像。 续四标定及内域。

[保面积重标的镜网锐价](results/R940-an-exact-area-form-and-the-sharp-transverse-mirror-comparison-by-material-Hamiltonian-flows.md)。同总面积后三镜网全谱下确界为 max(A/B−1)，恒弧时可取零。四十区间支整球同面积元且镜网<110 ppm，管>.100026D、材>.30018D。 续保弧等面积和内域剪切。

[镜网全张量精确校准](results/R940-matching-the-exact-full-tensor-on-the-three-closed-mirrors-by-physical-calibration-and-material-maps.md)。三轴实伸缩对数<33.2 ppm，全时镜弧严格等长，管>.10002D、材>.30015D且像正。C²改标后同一光滑度量在三镜整网全切面精确，过1 ppm的统一开领宽度未知。 续补整域。

[三镜上全谱最优价和真弧长](results/R940-sharp-common-spectrum-on-all-three-mirrors-and-physical-arc-lengths-after-arbitrary-material-changes.md)。任意保轴材料改标后镜网全谱下确界由十二弧真长度决定。四十区间物任靶>29.22181582 ppm，仅保首末镜弧也>20.04895130 ppm。 续实调镜弧。

[逐点消法移和必要切向导](results/R940-four-normal-orthogonal-stresses-and-the-required-tangential-change-on-the-forty-span-motion.md)。四十区间物一阶任意法移及自由共靶仍>75.24438 ppm。真法图幅≤.001、梯度≤.008仍>41.4624 ppm。一般导改≤.003欲达1 ppm，须有切向导离法移族>32.6181 ppm。 续切向实改。

[各姿任意仿射改形及同一度量的联合应力](results/R940-simultaneous-ambient-affine-fits-and-common-metric-stresses-on-the-closed-motion.md)。三镜m姿最优误差由≤3m项混合决定。四十区间实物九姿任意仿射后仍>74.93 ppm，1 ppm须另改导数>36.965 ppm。 续三轴及非仿射实改。

[四十区间全时低于79 ppm](results/R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md)。三镜全闭球、同一光滑靶，管≥.298749、材>.30018D且像正。任靶>77.64180913 ppm，同点任两价<77.60。 任意保端7 ppm空间三次改形仍过管与标。

[联优物全时低于85 ppm](results/R940-a-free-common-tensor-on-the-entire-79-target-motion-and-two-enclosed-physical-prices.md)。同一光滑靶保全族，任靶>84.24559582，管≥.2986651，材>.30008D且像正。 续更大位置改形。

[有限时间控制的唯一共同度量](results/R940-a-coordinate-independent-common-metric-from-finitely-many-time-Bernstein-inequalities.md)。逐点严格可行等价统一有限时间细分可行。每点三个变量的对数行列式中心定义一张固定位形的C¹靶。 续同一张量的固定靶位置精化。

[联优物全时几何与两姿真弦](results/R940-one-material-tensor-for-the-72-control-sphere-motion-with-a-sharp-two-pose-test.md)。目标84的72顶点实物全时管≥.2986651、材>.30008D且像正，同一光滑靶下全时误<87 ppm，任靶>85.55060026 ppm。

[各向线性流保整管](results/R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md)。原142全时位置差≤.0054、单位法差≤.054，曲率过则全管过。只控到旧像的距离可放至.0002174。独立静态拼接允许中心差.0053与法差.0536，不限切向改标。 续大窗实改。

[原中靶整时低于92.05 ppm](results/R940-the-1565-term-physical-motion-with-the-same-true-middle-and-a-perturbative-curvature-test.md)。1565项真位置修正，同一闭球保全142段，实峰>92.032。管≥.2986651，材>.30008D兼像正。 续全姿交弦压力与新运动的真区间验证。

[累计实改低于95 ppm](results/R940-a-free-initial-vertex-and-123-compact-terms-lower-the-whole-sphere-motion-below-95-ppm.md)。同一中靶保全142段，放开初姿共123项，真峰94.371至95。管≥.2986651，材>.30008D兼像正。 续累计实改与全姿共同靶。

[同靶实改低于100 ppm](results/R940-thirteen-compact-position-changes-strictly-lower-the-whole-closed-motion-below-100-ppm.md)。原142全峰>102.474，13项紧支撑位置修正后99.623至100。管≥.2986651，材>.30008D兼像正。 续累计实改与全姿共同靶。

[任意共同靶下两姿导数必改](results/R940-moving-the-derivative-center-is-necessary-even-with-a-free-metric-on-two-original-physical-poses.md)。原0与37.5两姿导数改≤.00036则任意共靶误>7.1235 ppm，无对称限制。1 ppm必改>.0007777。签距拼接允许非可积中心，需移>.0004605。 续新中心。

[含焦门的逐姿静态应力全对偶](results/R940-a-static-stress-test-for-the-whole-motion-with-the-focal-constraint-in-the-dual.md)。位置、导数、双焦门和居中线性应变的凸测试严格对偶。逐时<.2852 ppm即得整时.948 ppm，另有不控二阶的必要压力。 续真压力与新中心。

[独立静态改形经签距平均可拼全时](results/R940-independent-static-corrections-give-a-whole-motion-by-averaging-signed-distances-in-material-labels.md)。原142每时刻独立.35 ppm、同标位置差<.0001、导数差<.00036及焦门，即拼全时.948 ppm、管>.29866518，免控材参二阶。 待静态输入与冻结精化。

[全时压力与实改试算](notes/R940-local-physical-pulses-and-the-reusable-affine-cell-ceilings.md)。联合自由靶试算 84.246 ppm。另一路下压时焦积 >1，继续加真实曲率约束。

[整角坐标、混模共振、宽壁、斜周期与旧环入口](notes/2026-12-14-earlier-global-polar-data-turning-caps-and-torus-estimates.md)。宽壁还剩自由盘，旋转腰尚缺合帽，旧环的内禀周期障碍仍在。

## 共同完成门

任一路都必须在同一对象上取得完整共同g、全时厚度、同一时刻的材料幅与像改变。随后固定g/参数/材料钟/时段，做独立空间和时间精化并控制全部未采点，连续两号法球余量与覆盖误全部付清。最后实际网格与复现文件按README验收。预算、环境故障或某分支失败都不是停点，保留可续算状态并改输入继续。

完整历史从[本轮之前的HANDOFF](notes/2026-12-07-handoff-before-the-complete-capsule-and-two-mode-gauss-branches.md)、results.md及其归档索引续读；已登记结论不重做。最新实际run、未入库工件哈希及复现参数在对应结论；HANDOFF只保留数学现状与最近规则已读提交。








- [既往开口记录，512 层长肩、真实转场、双格与五姿](notes/2026-12-12-earlier-open-questions-on-long-shoulders-films-and-the-first-five-poses.md)

[任幅正曲非平腰转移](results/R940-a-finite-amplitude-alternating-positive-waist-in-the-static-to-moving-transfer.md)：全正领真实返回已闭；四行零核可换成中央截断曲面一条非零光程变分，自动有限加框后给固定g真换像。大幅静态、算术及该变分尚缺见证。