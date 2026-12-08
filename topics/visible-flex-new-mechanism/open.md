# OPEN：完整固定度量闭族仍未完成

## 最终要交付的同一对象

连通闭材料面M、固定g、空间C²连续的C²嵌入族F_t。全M×[0,1]相对Gram谱误≤1e−6，并在g、全部参数与时段固定后继续精化至solver／机器容差；全t reach≥.1D(F0)，同一t有δmat≥.3D(F0)且δE>0；完整可复现脚本及若干<5MB真网格。初g、初形、补帽、genus自由；只用初D0量规，不另锁全部Dt。有限失败不是全类否证；纯重标的恒像δE=0。

## A root：完整物形、全局表示与真实径向共同度量

最终需完整F*e=λ(q_y)q*g_round，固定同一λ/全部参数后付连续q微分同胚、裸管、装片全时双宏及冻结精化。初物形/初g自由。

### 当前真实父及续程

1. [30 joint父](notes/2026-12-08-four-actual-finite-focal-steps-retain-the-complete-thirty-step-sphere.md)：47951337682真4步，Gram峰.2738099162530654、log.242288741230603，全原有限几何/1081856面/硬g过；父art16124585681，保13929metric/8949geom。首次读回47963523611在0锥因浮点clamp不一致拒绝；[精确端点序列化修复](notes/2026-12-08-the-thirty-step-radial-snapshot-restores-identical-clamped-endpoints.md)后47964540436/J147135033371真正继续，原门不降。
2. [26 joint＋5 global physical父](notes/2026-12-08-four-true-global-pressure-steps-reach-a-coarse-uniformizer-resolution-barrier.md)：47959047488又真4步，三J末.5903267217/.5664952929/.5783518439。所有原物理、硬g、网和全场有限焦过，父art16125058833，保13268/9717站。该分支与30 joint分开。
3. 此全局支被最粗135426 P1球图拦住：所有较大试步三价均降/全真几何过，270594/540930两图全正，仅最粗1–2反面。后继从实际接受末态恢复两细J/G/材映射而不重PDE，原拒步不追认。首47967580191在pilot InsufficientProgress零步返回；新触619962f4仅强化方向正则，源40e1b897/8c92f6d8保持全部原solver/锥/物理/硬片门和两细新图定向/度数，粗失定向只是数值诊断。两细图正也未支付真统一化误差与共同g。
4. [真硬形偏移](results/R940-a-computed-finite-hard-shape-offset-preserves-convexity-of-the-actual-affine-focal-correction.md)独立47963538205/J147131664377运行；每个b必须真实重算H，不能缩放旧硬偏移冒新硬g，尚无新接受结论。

### 新完整C²圆盘空间

[真实方程／实现](notes/2026-12-08-direct-radial-metric-construction-on-the-two-true-C2-material-disks.md)：原n64真双盘具有极点rank2及精确开柱领，但κ1.19525、反球缺.006660使初管未过。每点48局部真控制列；whole212482站真实几何，不重原4拟合。
几何phase-I47965749076；同时直接物形＋36个极点正则径规系数47966983405，log G−ℓ(|p|²)I为实际共同g误差，领上g严格原值。后者用实际度量/几何最大混合缺陷验收，初物不可行已明确标记；不是已冻结的最终g。
[非负焦epigraph命题](results/R940-a-nonnegative-finite-focal-phase-one-epigraph-controls-the-actual-curvature-of-an-infeasible-parent.md)只给局部真实曲率上界，有限点与e>0均不冒连续reach。B另供严格几何可行新完整初物。

### 剩余实际命题

- 整体共同g到ppm并冻结；现在30 joint的.27381和全局面积正价均远未达标。静球输入/自由空间可换，不能用有限维停滞推一般no-go。
- 同一选定物形的C²、q全局可逆、连续裸管。已证两闭腰参矩形及连续肩只付局部硬g。
- [全时面板定理](results/R940-the-unchanged-circular-seat-carries-the-moving-panel-through-radius-0965-on-a-convex-periodic-waist.md)允许D≤9.62、半径.965、邻4相双宏，前提是实际完整凸腰、双原座及真裸管。
- 冻结g/全部参数/时段后全域空间时间精化至solver/机器，给若干<5MB真网格。单个厚初体、C¹,¹极限及P1有限能量均不替代完整C²族。


## B global：能产生完整运动的静态条件

静态圆作用须沿原完整平柱延拓周期弧长钟。凸腰、双弱座及同一连续裸管保证已证尺寸的面片真拼接，管至少为 $\min(r_{裸},.965)$。两种幅度可在靠近4的同一时间实现。径规联解已到30步，Gram峰 $.2738099163$，全局压力分支自26父另走5步，较细与满网末值.56649529/.57835184，粗图出现翻面，仍须连续误差证。 [全时面片](results/R940-the-unchanged-circular-seat-carries-the-moving-panel-through-radius-0965-on-a-convex-periodic-waist.md) · [两面积规的真同材增量](notes/2026-12-08-two-whole-material-area-rules-detect-the-first-global-pressure-step-in-a-shared-smooth-plane-registration.md)

以真实开平领焊两个Cartesian盘，等温圆作用等价于盘内两个共形方程和一个消去圆平均的面积标量；整物形可变。64格真实初物的焦峰1.19525须修正。另一全显式初物的脊顶能在原硬座上抬高2，完整连续D<8.873、reach≥.89、真负曲率开环和满秩极均保持。两独立全Green价从43.8321/43.7110降至11.8860/11.2288。当前固定负条阻止精确作用，须开放肩的实际三维物形及非平面纬圈，令全域缺陷收敛。半球单Green应力提供有余完整自由层的下降条件，仍须防降量消失或几何约束变活。[全局固定盘空间](results/R940-two-flat-collared-cartesian-disks-give-a-dense-smooth-construction-space-and-an-exact-fixed-coordinate-test-for-the-static-carrier.md) · [严格厚初物](results/R940-the-unchanged-moving-panel-waist-has-an-explicit-complete-mixed-curvature-cartesian-disk-carrier-of-reach-089-and-diameter-below-8856.md) · [全域缺口](GAPS.md)

## C exact：完整三维展开环面的真实共同度量

[全时严格厚的轴展开](results/R940-unwinding-a-spherical-space-curve-gives-a-complete-thick-torus-motion-with-large-image-and-material-displacement-and-exactly-constant-area-and-volume.md) **c8e6779f/e0bc1f53**。初D₀=66/7、全时reach=1、面积和体积恒，末δmat≥24/7、δE≥12/7，双标全时内距有余；原注册Gram误>.47且圆末负K积分不符。[重新分布整根曲率](notes/2026-12-08-two-complete-torus-spine-families-have-the-same-material-curvature-profile-and-leave-a-measurable-torsion-shear.md)保存逐材κ和全部K值，Frenet剪切仍大。

[完整平行法标](notes/2026-12-08-the-parallel-normal-material-frame-on-a-curvature-matched-spine-gives-a-complete-twenty-state-unwinding-torus-input.md)消Gsu并保20态，真短端材幅3.02035、像幅1.66994，固定注册的最优共同SPD误.75459。全弧许用半径.95、D₀上限9.50；远足仅采样。[首轮放开初形与全部XYZ](notes/2026-12-08-the-first-five-free-initial-whole-torus-steps-expose-fine-time-and-focal-violations-of-the-coarse-correction.md)有5个粗步，细真场焦1.74345、反球缺.002796、mean-g峰4.05934。当前真全时对谱及环境场、两材坐标核 **ddeb0b72/c18a6b6d**，所有物理门用真实组合后的场重验。尚需同时解决全时固定g与严格全管、固定输入细化。

[旧折的八球路径反证](results/R940-eight-open-balls-in-the-actual-terminal-passage-force-a-short-path-on-every-thick-completion-of-a-large-torus-fold.md)、[此前小波真实幅](notes/2026-12-08-seven-physical-middle-fields-on-the-actual-compact-band-and-its-fixed-signed-endpoint-metric.md)、[旧厚母同度量Cantor多像](results/R940-an-explicit-thick-closed-torus-supports-infinitely-many-exact-compact-first-bendings-and-a-continuum-of-isometric-images-with-distinct-volumes.md)。

## D cap　保两块真硬盘的全自由软环

[原正宽鞍片、平座、圆角与球帽](results/R940-the-shorter-wide-saddle-and-its-narrow-material-throat-pass-every-ordered-cross-ball-test-against-the-entire-fixed-receiver.md)的硬区保持共同度量。原最大可见星体初径恰为4.82，初两组真内距下界4.055/3.666。[真实整条角接缝](<results/R940-a-whole-contact-curve-meets-the-true-moving-saddle-corner-and-the-rounded-receiver-with-every-radial-segment-admissible.md>)提供了自由内足。对该最大星体的完整双偏置，[四真足严格反例](<results/R940-four-physical-sites-force-the-full-diameter-preserving-saddle-closing-below-radius-476.md>)给出边界reach<.476，低于所需.482。此实体退出。原初两隔板的强制内距与原软体的厚度证分属原构造。

新输入保初末主标P和Q。鞍面椭圆材料域取 $s=-.375+.975r\cos\theta$、$v=.045r\sin\theta$，另一盘取以原Q为极的独立静球盘。两盘之间释放全部原平座、圆角、球弧及第二隔板。对整补环直接求各时刻三维位置并共同确定初度量，同时要求真实初面P至Q长度足够、各时结合两硬盘有双侧法管、相界二阶迹一致。此前鞍带的[内禀曲率坐标](results/R940-two-independent-intrinsic-curvature-invariants-fix-the-continuous-identity-registration-of-the-moving-saddle.md)可在其保留下的非退化开片固定连续等距配准。新整闭形和固定g尚待求。

## 共同完成门

任一路都必须在同一对象上取得完整共同g、全时厚度、同一时刻的材料幅与像改变。随后固定g/参数/材料钟/时段，做独立空间和时间精化并控制全部未采点，连续两号法球余量与覆盖误全部付清。最后实际网格与复现文件按README验收。预算、环境故障或某分支失败都不是停点，保留回执并改输入继续。

完整历史从[本轮之前的HANDOFF](notes/2026-12-07-handoff-before-the-complete-capsule-and-two-mode-gauss-branches.md)、results.md及其归档索引续读；已登记结论不重做。最新实际run、工件、规则已读SHA和原生真pull记录在HANDOFF。
