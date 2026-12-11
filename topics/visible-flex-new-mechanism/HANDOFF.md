# HANDOFF：大振幅新机制

**进行中：完整固定g闭族仍欠。** 已被周期能量排除的固定环面不续同类重标，需改变物理像族或绕开该下界的适用假设。

最近已读公开根与本题 README 的提交：154d02eb5c057b117e1d3cb8001f5a85e358fc03。

验收：同一连通闭M，全t C²嵌入且空间C²连续；一个固定g全M×t相对Gram误≤1e−6，冻结全部参数/g/时段后精化至solver/机器；全t reach≥.1D0，同t δmat≥.3D0且δE>0；真mesh各<5MB且可复现。初g/形/genus自由，只初D0量规。有限失败≠全类no-go；恒像δE0；C⁰谱近不推K近；C¹,¹精确极限≠C²解。

## A root　闭球面的实际共同度量

[既有同物整球](results/R940-a-closed-moving-sphere-with-the-required-reach-and-both-displacements-at-all-times-before-metric-matching.md) 已证初径<2.958991、.296整管、双签材幅与异像；[共同g仅6%](results/R940-a-six-percent-uniform-common-metric-bound-and-a-strict-strain-witness-on-the-actual-closed-horizontal-sphere.md)。[旧极张量](results/R940-the-complete-fixed-polar-tensor-has-a-rigorous-three-ppm-metric-error-floor.md) 有3ppm误差底，已改共同极K并修正物理混合项因子2。[新极点实返](notes/R940-the-first-physical-pole-family-and-the-corrected-mixed-coefficient.md) 全族行列式代数为−.2，实核2.78e−16；末谱.04168、焦1.0943与初包球1.498仍越，保留工件16499442952继续扩张量。

[真实curl帽及完整重配谱](notes/R940-the-first-accepted-curl-cap-and-its-complete-material-registration.md) 的首物材料图实采Jac为正，全谱仍4.906。稳定续解已真实返回两阶段，curl降.328却范数升.095，后段焦率1.053、初包球1.494越界，未续相同curl目标。完整三Gram主求解48739809508在运行。[隐式全导与稳定法矩阵](results/R940-corrected-implicit-physical-derivatives-and-normal-matrices-on-the-actual-registered-cap.md) 先合真实修正导再平方，负谱−.00068回至−3.23e−15内，独立三相材料谱仍.474。时间样条可严格包含原场。[稳定极点式](results/R940-stable-evaluation-and-complete-common-area-derivatives-near-the-actual-cap-pole.md) 已核真实Jac至1e−9，每个接受步原子保存；后继已备严格包含的时间样条扩展，保存原始物理场后再解。

[腰角二喷与自由材料角](results/R940-the-exact-waist-angle-second-derivative-and-a-free-regular-material-angle-on-the-actual-cap.md) 实腰必有Θuu=−K₀D²ρa/C，原直接钟遗漏。以自由角及势的三个一阶分量直接求相对双谱，保极点与双整体。 [联合实解](computations/20261211-free-regular-waist-angle-and-implicit-physical-cap.json) 从真实末形16498534617恢复。

[实短轴外行及负倾角](results/R940-two-actual-mirror-meridians-force-outward-travel-and-a-negative-tilt-on-the-short-axis.md) 1ppm迫短轴长>2.0481597、累计外行>.11598。旧实两轴长差.0373，17个新实支撑已同长且同面积总H，独网四量残差<2.23e−13；仍须同物全谱全管。 [四根全导实算](computations/20261211-actual-registered-gram-on-the-four-integral-physical-branch.json)。

[全周实镜与同材轴互换](results/R940-swept-material-reflections-and-the-endpoint-meridian-swap-test-every-common-comparison-tensor.md) 扫镜迫近径g；旧端同材轴交换严迫任意g误>.01633631905。17个新实物34条整轴距初长均<6.064e−12，双轴外仍须全谱。

[新实闭球两轴全Gram](results/R940-a-global-regular-registration-with-full-gram-control-on-the-actual-mirrors-and-waist.md) 首四根修正体全时闭嵌入与异像，固定g使整腰极点零误、双轴全谱<2.036e−7；其焦量实测2.654超限，改物继续。

[全部当前证明、输出与计算入口](open.md)。新物须独自证全时管、双幅和同一固定g，再冻结全部输入精化。旧几何证不迁移给新数组。

## B global　卷盘与完整外壳

[双矩滚球及真实补面](results/R940-the-actual-two-moment-rolling-sphere-has-a-complete-time-tube-and-a-strict-unmarked-endpoint-diameter-gap.md)：原球严格整管、双宏与像差，同材两标绕路排误≤.01989348。保持原两标时新初像须改>.0084，两端同材均容移动仍至少一端>.0068。[Bonnet负盘](results/R940-a-noncongruent-equal-metric-associate-disk-fits-the-thick-two-moment-rolling-sphere-while-preserving-both-signed-Gauss-masses.md)可与两总矩及正负Gauss质量同付，小片不能消全壳捷径。

新.985开口卷盘已在190时胞严证D₀≤9.64、reach>.965001495、δE>.14215、两签>3.11370855/2.99303868。45对×20截面未见跨相捷径。凸母端径真不同；须实改非凸补面取得完整共同g。三相58射线全收、十标两导误<1.2e−11，Hermite角钟出现折返，正向球面流在三相实保十标二架。三张新物在同一材点K=−.023，九个径向物步后标记谱15.07629，另有[无标闭谱](results/R940-the-actual-two-moment-rolling-sphere-has-a-complete-time-tube-and-a-strict-unmarked-endpoint-diameter-gap.md#closed-surface-eigenvalues-of-the-finite-physical-deformations)物步与[两宽射线后的大幅实形调整](results/R940-the-actual-two-moment-rolling-sphere-has-a-complete-time-tube-and-a-strict-unmarked-endpoint-diameter-gap.md#finite-physical-changes-with-two-width-directions-protected)使半相/末相独网六谱峰降至.000661/.04346；较大径改后的[非凸端点](results/R940-the-actual-two-moment-rolling-sphere-has-a-complete-time-tube-and-a-strict-unmarked-endpoint-diameter-gap.md#two-actual-solid-rays-certify-the-complete-terminal-width-after-the-spectral-steps)另严过D₀<9.698603、δE>.1313864、两号>3.14266/3.02231。用[四标分歧覆周期](results/R940-four-marked-values-on-a-closed-sphere-produce-an-unregistered-torus-period-bound-for-every-common-metric.md)严排字面三角整球保标误差≤379/2379。新密网真焦峰1.443/1.454/1.156，实修续步后r=.988三相1270–1272个真足全过，峰.996139/.996001/.996048，整域另证。自由钟与径物联修末14步，独网log谱1.39163、两号3.759/4.519；新12材标在真光滑端已严过3.75586/4.50548、D₀<9.82389、δE>.0687427。现有[完整Gram旋度原函数](results/R940-an-integrated-angular-curl-and-the-potential-norm-control-the-complete-registered-metric-without-differentiating-the-norm-error.md)直接用于正则盘：腰通量误差与有符号curl径积分给重配谱倒数和全图条件。[较早各路线](https://github.com/Rogerhu12/math-research-public/blob/2dfe6808fb5ac3add00764ce05928551585ddc68/topics/visible-flex-new-mechanism/HANDOFF.md)。

## C exact jet extension

第五球初帽八次有界改形后，$D_0<2.065$，整腰曲率半径 $>.206423$；同相末材宏超 $.3D_0$ 至少 $.00252292$，去标见证 $>.30944491$。旧114初形和旧终腰由离轴双标排到 $\epsilon>.01520826$。[整腰与标记路](results/R940-the-signed-changing-waist-of-the-fifth-sphere-has-a-free-registration-path-and-rolling-width-test.md)。

当前整帽竖向半步的独立三Gram谱、焦比、法球超额为 $.62749023,1.19108034,.04193008$。随后两次 $1/16$ 水平纤维实步，工作格三值 $.62759063,1.17342494,.03362596$，真实系数工件 16483526245。其独立八段与合并整表 16489307504 已完成。原 48711676934 正改同一完整径场；[后继从保存的末系数接续](../../.github/workflows/exact-fifth-sphere-radial-continuation-from-the-completed-fiber-world.yml)。新自由轴与初片刚姿同时价腰、两帽和跨帽足，缺全时共靶1ppm及整管。[实际全帽与姿态公式](results/R940-a-thin-rolling-spherical-shell-bounds-all-unknown-ray-radii-in-the-joint-fifth-sphere-metric.md)。

[闭合双模球](results/R940-a-complete-thick-reference-with-two-flat-ports-can-preserve-the-tight-two-mode-core-and-have-positive-meridian-excess.md)：旧径规1ppm下材幅比<.179；新径长过剩.16738，两端2/3模已射击。31次有限物步末谱1.195、焦11.33，尚缺合格全幅。

## D cap　Bour闭环的全局共同度量

[同材图三种末形及其后继](<results/R940-a-saved-world-and-material-direction-lowers-both-extreme-registered-strains-on-the-ninth-torus.md>)的原三物全332段嵌入、reach≥D₀/10，D₀≤2.588826416。小末步双签>.30729142/.57564304D₀、像差>.18809108；698时同靶峰 .32217194，另172时见 .32238436。四截面任同伦重标误差>.04827687；两端即使任换整数标记仍>.04827679。三正材层将1244时下侧降到 .31626498，上侧未降。

同初的早晚两窗真物将初对315/327/332三能比上界同时降至1.095301/1.099748/1.097874；1025时全谱峰 .32202584；双签>.30694747/.57531310D₀，全332段管已证，像差>.18722234。全结点1/32真物在698时使同靶峰 .32217194→.32192911；新初径≤2.588685458、双签>.30750805/.57579168D₀、像差>.18847785。其五截面严迫任同伦共g误差>.05091732706；332时段全嵌入与reach≥D₀/10已证。继续两实物联合XYZ与正双时钟，异物管证分别计算。

八弧物在8411材点全时峰 .32088049，双签>.30645631/.57552736D₀、像差>.18752494；两种局部世界荷与可变尺度没有降低峰，全管未闭。[旧凸包物](results/R940-real-chords-of-each-torus-section-give-several-hull-preserving-world-directions-and-a-genuinely-variable-induced-initial-metric.md)对自身初g上峰 .89450740。缩短物1→332另证全管、两签>.30169068/.56997977D₀；面积/H分别迫误>.01750717/.03578187。完整固定g和冻结后精化仍欠。
