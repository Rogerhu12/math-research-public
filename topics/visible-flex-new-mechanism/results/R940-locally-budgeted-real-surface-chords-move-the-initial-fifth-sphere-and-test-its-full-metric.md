# 局部非负短弦同时改变第五球初面与各时物像

第五球上一件实体在 .2 初面的硬柱内外同时改变了帽的位置。独立重价后，选择四分之一步继续；硬柱全材料带固定。令 \(X_t\) 为该真实父物，\(a_{tj}\) 为其本时真实材料像点（也可取对侧真像点）。固定在初始材料上的非负函数 \(\chi_j\) 决定
\[
 Y_t=X_t+\sum_j u_j(t)\chi_j(a_{tj}-X_t).
\]
系数在八个时间结点间作线性插值，初结点同各时一起求并定为 \(g_*=Y_0^*e\)。每个选取的真实世界在全部时间只使用这一张初张量。若 \(\sum_j u_j(t)\chi_j\le1\) 且 \(u_j(t)\ge0\)，则 \(Y_t\) 逐点在本时 \(X_t\) 的凸包内，故初直径不增。支撑和硬柱正距保证两端的硬标不动。[原件与各时真实弦](R940-a-thin-rolling-spherical-shell-bounds-all-unknown-ray-radii-in-the-joint-fifth-sphere-metric.md#保护整个硬侧壁而同时释放它内外的空间场)

| 独立增益 | 新初张量相对变化 | 三 Gram | 焦比 | 普通法弦比 | 硬柱法弦比 |
|---|---:|---:|---:|---:|---:|
| 0 | 0（舍入至 \(7\times10^{-16}\)） | .5723603091 | 1.0844487882 | 1.0677902472 | 1.0155610823 |
| .125 | .0024037197 | .5719636348 | 1.0806025351 | 1.0667438493 | 1.0155218242 |
| .25 | .0048104906 | .5715954596 | 1.0794745612 | 1.0656987027 | 1.0154825158 |
| .5 | .0096331868 | 1.0383926142 | 1.1245057533 | 1.0636121581 | 1.0154037482 |
| .75 | .0144680909 | 1.6106719661 | 1.1652328739 | 1.0763442881 | 1.0153247800 |
| 1 | .0193152049 | 2.2566421153 | 1.3027101575 | 1.0960449199 | 1.0204472346 |

选定 .25 的全角硬柱亏量也由 .0025835598 降到 .0025285518。四项独立检验都改善，表中法管比仍有超过1的实测足。该步只给建设中的实际有限场，不给共同度量的精化证。实数数组所在工件 16601322265，ZIP SHA-256 `b4410afc2c053ffecebc3e828b36902bb2bb04bd58b7ab96a8af753c2a866544`。

## 有限两侧谱的空间预算

对 \(\chi=(1-|z|^2)_+^4\) 和固定单位轴 \(e\)，两种非负权 \(\psi_\pm=\chi(1\pm z\cdot e)/2\) 共同恢复原权。中心处的一阶导数相反，可在同一空间支撑上改变真实切平面。把各支撑立方体分八块；在每块用点至盒子的精确有理距离下界计算每个权的向上 dyadic 上界 \(b_{ij}\)。各时间结点同取 \(\sum_j b_{ij}u_j\le B\)，即可在全材料、全时控制实际权和。在这些物上 \(B=.24\)。

记 \(T=dX_t,\ D_j=d[\psi_j(a_{tj}-X_t)],\ \Delta=\sum_j u_jD_j\)。对任材料方向 \(v\)，柯西不等式给出
\[
 |\Delta v|^2\le B\sum_j u_j\,|D_jv|^2/\psi_j .
\]
权为零处其一喷也为零，相应项延取零。于是 \((T+\Delta)^*(T+\Delta)\) 在仿射下界 \(L=T^*T+2\operatorname{sym}(T^*\Delta)\) 与仿射上界 \(U=L+B\sum_j u_jD_j^*D_j/\psi_j\) 之间。对同一人为选择的有限 \(\epsilon\)，\(U_t\preceq(1+\epsilon)L_0,\ (1-\epsilon)U_0\preceq L_t\) 连同所有空间预算都是物理系数的凸充分条件。在新实物上交换最坏方向和足，并另测直接相对初 \(Y_0^*e\) 的完整谱；抽取有限足仍只构成有限验证。[正权盒和双向一喷](../scripts/r940_fit_independent_true_contact_regions_of_the_fifth_sphere_with_spatially_certified_convex_chord_budgets.py) · [上下两张完整矩阵的交换与真实位置](../scripts/r940_rebuild_each_fifth_sphere_inside_its_own_hull_while_solving_for_one_actual_initial_metric_across_all_times.py)。

## 同时改变两张实际第一形时，每号的全方向支撑恰是一张实矩阵

给定任意两张正在建设的真实切架，将作为方向下界的一侧按它自己的**旧**第一形白化。记其旧架为 \(U\in\mathbb R^{2\times3},\ UU^\top=I\)，新架为 \(A\)。另一侧的新架按同一个白化并除以允许长度比后记为 \(B\)。设 \(C=\operatorname{sym}(AU^\top)\)。每个单位材向 \(v\) 都有 \(v^\top Cv=(A^\top v)\cdot(U^\top v)\le |A^\top v|\)。因此全部方向满足 \(|B^\top v|\le v^\top Cv\) 就足以取得真两侧中的这一号。与旧架重合时，每个方向的支撑都取等且保其一阶导。对另一号，交换两侧、按新的受撑旧架重新白化。原材料和拟合世界的变量在两个窗中完全相同。对应固定 \(\epsilon\) 的两次长度比分别为 \(\sqrt{1+\epsilon}\) 和 \(1/\sqrt{1-\epsilon}\)。

上述全部单位材向的支撑不等式恰等价于存在一个 \(\tau\ge0\) 使
\[
 \begin{pmatrix}2C-\tau I_2&B\\B^\top&\tau I_3\end{pmatrix}\succeq0 .
\]
整个矩阵对两张新世界切架以及 \(\tau\) 仿射。令 \(G=BB^\top\)。实际上
\[
 \max_{|v|=1}\big[\sqrt{v^\top Gv}-v^\top Cv\big]
 =\inf_{\tau>0}{1\over2}\lambda_{\max}(\tau I+G/\tau-2C).
\]
算术几何均值给出“\(\le\)”。若 \(G\ne0\)，右边的凸函数在两端趋于无穷，故有内点极小 \(\tau_*\)。顶特征空间内单位向量的 \(v^\top Gv\) 取满其 Rayleigh 值域闭区间（实一维时是单点）。左右方向导数夹零，故 \(\tau_*^2\) 属于此区间。取使它等于 \(v^\top Gv\) 的顶特征向，前式取等。最后用 Schur 补；\(B=0\) 的情形直接取 \(\tau=0\)。该等价针对线性极支撑窗。旧短侧参考足处选取的方向，仍可能在大幅变形后与新短侧切架失配，因此还须重新定支撑并独立量真 \(G_t,G_0\)。

二维材料上可将 \(\tau\) 压在 \([\sqrt{\lambda_{\min}G},\sqrt{\lambda_{\max}G}]\) 内二分，每步只需一个二阶对称矩阵的顶特征方向。顶根重合时直接从 \(G\) 的两特征向混成使 Rayleigh 值等于 \(\tau^2\) 的两种候选。真方向的最大残差给下界，任正 \(\tau\) 给上界。用于物理交换时，还须对双侧使用同一材料足、同一初始系数；数值测试与严格向外界分开。[完整双向移动架的分离与有限真实控制荷](../scripts/r940_separate_the_complete_metric_windows_of_two_independently_moving_fifth_sphere_tangent_frames.py)。

## 空间局域弦修正改变初张量后的实测整球

从上表的真实四分之一步开始，用分八块定价的空间权与极性一喷重建每一截面。各行只和该行自己的实际初张量比较。独立角径网、非结点时刻和两号法足给出以下最大值。

| 增益 | 新初张量变化 | 三 Gram | 焦比 | 普通弦比 | 硬柱弦比 | 整圈亏量 |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0.000000000 | 0.571595460 | 1.079474561 | 1.065698703 | 1.015482516 | 0.002528552 |
| 0.125 | 0.048465982 | 0.571255321 | 1.076052146 | 1.063997008 | 1.014923502 | 0.002541159 |
| 0.25 | 0.098173348 | 0.570943661 | 1.072749577 | 1.062297968 | 1.014701732 | 0.002558953 |
| 0.5 | 0.201318199 | 0.570320530 | 1.072749577 | 1.058907836 | 1.014731312 | 0.002609269 |
| 0.75 | 0.309445919 | 0.569697652 | 1.075407278 | 1.055528275 | 1.015677647 | 0.002677953 |
| 1 | 0.422567015 | 0.584580268 | 1.087846679 | 1.052159253 | 1.023023805 | 0.002763635 |

综合原有谱、焦和有向弦代价，半步取最小值 6.48460421，旧值为 6.51760806。三分之四步的谱更低，焦峰与硬柱弦峰均较半步大。半步的整圈亏量较旧场增加，当前仍有普通及硬柱法弦超过1的实足。选取半步后必须从其全部非负系数与带号的一阶权还原新初面和各时场。完整重建数据在工件 16603137140，ZIP SHA-256 `3a66e9e0e1d8a0983efc4d84d9ed1eedcbf4adad5795af09ee779735cc9f6868`。[局部非负权与确切还原](../scripts/r940_fit_independent_true_contact_regions_of_the_fifth_sphere_with_spatially_certified_convex_chord_budgets.py)


## 两个切架均实动后的全向分离与第二个半步

在同一个返回的完整半步上，以每材站两张独立变化的真实切架对全部材料方向同时分离，连续检查两向相对速度窗。全部六个有限增益分别完成全角探测。以同一完整峰值择半步，其新初形第一形相对父初形的变化为 .4178968542，三Gram峰由 .5703205304 至 .5697536089，焦峰由 1.0727495767 至 1.0706823897；普通足、硬柱及全角距离亏仍为 1.0589078358、1.0147313123、.0026092691。四分之三步的三Gram峰已达 .8972723885。供重建新实物的工件为 16605405483，ZIP SHA-256 `5661fa805fc0316af707466a62a4f45cc60e633633478fc851ab0dbc71cd4a70`。

下一空间基直接使用材料点的非负四次周期截断真实弦权。其径向支撑严格内含材料区间，两端二喷不动；每站的活权组包含于任一活权的支持邻接表，以二进制有理端点的逐对相交精确检查，逐时间结点即可证全时全材的凸和。各真足的新方向由该足的材料坐标选择，允许原世界支撑未覆盖的邻腰、邻极位置。[全材料支撑、邻接证与六喷](../scripts/r940_fit_material_supported_world_chords_up_to_both_protected_ends_of_the_actual_fifth_sphere.py)


## 邻腰、邻极的材料弦和真实三分之四步

新的支撑与上一段相同的真实第二个半步合成。更新后的独立网包含新交换足，因此零增益的焦峰由原网的 1.07068 升至 1.09063。六个实际增益均用同一组留出的时空站、普通及硬圈弦、整圈距离估价，结果如下。

| 增益 | 三Gram | 焦比 | 普通弦比 | 硬柱弦比 | 整圈亏量 |
|---:|---:|---:|---:|---:|---:|
| 0 | .56975361 | 1.09063425 | 1.05890784 | 1.01473131 | .00260927 |
| .125 | .56973851 | 1.08499344 | 1.05722967 | 1.01431467 | .00253931 |
| .25 | .56972341 | 1.07936029 | 1.05555272 | 1.01389819 | .00246939 |
| .5 | .56969321 | 1.06811765 | 1.05220248 | 1.01306575 | .00232966 |
| .75 | .57097860 | 1.05980968 | 1.04885710 | 1.01223400 | .00219010 |
| 1 | .57561262 | 1.05945471 | 1.04827851 | 1.01140292 | .00205068 |

原定组合代价在 .75 取得 6.42499212，零增益为 6.55182898，全增益为 6.42812150。六组初形张量对本步父初形的变化均不超过 \(2.0\cdot10^{-15}\)。因此这一物步的收益落在后时刻，末件仍存在焦比及两类普通弦比大于1的实足。供重建真实新母场的工件 16606401961，ZIP SHA-256 `84a24530ae250370fa015a81f5782a85ee67415c232341518b4e15b40a3d64fc`。

## 后时材料弦可带号时的四分之一步

初时材料弦系数非负，在其余时间结点给两种符号相同的绝对值覆盖预算。每个时间的张量仍与同一次更新后的实际初形逐材比较。在同一独立网中，六个增益 (0,1/8,1/4,1/2,3/4,1) 的原组合代价依次为 6.42499212、6.42099196、6.41699240、6.42116696、6.42612390、6.43109288。取四分之一步，初张量相对上一步改变 .00024371657。该场的全谱峰 .57064220，焦比 1.05772961，普通法弦比 1.04885710，硬柱法弦比 1.01249722，整圈亏量 .00223386。普通法弦峰在六个增益上取相同值。

实体还原依次取上节的 .75 层及本节的 .25 层。本节实系数文件为 `fifth-sphere-signed-later-material-chords-with-a-convex-initial-body.json`，工件 16611529551 的 ZIP SHA-256 为 `ecb0445a0b4d7fca3bee9a14653a9df44ee3aa6ce278bed796baa881ffa600dc`。此物仍有焦及双足违反。后一方向在实际最坏弦两端分别放位移与一阶材料方向，并让焦、普通双足、硬柱双足各有自己的上界变量。[实际有序双足导数和局部修正](../scripts/r940_rebuild_each_fifth_sphere_inside_its_own_hull_while_solving_for_one_actual_initial_metric_across_all_times.py)

## 从有序双足同时修正普通法弦和硬柱法弦

从上节保存的四分之一步继续。实际有序普通弦的两脚分别置局部材标，第二脚的导数沿 \(N-2d(N\cdot d)/|d|^2\) 和它的反向取样，第一脚另含真实切平面变化。焦、普通双足、柱双足的峰值用三个独立变量。独立网逐相同时计算全部三Gram与新初张量、两号曲率和两种法弦。按上述原组合代价，在六个增益中选中 \(1/8\)。其中零步与非零各步的峰值为

| 增益 | 三Gram相对谱 | 焦比 | 普通法弦比 | 柱法弦比 |
|---|---:|---:|---:|---:|
| 0 | .5706421994 | 1.0577296086 | 1.0488571020 | 1.0124972227 |
| 1/8 | .5705171169 | 1.0578364471 | 1.0487095126 | 1.0082548255 |
| 1/4 | .5703942301 | 1.1188252292 | 1.1201714625 | 1.0040198329 |
| 1/2 | .5701551186 | 1.3039388873 | 1.3833220513 | 1.0092484441 |
| 3/4 | .6658015326 | 1.6524701476 | 2.1483838178 | 1.1092741690 |
| 1 | .8584280673 | 2.2455484150 | 2.9365818312 | 1.3394407199 |

八分之一步的初张量改变 .0840739787，整圈亏量 .0015225802。普通足、柱足和全谱下降，焦比上升 .0001068385。新场的系数及各候选独立网保存在 `fifth-sphere-ordered-two-foot-chords-and-three-independent-geometry-penalties.json`，工件 [16615380715](https://github.com/Rogerhu12/math-research-public/actions/runs/48966081353/artifacts/16615380715) 的 ZIP SHA-256 为 `a068ce9a5d30bab40b48576ce073b62635576361621b8090feadd607b714e374`。

## 固定八分步初面，校正实际双足处的法向二阶导数

从上节的八分步逐项重建世界。沿真实最坏焦点、普通弦两脚与硬柱脚放紧支材料二次型，按当前真实法向安装，第一时间的全部系数为零。每次交换都用候选曲面的完整位置、一阶导数及二阶导数重算。下表来自同一独立空间网和同一组加密时刻，包含零增益在新网找到的较大峰。

| 增益 | 三Gram相对谱 | 焦比 | 普通弦比 | 硬柱弦比 |
|---|---:|---:|---:|---:|
| 0 | .5724301580 | 1.0867793175 | 1.0572848319 | 1.0086207726 |
| 1/16 | .5724301580 | 1.0827773394 | 1.0434886664 | 1.0084614495 |
| 1/8 | .5724301580 | 1.0787820894 | 1.0417342444 | 1.0083021857 |
| 1/4 | .5724301580 | **1.0708120616** | 1.0422037390 | 1.0079838356 |
| 1/2 | .5724301580 | 1.0870303952 | 1.0790012911 | 1.0073478468 |
| 1 | .5737588671 | 1.2939804882 | 1.2831425953 | 1.0158857683 |

取焦比最低的四分之一步，保持其完整初面及全时控制。固定初谱峰仍在 .5724301580，三类几何量仍越界。下一空间控制同时覆盖三Gram活点的两个切向和两个材料一阶方向。复算需现有真实系数档案及验证过的 ZIP SHA-256 `86452a578a68175ab7ac620d73ccfe4ca1d8f359122709c0abb61e93cf45bfb2`。[真实六组候选与全部材料脚](https://github.com/Rogerhu12/math-research-public/actions/runs/48975534201/artifacts/16619269210)

## Actual tangent first jets on the focal-corrected quarter

The compact corrections are centered at the returned metric and contact sites. The two material covectors are independently paired with both tangent world directions at each selected metric site. The earlier normal Hessian columns remain available. The eight time coefficients of each column vanish at the initial time, so the reference metric is still the first form of the same attained initial surface. Comparing the parent again on this independent grid is important because the new angular points expose larger contacts.

| Additional gain | Metric error | Focal ratio | Ordinary foot ratio | Cylinder foot ratio |
|---:|---:|---:|---:|---:|
| 0 | .5724301580 | 1.0827351453 | 1.0544585746 | 1.0105935016 |
| 1/16 | .5704840008 | 1.0811598395 | 1.0538317965 | 1.0111746940 |
| 1/8 | .5697690723 | 1.0795856910 | 1.0531951367 | 1.0117570231 |
| 1/4 | .5795044104 | 1.1064143915 | 1.0612602750 | 1.0129251435 |

The eighth is a complete world field, with every old layer, every new coefficient, the time coordinates and both material/world direction tables retained. Its first three entries improve simultaneously while its cylinder contact grows. The stored full controls are in the [attained physical archive](https://github.com/Rogerhu12/math-research-public/actions/runs/48982171890/artifacts/16622510897), SHA256 `76ec6c596e371f99380bdc49da8cf9323c1a358046d4b62f154c3656f4ab67b8`. The independent evaluation used the 31-by-67 offset grid enlarged by the exchanged addresses and the intervening time stations. All four columns give finite evaluations on this one physical movie.

The continuation restores the actual eighth and preserves its initial reference. At each new cylinder hotspot it releases all three position components and both first derivatives in all three directions. Each exchange includes the differential at the actual nonzero world reached within the fit. The complete two-foot and focal evaluations are charged again on a separate grid.

## The attained coupled cylinder sixteenth

The combined value and first-jet loads use three world coordinates at the moving cap feet of the hard cylinder. Each finite field fixes time zero. The new ordered-foot search includes the rejected contacts from each physical exchange. On the same independent grid the resulting common-step prices are

| Applied coefficient | Relative spectrum | Focal ratio | Ordinary two-foot ratio | Cylinder ratio |
|---|---:|---:|---:|---:|
| 0 | .5707530671 | 1.0795856910 | 1.0634269237 | 1.0117570231 |
| 1/16 | .5702167645 | 1.0744499756 | 1.0623466045 | 1.0111182928 |
| 1/8 | .5696807826 | 1.2350191253 | 1.1159785044 | 1.0104789818 |

The sixteenth improves all four monitored quantities on this grid. The eighth introduces a larger focal violation. The retained coefficients belong to the sixteenth of the last physical proposal. The separately measured re-centered exchange has focal ratio 1.534515274. The authenticated complete output is artifact 16626733423, SHA-256 `3b02a8f2a2c9355d49b781ef37697ecbe87cd4e09b83c00555fd2425f83f3c51`. The continuation applies this same field first and uses both the accepted addresses and the eighth's rejected feet in a coefficient-penalized three-coordinate finite fit. The source verifies the reconstructed parent's four sampled peaks and its unchanged time-zero coefficients. These measurements leave violations of the requested tube and metric windows.
