# OPEN：完整固定度量闭族仍未完成

## 最终要交付的同一对象

连通闭材料面M、固定g、空间C²连续的C²嵌入族F_t。全M×[0,1]相对Gram谱误≤1e−6，并在g、全部参数与时段固定后继续精化至solver／机器容差；全t reach≥.1D(F0)，同一t有δmat≥.3D(F0)且δE>0；完整可复现脚本及若干<5MB真网格。初g、初形、补帽、genus自由；只用初D0量规，不另锁全部Dt。有限失败不是全类否证；纯重标的恒像δE=0。

## A root：完整非凸静态载体是否能具有内禀S¹

[精确联合核](results/R940-the-complete-static-carrier-metric-has-an-exact-joint-physical-coordinate-and-radial-density-differential.md)令实际F、二维球图q及径密度λ共同自由，求F*e=λ(q_y)q*g_round，只锁硬平柱。最终选择λ后在标准球上固定g*=λg_round，真实嵌入F∘q⁻¹须另核全局可逆。

已有[完整非凸初体](results/R940-an-entire-nonconvex-racetrack-sphere-has-equal-long-mirror-meridians-and-a-continuous-normal-radius-above-one-tenth-of-its-diameter.md)及全尺寸径2.08/深.055可见凹片的连续管引理；这些保证真实几何余量和材料钟宏幅，并不保证完整度量有S¹。旧正确290050点初体的连续证不得搬给变形后的物形。

原三物理步、帽角图及[后来十七个真实log联合步](notes/2026-12-07-seventeen-unsaturated-log-metric-updates-preserve-finite-geometry-but-do-not-produce-a-common-metric.md)全部完成。最后全290k对数目标9.031→7.392，最大真实相对g误却19587→27676；全点有限几何仍过。实际17步都未进入ADMM，小物形步主要伴随整体径信赖缩放，不能误说约束锁死。checkpoint art16070901010保存累计20个物理步；若延续须从该实系数恢复，不能重解旧步。

[纬角图的平柱剪切下界](results/R940-a-latitudinal-angular-twist-on-a-true-flat-cylinder-has-an-unavoidable-metric-error.md)定位了旧快速扭角在物理直带内的额外失真，仅排这种受限图。新498434点非恒强弧体的[六延迟图](notes/2026-12-07-six-delayed-charts-on-the-new-complete-nonconstant-carrier-still-have-large-metric-error.md)已完成：最佳宽2.6全log目标3.840904、g9385.14943，全部面正和直带六迹保持；仍非共同g。

[一般二维球图59步](notes/2026-12-07-fifty-nine-general-coordinate-updates-on-the-complete-new-carrier-improve-the-expansive-error-but-not-the-compressive-extreme.md)47846138434已完成：物形完全固定，最大真实相对g误9385→124.80365，但minEig仍1.57478e−5、maxabslog11.05881；全局有限图正性保持。工件16070184255含全部当前真实W／Y／q六迹，后续不重59步。

**正在执行47849839854/J146735291454**：恢复该图作为真实基底，放开全F／Q／λ。每点[两个完整log矩阵锥](results/R940-two-complete-log-matrix-cones-control-both-metric-extremes-with-the-full-varying-target-differential.md)同时控制上下特征值，完整微分包含目标H的逆根两项及log重根。实际全498k最大|log|必须下降、最大相对误不增、整个球图过，再做完整昂贵法球检查。所有原未缩放锥和线性几何另审计；构造期λ未冻结，有限接受不能代全连续证明。

## B global：同一厚闭球上的两个硬肩、两顶梭面帽与自由环

固定 $W=.105$ 的上下非恒曲率肩、$R=11$ 的两张梭面正帽及所有软过渡已组成同一闭球。统一帽高 $t\in(.08,.09)$ 严格使两条完整镜经线等长。全物有 $540{,}930$ 站、$1{,}081{,}856$ 面及正则极点六迹。有向证给裸 reach $\ge.944$、$D_0<9.418$。直径 $2.08$、深 $.055$ 的凹片随真的长圆弧座走 $4.00$，整族 reach $\ge.943$，两材标幅 $>2.88757$。两肩与两极帽各有精确的旋转内蕴度量。剩余任务是让两个完整自由环也具有同一个材料圆作用。 [完整闭体、管与物形工件](results/R940-the-fixed-equal-meridian-sphere-with-two-entire-saddle-shoulders-and-two-spindle-caps-has-a-continuous-tube-through-the-whole-moving-panel-family.md)

现已用实际物形的调和电势选自由纬线，使两条真硬边的材料角均固定。整球调和焊合的最细网全正，细网两边角差 $<6.7\cdot10^{-16}$；用 64 个纬度区间分别拟合标量密度，软区最大绝对对数误差仍为 $.689648$。零模与二模的物理通量相关在三网分别为 $-.07571,-.07260,-.07136$。对任意内区换标，若实际度量达到 $1$ ppm，连续相关绝对值必须 $\le10^{-6}$。 [两边界通量门、实际形导与整球注册](results/R940-the-two-hard-boundary-circles-of-a-complete-soft-annulus-impose-a-one-ppm-harmonic-flux-test-under-arbitrary-interior-registration.md)

已将真实世界空间的紧支二次分片统一接到两张硬图。新核从同一物形计算整张 $C^2$ 球面映射的一、二导，极点沿用正则材料坐标；纬向对数密度的样条在两个接口固定到二阶。运行只复用已存的调和节点，独立检查真实导数的定向、全部三角形与整软区 Gram。目前尚待该次完整输出，求解中的自由度仍是软区物形及一个共同材料度量。 [复现源码](scripts/r940_reconstruct_the_two_boundary_harmonic_registration_by_a_smooth_world_partition_with_both_prescribed_hard_metrics_and_regular_poles.py)

## C exact：双肘球的全像障碍、非凸脊环面的完整初态与公共度量延拓

[双肘球](results/R940-a-closed-two-elbow-opening-sphere-has-uniform-reach-and-simultaneous-large-image-and-material-motion-with-an-explicit-common-tensor-below-twenty-two-percent.md)的后继[内向双肘](results/R940-an-initially-open-inward-facing-two-elbow-sphere-has-global-reach-two-terminal-motion-witnesses-and-a-single-tensor-with-uniform-error-below-one-tenth.md)有全时 reach>.993639、初径<9.902329，同一末态的材料幅>3.004266、像幅>.266742；一个显式张量在全域全时的误差<.099234。对这两个**固定端像**，[内蕴小球面积与双肘距离证书](results/R940-intrinsic-small-ball-area-and-two-elbow-separation-rule-out-every-two-ppm-registration-of-the-two-fixed-inward-forearm-images.md)已严格排除任意材料重标达到2 ppm。真环境双射改变两个物像后，独立17时峰降至.097814；该新输入的连续 reach 仍欠。

[三个非圆真袖](results/R940-three-noncircular-support-collars-preserve-two-total-curvature-and-area-constraints-while-changing-the-material-length-of-the-central-passage.md)在17时保持总面积与总负曲率至求积精度，但转移幅度的共同度量峰.520248，单袖转动为.255728。[凸圈平行平面重建定理](results/R940-a-common-metric-reconstructs-the-heights-and-registered-pose-of-every-strictly-convex-material-hoop-in-parallel-planes.md)还允许轴高自由，固定度量和首个注册圆即定整带。[倾斜圈实物](results/R940-exact-material-latitude-lengths-on-moving-tilted-ovals-leave-longitudinal-strain-and-a-real-two-ball-intrusion-on-the-whole-elbow-sphere.md)已将每条纬线弧长误降至1.78e−15；完整误差.444294、主曲率达到1.515294，停止同一组控制。

当前[非凸脊闭环面与九相真空间曲圈](results/R940-a-complete-thick-torus-on-a-nonconvex-spine-has-exact-meridian-distances-and-a-periodic-binormal-continuation-of-nine-moving-marked-ovals.md)首次直接构成整闭初态。初径<9.903370，reach≥.994；同一经线上任两点的**整个环面内距**恰等于较短经线弧长。若指定末经线能接成整面，两标给材料幅>3.02887489，余>.05786414。整全角弧长和公共速度给定的binormal方程自动保留这两项真实Gram及正交性。47872734681/J146816252890，art16083118682，初物与9相位置/空间两喷流已存；8个正相在首宽.03的独立位置角导共同度量峰≤7.23e−7。更宽的单向推进在.033375–.05625触数值守门，二阶径向迹跨网误仍到.03987。当前改作**全经度与脊向周期的二维边值问题**。剩余是同一族的周期回收、完整固定g的空间时间精化、全时reach以及同末真实像变。初物证与单个经线窗不支付这些门。

## D cap：完整Gauss生成函数的非线性闭合与大幅形状

[完整生成函数方程和实际分支](results/R940-a-branchwise-generating-function-for-the-sphere-of-normals-reduces-an-entire-rotational-metric-to-one-scalar-closure-equation.md)以h_s=p′b及u=v+b准确实现Gauss面积和联络，只余一个法向闭合标量；h不除p′，混K的不同物质纬度可有独立分支。积分后的实际XYZ及两极/镜中纬二迹才用于g和几何检查，不能把未闭的形式frame当嵌入。

m3连续七个新状态已得实际g约1e−8，但材料幅很小且下一点先触κD>10。m2真各向异性极、精确极gauge的两整支也在g<1ppm时先到焦门：H.60支为经向曲率，H.72/B.25支为弱侧平面曲率。B.25已满足Xss=Xsu=0可插真正宽柱；再换退K条件不能解决已定位的弱侧压薄。旧两支停止重复。

当前唯一触8b5de409829d61874ab791c0406a761ee4d09287，真正m2/m4双临界初g的两种全非线性整帽求解：两角控制两个线性出口条件，再实际匹配两个有限幅度、极各向异性、整面六迹。有限生成谐波可生成无限Cartesian角谱，不触已证有限Cartesian谱刚性；线性双根不代非线性存在。双模后续short在固定角和幅度时g降至5.37e−7，静态再定角后1.33e−8；到双幅主项.047时细化至6.08e−7而κD10.5008，材料幅仅.0202D，当前固定比.17分支停止。原工件保留，不再磨同支。另一个解析正K全盘给真正连续时间的各向异性等距盘族；旧两盘间距被双端追逐排除后，选固定H1/16、圆盘q27/500、λ=16^(2t−1)、下盘镜高−1.908−.30t，r.484/目标初D4.83。八标1.47146仅是新局部宏窗，全盘全t两号球和全部标签追逐正在执行；整个补环仍是必须构造的真实物，不把双盘窗口当闭族。

从整面各纬度取上下镜八材料标，可用全O3协方差得到真实幅度下界；腰部两点幅度不是唯一可用见证。选定静态g后才用同一S¹相位，且还需真实全尺寸可见座/装件；恒像相位仍δE=0。

## 共同完成门

任一路都必须在同一对象上取得完整共同g、全时厚度、同一时刻的材料幅与像改变。随后固定g/参数/材料钟/时段，做独立空间和时间精化并控制全部未采点，连续两号法球余量与覆盖误全部付清。最后实际网格与复现文件按README验收。预算、环境故障或某分支失败都不是停点，保留回执并改输入继续。

完整历史从[本轮之前的HANDOFF](notes/2026-12-07-handoff-before-the-complete-capsule-and-two-mode-gauss-branches.md)、results.md及其归档索引续读；已登记结论不重做。最新实际run、工件、规则已读SHA和原生真pull记录在HANDOFF。
